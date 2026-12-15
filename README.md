# missingcare
Healthcare data quality &amp; equity audit app


## Data quality checks
MissingCare checks record count, missingness, duplicates, invalid categories,
and completeness. Rules are defined in `src/rules.py` and `docs/quality_rules.md`.
Run tests with `pytest`.
SQL analysis (DuckDB) lives in `sql/` and runs with `python src/run_sql.py`.