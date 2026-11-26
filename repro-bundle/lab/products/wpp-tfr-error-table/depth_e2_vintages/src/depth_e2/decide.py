"""Pure decision rules for E2 (downgrade-only vintage robustness panel for E1)."""

from __future__ import annotations

from depth_e2.constants import KILL_LO_THRESHOLD, MIN_N, N_PAIRS_REQUIRED


def decide(lo: float | None, n: int, min_n: int = MIN_N, threshold: float = KILL_LO_THRESHOLD) -> str:
    """Per-pair line, unchanged from E1: KILL if CI-lo is < threshold; otherwise GO.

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


def decide_overall(pair_verdicts: list[str], n_required: int = N_PAIRS_REQUIRED) -> str:
    """Downgrade-only relative to E1, on the same 2021–23 window (seen in aggregate).

    If at least n_required pairs are GO, return E1_ROBUST_TO_VINTAGE — this
    does not upgrade E1; it only records robustness to vintage choice.
    If fewer than n_required pairs are GO and at least n_required are
    evaluable, return E1_QUALIFIED_VINTAGE_DEPENDENT.
    NOT_EVALUABLE if fewer than n_required pairs are evaluable and the GO
    count is below n_required.
    """
    n_go = sum(v == "GO" for v in pair_verdicts)
    n_eval = sum(v in ("GO", "KILL") for v in pair_verdicts)
    if n_go >= n_required:
        return "E1_ROBUST_TO_VINTAGE"
    if n_eval < n_required:
        return "NOT_EVALUABLE"
    return "E1_QUALIFIED_VINTAGE_DEPENDENT"


def apply_shared_revision_qualifier(
    primary_verdict: str,
    n_go_pairs_with_qualifier_kill: int,
    n_fail_needed: int = 2,
) -> str:
    """Downgrade-only on E1_ROBUST_TO_VINTAGE if the revision qualifier fails
    on at least n_fail_needed of the GO pairs. Cannot upgrade a vintage
    downgrade or NOT_EVALUABLE.
    """
    if primary_verdict != "E1_ROBUST_TO_VINTAGE":
        return primary_verdict
    if n_go_pairs_with_qualifier_kill >= n_fail_needed:
        return "E1_ROBUST_TO_VINTAGE_QUALIFIED_SHARED_REVISION"
    return primary_verdict
