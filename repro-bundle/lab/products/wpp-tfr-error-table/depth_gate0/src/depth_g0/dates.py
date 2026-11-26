"""Parse messy UNSD census date strings and DHS year labels."""

from __future__ import annotations

import re
from datetime import date, timedelta
from calendar import monthrange

from depth_g0.constants import MONTH_ONLY_DAY, YEAR_ONLY_DAY, YEAR_ONLY_MONTH

_MONTHS = {
    "january": 1,
    "jan": 1,
    "february": 2,
    "feb": 2,
    "march": 3,
    "mar": 3,
    "april": 4,
    "apr": 4,
    "may": 5,
    "june": 6,
    "jun": 6,
    "july": 7,
    "jul": 7,
    "august": 8,
    "aug": 8,
    "september": 9,
    "sept": 9,
    "sep": 9,
    "october": 10,
    "oct": 10,
    "november": 11,
    "nov": 11,
    "december": 12,
    "dec": 12,
    # typo on the opened UNSD page (Ethiopia 1990-round)
    "octoer": 10,
}

_MONTH_ALT = "|".join(sorted(_MONTHS, key=len, reverse=True))
_MONTH_RE = re.compile(rf"(?P<mon>{_MONTH_ALT})\.?", re.I)


def _month(token: str) -> int | None:
    key = token.strip(".").lower()
    return _MONTHS.get(key)


def _last_day(year: int, month: int) -> int:
    return monthrange(year, month)[1]


def is_missing_or_planned(raw: str) -> bool:
    """True if the cell is empty, a dash, or only a parenthetical/bracketed plan."""
    s = raw.strip()
    if not s or s in {"-", "–", "—", "...", "…"}:
        return True
    if re.fullmatch(r"\(\s*\.{3,}\s*\)", s):
        return True
    # Entire cell is parenthetical or bracketed: planned / unconfirmed.
    if re.fullmatch(r"[\(\[][^\)\]]+[\)\]]", s):
        return True
    return False


def _strip_markers(raw: str) -> str:
    """Remove (P)/(H)/footnote markers; keep the date text."""
    s = raw.strip()
    s = re.sub(r"^\(\s*(?:P|H|\d+)\s*\)\s*", "", s, flags=re.I)
    s = re.sub(r"^\(\s*\d+\s*\)\s*", "", s)
    return s.strip()


def parse_census_date(raw: str) -> date | None:
    """Return the end date of a conducted census, or None if missing/planned/unparseable.

    Range end is used (more recent = later data). Month-only → day 15.
    Year-only or year-span → 30 June of the last year, except a span of
    calendar years with no month (e.g. '1985-1989') uses 31 December of
    the last year. ASSUMPTION, labeled.
    """
    if raw is None:
        return None
    s = " ".join(str(raw).split())
    if is_missing_or_planned(s):
        return None
    s = _strip_markers(s)
    if is_missing_or_planned(s):
        return None

    # Year-spanning range with months: '25 December 2023 - 9 January 2024'
    m = re.search(
        rf"(?P<d2>\d{{1,2}})\s+(?P<m2>{_MONTH_ALT})\.?\s+(?P<y2>\d{{4}})\s*$",
        s,
        flags=re.I,
    )
    if m and re.search(r"\d{4}", s[: m.start()]):
        mon = _month(m.group("m2"))
        if mon:
            return date(int(m.group("y2")), mon, int(m.group("d2")))

    # Same-month range: '16-30 April 2008' or '16–30 April 2008'
    m = re.search(
        rf"(?P<d1>\d{{1,2}})\s*[-–—]\s*(?P<d2>\d{{1,2}})\s+(?P<mon>{_MONTH_ALT})\.?\s+(?P<year>\d{{4}})",
        s,
        flags=re.I,
    )
    if m:
        mon = _month(m.group("mon"))
        if mon:
            return date(int(m.group("year")), mon, int(m.group("d2")))

    # Cross-month range, same year: '6 Nov.-15 Dec. 2019', '20 May-20 June 2009',
    # '21 Nov.-20 Dec. 1998', '28 Mar.-26 Apr. 2017', '25 April - 5 June 2023'
    m = re.search(
        rf"(?P<d2>\d{{1,2}})\s+(?P<m2>{_MONTH_ALT})\.?\s+(?P<year>\d{{4}})\s*$",
        s,
        flags=re.I,
    )
    if m and re.search(rf"{_MONTH_ALT}", s[: m.start()], flags=re.I):
        mon = _month(m.group("m2"))
        if mon:
            return date(int(m.group("year")), mon, int(m.group("d2")))

    # Single date: '20 March 1987', '1 October 2015'
    m = re.search(
        rf"^(?P<d>\d{{1,2}})\s+(?P<mon>{_MONTH_ALT})\.?\s+(?P<year>\d{{4}})$",
        s,
        flags=re.I,
    )
    if m:
        mon = _month(m.group("mon"))
        if mon:
            return date(int(m.group("year")), mon, int(m.group("d")))

    # Month + year only: 'February 2002', 'December 2003'
    m = re.search(rf"^(?P<mon>{_MONTH_ALT})\.?\s+(?P<year>\d{{4}})$", s, flags=re.I)
    if m:
        mon = _month(m.group("mon"))
        if mon:
            return date(int(m.group("year")), mon, MONTH_ONLY_DAY)

    # Year span with no month: '1985-1989'
    m = re.fullmatch(r"(?P<y1>19\d{2}|20\d{2})\s*[-–—]\s*(?P<y2>19\d{2}|20\d{2})", s)
    if m:
        y2 = int(m.group("y2"))
        return date(y2, 12, 31)

    # Year only
    m = re.fullmatch(r"(19\d{2}|20\d{2})", s)
    if m:
        return date(int(m.group(1)), YEAR_ONLY_MONTH, YEAR_ONLY_DAY)

    return None


def parse_dhs_survey_label(label: str) -> tuple[str, date] | None:
    """Parse 'Afghanistan 2015' or 'Albania 2017-18' or 'Bangladesh 1999-00 (5)'.

    Uses 30 June of the ending year (ASSUMPTION). '1999-00' → 2000.
    Returns (country_name, end_date) or None.
    """
    s = " ".join(str(label).split())
    s = re.sub(r"\s*\(\d+\)\s*$", "", s).strip()
    m = re.search(
        r"^(?P<name>.+?)\s+(?P<y1>19\d{2}|20\d{2})(?:\s*[-–—]\s*(?P<y2>\d{2,4}))?$",
        s,
    )
    if not m:
        return None
    name = m.group("name").strip()
    y1 = int(m.group("y1"))
    y2_raw = m.group("y2")
    if y2_raw is None:
        year = y1
    elif len(y2_raw) == 2:
        century = y1 // 100 * 100
        year = century + int(y2_raw)
        if year < y1:
            year += 100  # 1999-00 → 2000
    else:
        year = int(y2_raw)
    return name, date(year, YEAR_ONLY_MONTH, YEAR_ONLY_DAY)
