"""
Load simulated SAP exports into staging tables.
"""
import os
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()
CONN = os.getenv("DB_CONN", "postgresql://user:pass@localhost/sap_dwh")

SOURCES = {
    "stg_vbak":  "../data/sap_exports/vbak.csv",
    "stg_vbap":  "../data/sap_exports/vbap.csv",
    "stg_mara":  "../data/sap_exports/mara.csv",
    "stg_kna1":  "../data/sap_exports/kna1.csv",
    "stg_t001w": "../data/sap_exports/t001w.csv",
}

def main():
    engine = create_engine(CONN)
    for table, path in SOURCES.items():
        df = pd.read_csv(path)
        df.columns = [c.lower() for c in df.columns]
        df.to_sql(table, engine, if_exists="replace", index=False)
        print(f"Loaded {len(df)} rows into {table}")

if __name__ == "__main__":
    main()
