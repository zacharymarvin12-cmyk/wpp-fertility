"""Frozen constants for E3 (robustness across UN areas / regions)."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PRODUCT_ROOT = ROOT.parent
MANIFEST_PATH = ROOT / "MANIFEST.sha256"
PREREG_PATH = ROOT / "PREREG.md"
GATE0_SRC = PRODUCT_ROOT / "depth_gate0" / "src"

WPP_FEEDER = Path(
    "/workspace/lab/i10_fertility_rebound/data/wpp_vintages_tfr_medium_long.csv.gz"
)
WPP_OLD = Path("/workspace/lab/i10_fertility_rebound/data/wpp_old")
UNLOCATIONS = WPP_OLD / "wpp2019" / "data" / "UNlocations.txt"

BOOTSTRAP_B = 5000
BOOTSTRAP_SEED = 20261119
MIN_N_REPORT = 30  # descriptive reporting threshold only; not a decide() line
HETEROGENEITY_B = 5000
HETEROGENEITY_SEED = 20261119
REALIZED_VINTAGE = 2024
REVISION_OLD_VINTAGE = 2022
REVISION_OLD_PERIOD = "2015-2020"
COUNTRY_CODE_MAX = 900
E1_WINDOW_PERIOD = "2020-2025"
E1_WINDOW_YEARS = (2021, 2022, 2023)
F1_VINTAGE = 2017
F1_PERIOD = "2015-2020"
F1_YEARS = (2016, 2017, 2018, 2019, 2020)
F2_VINTAGE = 2019
F2_PERIOD = "2020-2025"
F2_YEARS = E1_WINDOW_YEARS
SCREEN_S1_VINTAGE = 2010
SCREEN_S1_PERIOD = "2010-2015"
SCREEN_S1_YEARS = (2011, 2012, 2013, 2014, 2015)
SCREEN_S2_VINTAGE = 2015
SCREEN_S2_PERIOD = "2015-2020"
SCREEN_S2_YEARS = F1_YEARS
PI_VINTAGE = 2019
PI_PERIOD = "2020-2025"
SEEN_PI_VINTAGE = 2015
SEEN_PI_PERIOD = "2015-2020"

CALL_AREAS = (
    "Africa",
    "Asia",
    "Europe",
    "Latin America and the Caribbean",
)
DESCRIPTIVE_AREAS = ("Oceania", "Northern America")
# Presence-only planned n (F1 ∩ F2 ∩ realized 2016-20 ∩ realized 2021-23):
# Africa 57, Asia 51, Europe 39, LAC 38, Oceania 13, Northern America 2.
