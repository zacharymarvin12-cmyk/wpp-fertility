"""Years since the most recent census or included DHS on or before AS_OF."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date

from depth_g0.constants import AS_OF
from depth_g0.match_names import match_name_to_code, name_to_code_index
from depth_g0.parse_census import CensusRecord
from depth_g0.parse_dhs import DhsSurvey


def years_since(as_of: date, last: date) -> float:
    return (as_of - last).days / 365.25


@dataclass
class Recency:
    country_code: int
    last_date: date
    last_source: str  # 'census' or 'dhs'
    years_since: float
    n_census_used: int
    n_dhs_used: int
    source_name: str


def build_recency(
    census: list[CensusRecord],
    dhs: list[DhsSurvey],
    name_code_pairs: list[tuple[str, int]],
    as_of: date | None = None,
) -> tuple[dict[int, Recency], dict[str, str]]:
    """Return (country_code → Recency, unmatched source names for logging).

    Only dates on or before as_of count. If a census and a DHS fall on the
    same day, last_source is 'census' (labeled tie-break).
    """
    as_of = as_of or AS_OF
    index = name_to_code_index(name_code_pairs)
    best: dict[int, Recency] = {}
    unmatched: dict[str, str] = {}

    def consider(src_name: str, d: date, source: str) -> None:
        if d > as_of:
            return
        code = match_name_to_code(src_name, index)
        if code is None:
            unmatched[f"{source}:{src_name}"] = src_name
            return
        ys = years_since(as_of, d)
        cur = best.get(code)
        if cur is None:
            best[code] = Recency(
                country_code=code,
                last_date=d,
                last_source=source,
                years_since=ys,
                n_census_used=int(source == "census"),
                n_dhs_used=int(source == "dhs"),
                source_name=src_name,
            )
            return
        if source == "census":
            cur.n_census_used += 1
        else:
            cur.n_dhs_used += 1
        if d > cur.last_date or (d == cur.last_date and source == "census"):
            cur.last_date = d
            cur.last_source = source
            cur.years_since = ys
            cur.source_name = src_name

    for rec in census:
        for d in rec.dates:
            consider(rec.name, d, "census")
    for s in dhs:
        consider(s.country_name, s.end_date, "dhs")
    return best, unmatched
