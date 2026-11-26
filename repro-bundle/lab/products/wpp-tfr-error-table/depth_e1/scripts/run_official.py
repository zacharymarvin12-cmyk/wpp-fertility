#!/usr/bin/env python3
"""Official E1 runner and synthetic dry run.

--official requires a verified manifest and then computes real F2 errors.
Do not invoke --official until an official run is authorized.

--synthetic never loads real F2 errors and does not require a manifest.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from depth_e1.constants import BOOTSTRAP_B, BOOTSTRAP_SEED  # noqa: E402
from depth_e1.manifest import official_unlocked, verify_manifest  # noqa: E402
from depth_e1.wpp_io import BlindnessError  # noqa: E402


def _json_default(o):
    if hasattr(o, "isoformat"):
        return o.isoformat()
    raise TypeError(type(o))


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--official", action="store_true")
    p.add_argument("--synthetic", action="store_true", help="Dry run with synthetic F2; no real F2")
    p.add_argument("--rho", type=float, default=0.6, help="Target residual correlation for --synthetic")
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
        from depth_e1.analyze import synthetic_numbers

        t0 = time.perf_counter()
        numbers, _panel = synthetic_numbers(rho=args.rho, B=args.B, seed=args.seed)
        numbers["cpu_s"] = time.perf_counter() - t0
        text = json.dumps(numbers, indent=2, sort_keys=True, default=_json_default)
        if args.out:
            args.out.parent.mkdir(parents=True, exist_ok=True)
            args.out.write_text(text, encoding="utf-8")
        print(text)
        return 0

    ok, issues, digest = verify_manifest()
    if not ok or not official_unlocked():
        print("official path refused: manifest does not verify", file=sys.stderr)
        for i in issues:
            print(" ", i, file=sys.stderr)
        return 3

    from depth_e1.analyze import official_numbers

    t0 = time.perf_counter()
    try:
        numbers, panel = official_numbers(B=args.B, seed=args.seed)
    except BlindnessError as exc:
        print(f"official path refused: {exc}", file=sys.stderr)
        return 3
    numbers["cpu_s"] = time.perf_counter() - t0
    numbers["manifest_hash"] = digest
    text = json.dumps(numbers, indent=2, sort_keys=True, default=_json_default)
    out = args.out or (ROOT / "outputs" / "official.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
