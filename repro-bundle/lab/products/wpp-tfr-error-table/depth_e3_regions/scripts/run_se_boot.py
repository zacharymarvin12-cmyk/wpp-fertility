#!/usr/bin/env python3
"""Seen-pair SE_boot for E3 (S1/S2 by UN area). Never computes 2021-2023 errors."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from depth_e3.analyze import seen_se_boot  # noqa: E402
from depth_e3.constants import BOOTSTRAP_B, BOOTSTRAP_SEED, CALL_AREAS  # noqa: E402


def main() -> int:
    raw = seen_se_boot(B=BOOTSTRAP_B, seed=BOOTSTRAP_SEED)
    # Drop any accidental future flag; this path does not load C-window errors.
    raw["future_errors_loaded"] = False
    raw["heldout_touched"] = False
    raw["realized_source"] = "WPP 2024 estimates"
    # planning SEs for call areas
    plan = {}
    for a in CALL_AREAS:
        rec = raw["areas"][a]
        plan[a] = {
            "n": rec["n"],
            "rho": rec["rho"],
            "lo": rec["lo"],
            "hi": rec["hi"],
            "se": rec["se"],
            "MDE_2_8_x_SE": 2.8 * rec["se"] if rec["se"] == rec["se"] else None,
            "seen_pair_only": True,
        }
    raw["planning"] = plan
    path = ROOT / "outputs" / "se_boot.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(raw, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(raw, indent=2))
    print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
