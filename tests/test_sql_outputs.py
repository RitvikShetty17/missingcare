import pandas as pd

def test_group_output_exists_and_valid():
    df = pd.read_csv("data/outcome_completeness_by_group.csv")
    assert {"group_column", "group_value", "records",
            "outcomes_recorded", "outcome_completeness_pct"} <= set(df.columns)
    assert df["outcome_completeness_pct"].between(0, 100).all()

def test_insurance_gap_is_large():
    df = pd.read_csv("data/outcome_completeness_by_group.csv")
    ins = df[df["group_column"] == "insurance_status"]["outcome_completeness_pct"]
    assert ins.max() - ins.min() > 10