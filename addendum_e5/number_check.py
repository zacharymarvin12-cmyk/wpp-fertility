#!/usr/bin/env python3
"""Extract-only number check for addendum_e5. Does not recompute any estimate.
Paths are relative to this package (addendum_e5/ lives next to depth_e5_level_baseline/
and repro-bundle/).
"""
from __future__ import annotations

import hashlib
import json
import sys
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

HERE = Path(__file__).resolve().parent
PKG = HERE.parent
DEPTH = PKG / "depth_e5_level_baseline"
BUNDLE_MANIFEST = PKG / "repro-bundle" / "MANIFEST.sha256"
OFFICIAL = DEPTH / "outputs" / "official.json"
OFFICIAL_SHA_FILE = DEPTH / "outputs" / "official.sha256"
RESULTS = DEPTH / "RESULTS.md"
ADDENDUM = HERE / "ADDENDUM.md"

REVIEWER_SAFE = (
    "Post-hoc, on the same seen window: adding the TFR level known at forecast time "
    "leaves E1's |e| persistence unchanged (partial ρ 0.53 [0.41, 0.64]); "
    "level alone barely ranks future miss size (ρ 0.04)."
)
REGISTERED = (
    "Past miss size still predicted future miss size after accounting for both the "
    "UN's own uncertainty width and the TFR level known at forecast time "
    "(partial rho 0.53 [0.41, 0.64]; post-hoc addendum, seen window)."
)
EXPECTED_OFFICIAL_SHA = "a2f1d611e79f3ad28a3b7b6ccbc8b4d59485bbf8259a5ac9d05ce850def4a4a8"
EXPECTED_MANIFEST_SHA = "31951b4d857c44624f92aab8bba493e25cc8e798e03b73ae98f572bfa7647a7c"
EXPECTED_PREREG_SHA = "a77a82daa4c44ea8ab2476ca8ff9d3fc1b6df23720c40bef0bbaf09462b6581e"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rnd(x: float, nd: int) -> str:
    q = Decimal("1e-{0}".format(nd))
    return str(Decimal(str(x)).quantize(q, rounding=ROUND_HALF_UP))


def main() -> int:
    official = json.loads(OFFICIAL.read_text())
    addendum = ADDENDUM.read_text()
    results = RESULTS.read_text()
    rows = []
    mismatches = 0

    def check(label: str, got, want, ok: bool) -> None:
        nonlocal mismatches
        status = "MATCH" if ok else "MISMATCH"
        if not ok:
            mismatches += 1
        rows.append((label, got, want, status))

    got_sha = sha256(OFFICIAL)
    check("official.json sha256", got_sha, EXPECTED_OFFICIAL_SHA, got_sha == EXPECTED_OFFICIAL_SHA)
    sha_file = OFFICIAL_SHA_FILE.read_text().split()[0]
    check("official.sha256 file", sha_file, EXPECTED_OFFICIAL_SHA, sha_file == EXPECTED_OFFICIAL_SHA)
    man_sha = sha256(BUNDLE_MANIFEST)
    check("repro-bundle/MANIFEST.sha256 file sha", man_sha, EXPECTED_MANIFEST_SHA, man_sha == EXPECTED_MANIFEST_SHA)
    prereg_sha = sha256(DEPTH / "PREREG.md")
    check("PREREG.md sha256", prereg_sha, EXPECTED_PREREG_SHA, prereg_sha == EXPECTED_PREREG_SHA)

    prim = official["primary_partial"]
    delta = official["delta"]
    checks = [
        ("partial rho display 0.530", rnd(prim["rho"], 3), "0.530"),
        ("partial lo 0.406", rnd(prim["lo"], 3), "0.406"),
        ("partial hi 0.638", rnd(prim["hi"], 3), "0.638"),
        ("safe-line 0.53", rnd(prim["rho"], 2), "0.53"),
        ("safe-line lo 0.41", rnd(prim["lo"], 2), "0.41"),
        ("safe-line hi 0.64", rnd(prim["hi"], 2), "0.64"),
        ("rho_past 0.517", rnd(delta["rho_past"], 3), "0.517"),
        ("rho_level 0.039", rnd(delta["rho_level"], 3), "0.039"),
        ("gloss level 0.04", rnd(delta["rho_level"], 2), "0.04"),
        ("delta 0.478", rnd(delta["est"], 3), "0.478"),
        ("delta lo 0.312", rnd(delta["lo"], 3), "0.312"),
        ("delta hi 0.637", rnd(delta["hi"], 3), "0.637"),
        ("delta label", delta["label"], "PAST_BETTER"),
        ("n", official["n"], 200),
        ("excluded", official["excluded_missing"], 0),
        ("B", official["B"], 5000),
        ("seed", official["seed"], 20261119),
        ("call", official["call"], "GO"),
        ("registered wording", official["wording"], REGISTERED),
    ]
    for label, got, want in checks:
        check(label, got, want, got == want)
        # also confirm the display form appears in ADDENDUM when it is a headline number
    for phrase, present in [
        ("0.530", "0.530" in addendum),
        ("[0.406, 0.638]", "[0.406, 0.638]" in addendum),
        ("0.517", "0.517" in addendum),
        ("0.039", "0.039" in addendum),
        ("+0.478", "+0.478" in addendum),
        ("[+0.312, +0.637]", "[+0.312, +0.637]" in addendum),
        (REGISTERED, REGISTERED in addendum and REGISTERED in results),
        (REVIEWER_SAFE, REVIEWER_SAFE in addendum),
    ]:
        check("ADDENDUM/RESULTS contains " + phrase[:60], present, True, present is True)

    print("E5 extract-only number check")
    print("official.json sha256", got_sha)
    for label, got, want, status in rows:
        print(f"  {status:9}  {label}")
        if status != "MATCH":
            print(f"           got={got!r} want={want!r}")
    print(f"MATCH {sum(1 for r in rows if r[3]=='MATCH')}  MISMATCH {mismatches}  of {len(rows)}")
    return 0 if mismatches == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
