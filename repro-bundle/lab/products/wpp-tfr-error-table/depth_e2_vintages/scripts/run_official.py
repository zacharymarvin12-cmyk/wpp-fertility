#!/usr/bin/env python3
"""Official runner and synthetic dry run.

--official requires a verified manifest, then sets the official-run token,
then computes E1-window errors (2021–23, seen in aggregate) against WPP 2024 estimates. Do not invoke
--official until Critic has cleared this plan and an official run is authorized.

--synthetic never loads the real feeder and does not require a manifest.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from depth_e2.constants import BOOTSTRAP_B, BOOTSTRAP_SEED  # noqa: E402
from depth_e2.manifest import (  # noqa: E402
    begin_official_run,
    end_official_run,
    official_unlocked,
    verify_manifest,
)
from depth_e2.wpp_io import BlindnessError  # noqa: E402


def _json_default(o):
    if hasattr(o, "isoformat"):
        return o.isoformat()
    raise TypeError(type(o))


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--official", action="store_true")
    p.add_argument("--synthetic", action="store_true")
    p.add_argument("--rho", type=float, default=0.6)
    p.add_argument("--B", type=int, default=BOOTSTRAP_B)
    p.add_argument("--seed", type=int, default=BOOTSTRAP_SEED)
    p.add_argument("--out", type=Path, default=None)
    args = p.parse_args(argv)

    if args.synthetic and args.official:
        print("refusing: --synthetic and --official are mutually exclusive", file=sys.stderr)
        return 2
    if not args.official and not args.synthetic:
        print(
            "refusing: pass --official after the manifest is verified "
            "(authorized official run only), or --synthetic for a dry run",
            file=sys.stderr,
        )
        return 2

    if args.synthetic:
        from depth_e2.analyze import synthetic_numbers

        t0 = time.perf_counter()
        numbers = synthetic_numbers(rho=args.rho, B=args.B, seed=args.seed)
        numbers["cpu_s"] = time.perf_counter() - t0
        text = json.dumps(numbers, indent=2, sort_keys=True, default=_json_default)
        if args.out:
            args.out.parent.mkdir(parents=True, exist_ok=True)
            args.out.write_text(text, encoding="utf-8")
        print(text)
        return 0

    ok, issues, digest = verify_manifest()
    if not ok:
        print("official path refused: manifest does not verify", file=sys.stderr)
        for i in issues:
            print(" ", i, file=sys.stderr)
        return 3

    from depth_e2.analyze import official_numbers

    begin_official_run()
    try:
        if not official_unlocked():
            print("official path refused: official-run token was not accepted", file=sys.stderr)
            return 3
        t0 = time.perf_counter()
        try:
            numbers = official_numbers(B=args.B, seed=args.seed)
        except BlindnessError as exc:
            print(f"official path refused: {exc}", file=sys.stderr)
            return 3
        numbers["cpu_s"] = time.perf_counter() - t0
        numbers["manifest_hash"] = digest
    finally:
        end_official_run()

    # For E4, also write the table CSV if rows were emitted.
    rows = numbers.get("table_rows")
    if rows:
        import pandas as pd

        csv_path = ROOT / "outputs" / "trust_table.csv"
        csv_path.parent.mkdir(parents=True, exist_ok=True)
        pd.DataFrame(rows).to_csv(csv_path, index=False)
        numbers["trust_table_csv"] = str(csv_path)

    text = json.dumps(numbers, indent=2, sort_keys=True, default=_json_default)
    out = args.out or (ROOT / "outputs" / "official.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
