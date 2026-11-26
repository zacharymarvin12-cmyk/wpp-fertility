"""CLI: tfr-lookup <ISO3> — realized WPP TFR errors for one country."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from tfr_lookup.table import LookupCsvError, find_rows, load_lookup, packaged_csv
from tfr_lookup.tiers import (
    find_tier,
    format_tier_block,
    load_tiers,
    packaged_tiers_csv,
)

SAFE_LINE = (
    "Among 200 countries, UN WPP medium-variant TFR errors in 2015-20 and "
    "2020-25 (partial), both measured against WPP 2024 estimates, ranked alike "
    "(Spearman 0.74, 95% CI 0.65–0.81); part of this reflects a shared later "
    "revision (0.60 after adjusting, post-hoc), and against independent later "
    "estimates an earlier pair ranked only weakly alike (0.22)."
)
CONFOUND_NOTE = (
    "Confound: every row is realized against WPP 2024 est; both errors subtract "
    "the same later revision (partial ρ 0.60 after removing it, post-hoc)."
)
INTERNAL_NOTE = (
    "Internal only. Any outside use goes through Lead Innovator. "
    "A public pooled-MAPE page already exists (TopDown Econ, "
    "https://topdownecon.com/wpp-accuracy)."
)
ROW_RULE = (
    "Each row is one realized error (n=1) at this country and horizon, "
    "not this country's accuracy. Not a claim that WPP is inaccurate."
)

WINDOW_ORDER = {"S1": 0, "S2": 1, "F1": 2, "F2": 3}


def format_country(rows: list, query: str, tier_row=None) -> str:
    rows = sorted(rows, key=lambda r: (WINDOW_ORDER.get(r.window, 99), r.period))
    r0 = rows[0]
    terciles = {r.tfr_tercile for r in rows if r.tfr_tercile}
    terc = next(iter(terciles), "")
    weak = any(r.weak_guide for r in rows)
    lines = [
        f"{r0.name}  ({r0.iso3 or '—'} / UN {r0.country_code})",
    ]
    if tier_row is not None:
        lines.append("")
        lines.append(format_tier_block(tier_row))
    if terc:
        lines.append(
            f"F1 realized-TFR tercile (held-out sample): {terc}."
        )
    if weak:
        lines.append(
            "Flag: weak_guide — this tercile's held-out persistence CI contains 0.3."
        )
    lines += ["", ROW_RULE, ""]
    header = (
        f"{'window':<8}{'vintage':<9}{'period':<12}"
        f"{'forecast':>10}{'realized':>10}{'e':>10}  realized_source"
    )
    lines.append(header)
    lines.append("-" * len(header))
    for r in rows:
        src = r.realized_source or "WPP 2024 est"
        lines.append(
            f"{r.window:<8}{r.vintage:<9}{r.period:<12}"
            f"{r.forecast_tfr:10.3f}{r.realized_tfr:10.3f}{r.signed_error:10.3f}  {src}"
        )
    lines.append("")
    for r in rows:
        lines.append(f"{r.window}: {r.role}. {r.realized_rule}")
    lines += [
        "",
        CONFOUND_NOTE,
        SAFE_LINE,
        "F2 carries the only new information: F1 signed errors correlate 0.945 "
        "with screen e_S2 (same realized years; later forecast of the same window).",
        "F2 compares a 5-year period forecast to a 3-year realized mean; that "
        "period-length level gap is not itself forecast error. F2 is COVID-affected.",
        "A descriptive re-score of the screen pair against each vintage's own later "
        "5-year estimates (labels, not annual means) gave ρ = 0.215, 95% CI "
        "[0.055, 0.361], n = 194; it does not change the held-out call.",
        INTERNAL_NOTE,
    ]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        prog="tfr-lookup",
        description=(
            "Look up one country's period-matched WPP medium-variant TFR forecast "
            "errors from the lab's frozen table. Internal $0 artifact. Each row is "
            "one realized error (n=1), not that country's accuracy."
        ),
    )
    p.add_argument(
        "query",
        nargs="?",
        help="ISO3 (KOR), ISO2, UN numeric country code, or a unique country name",
    )
    p.add_argument(
        "--name",
        help="Look up by country name (must resolve to one country)",
    )
    p.add_argument(
        "--csv",
        type=Path,
        help="Lookup table from `tfr-lookup --dump-csv`, or the packaged CSV",
    )
    p.add_argument(
        "--dump-csv",
        nargs="?",
        const="-",
        metavar="FILE",
        help="Write the packaged table to FILE, or stdout if omitted",
    )
    p.add_argument(
        "--csv-path",
        action="store_true",
        help="Print the path of the packaged lookup CSV and exit",
    )
    p.add_argument(
        "--tiers-csv",
        type=Path,
        help="Relative past-miss tier table (default: packaged trust_tiers.csv)",
    )
    p.add_argument(
        "--dump-tiers",
        nargs="?",
        const="-",
        metavar="FILE",
        help="Write the packaged relative past-miss tier table to FILE, or stdout if omitted",
    )
    p.add_argument(
        "--tiers-path",
        action="store_true",
        help="Print the path of the packaged tier CSV and exit",
    )
    args = p.parse_args(argv)

    if args.csv_path:
        print(packaged_csv())
        return 0

    if args.tiers_path:
        print(packaged_tiers_csv())
        return 0

    if args.dump_tiers is not None:
        src = packaged_tiers_csv()
        if not src.is_file():
            print(f"error: packaged tier table not found: {src}", file=sys.stderr)
            return 2
        data = src.read_text()
        if args.dump_tiers == "-":
            sys.stdout.write(data)
            if not data.endswith("\n"):
                sys.stdout.write("\n")
            sys.stdout.flush()
        else:
            dest = Path(args.dump_tiers)
            dest.write_text(data)
            print(f"wrote {dest} ({data.count(chr(10))} lines)", file=sys.stderr)
        return 0

    if args.dump_csv is not None:
        src = packaged_csv()
        data = src.read_text()
        if args.dump_csv == "-":
            sys.stdout.write(data)
            if not data.endswith("\n"):
                sys.stdout.write("\n")
            sys.stdout.flush()
        else:
            dest = Path(args.dump_csv)
            dest.write_text(data)
            print(f"wrote {dest} ({data.count(chr(10))} lines)", file=sys.stderr)
        return 0

    query = args.name or args.query
    if not query:
        p.print_help(sys.stderr)
        return 2

    try:
        table = load_lookup(args.csv)
    except LookupCsvError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    hits = find_rows(table, query)
    if not hits:
        print(f"error: no country matched {query!r}", file=sys.stderr)
        return 1

    by_code: dict[str, list] = {}
    for r in hits:
        by_code.setdefault(r.country_code, []).append(r)
    if len(by_code) > 1:
        print(
            f"error: {query!r} matched {len(by_code)} countries; be more specific:",
            file=sys.stderr,
        )
        for code, rs in sorted(by_code.items(), key=lambda kv: kv[1][0].name):
            r = rs[0]
            print(f"  {r.iso3 or '—':<4}  {r.country_code:<4}  {r.name}", file=sys.stderr)
        return 1

    country_rows = next(iter(by_code.values()))
    r0 = country_rows[0]
    try:
        tier_table = load_tiers(args.tiers_csv)
    except (OSError, ValueError, KeyError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    tier_row = find_tier(tier_table, iso3=r0.iso3, country_code=r0.country_code)
    print(format_country(country_rows, query, tier_row=tier_row))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
