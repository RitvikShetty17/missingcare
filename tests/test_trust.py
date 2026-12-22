import numpy as np
import pandas as pd
from trust import assess


def build(spec):
    g, o = [], []
    for name, n, recorded in spec:
        g += [name] * n
        o += ["Improved"] * recorded + [np.nan] * (n - recorded)
    return pd.DataFrame({"grp": g, "outcome_status": o})


def test_large_gap_is_unreliable():
    df = build([("A", 500, 470), ("B", 500, 335)])
    r = assess(df, "grp")
    assert r["level"] == "UNRELIABLE"
    assert r["worst_group"] == "B"


def test_equal_completeness_is_ok():
    df = build([("A", 500, 450), ("B", 500, 450)])
    assert assess(df, "grp")["level"] == "OK"


def test_small_group_is_excluded_and_flagged():
    df = build([("A", 500, 450), ("B", 500, 450), ("C", 10, 5)])
    r = assess(df, "grp")
    assert r["level"] == "CAUTION"
    assert "C" in r["small_groups_excluded"]