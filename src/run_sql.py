import pathlib
import duckdb

con = duckdb.connect()
con.execute("CREATE VIEW patients AS SELECT * FROM read_csv('data/missingcare_synthetic.csv', header=true, all_varchar=true)")
con.execute("CREATE VIEW patients_clean AS SELECT DISTINCT * FROM patients")

raw_n, clean_n = con.execute(
    "SELECT (SELECT COUNT(*) FROM patients), (SELECT COUNT(*) FROM patients_clean)"
).fetchone()
print(f"Rows raw: {raw_n} | after removing exact duplicates: {clean_n}\n")

for f in sorted(pathlib.Path("sql").glob("*.sql")):
    print(f"--- {f.name}")
    print(con.execute(f.read_text()).df().to_string(index=False), "\n")

GROUPS = ["insurance_status", "race_ethnicity", "age_group",
          "service_type", "language_access", "transportation_barrier"]

parts = [f"""
    SELECT '{g}' AS group_column,
           COALESCE({g}, 'Missing') AS group_value,
           COUNT(*) AS records,
           COUNT(outcome_status) AS outcomes_recorded,
           ROUND(100.0 * COUNT(outcome_status) / COUNT(*), 1) AS outcome_completeness_pct
    FROM patients_clean
    GROUP BY {g}""" for g in GROUPS]

result = con.execute(
    f"SELECT * FROM ({' UNION ALL '.join(parts)}) ORDER BY group_column, outcome_completeness_pct"
).df()

result.to_csv("data/outcome_completeness_by_group.csv", index=False)
print(result.to_string(index=False))

gap = (result.groupby("group_column")["outcome_completeness_pct"]
       .agg(lambda s: round(s.max() - s.min(), 1))
       .sort_values(ascending=False))
print("\nLargest completeness gap (max - min, in points):\n", gap)