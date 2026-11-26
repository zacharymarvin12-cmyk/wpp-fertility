"""E2 estimator: |e| partial given log PI width on registered vintage pairs."""

from __future__ import annotations

import numpy as np
import pandas as pd

from depth_e2.constants import (
    BOOTSTRAP_B,
    BOOTSTRAP_SEED,
    E1_REFERENCE_PAIR,
    PANEL_PAIRS,
    PLANNED_N,
    SEEN_AB_PAIRS,
)
from depth_e2.decide import apply_shared_revision_qualifier, decide, decide_overall
from depth_e2.partial import bootstrap_corr
from depth_e2.pi import pi_width_frame
from depth_e2.wpp_io import errors_for, revision_term_frame, tag_source


def _merge_pair(early: pd.DataFrame, late: pd.DataFrame, width: pd.DataFrame, revision: pd.DataFrame | None) -> pd.DataFrame:
    m = early.merge(late, on="country_code", how="inner", suffixes=("_early", "_late"))
    if "name_late" in m.columns:
        m["name"] = m["name_early"].fillna(m["name_late"])
    elif "name_early" in m.columns:
        m["name"] = m["name_early"]
    m = m.merge(width[["country_code", "width", "log_width"]], on="country_code", how="inner")
    if revision is not None:
        m = m.merge(revision[["country_code", "revision"]], on="country_code", how="left")
    m = m[np.isfinite(m["error_early"]) & np.isfinite(m["error_late"]) & np.isfinite(m["log_width"])].copy()
    return m


def emit_pair(panel: pd.DataFrame, *, B: int, seed: int, pair_id: str) -> dict:
    y1 = np.abs(panel["error_early"].to_numpy(dtype=float))
    y2 = np.abs(panel["error_late"].to_numpy(dtype=float))
    z = panel["log_width"].to_numpy(dtype=float)
    res = bootstrap_corr(y1, y2, z, B=B, seed=seed, partial=True)
    verdict = decide(res.lo, res.n)
    out = {
        "id": pair_id,
        "rho": res.rho,
        "lo": res.lo,
        "hi": res.hi,
        "se": res.se,
        "n": res.n,
        "B": res.B,
        "seed": res.seed,
        "verdict": verdict,
        "raw_rho": float(bootstrap_corr(y1, y2, None, B=B, seed=seed, partial=False).rho),
    }
    if "revision" in panel.columns and panel["revision"].notna().sum() >= res.n * 0.8:
        q = panel.dropna(subset=["revision"])
        zq = np.column_stack(
            [q["log_width"].to_numpy(dtype=float), q["revision"].to_numpy(dtype=float)]
        )
        qres = bootstrap_corr(
            np.abs(q["error_early"].to_numpy(dtype=float)),
            np.abs(q["error_late"].to_numpy(dtype=float)),
            zq,
            B=B,
            seed=seed,
            partial=True,
        )
        out["qualifier_rho"] = qres.rho
        out["qualifier_lo"] = qres.lo
        out["qualifier_hi"] = qres.hi
        out["qualifier_se"] = qres.se
        out["qualifier_n"] = qres.n
        out["qualifier_verdict"] = decide(qres.lo, qres.n)
    return out


def panel_from_feeder(df: pd.DataFrame, spec: dict) -> pd.DataFrame:
    early = errors_for(df, spec["early_vintage"], spec["early_period"], spec["early_years"]).rename(
        columns={"error": "error_early", "forecast": "forecast_early", "realized": "realized_early"}
    )
    late = errors_for(df, spec["late_vintage"], spec["late_period"], spec["late_years"]).rename(
        columns={"error": "error_late", "forecast": "forecast_late", "realized": "realized_late"}
    )
    width = pi_width_frame(spec["pi_vintage"], spec["pi_period"], 80)
    revision = revision_term_frame(df)
    return _merge_pair(early, late, width, revision)


def emit_from_pairs(pair_emissions: list[dict], *, synthetic: bool, future_errors_loaded: bool) -> dict:
    verdicts = [p["verdict"] for p in pair_emissions]
    overall = decide_overall(verdicts)
    n_qual_kill = sum(
        1
        for p in pair_emissions
        if p["verdict"] == "GO" and p.get("qualifier_verdict") == "KILL"
    )
    verdict = apply_shared_revision_qualifier(overall, n_qual_kill)
    return {
        "verdict": verdict,
        "primary_decide": overall,
        "n_pairs_go": sum(v == "GO" for v in verdicts),
        "n_pairs_kill": sum(v == "KILL" for v in verdicts),
        "n_pairs_not_evaluable": sum(v == "NOT_EVALUABLE" for v in verdicts),
        "n_go_pairs_qualifier_kill": n_qual_kill,
        "pairs": pair_emissions,
        "kill_wording": (
            "KILL means residual persistence ≥ 0.1 not shown at this n, "
            "not 'no persistence'"
        ),
        "overall_wording": (
            "This is a downgrade-only robustness panel for E1 on the same "
            "2021–23 window as E1 (seen in aggregate). "
            "E1_ROBUST_TO_VINTAGE means at least 3 of 4 pairs met the 0.1 line "
            "and does not upgrade E1. "
            "E1_QUALIFIED_VINTAGE_DEPENDENT means fewer than 3 of 4 pairs met "
            "the line, so E1 carries the qualifier vintage-dependent."
        ),
        "window_label": "same 2021–23 window as E1 (seen in aggregate)",
        "synthetic": synthetic,
        "future_errors_loaded": future_errors_loaded,
        "realized_source": "WPP 2024 estimates",
        "planned_n": PLANNED_N,
        "threshold": 0.1,
        "n_pairs_required": 3,
    }



def emit_abs_spearman_2017_vs_2019(df: pd.DataFrame, *, B: int, seed: int) -> dict:
    """Spearman of |e| for WPP 2017 vs WPP 2019 forecasts of 2020–2025, same realized years.

    Shows how non-independent P2/P4 (and the 2017 vs 2019 later sides) are.
    Uses the same 2021–23 window as E1 (seen in aggregate); official-run token required.
    """
    from depth_e2.constants import E1_WINDOW_PERIOD, E1_WINDOW_YEARS
    from depth_e2.partial import bootstrap_corr

    e2017 = errors_for(df, 2017, E1_WINDOW_PERIOD, E1_WINDOW_YEARS).rename(columns={"error": "e17"})
    e2019 = errors_for(df, 2019, E1_WINDOW_PERIOD, E1_WINDOW_YEARS).rename(columns={"error": "e19"})
    m = e2017.merge(e2019, on="country_code", how="inner")
    m = m[np.isfinite(m["e17"]) & np.isfinite(m["e19"])].copy()
    res = bootstrap_corr(
        np.abs(m["e17"].to_numpy(dtype=float)),
        np.abs(m["e19"].to_numpy(dtype=float)),
        None,
        B=B,
        seed=seed,
        partial=False,
    )
    return {
        "rho": res.rho,
        "lo": res.lo,
        "hi": res.hi,
        "se": res.se,
        "n": res.n,
        "B": res.B,
        "seed": res.seed,
        "label": "Spearman of |e| between WPP 2017 and WPP 2019 forecasts of 2020–2025, against WPP 2024 estimates (same 2021–23 window as E1, seen in aggregate)",
        "window_label": "same 2021–23 window as E1 (seen in aggregate)",
    }

def official_numbers(B: int = BOOTSTRAP_B, seed: int = BOOTSTRAP_SEED) -> dict:
    from depth_e2.wpp_io import load_feeder

    df = load_feeder()
    emissions = []
    for spec in PANEL_PAIRS:
        panel = panel_from_feeder(df, spec)
        em = emit_pair(panel, B=B, seed=seed, pair_id=spec["id"])
        em["early_vintage"] = spec["early_vintage"]
        em["late_vintage"] = spec["late_vintage"]
        em["pi_vintage"] = spec["pi_vintage"]
        emissions.append(em)
    out = emit_from_pairs(emissions, synthetic=False, future_errors_loaded=True)
    # Labeled already-seen E1 pair; not in the panel call.
    e1_panel = panel_from_feeder(df, E1_REFERENCE_PAIR)
    e1 = emit_pair(e1_panel, B=B, seed=seed, pair_id="E1_REFERENCE")
    e1["in_the_call"] = False
    e1["label"] = "already-seen E1 pair; not in the E2 panel call"
    out["e1_reference"] = e1
    out["abs_spearman_e_2017_vs_2019"] = emit_abs_spearman_2017_vs_2019(df, B=B, seed=seed)
    out["code_remap"] = dict(df.attrs.get("code_remap") or {})
    return out


def seen_ab_se_boot(B: int = BOOTSTRAP_B, seed: int = BOOTSTRAP_SEED) -> list[dict]:
    """A→B pairs only. Never touches the 2021-2023 E1 window."""
    from depth_e2.wpp_io import load_feeder

    df = load_feeder()
    out = []
    for spec in SEEN_AB_PAIRS:
        panel = panel_from_feeder(df, spec)
        em = emit_pair(panel, B=B, seed=seed, pair_id=spec["id"])
        em["early_vintage"] = spec["early_vintage"]
        em["late_vintage"] = spec["late_vintage"]
        em["pi_vintage"] = spec["pi_vintage"]
        em["window"] = "seen_AB"
        out.append(em)
    return out


def _toy_pair_panel(n: int, rho: float, seed: int) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    logw = rng.normal(size=n)
    e1 = rng.normal(size=n)
    resid = np.sqrt(max(0.0, 1.0 - rho**2))
    e2 = rho * e1 + resid * rng.normal(size=n)
    rev = rng.normal(size=n)
    return tag_source(
        pd.DataFrame(
            {
                "country_code": np.arange(n),
                "error_early": e1,
                "error_late": e2,
                "log_width": logw,
                "width": np.exp(logw),
                "revision": rev,
                "name": [f"T{i}" for i in range(n)],
            }
        ),
        "toy",
    )


def synthetic_numbers(
    rho: float = 0.6,
    B: int = 400,
    seed: int = BOOTSTRAP_SEED,
    n: int = 200,
    pair_rhos: list[float] | None = None,
) -> dict:
    """Dry run on synthetic late-window errors. Never loads the real feeder."""
    rhos = pair_rhos if pair_rhos is not None else [rho, rho, rho, rho]
    emissions = []
    for i, r in enumerate(rhos, start=1):
        panel = _toy_pair_panel(n, r, seed + 17 * i)
        em = emit_pair(panel, B=B, seed=seed, pair_id=f"P{i}")
        emissions.append(em)
    out = emit_from_pairs(emissions, synthetic=True, future_errors_loaded=False)
    out["synthetic_rho"] = rho
    out["synthetic_pair_rhos"] = list(rhos)
    # Toy analogue of |e| Spearman between two late vintages of the same period.
    rng = np.random.default_rng(seed + 99)
    a = rng.normal(size=n)
    b = 0.8 * a + np.sqrt(1 - 0.8**2) * rng.normal(size=n)
    from depth_e2.partial import bootstrap_corr as _bc

    sp = _bc(np.abs(a), np.abs(b), None, B=B, seed=seed, partial=False)
    out["abs_spearman_e_2017_vs_2019"] = {
        "rho": sp.rho,
        "lo": sp.lo,
        "hi": sp.hi,
        "se": sp.se,
        "n": sp.n,
        "B": sp.B,
        "seed": sp.seed,
        "label": "synthetic analogue of |e| Spearman between 2017 and 2019 vintages of 2020–2025",
        "synthetic": True,
    }
    return out
