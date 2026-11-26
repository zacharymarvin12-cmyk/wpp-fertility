#!/usr/bin/env python3
"""Seen-pair SE_boot for E2 (A→B windows only). Never computes 2021-2023 errors."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from depth_e2.analyze import seen_ab_se_boot  # noqa: E402
from depth_e2.constants import BOOTSTRAP_B, BOOTSTRAP_SEED  # noqa: E402


def main() -> int:
    # Do not import or call E1-window loaders. seen_ab_se_boot uses 2011-15 and 2016-20 only.
    rows = seen_ab_se_boot(B=BOOTSTRAP_B, seed=BOOTSTRAP_SEED)
    conservative = max(r["se"] for r in rows)
    out = {
        "seen_AB": rows,
        "conservative_SE_boot": conservative,
        "MDE_2_8_x_conservative_SE": 2.8 * conservative,
        "line": 0.1,
        "realized_source": "WPP 2024 estimates",
        "B": BOOTSTRAP_B,
        "seed": BOOTSTRAP_SEED,
        "heldout_touched": False,
    }
    path = ROOT / "outputs" / "se_boot.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=2))
    print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
