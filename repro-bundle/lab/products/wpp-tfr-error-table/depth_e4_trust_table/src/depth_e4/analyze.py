"""Build the relative past-miss tier table from past-only information.

This is a product artifact, not an official test. It never scores the
2021–23 E1 window. Performance figures cited next to the table are
already-seen in-sample numbers (E1 association; S1→S2 tier analogue).
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from depth_e4.constants import (
    COUNTRY_CODE_MAX,
    F1_PERIOD,
    F1_VINTAGE,
    F1_YEARS,
    PI_PERIOD,
    PI_VINTAGE,
    TIER_LABELS,
    UNLOCATIONS,
    WPP2024_INDICATORS,
)
from depth_e4.pi import pi_width_frame
from depth_e4.wpp_io import errors_for, load_feeder


IN_SAMPLE_NOTES = {
    "window_label": "in-sample on the E1 window and the screen pair; not a new unseen-window validation",
    "e1_raw_spearman_abs": 0.5170571203244646,
    "e1_partial_rho": 0.5309783510734284,
    "e1_partial_lo": 0.408297588071263,
    "e1_partial_hi": 0.6384562882856823,
    "e1_n": 200,
    "e1_note": (
        "E1 already showed that past |e_F1| ranks with future |e_F2| against "
        "WPP 2024 estimates (raw Spearman 0.517; width-controlled partial "
        "0.531 [0.408, 0.639], n=200). The table is a tercile coarsening of "
        "that already-seen association. Both are in-sample on the same window "
        "and are not independent of E1."
    ),
    "s1s2_tier_spearman": 0.3614,
    "s1s2_tier_lo": 0.2329,
    "s1s2_tier_hi": 0.4797,
    "s1s2_n": 195,
    "s1s2_note": (
        "Seen S1→S2 analogue: Spearman of |e_S1| terciles with |e_S2| was "
        "0.361 [0.233, 0.480], n=195, against WPP 2024 estimates. "
        "Non-independent of the parent screen."
    ),
    "s1s2_means_monotone": True,
    "s1s2_mean_abs_t1": 0.155,
    "s1s2_mean_abs_t2": 0.214,
    "s1s2_mean_abs_t3": 0.392,
    "nonmonotone_annotation": (
        "On the seen S1→S2 analogue, mean |e| was monotone across tiers "
        "(0.155 < 0.214 < 0.392). Monotonicity on the E1 window is also "
        "in-sample and is not computed in this product build (the 2021–23 "
        "window is not rescored here)."
    ),
    "wording_ban": (
        "Tiers are relative past-miss ranks against WPP 2024 estimates. "
        "Not a claim that a forecast is accurate, that a country is to be "
        "trusted absolutely, or that WPP is inaccurate."
    ),
}


def assign_tiers(abs_e: np.ndarray) -> tuple[np.ndarray, float, float]:
    """Terciles of past |e| using percentile cuts (linear interpolation).

    Tier 1: |e| <= q(100/3); tier 2: q(100/3) < |e| <= q(200/3); tier 3: above.
    Ties at a cut go to the lower-numbered tier.
    """
    x = np.asarray(abs_e, dtype=float)
    q1, q2 = np.percentile(x, [100.0 / 3.0, 200.0 / 3.0])
    t = np.ones(x.size, dtype=int)
    t[x > q1] = 2
    t[x > q2] = 3
    return t, float(q1), float(q2)


def iso3_lookup() -> pd.DataFrame:
    ind = pd.read_csv(WPP2024_INDICATORS, usecols=["LocID", "ISO3_code"], dtype={"ISO3_code": "string"}, low_memory=False)
    ind["country_code"] = pd.to_numeric(ind["LocID"], errors="coerce")
    ind = ind[ind["country_code"].notna() & (ind["country_code"] < COUNTRY_CODE_MAX)].copy()
    ind["country_code"] = ind["country_code"].astype(int)
    ind["iso3"] = ind["ISO3_code"].astype(str).str.strip().str.upper()
    ind = ind[ind["iso3"].ne("") & ind["iso3"].ne("NAN")]
    return ind[["country_code", "iso3"]].drop_duplicates("country_code")


def area_lookup(remap: dict | None = None) -> pd.DataFrame:
    loc = pd.read_csv(UNLOCATIONS, sep="\t")
    loc["country_code"] = pd.to_numeric(loc["country_code"], errors="coerce")
    loc = loc[loc["country_code"].notna() & (loc["country_code"] < COUNTRY_CODE_MAX)].copy()
    loc["country_code"] = loc["country_code"].astype(int)
    if remap:
        loc["country_code"] = loc["country_code"].replace(remap)
    return loc[["country_code", "area_name"]].drop_duplicates("country_code")


def build_past_only_table(df: pd.DataFrame | None = None) -> tuple[pd.DataFrame, dict]:
    """Terciles of |e_F1| against WPP 2024 estimates. Does not load 2021–23 errors."""
    if df is None:
        df = load_feeder()
    past = errors_for(df, F1_VINTAGE, F1_PERIOD, F1_YEARS).rename(
        columns={"error": "e_past", "forecast": "f1_forecast", "realized": "f1_realized"}
    )
    width = pi_width_frame(PI_VINTAGE, PI_PERIOD, 80)
    m = past.merge(width[["country_code", "width", "log_width"]], on="country_code", how="inner")
    m = m.merge(area_lookup(df.attrs.get("code_remap") or {}), on="country_code", how="left")
    m = m.merge(iso3_lookup(), on="country_code", how="left")
    m = m[np.isfinite(m["e_past"]) & np.isfinite(m["log_width"])].copy()
    abs_past = np.abs(m["e_past"].to_numpy(dtype=float))
    tiers, q1, q2 = assign_tiers(abs_past)
    m["abs_e_past"] = abs_past
    m["tier"] = tiers
    m["tier_label"] = m["tier"].map(TIER_LABELS)
    m["realized_source"] = "WPP 2024 estimates"
    m["tier_rule"] = "tercile of |e_F1| (WPP 2017 → 2015-2020 vs mean WPP 2024 est 2016-2020)"
    cols = [
        "name",
        "country_code",
        "iso3",
        "area_name",
        "f1_forecast",
        "f1_realized",
        "e_past",
        "abs_e_past",
        "tier",
        "tier_label",
        "width",
        "log_width",
        "realized_source",
        "tier_rule",
    ]
    table = m.sort_values(["tier", "abs_e_past", "country_code"])[cols].reset_index(drop=True)
    meta = dict(IN_SAMPLE_NOTES)
    meta.update(
        {
            "n": int(len(table)),
            "q1": float(q1),
            "q2": float(q2),
            "n_tier1": int((table["tier"] == 1).sum()),
            "n_tier2": int((table["tier"] == 2).sum()),
            "n_tier3": int((table["tier"] == 3).sum()),
            "code_remap": dict(df.attrs.get("code_remap") or {}),
            "e1_window_errors_loaded": False,
        }
    )
    return table, meta
