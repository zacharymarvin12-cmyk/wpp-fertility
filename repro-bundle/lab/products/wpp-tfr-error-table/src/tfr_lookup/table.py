"""Load and query the packaged country-level TFR error table."""

from __future__ import annotations

import csv
import json
from dataclasses import dataclass
from pathlib import Path

from tfr_lookup.paths import LOOKUP_CSV, META_JSON

ROW_WORDING = (
    "This is one realized error (n=1) at this country and horizon, "
    "not this country's accuracy."
)


class LookupCsvError(ValueError):
    """Packaged or user-supplied lookup table is unusable."""


@dataclass(frozen=True)
class Row:
    iso3: str
    iso2: str
    country_code: str
    name: str
    window: str
    vintage: str
    period: str
    forecast_tfr: float
    realized_tfr: float
    signed_error: float
    abs_error: float
    realized_source: str
    realized_rule: str
    role: str
    tfr_tercile: str
    weak_guide: bool
    row_wording: str


def _as_bool(value: str) -> bool:
    return str(value).strip().lower() in {"1", "true", "yes", "y"}


def load_lookup(path: Path | None = None) -> list[Row]:
    src = Path(path) if path is not None else LOOKUP_CSV
    if not src.is_file():
        raise LookupCsvError(f"lookup CSV not found: {src}")
    required = {
        "iso3",
        "iso2",
        "country_code",
        "name",
        "window",
        "vintage",
        "period",
        "forecast_tfr",
        "realized_tfr",
        "signed_error",
        "abs_error",
        "realized_source",
        "realized_rule",
        "role",
        "tfr_tercile",
        "weak_guide",
        "row_wording",
    }
    with src.open(newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None or required - set(reader.fieldnames):
            missing = sorted(required - set(reader.fieldnames or []))
            raise LookupCsvError(f"lookup CSV missing columns: {missing}")
        rows: list[Row] = []
        for raw in reader:
            try:
                rows.append(
                    Row(
                        iso3=raw["iso3"].strip().upper(),
                        iso2=raw["iso2"].strip().upper(),
                        country_code=raw["country_code"].strip(),
                        name=raw["name"].strip(),
                        window=raw["window"].strip(),
                        vintage=raw["vintage"].strip(),
                        period=raw["period"].strip(),
                        forecast_tfr=float(raw["forecast_tfr"]),
                        realized_tfr=float(raw["realized_tfr"]),
                        signed_error=float(raw["signed_error"]),
                        abs_error=float(raw["abs_error"]),
                        realized_source=raw["realized_source"].strip(),
                        realized_rule=raw["realized_rule"].strip(),
                        role=raw["role"].strip(),
                        tfr_tercile=raw["tfr_tercile"].strip(),
                        weak_guide=_as_bool(raw["weak_guide"]),
                        row_wording=(raw["row_wording"] or ROW_WORDING).strip(),
                    )
                )
            except (TypeError, ValueError) as exc:
                raise LookupCsvError(f"bad numeric field in {src}: {exc}") from exc
    if not rows:
        raise LookupCsvError(f"lookup CSV is empty: {src}")
    return rows


def load_meta(path: Path | None = None) -> dict:
    src = Path(path) if path is not None else META_JSON
    return json.loads(src.read_text())


def packaged_csv() -> Path:
    return LOOKUP_CSV


def find_rows(rows: list[Row], query: str) -> list[Row]:
    q = query.strip()
    if not q:
        return []
    qu = q.upper()
    exact: list[Row] = []
    for r in rows:
        if r.iso3 == qu or r.iso2 == qu or r.country_code == q or r.country_code == q.lstrip("0"):
            exact.append(r)
    if exact:
        return exact
    # numeric UN code with leading zeros
    if q.isdigit():
        code = str(int(q))
        exact = [r for r in rows if r.country_code == code]
        if exact:
            return exact
    matches = [r for r in rows if q.lower() in r.name.lower()]
    return matches


def countries_matching_name(rows: list[Row], query: str) -> list[tuple[str, str, str]]:
    seen: dict[str, tuple[str, str, str]] = {}
    for r in find_rows(rows, query):
        seen.setdefault(r.country_code, (r.iso3, r.country_code, r.name))
    return list(seen.values())
