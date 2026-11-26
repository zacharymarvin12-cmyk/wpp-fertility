from __future__ import annotations

from pathlib import Path

PKG = Path(__file__).resolve().parent
LOOKUP_CSV = PKG / "data" / "lookup.csv"
META_JSON = PKG / "data" / "meta.json"
TRUST_TIERS_CSV = PKG / "data" / "trust_tiers.csv"

