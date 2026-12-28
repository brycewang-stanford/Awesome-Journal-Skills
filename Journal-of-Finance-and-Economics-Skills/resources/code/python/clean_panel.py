"""
clean_panel.py —— 面板数据清洗模板（pandas）

对应 Stata 01_clean.do 的 Python 版，产出同名变量，适合先在 Python 清洗再进 Stata。
数据全部读入内存；超出内存的大库（工业企业库、海关库、税收调查）先用
pd.read_stata(..., chunksize=...) 分块筛选。原则同：原始只读、筛选留痕、缩尾可追溯。
"""
from __future__ import annotations
import numpy as np
import pandas as pd

RAW = "data/raw"
CLEAN = "data/clean"


def winsorize(s: pd.Series, lower: float = 0.01, upper: float = 0.99) -> pd.Series:
    """按分位双侧缩尾，缓解极端值。"""
    lo, hi = s.quantile(lower), s.quantile(upper)
    return s.clip(lower=lo, upper=hi)


def build_analysis_sample() -> pd.DataFrame:
    # 1. 读入与合并（明确合并键与匹配率）
    # 不转值标签：否则 treat == 1 恒为假
    fin = pd.read_stata(f"{RAW}/firm_financials.dta", convert_categoricals=False)
    gov = pd.read_stata(f"{RAW}/governance.dta", convert_categoricals=False)
    pol = pd.read_stata(f"{RAW}/policy.dta", convert_categoricals=False)    # 含处理变量 treat
    df = fin
    for name, other, keys in (("governance", gov, ["stkcd", "year"]),
                              ("policy", pol, ["city", "year"])):
        df = df.merge(other, on=keys, how="left", indicator=True,
                      validate="m:1")                 # 被并入表的键有重复则报错
        print(f"{name} 合并匹配率:", (df["_merge"] == "both").mean().round(3))
        df = df.drop(columns="_merge")
    df["id"] = df.groupby("stkcd").ngroup() + 1       # 数值型个体编号

    # 2. 交叠 DID：首次受处理年份（从不处理者设为 0）。必须在删样本之前生成：
    #    若首个受处理年份的 Y 缺失，删样本后再算会把处理时点推后。政策按城市推行，故按
    #    城市取首年：按企业取，会把处理开始后才进入样本的企业误记为进入当年才受处理
    #    （处理在企业层面分配则把 "city" 改为 "id"；迁过城市的企业须先固定为初始城市）
    first = (df[df["treat"] == 1].groupby("city")["year"].min()
             .rename("gvar"))
    df = df.merge(first, on="city", how="left")
    df["gvar"] = df["gvar"].fillna(0).astype(int)

    # 3. 样本筛选（每步留痕）
    n0 = len(df)
    df = df[df["industry"] != "金融业"]
    df = df[~df["stknm"].str.contains("ST", na=False)]
    df = df.dropna(subset=["rd_invest", "treat"])
    print(f"样本筛选: {n0} → {len(df)}")

    # 4. 变量构造（公式 + 来源注释，对应变量定义表）
    asset = df["asset"].where(df["asset"] > 0)   # 总资产 <= 0 记为缺失，避免 -inf
    df["size"] = np.log(asset)                # 企业规模 = ln(总资产), CSMAR
    df["lev"] = df["debt"] / asset            # 资产负债率
    df["roa"] = df["ni"] / asset              # 总资产收益率
    # 数值编码 1, 2, ...（供 Stata 聚类与 absorb(a#b)）；空字符串记为缺失，与 egen group() 一致
    for v, code in (("city", "city_code"), ("industry", "ind_code"), ("province", "prov_code")):
        df[code] = df[v].mask(df[v] == "").rank(method="dense")
    for v, code in (("industry", "ind_code"), ("province", "prov_code")):
        for k in range(1, int(df[code].max()) + 1):  # 虚拟变量 industry_1 ...，供 06_dml.do
            df[f"{v}_{k}"] = (df[code] == k).astype(float).where(df[code].notna())

    # 5. 缩尾
    for v in ["rd_invest", "size", "lev", "roa"]:
        df[v] = winsorize(df[v])

    return df


if __name__ == "__main__":
    out = build_analysis_sample()
    out.to_stata(f"{CLEAN}/analysis.dta", write_index=False, version=118)
    print("analysis.dta 已生成, N =", len(out))
