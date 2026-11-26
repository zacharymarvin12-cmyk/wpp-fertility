#!/usr/bin/env python3
"""Outcome-blind OC. Synthetic panels only; never computes F2 errors."""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from depth_g0.oc import operating_characteristic  # noqa: E402
from depth_g0.wpp_io import BlindnessError, future_window_frame, load_feeder  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--n", type=int, default=200)
    p.add_argument("--B", type=int, default=1000)
    p.add_argument("--n-reps", type=int, default=200)
    p.add_argument("--seed", type=int, default=20261119)
    p.add_argument("--out", type=Path, default=ROOT / "outputs" / "oc.json")
    args = p.parse_args(argv)

    # Guard: this script must not compute future-window errors.
    try:
        future_window_frame(load_feeder(), require_unlock=True)
        print("ERROR: OC path computed future-window errors", file=sys.stderr)
        return 2
    except BlindnessError:
        pass

    t0 = time.perf_counter()
    result = operating_characteristic(n=args.n, B=args.B, seed=args.seed, n_reps=args.n_reps)
    result["cpu_s"] = time.perf_counter() - t0
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
