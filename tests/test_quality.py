import pandas as pd
import numpy as np
from quality import (record_count, missingness, duplicate_summary,
                     invalid_categories, completeness_score, required_field_gaps)


def sample():
    return pd.DataFrame({
        "patient_id": ["P1", "P2", "P2", "P3"],
        "age_group": ["18-34", "35-49", "35-49", "99+"],
        "race_ethnicity": ["White", None, None, "Asian"],
        "insurance_status": ["Private", "Medicaid", "Medicaid", "Uninsured"],
        "service_type": ["Primary Care", "primary care", "primary care", "Chronic Care"],
        "appointment_completed": ["Yes", "No", "No", "Yes"],
        "outcome_status": ["Improved", np.nan, np.nan, "Stable"],
    })


def test_record_count():
    assert record_count(sample()) == 4


def test_missingness_outcome():
    m = missingness(sample()).set_index("column")
    assert m.loc["outcome_status", "missing_pct"] == 50.0


def test_duplicates():
    d = duplicate_summary(sample())
    assert d["full_row_duplicates"] == 1
    assert d["duplicate_patient_ids"] == 1


def test_invalid_categories():
    bad = invalid_categories(sample())
    assert "primary care" in bad["invalid_value"].values
    assert "99+" in bad["invalid_value"].values


def test_required_gaps():
    gaps = required_field_gaps(sample())
    assert gaps.loc[gaps["column"] == "race_ethnicity", "blank_count"].iloc[0] == 2


def test_completeness_between_0_and_100():
    assert 0 <= completeness_score(sample()) <= 100