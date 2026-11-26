"""Frozen constants for the E1 test."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # depth_e1/
PRODUCT_ROOT = ROOT.parent
SRC_ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "MANIFEST.sha256"
E1_PREREG_PATH = PRODUCT_ROOT / "E1_PREREG.md"
GATE0_SRC = PRODUCT_ROOT / "depth_gate0" / "src"

WPP_FEEDER = Path(
    "/workspace/lab/i10_fertility_rebound/data/wpp_vintages_tfr_medium_long.csv.gz"
)
WPP_OLD = Path("/workspace/lab/i10_fertility_rebound/data/wpp_old")
WPP2019_DATA = WPP_OLD / "wpp2019" / "data"

BOOTSTRAP_B = 5000
BOOTSTRAP_SEED = 20261119
MIN_N = 100
KILL_LO_THRESHOLD = 0.1  # KILL if primary partial-rho CI-lo is < 0.1
FISHER_Z_SE_REF = 0.0714  # v1 planning SE; B2 compares SE_boot to this
SE_BOOT_OC_RATIO = 1.25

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
REALIZED_VINTAGE = 2024
REVISION_OLD_VINTAGE = 2022
REVISION_OLD_PERIOD = "2015-2020"
COUNTRY_CODE_MAX = 900

# Primary PI: WPP 2019 80% TFR width for the F2 horizon
PI_PERIOD = "2020-2025"
PI_VINTAGE = 2019
PI_LEVEL = 80
# Seen-pair / pre-run PI horizons
PI_F1_VINTAGE = 2017
PI_F1_PERIOD = "2015-2020"
PI_S2_VINTAGE = 2015
PI_S2_PERIOD = "2015-2020"

HELD_OUT_FLAG_RHO = 0.7
