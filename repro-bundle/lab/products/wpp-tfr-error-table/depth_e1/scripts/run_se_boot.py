#!/usr/bin/env python3
"""Outcome-blind SE_boot on a seen pair. Does not compute F2 errors."""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from depth_e1.analyze import prerun_f1_vs_width, seen_pair_se_boot  # noqa: E402
from depth_e1.constants import BOOTSTRAP_B, BOOTSTRAP_SEED, FISHER_Z_SE_REF, SE_BOOT_OC_RATIO  # noqa: E402
from depth_e1.pi import width_80_vs_95_spearman  # noqa: E402


def main() -> int:
    # This script must never call future_window_frame, including as a
    # "refuse" probe: after the manifest verifies, that probe would compute
    # real F2 errors.

    t0 = time.perf_counter()
    seen = seen_pair_se_boot(B=BOOTSTRAP_B, seed=BOOTSTRAP_SEED)
    prerun = prerun_f1_vs_width()
    wcorr = width_80_vs_95_spearman(2019, "2020-2025")
    se = float(seen["SE_boot"])
    ratio = se / FISHER_Z_SE_REF
    out = {
        "seen_pair": seen,
        "prerun_f1_vs_width": prerun,
        "width80_vs_width95": wcorr,
        "SE_boot": se,
        "FISHER_Z_SE_REF": FISHER_Z_SE_REF,
        "SE_boot_over_fisher": ratio,
        "oc_rerun_required": bool(ratio > SE_BOOT_OC_RATIO),
        "cpu_s": time.perf_counter() - t0,
    }
    dest = ROOT / "outputs" / "se_boot.json"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(out, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps(out, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
