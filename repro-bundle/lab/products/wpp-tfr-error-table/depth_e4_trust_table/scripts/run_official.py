#!/usr/bin/env python3
"""E4 is not an official test. The only runner is build_trust_table.py (past-only)."""

from __future__ import annotations

import argparse
import sys


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--official", action="store_true")
    p.add_argument("--synthetic", action="store_true")
    p.add_argument("--rho", type=float, default=None)
    p.add_argument("--B", type=int, default=None)
    p.add_argument("--seed", type=int, default=None)
    p.add_argument("--out", default=None)
    args = p.parse_args(argv)
    if args.official:
        print(
            "refusing: E4 is not an official test; it is a product table. "
            "Use scripts/build_trust_table.py (past-only; does not score the 2021-23 window).",
            file=sys.stderr,
        )
        return 2
    if args.synthetic:
        print(
            "refusing: E4 has no official-test synthetic runner; "
            "unit tests cover assign_tiers and the past-only builder.",
            file=sys.stderr,
        )
        return 2
    print(
        "refusing: E4 is a product artifact. Use scripts/build_trust_table.py.",
        file=sys.stderr,
    )
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
