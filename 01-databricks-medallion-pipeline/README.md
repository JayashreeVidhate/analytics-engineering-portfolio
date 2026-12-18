# Azure Databricks Medallion Pipeline (Bronze / Silver / Gold)

End-to-end data pipeline on **Databricks Community Edition** following the medallion architecture.

## Architecture
```
Raw CSV → Bronze (raw ingestion) → Silver (cleansed & conformed) → Gold (aggregated marts) → Analytics / Power BI
```

## Tech Stack
- Azure Databricks (Community Edition — free)
- PySpark + Spark SQL
- Delta Lake (ACID, time travel, schema evolution)

## Notebooks
- `01_bronze_ingest.py` — raw file ingestion into Bronze Delta tables
- `02_silver_transform.py` — cleansing, deduplication, type casting
- `03_gold_aggregate.py` — business aggregations for reporting
- `04_time_travel_demo.py` — demonstrates Delta Lake time travel

## How to Run
1. Create a free Databricks Community Edition account: https://community.cloud.databricks.com
2. Upload CSVs from `/data/` to DBFS `/FileStore/tables/`
3. Import notebooks from `/notebooks/` into your workspace
4. Run them in order 01 → 02 → 03

## Data Contracts
Each layer has a documented schema and SLA in `/docs/`.
