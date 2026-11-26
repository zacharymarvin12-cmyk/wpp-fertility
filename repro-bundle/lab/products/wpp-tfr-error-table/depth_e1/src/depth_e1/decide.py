"""Pure decision rule for E1, plus the downgrade-only qualifier."""

from __future__ import annotations

from depth_e1.constants import KILL_LO_THRESHOLD, MIN_N


def decide(lo: float | None, n: int, min_n: int = MIN_N, threshold: float = KILL_LO_THRESHOLD) -> str:
    """KILL if the primary partial-ρ CI lower bound is < threshold; otherwise GO.

    NOT_EVALUABLE if n < min_n or lo is not a finite number.
    Exact equality lo == threshold is GO.

    KILL means residual persistence ≥ threshold was not shown at this n,
    not that there is no persistence.
    """
    if n < min_n:
        return "NOT_EVALUABLE"
    if lo is None:
        return "NOT_EVALUABLE"
    try:
        x = float(lo)
    except (TypeError, ValueError):
        return "NOT_EVALUABLE"
    if x != x or x in (float("inf"), float("-inf")):
        return "NOT_EVALUABLE"
    if x < threshold:
        return "KILL"
    return "GO"


def apply_shared_revision_qualifier(
    primary_verdict: str,
    qualifier_lo: float | None,
    n_qual: int,
    min_n: int = MIN_N,
    threshold: float = KILL_LO_THRESHOLD,
) -> str:
    """Downgrade-only: GO → GO_QUALIFIED_SHARED_REVISION if qualifier CI-lo < threshold.

    Cannot upgrade KILL or NOT_EVALUABLE. If the qualifier itself is not
    evaluable, the primary verdict is left unchanged.
    """
    if primary_verdict != "GO":
        return primary_verdict
    if n_qual < min_n:
        return primary_verdict
    if qualifier_lo is None:
        return primary_verdict
    try:
        x = float(qualifier_lo)
    except (TypeError, ValueError):
        return primary_verdict
    if x != x or x in (float("inf"), float("-inf")):
        return primary_verdict
    if x < threshold:
        return "GO_QUALIFIED_SHARED_REVISION"
    return "GO"
