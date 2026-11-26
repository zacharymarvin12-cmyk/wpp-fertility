"""Load WPP vintages, seen-window errors, and (only in an official run) E1-window errors (2021–23, seen in aggregate).

The E1 window means any forecast error scored against WPP 2024 estimates for
years 2021, 2022, or 2023 (the 2020-2025 realized window, already scored in aggregate by E1). A verified
manifest is not enough. The official-run token must also be set, and even
then only the official runner should call the real feeder. require_unlock=False
is refused on a real feeder. Tests use toy frames tagged wpp_source='toy' only.
"""

from __future__ import annotations

import pandas as pd

from depth_e3.constants import (
    COUNTRY_CODE_MAX,
    E1_WINDOW_PERIOD,
    E1_WINDOW_YEARS,
    REALIZED_VINTAGE,
    REVISION_OLD_PERIOD,
    REVISION_OLD_VINTAGE,
    WPP_FEEDER,
)
from depth_e3.manifest import official_unlocked, official_run_active, verify_manifest


class BlindnessError(Exception):
    """Raised if an E1-window (2021–23) error is requested outside an official run."""


def tag_source(df: pd.DataFrame, source: str) -> pd.DataFrame:
    df.attrs["wpp_source"] = source
    return df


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
    return tag_source(df, "real_feeder")


def remap_obsolete_codes(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[int, int]]:
    from depth_e3.names import normalize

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


def uses_e1_window(period: str, years: tuple[int, ...]) -> bool:
    return period == E1_WINDOW_PERIOD or bool(set(years) & set(E1_WINDOW_YEARS))


def _assert_heldout_allowed(df: pd.DataFrame) -> None:
    source = df.attrs.get("wpp_source", "unknown")
    if source == "toy":
        return
    if source == "real_feeder":
        ok, issues, _ = verify_manifest()
        if official_run_active() and ok:
            return
        raise BlindnessError(
            "real E1-window errors (2021–23, seen in aggregate) (2021-2023 / 2020-2025 against WPP 2024 estimates) "
            "are computed only inside scripts/run_official.py --official after the "
            "manifest verifies and the official-run token is set; a verified "
            "manifest alone does not unlock; tests must use toy frames, never the "
            "real feeder. issues=" + "; ".join(issues)
        )
    raise BlindnessError(
        "E1-window errors (2021–23, seen in aggregate) require attrs wpp_source='toy' or an official run on the real feeder"
    )


def forecast_frame(df: pd.DataFrame, vintage: int, period: str) -> pd.DataFrame:
    sub = df[
        (df["vintage"] == vintage)
        & (df["kind"] == "proj")
        & (df["period"] == period)
        & df["tfr"].notna()
    ][["name", "country_code", "tfr"]].drop_duplicates(subset=["country_code"])
    return sub.rename(columns={"tfr": "forecast"})


def realized_mean(df: pd.DataFrame, years: tuple[int, ...], vintage: int = REALIZED_VINTAGE) -> pd.DataFrame:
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


def five_year_est(df: pd.DataFrame, vintage: int, period: str) -> pd.DataFrame:
    sub = df[
        (df["vintage"] == vintage)
        & (df["kind"] == "est")
        & (df["period"] == period)
        & df["tfr"].notna()
    ][["name", "country_code", "tfr"]].drop_duplicates(subset=["country_code"])
    return sub.rename(columns={"tfr": "est"})


def errors_for(
    df: pd.DataFrame,
    vintage: int,
    period: str,
    years: tuple[int, ...],
) -> pd.DataFrame:
    """Signed error = forecast − realized (against the given realized vintage, default WPP 2024).

    If the realized years or period are the E1 window (2021-2023 / 2020-2025), this refuses
    unless the official-run token is set (real feeder) or the frame is a toy.
    """
    if uses_e1_window(period, years):
        _assert_heldout_allowed(df)
    f = forecast_frame(df, vintage, period)
    r = realized_mean(df, years)
    out = f.merge(r, on="country_code", how="inner", suffixes=("_f", ""))
    if "name_f" in out.columns:
        out["name"] = out["name"].fillna(out["name_f"])
        out = out.drop(columns=["name_f"])
    out["error"] = out["forecast"] - out["realized"]
    return out[["name", "country_code", "forecast", "realized", "error"]]


def revision_term_frame(df: pd.DataFrame) -> pd.DataFrame:
    """WPP 2024 (2016-2020 mean) minus WPP 2022 5-year 2015-2020. Seen; allowed before hash."""
    new = realized_mean(df, (2016, 2017, 2018, 2019, 2020)).rename(columns={"realized": "wpp2024_2016_20"})
    old = five_year_est(df, REVISION_OLD_VINTAGE, REVISION_OLD_PERIOD).rename(
        columns={"est": "wpp2022_2015_20"}
    )
    out = new.merge(old, on="country_code", how="inner", suffixes=("_new", ""))
    if "name_new" in out.columns:
        out["name"] = out["name"].fillna(out["name_new"])
        out = out.drop(columns=["name_new"])
    out["revision"] = out["wpp2024_2016_20"] - out["wpp2022_2015_20"]
    return out


def presence_set(df: pd.DataFrame, vintage: int, period: str, years: tuple[int, ...]) -> set[int]:
    """Presence only: no error subtraction."""
    f = set(forecast_frame(df, vintage, period)["country_code"].astype(int))
    r = set(realized_mean(df, years)["country_code"].astype(int))
    return f & r
