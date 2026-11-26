"""Frozen constants for the depth gate-zero test."""

from __future__ import annotations

from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC_ROOT = Path(__file__).resolve().parents[1]
DATA_SOURCES = ROOT / "data" / "sources"
CENSUS_HTML = DATA_SOURCES / "unsd_censusdates.html"
DHS_HTML = DATA_SOURCES / "dhs_available_datasets.html"
WPP_FEEDER = Path(
    "/workspace/lab/i10_fertility_rebound/data/wpp_vintages_tfr_medium_long.csv.gz"
)
MANIFEST_PATH = ROOT / "MANIFEST.sha256"

# As-of the future forecast vintage (WPP 2019). Mid-year convention.
# ASSUMPTION: 1 July 2019, not a publication date independently opened this run.
AS_OF = date(2019, 7, 1)

# Official call
BOOTSTRAP_B = 5000
BOOTSTRAP_SEED = 20261119
MIN_N = 100
KILL_LO_THRESHOLD = 0.2  # KILL if partial-rho CI lower bound is < 0.2

# Future-window definition (same as parent product F1/F2)
F1_VINTAGE = 2017
F1_PERIOD = "2015-2020"
F1_REALIZED_YEARS = (2016, 2017, 2018, 2019, 2020)
F2_VINTAGE = 2019
F2_PERIOD = "2020-2025"
F2_REALIZED_YEARS = (2021, 2022, 2023)
SCREEN_S1_VINTAGE = 2010
SCREEN_S1_PERIOD = "2010-2015"
SCREEN_S1_REALIZED_YEARS = (2011, 2012, 2013, 2014, 2015)
SCREEN_S2_VINTAGE = 2015
SCREEN_S2_PERIOD = "2015-2020"
SCREEN_S2_REALIZED_YEARS = (2016, 2017, 2018, 2019, 2020)
REVISION_OLD_VINTAGE = 2022
REVISION_OLD_PERIOD = "2015-2020"
REALIZED_VINTAGE = 2024
COUNTRY_CODE_MAX = 900  # exclusive; aggregates are >= 900

# Held-out vs screen flag (lesson): correlation >= this is not independently held out
HELD_OUT_FLAG_RHO = 0.7

# DHS types counted as fertility-relevant household surveys
DHS_INCLUDED_TYPES = frozenset(
    {"Standard DHS", "Interim DHS", "Continuous DHS"}
)

# Month-only dates use the 15th; year-only dates use 30 June. Labeled assumptions.
MONTH_ONLY_DAY = 15
YEAR_ONLY_MONTH = 6
YEAR_ONLY_DAY = 30
