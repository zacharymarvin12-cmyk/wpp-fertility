"""Parse the opened UNSD census-dates HTML into (name, dates) records."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from datetime import date
from html import unescape
from pathlib import Path

from depth_g0.constants import CENSUS_HTML
from depth_g0.dates import parse_census_date

_OPEN_DIV = re.compile(r"<div\b", re.I)
_CLOSE_DIV = re.compile(r"</div>", re.I)
_COL = re.compile(r'<div class="col-md-2"[^>]*>', re.I)
_REGION_PREFIX = re.compile(
    r"^(AFRICA|AMERICA,\s*NO(?:RTH)?|AMERICA,\s*SO(?:UTH)?|ASIA|EUROPE|OCEANIA)"
    r"\s+Countries or areas\s+",
    re.I,
)

# Month names as whole words only (do not match Mayotte as May).
_MONTH_WORD = (
    r"(?:January|February|March|April|May|June|July|August|September|"
    r"October|October|Octoer|November|December|"
    r"Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sept|Sep|Oct|Nov|Dec)\.?"
)
_DATE_LIKE = re.compile(
    rf"^(?:[-–—]|$|\(\s*\.{{3,}}\s*\)|\(\s*20\d{{2}}\s*\)|\[\s*20\d{{2}}\s*\]|"
    rf"\(\s*\d{{1,2}}\s|[\(\[]?(?:P|H|\d+)\)\s|"
    rf"\d{{1,2}}\s*(?:[-–—]\s*\d{{1,2}}\s*)?(?:{_MONTH_WORD})?|"
    rf"{_MONTH_WORD}\s|(?:19|20)\d{{2}}"
    rf")",
    re.I,
)


def _match_close(html: str, inner_start: int) -> int | None:
    depth = 1
    j = inner_start
    while depth and j < len(html):
        m2 = _OPEN_DIV.search(html, j)
        m3 = _CLOSE_DIV.search(html, j)
        if not m3:
            return None
        if m2 and m2.start() < m3.start():
            depth += 1
            j = m2.end()
        else:
            depth -= 1
            if depth == 0:
                return m3.start()
            j = m3.end()
    return None


def _cell_text(inner: str) -> str:
    s = re.sub(r"<br\s*/?>", " ", inner, flags=re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    s = unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def extract_col_texts(html: str) -> list[str]:
    cells = []
    for m in _COL.finditer(html):
        end = _match_close(html, m.end())
        if end is None:
            continue
        cells.append(_cell_text(html[m.end() : end]))
    return cells


def _is_date_or_empty(cell: str) -> bool:
    if not cell or cell in {"-", "–", "—", "...", "…"}:
        return True
    if _DATE_LIKE.match(cell):
        return True
    return False


def _is_country_name(cell: str) -> bool:
    if not cell:
        return False
    if _REGION_PREFIX.match(cell):
        return True
    if _is_date_or_empty(cell):
        return False
    # Footnote-only or symbols
    if cell.lower() in {"symbols", "footnotes", "note", "africa", "asia", "europe", "oceania"}:
        return False
    return True


def _country_name(cell: str) -> str:
    m = _REGION_PREFIX.match(cell)
    if m:
        return cell[m.end() :].strip()
    # Drop trailing footnote numbers: 'Pitcairn (11)', 'Belgium (4)'
    return re.sub(r"\s*\(\d+(?:\s*\)\s*\(\d+)*\s*\)\s*$", "", cell).strip()


@dataclass
class CensusRecord:
    name: str
    raw_cells: list[str] = field(default_factory=list)
    dates: list[date] = field(default_factory=list)


def parse_census_html(html: str) -> list[CensusRecord]:
    cells = extract_col_texts(html)
    records: list[CensusRecord] = []
    i = 0
    n = len(cells)
    while i < n:
        cell = cells[i]
        if _is_country_name(cell):
            name = _country_name(cell)
            raw = cells[i + 1 : i + 6]
            rec = CensusRecord(name=name, raw_cells=list(raw))
            for r in raw:
                d = parse_census_date(r)
                if d is not None:
                    rec.dates.append(d)
            records.append(rec)
            i += 1 + 5
            # Trailing continuation rows (housing / mid-round censuses)
            while i < n and not _is_country_name(cells[i]):
                # Consume a ragged continuation: skip empty leading cells
                # and parse any date-like cells until the next country name.
                if not cells[i]:
                    i += 1
                    continue
                if _is_date_or_empty(cells[i]):
                    d = parse_census_date(cells[i])
                    if d is not None and records:
                        records[-1].dates.append(d)
                        records[-1].raw_cells.append(cells[i])
                    i += 1
                    continue
                # Unknown token: skip
                i += 1
            continue
        i += 1
    return records


def load_census(path: Path | None = None) -> list[CensusRecord]:
    p = path or CENSUS_HTML
    html = p.read_text(encoding="utf-8", errors="replace")
    return parse_census_html(html)
