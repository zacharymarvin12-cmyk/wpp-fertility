import numpy as np
import pandas as pd

from depth_e4.analyze import IN_SAMPLE_NOTES, assign_tiers, build_past_only_table
from depth_e4.wpp_io import errors_for, tag_source


def test_assign_tiers_cuts_and_ties():
    # 1,1,2,3,3,9 → q1=1.666..., q2=3.0; values == q2 stay in tier 2.
    x = np.array([1.0, 1.0, 2.0, 3.0, 3.0, 9.0])
    t, q1, q2 = assign_tiers(x)
    assert t.tolist() == [1, 1, 2, 2, 2, 3]
    assert q1 < 2.0 < q2
    assert abs(q2 - 3.0) < 1e-12


def test_in_sample_citations():
    assert abs(IN_SAMPLE_NOTES["s1s2_tier_spearman"] - 0.3614) < 1e-6
    assert abs(IN_SAMPLE_NOTES["e1_partial_rho"] - 0.5309783510734284) < 1e-9
    assert "in-sample" in IN_SAMPLE_NOTES["window_label"]
    assert "not a claim" in IN_SAMPLE_NOTES["wording_ban"].lower()


def test_build_past_only_does_not_load_e1_window(monkeypatch):
    calls = []

    def wrapped(df, vintage, period, years):
        calls.append((vintage, period, tuple(years)))
        if set(years) & {2021, 2022, 2023} or period == "2020-2025":
            raise AssertionError("builder must not score the 2021-23 window")
        return errors_for(df, vintage, period, years)

    monkeypatch.setattr("depth_e4.analyze.errors_for", wrapped)
    table, meta = build_past_only_table()
    assert meta["e1_window_errors_loaded"] is False
    assert meta["n"] >= 100
    assert set(table["tier"].unique()) <= {1, 2, 3}
    assert table["realized_source"].eq("WPP 2024 estimates").all()
    assert "abs_e_past" in table.columns
    assert not any(set(y) & {2021, 2022, 2023} for _, _, y in calls)
    assert all(p != "2020-2025" for _, p, _ in calls)


def test_no_decide_module():
    import importlib

    with __import__("pytest").raises(ModuleNotFoundError):
        importlib.import_module("depth_e4.decide")
