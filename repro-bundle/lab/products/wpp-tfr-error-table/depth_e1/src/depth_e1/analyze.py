"""Build the E1 analytic panel and emit every registered number.

Real F2 errors are computed only when official_unlocked() is true.
Synthetic-F2 dry runs never call the real future-window loader.
"""

from __future__ import annotations

import sys
from typing import Any

import numpy as np
import pandas as pd

from depth_e1.constants import (
    BOOTSTRAP_B,
    BOOTSTRAP_SEED,
    GATE0_SRC,
    HELD_OUT_FLAG_RHO,
    KILL_LO_THRESHOLD,
    MIN_N,
    PI_F1_PERIOD,
    PI_F1_VINTAGE,
    PI_LEVEL,
    PI_PERIOD,
    PI_S2_PERIOD,
    PI_S2_VINTAGE,
    PI_VINTAGE,
)
from depth_e1.decide import apply_shared_revision_qualifier, decide
from depth_e1.manifest import official_unlocked, verify_manifest
from depth_e1.partial import bootstrap_corr, spearman
from depth_e1.pi import pi_width_frame, width_80_vs_95_spearman
from depth_e1.wpp_io import (
    BlindnessError,
    future_window_frame,
    load_feeder,
    name_code_pairs,
    past_window_frame,
    presence_counts,
    revision_term_frame,
    screen_window_frame,
)


def _corr_dict(tag: str, res) -> dict:
    return {
        f"{tag}_rho": res.rho,
        f"{tag}_lo": res.lo,
        f"{tag}_hi": res.hi,
        f"{tag}_se": res.se,
        f"{tag}_n": res.n,
        f"{tag}_B": res.B,
        f"{tag}_seed": res.seed,
    }


def attach_recency(panel: pd.DataFrame, df: pd.DataFrame) -> pd.DataFrame:
    """Gate-zero years-since-last census/DHS, as of 2019-07-01. Descriptive only."""
    if str(GATE0_SRC) not in sys.path:
        sys.path.insert(0, str(GATE0_SRC))
    from depth_g0.constants import AS_OF
    from depth_g0.parse_census import load_census
    from depth_g0.parse_dhs import load_dhs
    from depth_g0.recency import build_recency

    recency, unmatched = build_recency(load_census(), load_dhs(), name_code_pairs(df), as_of=AS_OF)
    out = panel.copy()
    out["years_since"] = out["country_code"].map(
        lambda c: recency[c].years_since if c in recency else np.nan
    )
    out["last_data_source"] = out["country_code"].map(
        lambda c: recency[c].last_source if c in recency else None
    )
    out.attrs["n_recency_mapped"] = len(recency)
    out.attrs["unmatched_recency_names"] = sorted(unmatched.values())
    return out


def build_covariate_panel(df: pd.DataFrame | None = None) -> pd.DataFrame:
    """F1, screen, revision, PI widths, recency. No F2 errors."""
    df = df if df is not None else load_feeder()
    past = past_window_frame(df)
    screen = screen_window_frame(df)
    rev = revision_term_frame(df)
    w80 = pi_width_frame(PI_VINTAGE, PI_PERIOD, 80).rename(
        columns={"width": "width80", "log_width": "log_width80"}
    )
    w95 = pi_width_frame(PI_VINTAGE, PI_PERIOD, 95).rename(
        columns={"width": "width95", "log_width": "log_width95"}
    )
    w_f1 = pi_width_frame(PI_F1_VINTAGE, PI_F1_PERIOD, 80).rename(
        columns={"width": "width80_f1", "log_width": "log_width80_f1"}
    )
    w_s2 = pi_width_frame(PI_S2_VINTAGE, PI_S2_PERIOD, 80).rename(
        columns={"width": "width80_s2", "log_width": "log_width80_s2"}
    )
    panel = past.merge(rev[["country_code", "revision"]], on="country_code", how="left")
    panel = panel.merge(screen[["country_code", "e_s1", "e_s2"]], on="country_code", how="left")
    panel = panel.merge(w80[["country_code", "width80", "log_width80"]], on="country_code", how="left")
    panel = panel.merge(w95[["country_code", "width95", "log_width95"]], on="country_code", how="left")
    panel = panel.merge(w_f1[["country_code", "width80_f1", "log_width80_f1"]], on="country_code", how="left")
    panel = panel.merge(w_s2[["country_code", "width80_s2", "log_width80_s2"]], on="country_code", how="left")
    panel = attach_recency(panel, df)
    panel.attrs["presence"] = presence_counts(df)
    panel.attrs["code_remap"] = dict(df.attrs.get("code_remap") or {})
    return panel


def attach_real_future(panel: pd.DataFrame, df: pd.DataFrame | None = None) -> pd.DataFrame:
    """Load real F2 errors. Requires a verified manifest."""
    if not official_unlocked():
        raise BlindnessError("future-window errors are not computed before the manifest verifies")
    df = df if df is not None else load_feeder()
    future = future_window_frame(df, require_unlock=True)
    out = panel.merge(
        future[["country_code", "e_future", "f2_forecast", "f2_realized"]],
        on="country_code",
        how="inner",
    )
    out.attrs.update(panel.attrs)
    return out


def attach_synthetic_future(
    panel: pd.DataFrame,
    rho: float,
    seed: int,
    z_col: str = "log_width80",
) -> pd.DataFrame:
    """Attach a synthetic e_future with residual Spearman ≈ rho after z_col.

    Does not load or compute real F2 errors. |e_past| and log width are
    used only as already-seen / pre-F2 covariates.
    """
    out = panel.dropna(subset=["e_past", z_col]).copy()
    n = len(out)
    rng = np.random.default_rng(seed)
    abs_past = np.abs(out["e_past"].to_numpy(dtype=float))
    z = out[z_col].to_numpy(dtype=float)
    # Residual of ranked |e_past| on rank(z), then a Gaussian partner
    from depth_e1.partial import _residualize, rankdata

    r_abs = _residualize(abs_past, z.reshape(-1, 1))
    r_abs = r_abs - r_abs.mean()
    sd = r_abs.std()
    if sd > 0:
        r_abs = r_abs / sd
    resid2 = rho * r_abs + np.sqrt(max(0.0, 1.0 - rho**2)) * rng.normal(size=n)
    # Reconstruct a magnitude that, after residualizing on z, tracks resid2.
    # Adding a rank-z component makes the *raw* |e| correlation larger than rho.
    rz = rankdata(z)
    rz = (rz - rz.mean()) / (rz.std() if rz.std() > 0 else 1.0)
    score = resid2 + 0.4 * rz
    # Positive absolute errors
    abs_fut = 0.05 + (score - score.min())
    # Restore a random sign so signed series exist for the co-headline tests
    signs = rng.choice(np.array([-1.0, 1.0]), size=n)
    out["e_future"] = signs * abs_fut
    out.attrs.update(panel.attrs)
    out.attrs["synthetic_rho_target"] = float(rho)
    out.attrs["synthetic"] = True
    return out


def emit_from_panel(
    panel: pd.DataFrame,
    B: int = BOOTSTRAP_B,
    seed: int = BOOTSTRAP_SEED,
    future_errors_loaded: bool = False,
    synthetic: bool = False,
    extra: dict | None = None,
) -> dict[str, Any]:
    """Run every registered correlation and the decide() rule on a complete panel."""
    need = ["e_past", "e_future", "log_width80"]
    primary = panel.dropna(subset=need).copy()
    n = int(len(primary))
    abs1 = np.abs(primary["e_past"].to_numpy(dtype=float))
    abs2 = np.abs(primary["e_future"].to_numpy(dtype=float))
    z_w = primary[["log_width80"]].to_numpy(dtype=float)

    raw = bootstrap_corr(abs1, abs2, None, B=B, seed=seed, partial=False)
    partial_w = bootstrap_corr(abs1, abs2, z_w, B=B, seed=seed, partial=True)

    # Qualifier: |e| partial given log width AND revision (downgrade only)
    qual = primary.dropna(subset=["revision"]).copy()
    if len(qual) >= 3:
        q_res = bootstrap_corr(
            np.abs(qual["e_past"].to_numpy()),
            np.abs(qual["e_future"].to_numpy()),
            qual[["log_width80", "revision"]].to_numpy(),
            B=B,
            seed=seed,
            partial=True,
        )
    else:
        q_res = None

    # Signed revision co-headline
    if len(qual) >= 3:
        signed_rev = bootstrap_corr(
            qual["e_past"].to_numpy(),
            qual["e_future"].to_numpy(),
            qual[["revision"]].to_numpy(),
            B=B,
            seed=seed,
            partial=True,
        )
    else:
        signed_rev = None

    # 95% width partial: logged, not presented as a robustness check
    p95 = primary.dropna(subset=["log_width95"])
    if len(p95) >= 3:
        partial_95 = bootstrap_corr(
            np.abs(p95["e_past"].to_numpy()),
            np.abs(p95["e_future"].to_numpy()),
            p95[["log_width95"]].to_numpy(),
            B=B,
            seed=seed,
            partial=True,
        )
    else:
        partial_95 = None

    # Optional PI-scaled sensitivity (not the call)
    scaled = primary.dropna(subset=["width80_f1", "width80"])
    if len(scaled) >= 3:
        s1 = np.abs(scaled["e_past"].to_numpy()) / scaled["width80_f1"].to_numpy()
        s2 = np.abs(scaled["e_future"].to_numpy()) / scaled["width80"].to_numpy()
        scaled_res = bootstrap_corr(s1, s2, None, B=B, seed=seed, partial=False)
    else:
        scaled_res = None

    rho_abs1_logw = (
        float(spearman(abs1, primary["log_width80"].to_numpy())) if n >= 3 else float("nan")
    )
    rho_abs2_logw = (
        float(spearman(abs2, primary["log_width80"].to_numpy())) if n >= 3 else float("nan")
    )

    primary_call = decide(partial_w.lo if n else None, n)
    qual_lo = q_res.lo if q_res is not None else None
    n_qual = q_res.n if q_res is not None else 0
    verdict = apply_shared_revision_qualifier(primary_call, qual_lo, n_qual)

    # Recency strata (descriptive): split years_since at the primary-sample median
    strata = {}
    if "years_since" in primary.columns and primary["years_since"].notna().sum() >= 3:
        med = float(primary["years_since"].median())
        low = primary[primary["years_since"] <= med].dropna(subset=need)
        high = primary[primary["years_since"] > med].dropna(subset=need)
        strata["recency_median"] = med
        strata["n_recency_at_or_below_median"] = int(len(low))
        strata["n_recency_above_median"] = int(len(high))
        for label, sub in (("at_or_below_median", low), ("above_median", high)):
            if len(sub) >= 3:
                r = bootstrap_corr(
                    np.abs(sub["e_past"].to_numpy()),
                    np.abs(sub["e_future"].to_numpy()),
                    sub[["log_width80"]].to_numpy(),
                    B=B,
                    seed=seed,
                    partial=True,
                )
                strata.update(_corr_dict(f"partial_width_recency_{label}", r))
            else:
                strata[f"partial_width_recency_{label}_n"] = int(len(sub))

    # Diagnostic screen flags only (not headlines)
    flags = []
    diag = {}
    if "e_s2" in primary.columns:
        s2 = primary.dropna(subset=["e_s2"])
        if len(s2) >= 3:
            diag["spearman_e_F1_e_S2"] = float(spearman(s2["e_past"].to_numpy(), s2["e_s2"].to_numpy()))
            diag["spearman_e_F2_e_S2"] = float(spearman(s2["e_future"].to_numpy(), s2["e_s2"].to_numpy()))
            diag["n_for_e_F1_e_S2"] = int(len(s2))
            if abs(diag["spearman_e_F1_e_S2"]) >= HELD_OUT_FLAG_RHO:
                flags.append("e_F1_vs_e_S2")
            if abs(diag["spearman_e_F2_e_S2"]) >= HELD_OUT_FLAG_RHO:
                flags.append("e_F2_vs_e_S2")
    if "e_s1" in primary.columns:
        s1 = primary.dropna(subset=["e_s1"])
        if len(s1) >= 3:
            diag["spearman_e_F2_e_S1"] = float(spearman(s1["e_future"].to_numpy(), s1["e_s1"].to_numpy()))
            diag["n_for_e_F2_e_S1"] = int(len(s1))
            if abs(diag["spearman_e_F2_e_S1"]) >= HELD_OUT_FLAG_RHO:
                flags.append("e_F2_vs_e_S1")

    n_universe = int(panel["e_past"].notna().sum()) if "e_past" in panel else n
    n_dropped_width = int(
        (panel["e_past"].notna() & panel["e_future"].notna() & panel["log_width80"].isna()).sum()
    ) if "e_future" in panel.columns else 0

    out: dict[str, Any] = {
        "verdict": verdict,
        "primary_decide": primary_call,
        "kill_wording": (
            f"KILL means residual persistence ≥ {KILL_LO_THRESHOLD} not shown at this n, "
            "not 'no persistence'"
        ),
        "threshold": KILL_LO_THRESHOLD,
        "min_n": MIN_N,
        "n_countries_primary": n,
        "n_universe_with_e_past": n_universe,
        "n_dropped_missing_width": n_dropped_width,
        "future_errors_loaded": bool(future_errors_loaded),
        "synthetic": bool(synthetic),
        **_corr_dict("partial_abs_given_logwidth80", partial_w),
        **_corr_dict("raw_abs", raw),
        "spearman_abs_e_F1_logwidth80": rho_abs1_logw,
        "spearman_abs_e_F2_logwidth80": rho_abs2_logw,
        "not_independently_held_out_flags": flags,
        "held_out_flag_threshold": HELD_OUT_FLAG_RHO,
        "width80_mean": float(primary["width80"].mean()) if n else float("nan"),
        "width80_median": float(primary["width80"].median()) if n else float("nan"),
        "width80_min": float(primary["width80"].min()) if n else float("nan"),
        "width80_max": float(primary["width80"].max()) if n else float("nan"),
        **diag,
        **strata,
    }
    if q_res is not None:
        out.update(_corr_dict("partial_abs_given_logwidth80_and_revision", q_res))
    if signed_rev is not None:
        out.update(_corr_dict("partial_signed_given_revision", signed_rev))
    if partial_95 is not None:
        out.update(_corr_dict("partial_abs_given_logwidth95", partial_95))
    if scaled_res is not None:
        out.update(_corr_dict("spearman_pi_scaled_abs", scaled_res))
    if extra:
        out.update(extra)
    return out


def official_numbers(B: int = BOOTSTRAP_B, seed: int = BOOTSTRAP_SEED) -> tuple[dict, pd.DataFrame]:
    """Full official path. Requires a verified manifest. Uses real F2."""
    ok, issues, manifest_hash = verify_manifest()
    if not ok:
        raise BlindnessError("official path refused: " + "; ".join(issues))
    df = load_feeder()
    panel = build_covariate_panel(df)
    panel = attach_real_future(panel, df)
    extra = {
        "manifest_ok": True,
        "manifest_hash": manifest_hash,
        "presence": dict(panel.attrs.get("presence") or {}),
        "code_remap": dict(panel.attrs.get("code_remap") or {}),
        "width80_vs_width95": width_80_vs_95_spearman(PI_VINTAGE, PI_PERIOD),
    }
    numbers = emit_from_panel(
        panel, B=B, seed=seed, future_errors_loaded=True, synthetic=False, extra=extra
    )
    return numbers, panel


def synthetic_numbers(
    rho: float,
    B: int = BOOTSTRAP_B,
    seed: int = BOOTSTRAP_SEED,
    panel: pd.DataFrame | None = None,
) -> tuple[dict, pd.DataFrame]:
    """End-to-end dry run on synthetic F2. Never loads real F2."""
    if panel is None:
        panel = build_covariate_panel()
    syn = attach_synthetic_future(panel, rho=rho, seed=seed)
    extra = {
        "manifest_ok": False,
        "manifest_hash": "",
        "synthetic_rho_target": float(rho),
        "presence": dict(panel.attrs.get("presence") or {}),
    }
    numbers = emit_from_panel(
        syn, B=B, seed=seed, future_errors_loaded=False, synthetic=True, extra=extra
    )
    return numbers, syn


def seen_pair_se_boot(B: int = BOOTSTRAP_B, seed: int = BOOTSTRAP_SEED) -> dict:
    """Registered bootstrap SE on the already-seen screen |e_S1| vs |e_S2| given
    log WPP 2015 80% width for 2015-2020. No F2."""
    df = load_feeder()
    screen = screen_window_frame(df)
    w = pi_width_frame(PI_S2_VINTAGE, PI_S2_PERIOD, 80)
    m = screen.merge(w, on="country_code", how="inner").dropna(subset=["e_s1", "e_s2", "log_width"])
    res = bootstrap_corr(
        np.abs(m["e_s1"].to_numpy()),
        np.abs(m["e_s2"].to_numpy()),
        m[["log_width"]].to_numpy(),
        B=B,
        seed=seed,
        partial=True,
        keep_draws=False,
    )
    return {
        "pair": "abs(e_S1) vs abs(e_S2) given log WPP2015 80% width 2015-2020",
        **_corr_dict("seen", res),
        "SE_boot": res.se,
    }


def prerun_f1_vs_width() -> dict:
    """Spearman of |e_F1| vs log WPP 2017 80% width for 2015-2020. No F2."""
    df = load_feeder()
    past = past_window_frame(df)
    w = pi_width_frame(PI_F1_VINTAGE, PI_F1_PERIOD, 80)
    m = past.merge(w, on="country_code", how="inner").dropna(subset=["e_past", "log_width"])
    rho = float(spearman(np.abs(m["e_past"].to_numpy()), m["log_width"].to_numpy()))
    return {
        "spearman_abs_e_F1_logwidth80_wpp2017_2015_20": rho,
        "n": int(len(m)),
        "pair": "|e_F1| vs log WPP2017 80% width 2015-2020",
    }
