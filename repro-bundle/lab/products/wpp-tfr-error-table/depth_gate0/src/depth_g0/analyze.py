"""Build the official analytic panel and emit every registered number.

Future-window errors are computed only when official_unlocked() is true.
"""

from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from depth_g0.constants import (
    AS_OF,
    BOOTSTRAP_B,
    BOOTSTRAP_SEED,
    HELD_OUT_FLAG_RHO,
    KILL_LO_THRESHOLD,
    MIN_N,
)
from depth_g0.decide import decide
from depth_g0.manifest import official_unlocked, verify_manifest
from depth_g0.parse_census import load_census
from depth_g0.parse_dhs import load_dhs
from depth_g0.partial import bootstrap_corr, spearman
from depth_g0.recency import build_recency
from depth_g0.wpp_io import (
    BlindnessError,
    future_window_frame,
    load_feeder,
    past_window_frame,
    presence_counts,
    revision_term_frame,
    screen_window_frame,
    name_code_pairs,
    universe_names,
)


def _corr_dict(tag: str, res) -> dict:
    return {
        f"{tag}_rho": res.rho,
        f"{tag}_lo": res.lo,
        f"{tag}_hi": res.hi,
        f"{tag}_n": res.n,
        f"{tag}_B": res.B,
        f"{tag}_seed": res.seed,
    }


def build_panel(unlock: bool) -> tuple[pd.DataFrame, dict]:
    df = load_feeder()
    meta: dict = {"as_of": AS_OF.isoformat(), "presence": presence_counts(df), "code_remap": dict(df.attrs.get("code_remap") or {})}
    past = past_window_frame(df)
    screen = screen_window_frame(df)
    rev = revision_term_frame(df)
    pairs = name_code_pairs(df)
    census = load_census()
    dhs = load_dhs()
    recency, unmatched = build_recency(census, dhs, pairs, as_of=AS_OF)
    meta["n_census_records"] = len(census)
    meta["n_dhs_surveys_included"] = len(dhs)
    meta["n_countries_with_recency"] = len(recency)
    meta["n_unmatched_source_names"] = len(unmatched)
    meta["unmatched_source_names"] = sorted(unmatched.values())
    meta["n_census_matched"] = sum(1 for r in census if r.name and recency)
    # recency coverage among past-window countries
    panel = past.merge(rev[["country_code", "revision"]], on="country_code", how="left")
    panel = panel.merge(
        screen[["country_code", "e_s1", "e_s2"]], on="country_code", how="left"
    )
    panel["years_since"] = panel["country_code"].map(lambda c: recency[c].years_since if c in recency else np.nan)
    panel["last_data_date"] = panel["country_code"].map(
        lambda c: recency[c].last_date.isoformat() if c in recency else None
    )
    panel["last_data_source"] = panel["country_code"].map(
        lambda c: recency[c].last_source if c in recency else None
    )
    if unlock:
        future = future_window_frame(df, require_unlock=True)
        panel = panel.merge(
            future[["country_code", "e_future", "f2_forecast", "f2_realized"]],
            on="country_code",
            how="inner",
        )
    else:
        panel["e_future"] = np.nan
    meta["n_panel_rows"] = int(len(panel))
    return panel, meta


def official_numbers(B: int = BOOTSTRAP_B, seed: int = BOOTSTRAP_SEED) -> dict:
    ok, issues, manifest_hash = verify_manifest()
    if not ok:
        raise BlindnessError("official path refused: " + "; ".join(issues))
    panel, meta = build_panel(unlock=True)
    # Primary sample: finite e_past, e_future, years_since, tfr_level
    need = ["e_past", "e_future", "years_since", "tfr_level"]
    primary = panel.dropna(subset=need).copy()
    n_dropped_recency = int(
        (
            panel["e_past"].notna()
            & panel["e_future"].notna()
            & panel["years_since"].isna()
        ).sum()
    )
    n_universe = int((panel["e_past"].notna() & panel["e_future"].notna()).sum())
    n = int(len(primary))
    y1 = primary["e_past"].to_numpy()
    y2 = primary["e_future"].to_numpy()
    z_qt = primary[["years_since", "tfr_level"]].to_numpy()
    z_q = primary[["years_since"]].to_numpy()
    z_t = primary[["tfr_level"]].to_numpy()

    raw = bootstrap_corr(y1, y2, None, B=B, seed=seed, partial=False)
    partial_qt = bootstrap_corr(y1, y2, z_qt, B=B, seed=seed, partial=True)
    partial_q = bootstrap_corr(y1, y2, z_q, B=B, seed=seed, partial=True)
    partial_t = bootstrap_corr(y1, y2, z_t, B=B, seed=seed, partial=True)

    # Revision co-headline: countries with revision term (same primary if possible)
    rev = primary.dropna(subset=["revision"]).copy()
    y1r, y2r, zr = rev["e_past"].to_numpy(), rev["e_future"].to_numpy(), rev[["revision"]].to_numpy()
    partial_rev = bootstrap_corr(y1r, y2r, zr, B=B, seed=seed, partial=True)
    z_triple = rev[["years_since", "tfr_level", "revision"]].to_numpy()
    partial_triple = bootstrap_corr(y1r, y2r, z_triple, B=B, seed=seed, partial=True)
    raw_rev_rho_f1 = float(spearman(rev["e_past"].to_numpy(), rev["revision"].to_numpy()))
    raw_rev_rho_f2 = float(spearman(rev["e_future"].to_numpy(), rev["revision"].to_numpy()))

    # Held-out vs screen correlations
    s2 = primary.dropna(subset=["e_s2"])
    s1 = primary.dropna(subset=["e_s1"])
    rho_f1_s2 = float(spearman(s2["e_past"].to_numpy(), s2["e_s2"].to_numpy())) if len(s2) >= 3 else float("nan")
    rho_f2_s2 = float(spearman(s2["e_future"].to_numpy(), s2["e_s2"].to_numpy())) if len(s2) >= 3 else float("nan")
    rho_f2_s1 = float(spearman(s1["e_future"].to_numpy(), s1["e_s1"].to_numpy())) if len(s1) >= 3 else float("nan")
    rho_f1_s1 = float(spearman(s1["e_past"].to_numpy(), s1["e_s1"].to_numpy())) if len(s1) >= 3 else float("nan")
    flagged = [
        name
        for name, val in {
            "e_F1_vs_e_S2": rho_f1_s2,
            "e_F2_vs_e_S2": rho_f2_s2,
            "e_F2_vs_e_S1": rho_f2_s1,
        }.items()
        if np.isfinite(val) and abs(val) >= HELD_OUT_FLAG_RHO
    ]

    # Already-seen screen pair raw ρ on the screen merge (descriptive)
    screen_both = panel.dropna(subset=["e_s1", "e_s2"])
    screen_raw = None
    if len(screen_both) >= 3:
        screen_raw = bootstrap_corr(
            screen_both["e_s1"].to_numpy(),
            screen_both["e_s2"].to_numpy(),
            None,
            B=B,
            seed=seed,
            partial=False,
        )

    verdict = decide(partial_qt.lo, n)
    out = {
        "verdict": verdict,
        "threshold": KILL_LO_THRESHOLD,
        "min_n": MIN_N,
        "n_countries_primary": n,
        "n_universe_both_errors": n_universe,
        "n_dropped_missing_recency": n_dropped_recency,
        "n_revision": int(len(rev)),
        "as_of": AS_OF.isoformat(),
        "manifest_ok": True,
        "manifest_hash": manifest_hash,
        "future_errors_loaded": True,
        **_corr_dict("partial_quality_tfr", partial_qt),
        **_corr_dict("raw", raw),
        **_corr_dict("partial_recency_only", partial_q),
        **_corr_dict("partial_tfr_only", partial_t),
        **_corr_dict("partial_revision", partial_rev),
        **_corr_dict("partial_triple", partial_triple),
        "revision_spearman_with_e_F1": raw_rev_rho_f1,
        "revision_spearman_with_e_F2": raw_rev_rho_f2,
        "spearman_e_F1_e_S2": rho_f1_s2,
        "spearman_e_F1_e_S1": rho_f1_s1,
        "spearman_e_F2_e_S2": rho_f2_s2,
        "spearman_e_F2_e_S1": rho_f2_s1,
        "n_for_e_F1_e_S2": int(len(s2)),
        "n_for_e_F2_e_S1": int(len(s1)),
        "held_out_flag_threshold": HELD_OUT_FLAG_RHO,
        "not_independently_held_out_flags": flagged,
        "years_since_mean": float(primary["years_since"].mean()),
        "years_since_sd": float(primary["years_since"].std(ddof=1)),
        "years_since_min": float(primary["years_since"].min()),
        "years_since_max": float(primary["years_since"].max()),
        "years_since_median": float(primary["years_since"].median()),
        "tfr_level_mean": float(primary["tfr_level"].mean()),
        "tfr_level_sd": float(primary["tfr_level"].std(ddof=1)),
        "tfr_level_min": float(primary["tfr_level"].min()),
        "tfr_level_max": float(primary["tfr_level"].max()),
        "n_last_source_census": int((primary["last_data_source"] == "census").sum()),
        "n_last_source_dhs": int((primary["last_data_source"] == "dhs").sum()),
        **{k: meta[k] for k in (
            "n_census_records",
            "n_dhs_surveys_included",
            "n_countries_with_recency",
            "n_unmatched_source_names",
            "unmatched_source_names",
            "presence",
            "code_remap",
        )},
    }
    if screen_raw is not None:
        out.update(_corr_dict("screen_raw_S1_S2", screen_raw))
    return out, primary
