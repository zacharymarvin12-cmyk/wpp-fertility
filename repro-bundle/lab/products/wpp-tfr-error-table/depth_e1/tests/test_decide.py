"""Best-case passes, near-miss fails, null KILL, exact threshold GO, qualifier."""

from depth_e1.constants import KILL_LO_THRESHOLD, MIN_N
from depth_e1.decide import apply_shared_revision_qualifier, decide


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


def test_qualifier_downgrade_only():
    assert apply_shared_revision_qualifier("GO", 0.05, 200) == "GO_QUALIFIED_SHARED_REVISION"
    assert apply_shared_revision_qualifier("GO", 0.099, 200) == "GO_QUALIFIED_SHARED_REVISION"
    assert apply_shared_revision_qualifier("GO", 0.10, 200) == "GO"
    assert apply_shared_revision_qualifier("GO", 0.40, 200) == "GO"
    # cannot upgrade
    assert apply_shared_revision_qualifier("KILL", 0.05, 200) == "KILL"
    assert apply_shared_revision_qualifier("KILL", 0.50, 200) == "KILL"
    assert apply_shared_revision_qualifier("NOT_EVALUABLE", 0.05, 200) == "NOT_EVALUABLE"
    # qualifier not evaluable: leave GO unchanged
    assert apply_shared_revision_qualifier("GO", None, 200) == "GO"
    assert apply_shared_revision_qualifier("GO", float("nan"), 200) == "GO"
    assert apply_shared_revision_qualifier("GO", 0.05, MIN_N - 1) == "GO"
