"""E5 decision and wording ladder. Pure functions; no I/O."""
import math

KILL_LO = 0.1
MIN_N = 100


def decide_primary(lo, n):
    """(a) partial |e_F2| ~ |e_F1| | rank(log width80), rank(L19)."""
    if n is None or n < MIN_N or lo is None or not math.isfinite(lo):
        return "NOT_EVALUABLE"
    return "KILL" if lo < KILL_LO else "GO"


HALF_E1 = 0.265  # half of E1's 0.531 (Amendment A1, Critic)


def ladder_primary(call, rho=float("nan"), lo=float("nan"), hi=float("nan")):
    ci = f"partial rho {rho:.2f} [{lo:.2f}, {hi:.2f}]"
    if call == "GO":
        return ("Past miss size still predicted future miss size after accounting for both the UN's own uncertainty width "
                f"and the TFR level known at forecast time ({ci}; post-hoc addendum, seen window).")
    if call == "KILL":
        if rho <= HALF_E1:
            return ("Post-hoc addendum, seen window: the |e| persistence in E1 is largely explained by TFR level; residual "
                    f"persistence >= 0.1 is not shown at this n once level is controlled ({ci}).")
        return (f"Post-hoc addendum, seen window: residual persistence >= 0.1 is not shown once level is controlled ({ci}); "
                "point estimate remains substantial and width/level are collinear (rho 0.89), so this is not evidence that level explains it.")
    return "Post-hoc addendum: not evaluable (n < 100 or undefined CI)."


def ladder_delta(lo, hi):
    """(b) paired Delta = rho(|e_F1|,|e_F2|) - rho(L19,|e_F2|)."""
    if not (math.isfinite(lo) and math.isfinite(hi)):
        return "NOT_EVALUABLE"
    if lo > 0:
        return "PAST_BETTER"
    if hi < 0:
        return "LEVEL_BETTER"
    return "NO_DETECTABLE_DIFFERENCE"
