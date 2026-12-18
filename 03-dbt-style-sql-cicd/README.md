# dbt-Style Modular SQL with Git CI/CD

Modular SQL transformations using **dbt Core + DuckDB** with automated testing via **PyTest** and **GitHub Actions**.

## Structure
```
models/
├── staging/       -- 1:1 with raw sources, light cleaning
├── intermediate/  -- business logic, joins
└── marts/         -- final, user-facing tables
tests/             -- custom data tests
macros/            -- reusable Jinja/SQL
```

## Tech Stack
- dbt Core (free, open source)
- DuckDB (zero-install SQL engine)
- PyTest (unit tests)
- GitHub Actions (CI)

## How to Run
```bash
pip install -r requirements.txt
dbt init         # if first time
dbt debug
dbt run
dbt test
```

## CI/CD
Every push triggers `.github/workflows/ci.yml` which runs:
- `dbt compile`
- `dbt run` against DuckDB
- `dbt test` (built-in + custom tests)
- `pytest tests/`

## Data Tests Included
- Uniqueness, not-null, accepted values, referential integrity
- Freshness checks on source tables
- Custom test: revenue values must be positive
