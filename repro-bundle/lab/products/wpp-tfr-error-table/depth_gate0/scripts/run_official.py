#!/usr/bin/env python3
"""Official depth gate-zero runner. Refuses unless the manifest verifies."""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from depth_g0.constants import BOOTSTRAP_B, BOOTSTRAP_SEED  # noqa: E402
from depth_g0.manifest import official_unlocked, verify_manifest  # noqa: E402
from depth_g0.wpp_io import BlindnessError  # noqa: E402


def _json_default(o):
    if hasattr(o, "isoformat"):
        return o.isoformat()
    if isinstance(o, float):
        return o
    raise TypeError(type(o))


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--official", action="store_true")
    p.add_argument("--B", type=int, default=BOOTSTRAP_B)
    p.add_argument("--seed", type=int, default=BOOTSTRAP_SEED)
    p.add_argument("--out", type=Path, default=ROOT / "outputs" / "official.json")
    p.add_argument("--pairs-out", type=Path, default=ROOT / "outputs" / "official_pairs.csv")
    args = p.parse_args(argv)

    if not args.official:
        print("refusing: pass --official after the manifest is written and verified", file=sys.stderr)
        return 2

    ok, issues, digest = verify_manifest()
    if not ok or not official_unlocked():
        print("official path refused: manifest does not verify", file=sys.stderr)
        for i in issues:
            print(" ", i, file=sys.stderr)
        return 3

    # Import analyze only after the guard so a refused official path does not
    # compute future-window errors.
    from depth_g0.analyze import official_numbers

    t0 = time.perf_counter()
    try:
        numbers, pairs = official_numbers(B=args.B, seed=args.seed)
    except BlindnessError as exc:
        print(f"official path refused: {exc}", file=sys.stderr)
        return 3
    numbers["cpu_s"] = time.perf_counter() - t0
    numbers["manifest_hash"] = digest
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(numbers, indent=2, sort_keys=True, default=_json_default), encoding="utf-8")
    cols = [
        "country_code",
        "name",
        "e_past",
        "e_future",
        "tfr_level",
        "years_since",
        "revision",
        "e_s1",
        "e_s2",
        "last_data_date",
        "last_data_source",
    ]
    keep = [c for c in cols if c in pairs.columns]
    pairs[keep].to_csv(args.pairs_out, index=False)
    print(json.dumps(numbers, indent=2, sort_keys=True, default=_json_default))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
