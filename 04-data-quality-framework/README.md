# Automated Data Quality Framework

Python-based data quality framework combining **PyTest** and **Great Expectations** to validate pipeline outputs, with a Power BI monitoring report.

## Checks Included
- Null checks on required columns
- Referential integrity (FK orphans)
- Range checks (business bounds)
- Duplicate detection
- Freshness (max date within threshold)
- Accepted-value enum checks

## Tech Stack
- Python (Pandas, SQLAlchemy)
- Great Expectations (expectation suites)
- PyTest (unit tests on transformation logic)
- Power BI (monitoring report)

## How to Run
```bash
pip install -r requirements.txt
python python/run_validations.py
pytest python/ -v
```

Results are written to `dq_results` table (or local SQLite for demo) and visualized in `powerbi/dq_monitor.pbix`.

## Example Expectation
```python
validator.expect_column_values_to_not_be_null("sale_id")
validator.expect_column_values_to_be_between("unit_price", min_value=0, max_value=10000)
validator.expect_column_values_to_be_in_set("region_code", ["DE-N","DE-S","DE-E","DE-W"])
```
