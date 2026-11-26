"""Load WPP vintages, seen-window errors, and (only after unlock) future-window errors."""

from __future__ import annotations

import pandas as pd

from depth_e1.constants import (
    COUNTRY_CODE_MAX,
    F1_PERIOD,
    F1_REALIZED_YEARS,
    F1_VINTAGE,
    F2_PERIOD,
    F2_REALIZED_YEARS,
    F2_VINTAGE,
    REALIZED_VINTAGE,
    REVISION_OLD_PERIOD,
    REVISION_OLD_VINTAGE,
    SCREEN_S1_PERIOD,
    SCREEN_S1_REALIZED_YEARS,
    SCREEN_S1_VINTAGE,
    SCREEN_S2_PERIOD,
    SCREEN_S2_REALIZED_YEARS,
    SCREEN_S2_VINTAGE,
    WPP_FEEDER,
)
from depth_e1.manifest import official_unlocked


class BlindnessError(Exception):
    """Raised if a future-window error is requested before the manifest verifies."""


def load_feeder(path=None) -> pd.DataFrame:
    df = pd.read_csv(path or WPP_FEEDER)
    df["country_code"] = pd.to_numeric(df["country_code"], errors="coerce")
    df = df[df["country_code"].notna() & (df["country_code"] < COUNTRY_CODE_MAX)].copy()
    df["country_code"] = df["country_code"].astype(int)
    df["vintage"] = pd.to_numeric(df["vintage"], errors="coerce")
    df["period"] = df["period"].astype(str)
    df["tfr"] = pd.to_numeric(df["tfr"], errors="coerce")
    df, mapping = remap_obsolete_codes(df)
    df.attrs["code_remap"] = mapping
    return df


def remap_obsolete_codes(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[int, int]]:
    """If a normalized name's latest-vintage code differs from an earlier code
    (e.g. WPP 2010 Sudan 736 vs later 729), rewrite the earlier code.
    """
    from depth_e1.names import normalize

    sub = df.dropna(subset=["name", "country_code", "vintage"]).copy()
    latest = sub.sort_values("vintage").groupby(sub["name"].map(normalize), as_index=True).tail(1)
    modern = {normalize(n): int(c) for n, c in zip(latest["name"], latest["country_code"])}
    mapping: dict[int, int] = {}
    new_codes = []
    for name, code in zip(df["name"], df["country_code"]):
        if pd.isna(name) or pd.isna(code):
            new_codes.append(code)
            continue
        m = modern.get(normalize(str(name)))
        code_i = int(code)
        if m is not None and m != code_i:
            mapping[code_i] = m
            new_codes.append(m)
        else:
            new_codes.append(code_i)
    out = df.copy()
    out["country_code"] = new_codes
    return out, mapping


def name_code_pairs(df: pd.DataFrame) -> list[tuple[str, int, int]]:
    sub = df.dropna(subset=["name", "country_code", "vintage"])[
        ["name", "country_code", "vintage"]
    ].drop_duplicates()
    return [(str(a), int(b), int(v)) for a, b, v in sub.itertuples(index=False, name=None)]


def _forecast(df: pd.DataFrame, vintage: int, period: str) -> pd.DataFrame:
    sub = df[
        (df["vintage"] == vintage)
        & (df["kind"] == "proj")
        & (df["period"] == period)
        & df["tfr"].notna()
    ][["name", "country_code", "tfr"]].drop_duplicates(subset=["country_code"])
    return sub.rename(columns={"tfr": "forecast"})


def _realized_mean(df: pd.DataFrame, years: tuple[int, ...], vintage: int = REALIZED_VINTAGE) -> pd.DataFrame:
    labels = {str(y) for y in years}
    sub = df[
        (df["vintage"] == vintage)
        & (df["kind"] == "est")
        & (df["period"].isin(labels))
        & df["tfr"].notna()
    ]
    g = sub.groupby(["name", "country_code"], as_index=False).agg(
        n_years=("period", "nunique"), realized=("tfr", "mean")
    )
    return g[g["n_years"] == len(years)].drop(columns=["n_years"])


def _five_year_est(df: pd.DataFrame, vintage: int, period: str) -> pd.DataFrame:
    sub = df[
        (df["vintage"] == vintage)
        & (df["kind"] == "est")
        & (df["period"] == period)
        & df["tfr"].notna()
    ][["name", "country_code", "tfr"]].drop_duplicates(subset=["country_code"])
    return sub.rename(columns={"tfr": "est"})


def _errors_for(df: pd.DataFrame, vintage: int, period: str, years: tuple[int, ...]) -> pd.DataFrame:
    f = _forecast(df, vintage, period)
    r = _realized_mean(df, years)
    out = f.merge(r, on="country_code", how="inner", suffixes=("_f", ""))
    if "name_f" in out.columns:
        out["name"] = out["name"].fillna(out["name_f"])
        out = out.drop(columns=["name_f"])
    out["error"] = out["forecast"] - out["realized"]
    return out[["name", "country_code", "forecast", "realized", "error"]]


def past_window_frame(df: pd.DataFrame) -> pd.DataFrame:
    """F1 errors. Allowed before hash."""
    f1 = _errors_for(df, F1_VINTAGE, F1_PERIOD, F1_REALIZED_YEARS)
    return f1.rename(columns={"error": "e_past", "realized": "tfr_level", "forecast": "f1_forecast"})


def screen_window_frame(df: pd.DataFrame) -> pd.DataFrame:
    """S1/S2 errors (already-seen screen). Allowed before hash."""
    s1 = _errors_for(df, SCREEN_S1_VINTAGE, SCREEN_S1_PERIOD, SCREEN_S1_REALIZED_YEARS)
    s2 = _errors_for(df, SCREEN_S2_VINTAGE, SCREEN_S2_PERIOD, SCREEN_S2_REALIZED_YEARS)
    s1 = s1.rename(columns={"error": "e_s1", "forecast": "s1_forecast", "realized": "s1_realized"})
    s2 = s2.rename(columns={"error": "e_s2", "forecast": "s2_forecast", "realized": "s2_realized"})
    m = s1.merge(s2, on="country_code", how="inner", suffixes=("_s1x", ""))
    if "name_s1x" in m.columns:
        m["name"] = m["name"].fillna(m["name_s1x"])
        m = m.drop(columns=["name_s1x"])
    return m


def revision_term_frame(df: pd.DataFrame) -> pd.DataFrame:
    new = _realized_mean(df, F1_REALIZED_YEARS).rename(columns={"realized": "wpp2024_2016_20"})
    old = _five_year_est(df, REVISION_OLD_VINTAGE, REVISION_OLD_PERIOD).rename(
        columns={"est": "wpp2022_2015_20"}
    )
    out = new.merge(old, on="country_code", how="inner", suffixes=("_new", ""))
    if "name_new" in out.columns:
        out["name"] = out["name"].fillna(out["name_new"])
        out = out.drop(columns=["name_new"])
    out["revision"] = out["wpp2024_2016_20"] - out["wpp2022_2015_20"]
    return out


def future_window_frame(df: pd.DataFrame, *, require_unlock: bool = True) -> pd.DataFrame:
    """F2 errors. Refuses unless the manifest verifies (code-enforced blindness).

    The arithmetic is the registered official path. Callers that have not
    unlocked the manifest never reach the subtraction.
    """
    if require_unlock and not official_unlocked():
        raise BlindnessError(
            "future-window errors are not computed before the manifest verifies"
        )
    f2 = _errors_for(df, F2_VINTAGE, F2_PERIOD, F2_REALIZED_YEARS)
    return f2.rename(columns={"error": "e_future", "forecast": "f2_forecast", "realized": "f2_realized"})


def presence_counts(df: pd.DataFrame) -> dict[str, int]:
    """Presence only: no error subtraction for the future window."""

    def n_forecast(v, p):
        return int(_forecast(df, v, p)["country_code"].nunique())

    def n_realized(years):
        return int(_realized_mean(df, years)["country_code"].nunique())

    f1 = set(_forecast(df, F1_VINTAGE, F1_PERIOD)["country_code"])
    f2 = set(_forecast(df, F2_VINTAGE, F2_PERIOD)["country_code"])
    r1 = set(_realized_mean(df, F1_REALIZED_YEARS)["country_code"])
    r2 = set(_realized_mean(df, F2_REALIZED_YEARS)["country_code"])
    return {
        "n_f1_forecast": n_forecast(F1_VINTAGE, F1_PERIOD),
        "n_f2_forecast": n_forecast(F2_VINTAGE, F2_PERIOD),
        "n_f1_realized": n_realized(F1_REALIZED_YEARS),
        "n_f2_realized": n_realized(F2_REALIZED_YEARS),
        "n_intersection_presence": len(f1 & f2 & r1 & r2),
    }
