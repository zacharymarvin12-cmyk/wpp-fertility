from depth_e2.constants import KILL_LO_THRESHOLD, MIN_N
from depth_e2.decide import apply_shared_revision_qualifier, decide, decide_overall


def test_best_case_passes():
    assert decide(0.50, n=200) == "GO"
    assert decide(0.10, n=200) == "GO"
    assert decide(KILL_LO_THRESHOLD, n=200) == "GO"


def test_near_miss_fails():
    assert decide(0.099, n=200) == "KILL"
    assert decide(KILL_LO_THRESHOLD - 1e-12, n=200) == "KILL"


def test_null_kills():
    assert decide(-0.05, n=200) == "KILL"
    assert decide(0.0, n=200) == "KILL"
    assert decide(0.09, n=200) == "KILL"


def test_not_evaluable():
    assert decide(0.9, n=MIN_N - 1) == "NOT_EVALUABLE"
    assert decide(None, n=200) == "NOT_EVALUABLE"
    assert decide(float("nan"), n=200) == "NOT_EVALUABLE"
    assert decide(float("inf"), n=200) == "NOT_EVALUABLE"
    assert decide("not-a-number", n=200) == "NOT_EVALUABLE"


def test_min_n_boundary():
    assert decide(0.5, n=MIN_N) == "GO"
    assert decide(0.05, n=MIN_N) == "KILL"


def test_overall_downgrade_only_relative_to_e1():
    assert decide_overall(["GO", "GO", "GO", "GO"]) == "E1_ROBUST_TO_VINTAGE"
    assert decide_overall(["GO", "GO", "GO", "KILL"]) == "E1_ROBUST_TO_VINTAGE"
    assert decide_overall(["GO", "GO", "KILL", "KILL"]) == "E1_QUALIFIED_VINTAGE_DEPENDENT"
    assert decide_overall(["GO", "KILL", "KILL", "KILL"]) == "E1_QUALIFIED_VINTAGE_DEPENDENT"
    assert decide_overall(["GO", "GO", "NOT_EVALUABLE", "NOT_EVALUABLE"]) == "NOT_EVALUABLE"
    assert decide_overall(["GO", "GO", "GO", "NOT_EVALUABLE"]) == "E1_ROBUST_TO_VINTAGE"
    assert decide_overall(["KILL", "KILL", "NOT_EVALUABLE", "NOT_EVALUABLE"]) == "NOT_EVALUABLE"


def test_qualifier_downgrade_only():
    assert apply_shared_revision_qualifier("E1_ROBUST_TO_VINTAGE", 2) == "E1_ROBUST_TO_VINTAGE_QUALIFIED_SHARED_REVISION"
    assert apply_shared_revision_qualifier("E1_ROBUST_TO_VINTAGE", 1) == "E1_ROBUST_TO_VINTAGE"
    assert apply_shared_revision_qualifier("E1_ROBUST_TO_VINTAGE", 0) == "E1_ROBUST_TO_VINTAGE"
    assert apply_shared_revision_qualifier("E1_QUALIFIED_VINTAGE_DEPENDENT", 4) == "E1_QUALIFIED_VINTAGE_DEPENDENT"
    assert apply_shared_revision_qualifier("NOT_EVALUABLE", 4) == "NOT_EVALUABLE"
