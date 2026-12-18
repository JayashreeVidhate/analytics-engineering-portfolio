"""
Run a suite of data quality rules against a dataset, log results.
"""
import pandas as pd
from datetime import datetime, timedelta

def null_check(df, col):
    nulls = df[col].isnull().sum()
    return {"rule": f"{col} not null", "failed": int(nulls)}

def range_check(df, col, min_v, max_v):
    bad = df[(df[col] < min_v) | (df[col] > max_v)].shape[0]
    return {"rule": f"{col} in [{min_v},{max_v}]", "failed": int(bad)}

def duplicate_check(df, col):
    dups = df[col].duplicated().sum()
    return {"rule": f"{col} unique", "failed": int(dups)}

def accepted_values(df, col, allowed):
    bad = (~df[col].isin(allowed)).sum()
    return {"rule": f"{col} in {allowed}", "failed": int(bad)}

def freshness_check(df, date_col, max_days):
    max_date = pd.to_datetime(df[date_col]).max()
    stale = (datetime.now() - max_date).days > max_days
    return {"rule": f"{date_col} freshness <= {max_days}d", "failed": int(stale)}

def run_all(df):
    results = [
        null_check(df, "sale_id"),
        null_check(df, "unit_price"),
        range_check(df, "unit_price", 0, 10000),
        duplicate_check(df, "sale_id"),
        accepted_values(df, "region_code", ["DE-N","DE-S","DE-E","DE-W"]),
        freshness_check(df, "sale_date", 7),
    ]
    results_df = pd.DataFrame(results)
    results_df["run_at"] = datetime.utcnow()
    print(results_df)
    failed = results_df[results_df["failed"] > 0]
    if not failed.empty:
        print("ALERT: Data quality failures detected")
    return results_df

if __name__ == "__main__":
    sample = pd.DataFrame({
        "sale_id": [1, 2, 3, 3],
        "sale_date": pd.to_datetime(["2025-01-01","2025-01-02","2025-01-03","2025-01-04"]),
        "region_code": ["DE-N","DE-X","DE-S","DE-W"],
        "unit_price": [10.0, -1.0, 15.0, 20.0],
    })
    run_all(sample)
