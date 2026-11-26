"""E3 estimator: E1 |e| partial given log width, within UN areas."""

from __future__ import annotations

import numpy as np
import pandas as pd

from depth_e3.constants import (
    BOOTSTRAP_B,
    BOOTSTRAP_SEED,
    CALL_AREAS,
    HETEROGENEITY_B,
    HETEROGENEITY_SEED,
    COUNTRY_CODE_MAX,
    DESCRIPTIVE_AREAS,
    F1_PERIOD,
    F1_VINTAGE,
    F1_YEARS,
    F2_PERIOD,
    F2_VINTAGE,
    F2_YEARS,
    PI_PERIOD,
    PI_VINTAGE,
    SCREEN_S1_PERIOD,
    SCREEN_S1_VINTAGE,
    SCREEN_S1_YEARS,
    SCREEN_S2_PERIOD,
    SCREEN_S2_VINTAGE,
    SCREEN_S2_YEARS,
    SEEN_PI_PERIOD,
    SEEN_PI_VINTAGE,
    UNLOCATIONS,
)
from depth_e3.partial import bootstrap_corr, partial_spearman
from depth_e3.pi import pi_width_frame
from depth_e3.wpp_io import errors_for, revision_term_frame, tag_source


def area_lookup(remap: dict | None = None) -> pd.DataFrame:
    loc = pd.read_csv(UNLOCATIONS, sep="\t")
    loc["country_code"] = pd.to_numeric(loc["country_code"], errors="coerce")
    loc = loc[loc["country_code"].notna() & (loc["country_code"] < COUNTRY_CODE_MAX)].copy()
    loc["country_code"] = loc["country_code"].astype(int)
    if remap:
        loc["country_code"] = loc["country_code"].replace(remap)
    return loc[["country_code", "area_name", "reg_name"]].drop_duplicates("country_code")


def emit_area(g: pd.DataFrame, *, B: int, seed: int, area: str) -> dict:
    y1 = np.abs(g["e_past"].to_numpy(dtype=float))
    y2 = np.abs(g["e_future"].to_numpy(dtype=float))
    z = g["log_width"].to_numpy(dtype=float)
    res = bootstrap_corr(y1, y2, z, B=B, seed=seed, partial=True)
    out = {
        "area": area,
        "rho": res.rho,
        "lo": res.lo,
        "hi": res.hi,
        "se": res.se,
        "n": res.n,
        "B": res.B,
        "seed": res.seed,
        "in_the_call_set": area in CALL_AREAS,
    }
    if "revision" in g.columns and g["revision"].notna().all():
        zq = np.column_stack([z, g["revision"].to_numpy(dtype=float)])
        q = bootstrap_corr(y1, y2, zq, B=B, seed=seed, partial=True)
        out["revision_partial_rho"] = q.rho
        out["revision_partial_lo"] = q.lo
        out["revision_partial_hi"] = q.hi
        out["revision_partial_se"] = q.se
        out["revision_partial_n"] = q.n
    return out


def area_point_partials(panel: pd.DataFrame, areas: tuple[str, ...] = CALL_AREAS) -> dict[str, float]:
    """Point partial Spearman of |e_future| on |e_past| given log width, by area."""
    out: dict[str, float] = {}
    for area in areas:
        g = panel[panel["area_name"] == area]
        if len(g) < 3:
            out[area] = float("nan")
            continue
        out[area] = float(
            partial_spearman(
                np.abs(g["e_past"].to_numpy(dtype=float)),
                np.abs(g["e_future"].to_numpy(dtype=float)),
                g["log_width"].to_numpy(dtype=float),
            )
        )
    return out


def spread_range(rhos: dict[str, float]) -> float:
    vals = [v for v in rhos.values() if v == v]
    if len(vals) < 2:
        return float("nan")
    return float(max(vals) - min(vals))


def permutation_heterogeneity(
    panel: pd.DataFrame,
    *,
    B: int = HETEROGENEITY_B,
    seed: int = HETEROGENEITY_SEED,
    areas: tuple[str, ...] = CALL_AREAS,
) -> dict:
    """Permute area labels within the panel; p = share of spreads >= observed range.

    The statistic is the range (max minus min) of the four large-area point
    partial Spearmans. Seed and B are stated. This is not a decide() verdict.
    """
    obs = area_point_partials(panel, areas)
    obs_spread = spread_range(obs)
    finite = [obs[a] for a in areas if obs[a] == obs[a]]
    rng = np.random.default_rng(seed)
    labels = panel["area_name"].to_numpy().copy()
    n_ge = 0
    for _ in range(B):
        perm = labels.copy()
        rng.shuffle(perm)
        tmp = panel.copy()
        tmp["area_name"] = perm
        sp = spread_range(area_point_partials(tmp, areas))
        if obs_spread == obs_spread and sp == sp and sp >= obs_spread:
            n_ge += 1
    p = float(n_ge) / float(B) if B else float("nan")
    return {
        "observed_spread": obs_spread,
        "observed_range": obs_spread,
        "observed_min": (float(min(finite)) if finite else float("nan")),
        "observed_max": (float(max(finite)) if finite else float("nan")),
        "observed_partials": obs,
        "p": p,
        "B": B,
        "seed": seed,
        "statistic": "range of the four large-area partial Spearmans (max minus min)",
        "p_definition": "share of area-label permutations with spread >= observed spread",
    }


def emit_from_panel(
    panel: pd.DataFrame,
    *,
    B: int,
    seed: int,
    synthetic: bool,
    future_errors_loaded: bool,
    het_B: int = HETEROGENEITY_B,
    het_seed: int = HETEROGENEITY_SEED,
) -> dict:
    areas = {}
    for area, g in panel.groupby("area_name"):
        areas[str(area)] = emit_area(g, B=B, seed=seed, area=str(area))
    for area in CALL_AREAS + DESCRIPTIVE_AREAS:
        if area not in areas:
            areas[area] = {
                "area": area,
                "rho": float("nan"),
                "lo": None,
                "hi": None,
                "se": float("nan"),
                "n": 0,
                "in_the_call_set": area in CALL_AREAS,
            }
    het = permutation_heterogeneity(panel, B=het_B, seed=het_seed, areas=CALL_AREAS)
    wording = (
        f"area estimates [{het['observed_min']:.3f}, {het['observed_max']:.3f}]; "
        f"heterogeneity p = {het['p']:.4f} (B={het['B']}, seed={het['seed']}); "
        "per-area power is low (MDE 0.28–0.48)"
    )
    return {
        "areas": areas,
        "heterogeneity": het,
        "heterogeneity_wording": wording,
        "banned_claims": (
            "Do not claim that the pattern holds in every region, or that it is "
            "confined to Africa, unless the heterogeneity test and the per-area "
            "CIs support that claim."
        ),
        "window_label": "same 2021–23 window as E1 (seen in aggregate)",
        "analysis_type": "secondary analysis of a seen window; descriptive heterogeneity, no verdict",
        "synthetic": synthetic,
        "future_errors_loaded": future_errors_loaded,
        "realized_source": "WPP 2024 estimates",
        "n_primary": int(len(panel)),
    }


def official_numbers(B: int = BOOTSTRAP_B, seed: int = BOOTSTRAP_SEED) -> dict:
    from depth_e3.wpp_io import load_feeder

    df = load_feeder()
    past = errors_for(df, F1_VINTAGE, F1_PERIOD, F1_YEARS).rename(columns={"error": "e_past"})
    fut = errors_for(df, F2_VINTAGE, F2_PERIOD, F2_YEARS).rename(columns={"error": "e_future"})
    width = pi_width_frame(PI_VINTAGE, PI_PERIOD, 80)
    rev = revision_term_frame(df)
    loc = area_lookup(df.attrs.get("code_remap") or {})
    m = past.merge(fut, on="country_code", how="inner", suffixes=("_p", "_f"))
    m = m.merge(width[["country_code", "width", "log_width"]], on="country_code", how="inner")
    m = m.merge(rev[["country_code", "revision"]], on="country_code", how="left")
    m = m.merge(loc, on="country_code", how="left")
    m = m[np.isfinite(m["e_past"]) & np.isfinite(m["e_future"]) & np.isfinite(m["log_width"])].copy()
    out = emit_from_panel(m, B=B, seed=seed, synthetic=False, future_errors_loaded=True)
    out["code_remap"] = dict(df.attrs.get("code_remap") or {})
    out["n_missing_area"] = int(m["area_name"].isna().sum())
    return out


def seen_se_boot(B: int = BOOTSTRAP_B, seed: int = BOOTSTRAP_SEED) -> dict:
    """S1/S2 |e| partial given log WPP 2015 width, by area. No 2021-2023 errors."""
    from depth_e3.wpp_io import load_feeder

    df = load_feeder()
    s1 = errors_for(df, SCREEN_S1_VINTAGE, SCREEN_S1_PERIOD, SCREEN_S1_YEARS).rename(columns={"error": "e_past"})
    s2 = errors_for(df, SCREEN_S2_VINTAGE, SCREEN_S2_PERIOD, SCREEN_S2_YEARS).rename(columns={"error": "e_future"})
    width = pi_width_frame(SEEN_PI_VINTAGE, SEEN_PI_PERIOD, 80)
    rev = revision_term_frame(df)
    loc = area_lookup(df.attrs.get("code_remap") or {})
    m = s1.merge(s2, on="country_code", how="inner", suffixes=("_p", "_f"))
    m = m.merge(width[["country_code", "width", "log_width"]], on="country_code", how="inner")
    m = m.merge(rev[["country_code", "revision"]], on="country_code", how="left")
    m = m.merge(loc, on="country_code", how="left")
    m = m[np.isfinite(m["e_past"]) & np.isfinite(m["e_future"]) & np.isfinite(m["log_width"])].copy()
    return emit_from_panel(m, B=B, seed=seed, synthetic=False, future_errors_loaded=False)


def _toy_panel(n_per: dict[str, int], rho: dict[str, float], seed: int) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    rows = []
    code = 1
    for area, n in n_per.items():
        r = rho.get(area, 0.0)
        logw = rng.normal(size=n)
        e1 = rng.normal(size=n)
        e2 = r * e1 + np.sqrt(max(0.0, 1.0 - r**2)) * rng.normal(size=n)
        for i in range(n):
            rows.append(
                {
                    "country_code": code,
                    "e_past": float(e1[i]),
                    "e_future": float(e2[i]),
                    "log_width": float(logw[i]),
                    "width": float(np.exp(logw[i])),
                    "revision": float(rng.normal()),
                    "area_name": area,
                }
            )
            code += 1
    return tag_source(pd.DataFrame(rows), "toy")


def synthetic_numbers(
    rho: float = 0.6,
    B: int = 300,
    seed: int = BOOTSTRAP_SEED,
    area_rhos: dict[str, float] | None = None,
    n_per: dict[str, int] | None = None,
    het_B: int | None = None,
) -> dict:
    """Dry run on synthetic F2. Never loads the real feeder."""
    n_per = n_per or {
        "Africa": 55,
        "Asia": 51,
        "Europe": 39,
        "Latin America and the Caribbean": 38,
        "Oceania": 13,
        "Northern America": 2,
    }
    if area_rhos is None:
        area_rhos = {a: rho for a in n_per}
    panel = _toy_panel(n_per, area_rhos, seed)
    out = emit_from_panel(
        panel,
        B=B,
        seed=seed,
        synthetic=True,
        future_errors_loaded=False,
        het_B=het_B if het_B is not None else min(400, B * 2),
        het_seed=seed,
    )
    out["synthetic_rho"] = rho
    out["synthetic_area_rhos"] = dict(area_rhos)
    return out
