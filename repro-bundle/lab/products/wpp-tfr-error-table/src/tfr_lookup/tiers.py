"""Relative past-miss tiers (in-sample product table; not a new unseen-window test)."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path

from tfr_lookup.paths import TRUST_TIERS_CSV

IN_SAMPLE_LINE = (
    "Relative past-miss tier is in-sample: E1 already associated past |e_F1| with "
    "future |e_F2| against WPP 2024 estimates (raw Spearman 0.517; partial 0.531 "
    "[0.408, 0.638], n=200). The S1→S2 tier analogue Spearman was 0.361 "
    "[0.233, 0.480], n=195. Both are already-seen windows, not a new validation."
)
TIER_BAN = (
    "Tiers are relative past-miss ranks against WPP 2024 estimates, "
    "not a claim that a forecast is accurate or that WPP is inaccurate."
)


@dataclass(frozen=True)
class TierRow:
    iso3: str
    country_code: str
    name: str
    area_name: str
    abs_e_past: float
    tier: int
    tier_label: str
    realized_source: str
    tier_rule: str


def packaged_tiers_csv() -> Path:
    return TRUST_TIERS_CSV


def load_tiers(path: Path | None = None) -> list[TierRow]:
    src = Path(path) if path is not None else TRUST_TIERS_CSV
    if not src.is_file():
        return []
    with src.open(newline="") as f:
        reader = csv.DictReader(f)
        rows: list[TierRow] = []
        for raw in reader:
            iso3 = (raw.get("iso3") or "").strip().upper()
            if iso3 in {"", "NAN"}:
                iso3 = ""
            rows.append(
                TierRow(
                    iso3=iso3,
                    country_code=str(raw.get("country_code") or "").strip(),
                    name=(raw.get("name") or "").strip(),
                    area_name=(raw.get("area_name") or "").strip(),
                    abs_e_past=float(raw["abs_e_past"]),
                    tier=int(raw["tier"]),
                    tier_label=(raw.get("tier_label") or "").strip(),
                    realized_source=(raw.get("realized_source") or "WPP 2024 estimates").strip(),
                    tier_rule=(raw.get("tier_rule") or "").strip(),
                )
            )
    return rows


def find_tier(rows: list[TierRow], iso3: str = "", country_code: str = "") -> TierRow | None:
    if iso3:
        q = iso3.strip().upper()
        for r in rows:
            if r.iso3 == q:
                return r
    if country_code:
        q = str(country_code).strip()
        for r in rows:
            if r.country_code == q or r.country_code == q.lstrip("0"):
                return r
    return None


def format_tier_block(row: TierRow) -> str:
    return "\n".join(
        [
            (
                f"Relative past-miss tier (in-sample, not a new unseen-window "
                f"validation): {row.tier} — {row.tier_label} "
                f"(|e_F1|={row.abs_e_past:.3f}, {row.realized_source})."
            ),
            f"  Rule: {row.tier_rule}.",
            f"  {IN_SAMPLE_LINE}",
            f"  {TIER_BAN}",
        ]
    )
