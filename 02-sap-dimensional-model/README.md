# SAP-Style ERP Ingestion & Dimensional Model

Simulated SAP-style source tables ingested into a conformed star schema, mimicking SAP BW / S/4HANA → analytics warehouse flow.

## Simulated SAP Tables
| File | SAP equivalent | Purpose |
|---|---|---|
| `vbak.csv` | VBAK | Sales order headers |
| `vbap.csv` | VBAP | Sales order line items |
| `mara.csv` | MARA | Materials master |
| `kna1.csv` | KNA1 | Customer master |
| `t001w.csv` | T001W | Plants |

## Target Star Schema
```
             dim_date
                 |
dim_customer — fact_sales_orders — dim_material
                 |
             dim_plant
```

Includes surrogate keys, incremental loads, and SCD Type 2 for dim_customer.

## How to Run
1. Spin up a local PostgreSQL (or use DuckDB for zero-install)
2. `python python/01_load_staging.py` — loads CSVs to staging
3. Run SQL scripts in `/sql/` in order
4. Open `/powerbi/sales_dashboard.pbix`

## Source-to-Target Mapping
See `docs/source_to_target_mapping.md`.
