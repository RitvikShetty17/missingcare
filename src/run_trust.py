import pandas as pd
from rules import GROUP_COLUMNS
from trust import assess_all

df = pd.read_csv("data/missingcare_synthetic.csv").drop_duplicates()
res = assess_all(df, GROUP_COLUMNS)
res.to_csv("data/trust_assessment.csv", index=False)

cols = ["group_column", "level", "gap_points", "best_group", "worst_group", "p_value"]
print(res[cols].to_string(index=False))
print()
for _, r in res[res["level"] != "OK"].iterrows():
    print(f"[{r['level']}] {r['group_column']}: {r['message']}\n")