"""Pure decision rule for the depth gate-zero official call."""

from __future__ import annotations

from depth_g0.constants import KILL_LO_THRESHOLD, MIN_N


def decide(lo: float | None, n: int, min_n: int = MIN_N, threshold: float = KILL_LO_THRESHOLD) -> str:
    """KILL if the partial-ρ CI lower bound is < threshold; otherwise GO.

    NOT_EVALUABLE if n < min_n or lo is not a finite number.
    Exact equality lo == threshold is GO.
    """
    if n < min_n:
        return "NOT_EVALUABLE"
    if lo is None:
        return "NOT_EVALUABLE"
    try:
        x = float(lo)
    except (TypeError, ValueError):
        return "NOT_EVALUABLE"
    if x != x or x in (float("inf"), float("-inf")):  # NaN or inf
        return "NOT_EVALUABLE"
    if x < threshold:
        return "KILL"
    return "GO"
