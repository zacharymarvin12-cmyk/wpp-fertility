"""Best-case passes, near-miss fails, null KILL, exact threshold GO."""

from depth_g0.constants import KILL_LO_THRESHOLD, MIN_N
from depth_g0.decide import decide


def test_best_case_passes():
    assert decide(0.50, n=200) == "GO"
    assert decide(0.85, n=200) == "GO"
    assert decide(0.20, n=200) == "GO"  # exact threshold is GO


def test_near_miss_fails():
    assert decide(0.199, n=200) == "KILL"
    assert decide(KILL_LO_THRESHOLD - 1e-12, n=200) == "KILL"


def test_null_kills():
    assert decide(-0.05, n=200) == "KILL"
    assert decide(0.0, n=200) == "KILL"
    assert decide(0.19, n=200) == "KILL"


def test_not_evaluable():
    assert decide(0.9, n=MIN_N - 1) == "NOT_EVALUABLE"
    assert decide(None, n=200) == "NOT_EVALUABLE"
    assert decide(float("nan"), n=200) == "NOT_EVALUABLE"
    assert decide(float("inf"), n=200) == "NOT_EVALUABLE"
    assert decide("not-a-number", n=200) == "NOT_EVALUABLE"


def test_min_n_boundary():
    assert decide(0.5, n=MIN_N) == "GO"
    assert decide(0.1, n=MIN_N) == "KILL"
