"""
dml_doubleml.py —— 双重机器学习（DoubleML，Bach et al. 2022）

对应 Stata 06_dml.do。偏线性模型 (PLR)：Y = θ·D + g(X) + ε，D = m(X) + v。
报告要素：模型类型、交叉拟合折数 K、干扰函数学习器、正交得分标准误，并对
不同学习器做稳健性对比（Chernozhukov et al. 2018）。面板数据按企业（id）聚类：
同一企业的观测分在同一折，标准误按企业聚类。
"""
from __future__ import annotations
import numpy as np
import pandas as pd
from doubleml import DoubleMLData, DoubleMLPLR
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.linear_model import LassoCV

np.random.seed(20260606)                  # 分折与学习器可复现

df = pd.read_stata("data/clean/analysis.dta", convert_categoricals=False)
y_col = "rd_invest"                       # ← 结果变量
d_col = "digital"                         # ← 处理变量
controls = ["size", "lev", "roa", "age", "soe"]          # ← 控制变量（与 06_dml.do 一致）
factors = ["industry", "province"]        # ← 分类控制，转为虚拟变量
df[factors] = df[factors].mask(df[factors] == "")     # Stata 的字符型缺失是空字符串
df = df.dropna(subset=[y_col, d_col] + controls + factors)   # DoubleML 不接受缺失值
dummies = pd.get_dummies(df[factors].astype("category"),
                         drop_first=True, dtype=float)
x_cols = controls + list(dummies.columns)
df = df[["id", y_col, d_col] + controls].join(dummies)

dml_data = DoubleMLData(df, y_col=y_col, d_cols=d_col, x_cols=x_cols,
                        cluster_cols="id")               # 需要 doubleml >= 0.11

learners = {
    "lasso": (LassoCV(), LassoCV()),
    "rf": (RandomForestRegressor(n_estimators=500, min_samples_leaf=5),
           RandomForestRegressor(n_estimators=500, min_samples_leaf=5)),
    "gbm": (GradientBoostingRegressor(), GradientBoostingRegressor()),
}

# 对每种学习器估计，做稳健性对比
for name, (ml_l, ml_m) in learners.items():
    plr = DoubleMLPLR(dml_data, ml_l=ml_l, ml_m=ml_m, n_folds=5, n_rep=5)
    plr.fit()
    print(f"[{name}] theta = {plr.coef[0]:.4f}  se = {plr.se[0]:.4f}  "
          f"95%CI = {plr.confint().values.round(4).tolist()}")
