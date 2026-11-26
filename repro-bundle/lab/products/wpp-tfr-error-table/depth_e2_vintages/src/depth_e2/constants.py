"""Frozen constants for E2 (robustness across WPP vintages)."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PRODUCT_ROOT = ROOT.parent
MANIFEST_PATH = ROOT / "MANIFEST.sha256"
PREREG_PATH = ROOT / "PREREG.md"

WPP_FEEDER = Path(
    "/workspace/lab/i10_fertility_rebound/data/wpp_vintages_tfr_medium_long.csv.gz"
)
WPP_OLD = Path("/workspace/lab/i10_fertility_rebound/data/wpp_old")

BOOTSTRAP_B = 5000
BOOTSTRAP_SEED = 20261119
MIN_N = 100
KILL_LO_THRESHOLD = 0.1
N_PAIRS_REGISTERED = 4
N_PAIRS_REQUIRED = 3
REALIZED_VINTAGE = 2024
REVISION_OLD_VINTAGE = 2022
REVISION_OLD_PERIOD = "2015-2020"
COUNTRY_CODE_MAX = 900
E1_WINDOW_PERIOD = "2020-2025"
E1_WINDOW_YEARS = (2021, 2022, 2023)
YEARS_A = (2011, 2012, 2013, 2014, 2015)
YEARS_B = (2016, 2017, 2018, 2019, 2020)
YEARS_C = E1_WINDOW_YEARS

# Robustness-panel B→C pairs on the same 2021–23 window as E1 (seen in aggregate).
# P1 and P3 use the identical future side as E1 (|e_F2|). E1's 2017 vs 2019 pair
# is a labeled already-seen reference and is not in the panel call.
PANEL_PAIRS = (
    {
        "id": "P1",
        "early_vintage": 2015,
        "early_period": "2015-2020",
        "early_years": YEARS_B,
        "late_vintage": 2019,
        "late_period": "2020-2025",
        "late_years": YEARS_C,
        "pi_vintage": 2019,
        "pi_period": "2020-2025",
    },
    {
        "id": "P2",
        "early_vintage": 2015,
        "early_period": "2015-2020",
        "early_years": YEARS_B,
        "late_vintage": 2017,
        "late_period": "2020-2025",
        "late_years": YEARS_C,
        "pi_vintage": 2017,
        "pi_period": "2020-2025",
    },
    {
        "id": "P3",
        "early_vintage": 2012,
        "early_period": "2015-2020",
        "early_years": YEARS_B,
        "late_vintage": 2019,
        "late_period": "2020-2025",
        "late_years": YEARS_C,
        "pi_vintage": 2019,
        "pi_period": "2020-2025",
    },
    {
        "id": "P4",
        "early_vintage": 2012,
        "early_period": "2015-2020",
        "early_years": YEARS_B,
        "late_vintage": 2017,
        "late_period": "2020-2025",
        "late_years": YEARS_C,
        "pi_vintage": 2017,
        "pi_period": "2020-2025",
    },
)

# Already-seen A→B pairs (realized 2011-15 vs 2016-20). Allowed before official.
SEEN_AB_PAIRS = (
    {
        "id": "AB_2010_2012",
        "early_vintage": 2010,
        "early_period": "2010-2015",
        "early_years": YEARS_A,
        "late_vintage": 2012,
        "late_period": "2015-2020",
        "late_years": YEARS_B,
        "pi_vintage": 2012,
        "pi_period": "2015-2020",
    },
    {
        "id": "AB_2010_2015",
        "early_vintage": 2010,
        "early_period": "2010-2015",
        "early_years": YEARS_A,
        "late_vintage": 2015,
        "late_period": "2015-2020",
        "late_years": YEARS_B,
        "pi_vintage": 2015,
        "pi_period": "2015-2020",
    },
)

# E1 pair: already seen in official E1; emitted as a labeled reference only.
E1_REFERENCE_PAIR = {
    "id": "E1_REFERENCE",
    "early_vintage": 2017,
    "early_period": "2015-2020",
    "early_years": YEARS_B,
    "late_vintage": 2019,
    "late_period": "2020-2025",
    "late_years": YEARS_C,
    "pi_vintage": 2019,
    "pi_period": "2020-2025",
}

PLANNED_N = 200
