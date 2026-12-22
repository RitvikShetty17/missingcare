import numpy as np
import pandas as pd
from scipy.stats import chi2_contingency
from rules import (OUTCOME_COL, MIN_GROUP_SIZE, GAP_CAUTION,
                   GAP_UNRELIABLE, ALPHA)


def group_completeness(df, group_col, outcome_col=OUTCOME_COL):
    g = df.assign(_g=df[group_col].fillna("Missing")).groupby("_g")[outcome_col]
    t = pd.DataFrame({"records": g.size(), "outcomes_recorded": g.count()})
    t = t.reset_index(names="group_value")
    t["outcome_completeness_pct"] = (
        t["outcomes_recorded"] / t["records"] * 100).round(1)
    return t


def assess(df, group_col, outcome_col=OUTCOME_COL):
    t = group_completeness(df, group_col, outcome_col)
    small = t[t["records"] < MIN_GROUP_SIZE]
    big = t[t["records"] >= MIN_GROUP_SIZE]
    small_names = ", ".join(small["group_value"].astype(str))

    out = {"group_column": group_col, "groups_compared": len(big),
           "small_groups_excluded": small_names, "best_group": None,
           "best_pct": None, "worst_group": None, "worst_pct": None,
           "gap_points": 0.0, "p_value": None}

    if len(big) < 2:
        out["level"] = "CAUTION"
        out["message"] = (f"Not enough groups with at least {MIN_GROUP_SIZE} "
                          f"records to compare {group_col}.")
        return out

    best = big.loc[big["outcome_completeness_pct"].idxmax()]
    worst = big.loc[big["outcome_completeness_pct"].idxmin()]
    gap = round(float(best["outcome_completeness_pct"]
                      - worst["outcome_completeness_pct"]), 1)

    observed = np.array([big["outcomes_recorded"],
                         big["records"] - big["outcomes_recorded"]]).T
    p = 1.0 if (observed.sum(axis=0) == 0).any() else chi2_contingency(observed)[1]
    significant = p < ALPHA

    if gap >= GAP_UNRELIABLE and significant:
        level = "UNRELIABLE"
    elif gap >= GAP_CAUTION and significant:
        level = "CAUTION"
    else:
        level = "OK"
    if level == "OK" and len(small) > 0:
        level = "CAUTION"

    out.update({"best_group": best["group_value"],
                "best_pct": float(best["outcome_completeness_pct"]),
                "worst_group": worst["group_value"],
                "worst_pct": float(worst["outcome_completeness_pct"]),
                "gap_points": gap, "p_value": float(p), "level": level})

    if level in ("UNRELIABLE", "CAUTION") and gap >= GAP_CAUTION:
        prefix = ("Outcome comparison may be unreliable. "
                  if level == "UNRELIABLE" else "Use caution. ")
        msg = (f"{prefix}{best['group_value']} has {out['best_pct']:.0f}% outcome "
               f"completeness while {worst['group_value']} has {out['worst_pct']:.0f}%. "
               f"Because missing outcome information is substantially higher in "
               f"{worst['group_value']}, observed outcome differences may not "
               f"represent actual differences between groups.")
    elif level == "OK":
        msg = "No material difference in outcome completeness across groups."
    else:
        msg = "Outcome completeness is similar across the larger groups."
    if len(small) > 0:
        msg += (f" Groups with fewer than {MIN_GROUP_SIZE} records were excluded "
                f"from the comparison: {small_names}.")
    out["message"] = msg
    return out


def assess_all(df, group_columns, outcome_col=OUTCOME_COL):
    rows = [assess(df, c, outcome_col) for c in group_columns if c in df.columns]
    return pd.DataFrame(rows)