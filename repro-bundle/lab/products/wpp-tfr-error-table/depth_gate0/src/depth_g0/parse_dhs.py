"""Parse the opened DHS available-datasets listing (robots-allowed page)."""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import date
from html import unescape
from pathlib import Path

from depth_g0.constants import DHS_HTML, DHS_INCLUDED_TYPES
from depth_g0.dates import parse_dhs_survey_label


@dataclass
class DhsSurvey:
    country_name: str
    label: str
    typ: str
    end_date: date


def _cell_text(inner: str) -> str:
    s = re.sub(r"<br\s*/?>", " ", inner, flags=re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    s = unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def parse_dhs_html(html: str, included_types: frozenset[str] | None = None) -> list[DhsSurvey]:
    included = included_types if included_types is not None else DHS_INCLUDED_TYPES
    cells = [
        _cell_text(c)
        for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", html, flags=re.I | re.S)
    ]
    surveys: list[DhsSurvey] = []
    i = 0
    n = len(cells)
    header = {
        "survey",
        "type",
        "phase",
        "recode",
        "survey datasets",
        "gps datasets",
        "hiv/other biomarkers datasets",
        "spa datasets",
    }
    while i + 7 < n:
        if cells[i].lower() == "survey" and cells[i + 1].lower() == "type":
            i += 8
            continue
        label, typ = cells[i], cells[i + 1]
        # Require a survey-like label
        parsed = parse_dhs_survey_label(label)
        if parsed is None:
            i += 1
            continue
        name, end = parsed
        if typ in included:
            surveys.append(DhsSurvey(country_name=name, label=label, typ=typ, end_date=end))
        i += 8
    return surveys


def load_dhs(path: Path | None = None) -> list[DhsSurvey]:
    p = path or DHS_HTML
    return parse_dhs_html(p.read_text(encoding="utf-8", errors="replace"))
