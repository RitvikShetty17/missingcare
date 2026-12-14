import pandas as pd
from rules import ALLOWED, REQUIRED, ID_COLUMN


def load_data(path_or_buffer):
    return pd.read_csv(path_or_buffer)


def record_count(df):
    return len(df)


def missingness(df):
    out = pd.DataFrame({
        "missing_count": df.isna().sum(),
        "missing_pct": (df.isna().mean() * 100).round(1),
    })
    out["completeness_pct"] = (100 - out["missing_pct"]).round(1)
    return out.sort_values("missing_pct", ascending=False).reset_index(names="column")


def duplicate_summary(df):
    return {
        "full_row_duplicates": int(df.duplicated().sum()),
        "duplicate_patient_ids": int(df[ID_COLUMN].duplicated().sum()) if ID_COLUMN in df else 0,
    }


def invalid_categories(df):
    rows = []
    for col, allowed in ALLOWED.items():
        if col not in df.columns:
            continue
        bad = df[col].dropna()
        bad = bad[~bad.isin(allowed)]
        for value, count in bad.value_counts().items():
            rows.append({"column": col, "invalid_value": value, "count": int(count)})
    return pd.DataFrame(rows, columns=["column", "invalid_value", "count"])


def required_field_gaps(df):
    rows = []
    for col in REQUIRED:
        if col in df.columns:
            n = int(df[col].isna().sum())
            if n:
                rows.append({"column": col, "blank_count": n})
    return pd.DataFrame(rows, columns=["column", "blank_count"])


def completeness_score(df):
    if df.size == 0:
        return 0.0
    return round(float(df.notna().sum().sum() / df.size * 100), 1)


def run_all(df):
    return {
        "records": record_count(df),
        "completeness_score": completeness_score(df),
        "missingness": missingness(df),
        "duplicates": duplicate_summary(df),
        "invalid_categories": invalid_categories(df),
        "required_gaps": required_field_gaps(df),
    }