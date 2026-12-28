"""
clean_panel.py —— Panel-data cleaning template (pandas)

The Python counterpart of Stata 01_clean.do, for micro data that is cleaned in
Python before entering Stata. Both files are read fully into memory; for files
larger than memory, filter in chunks with pd.read_stata(..., chunksize=...) first.
Same principles: raw is read-only, filters are recorded, winsorization is traceable.
"""
from __future__ import annotations
import numpy as np
import pandas as pd

RAW = "data/raw"
CLEAN = "data/clean"


def winsorize(s: pd.Series, lower: float = 0.01, upper: float = 0.99) -> pd.Series:
    """Two-sided winsorization by quantile to mitigate outliers."""
    lo, hi = s.quantile(lower), s.quantile(upper)
    return s.clip(lower=lo, upper=hi)


def build_analysis_sample() -> pd.DataFrame:
    # 1. Read and merge (state merge keys and match rate)
    # Keep numeric codes: with value labels converted, treat == 1 would never be true
    main = pd.read_stata(f"{RAW}/main.dta", convert_categoricals=False)
    extra = pd.read_stata(f"{RAW}/extra1.dta", convert_categoricals=False)
    df = main.merge(extra, on=["id", "year"], how="left", indicator=True,
                    validate="m:1")           # stop if extra1 has duplicate keys
    print("merge match rate:", (df["_merge"] == "both").mean().round(3))
    df = df.drop(columns="_merge")

    # 2. Staggered DID: first treated period (never-treated set to 0). Built before
    #    any row is dropped: if the first treated year has a missing Y, building it
    #    after the filters would date the treatment too late
    first = (df[df["treat"] == 1].groupby("id")["year"].min()
             .rename("gvar"))
    df = df.merge(first, on="id", how="left")
    df["gvar"] = df["gvar"].fillna(0).astype(int)

    # 3. Sample filters (record each step)
    n0 = len(df)
    df = df[df["category"] != "excluded_group"]
    df = df[~df["name"].str.contains("FLAG", na=False)]
    df = df.dropna(subset=["Y", "treat"])
    print(f"sample filtering: {n0} -> {len(df)}")

    # 4. Variable construction (formula + source notes, per the variable-definition table)
    asset = df["asset"].where(df["asset"] > 0)   # asset <= 0 -> missing, not -inf
    df["size"] = np.log(asset)                # Size = ln(total assets)
    df["lev"] = df["debt"] / asset            # Leverage ratio
    df["roa"] = df["ni"] / asset              # Return on assets
    for v in ("industry", "area"):            # dummies industry_1 ... for 06_dml.do
        code = df[v].mask(df[v] == "").rank(method="dense")   # 1, 2, ...; missing stays missing
        for k in range(1, int(code.max()) + 1):
            df[f"{v}_{k}"] = (code == k).astype(float).where(code.notna())

    # 5. Winsorize
    for v in ["Y", "size", "lev", "roa"]:
        df[v] = winsorize(df[v])

    return df


if __name__ == "__main__":
    out = build_analysis_sample()
    out.to_stata(f"{CLEAN}/analysis.dta", write_index=False, version=118)
    print("analysis.dta generated, N =", len(out))
