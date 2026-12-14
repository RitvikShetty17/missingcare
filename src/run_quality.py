from quality import load_data, run_all

df = load_data("data/missingcare_synthetic.csv")
r = run_all(df)

print("Records:", r["records"])
print("Overall completeness:", r["completeness_score"], "%")
print("\nMissingness:\n", r["missingness"].to_string(index=False))
print("\nDuplicates:", r["duplicates"])
print("\nInvalid categories:\n", r["invalid_categories"].to_string(index=False))
print("\nRequired field gaps:\n", r["required_gaps"].to_string(index=False))