"""Load UN WPP probabilistic TFR prediction-interval widths from on-disk packages."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from depth_e2.constants import COUNTRY_CODE_MAX, WPP_OLD


def _package_data(vintage: int) -> Path:
    return WPP_OLD / f"wpp{vintage}" / "data"


def load_tfr_bounds(vintage: int, level: int, side: str) -> pd.DataFrame:
    if level not in (80, 95) or side not in ("l", "u"):
        raise ValueError(f"level={level} side={side}")
    path = _package_data(vintage) / f"tfrproj{level}{side}.txt"
    if not path.is_file():
        raise FileNotFoundError(path)
    df = pd.read_csv(path, sep="\t")
    df.columns = [str(c).strip().strip('"') for c in df.columns]
    df["country_code"] = pd.to_numeric(df["country_code"], errors="coerce")
    df = df[df["country_code"].notna() & (df["country_code"] < COUNTRY_CODE_MAX)].copy()
    df["country_code"] = df["country_code"].astype(int)
    return df


def pi_width_frame(vintage: int, period: str, level: int = 80) -> pd.DataFrame:
    lo = load_tfr_bounds(vintage, level, "l")
    up = load_tfr_bounds(vintage, level, "u")
    if period not in lo.columns or period not in up.columns:
        raise KeyError(f"period {period} not in wpp{vintage} TFR {level}% PI tables")
    left = lo[["country_code", period]].rename(columns={period: "lo"})
    right = up[["country_code", period]].rename(columns={period: "up"})
    out = left.merge(right, on="country_code", how="inner")
    out["width"] = pd.to_numeric(out["up"], errors="coerce") - pd.to_numeric(out["lo"], errors="coerce")
    out = out[out["width"].notna() & (out["width"] > 0)].copy()
    out["log_width"] = np.log(out["width"].to_numpy(dtype=float))
    out["pi_vintage"] = vintage
    out["pi_period"] = period
    out["pi_level"] = level
    return out[["country_code", "width", "log_width", "pi_vintage", "pi_period", "pi_level"]]
