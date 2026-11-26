#!/usr/bin/env python3
"""Build the past-only relative past-miss tier table. Never scores 2021–23 errors."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PRODUCT = ROOT.parent
sys.path.insert(0, str(ROOT / "src"))

from depth_e4.analyze import build_past_only_table  # noqa: E402


def main() -> int:
    table, meta = build_past_only_table()
    if meta.get("e1_window_errors_loaded"):
        print("refusing: builder loaded 2021-23 errors", file=sys.stderr)
        return 2
    out_dir = ROOT / "outputs"
    out_dir.mkdir(parents=True, exist_ok=True)
    csv_path = out_dir / "trust_table.csv"
    meta_path = out_dir / "trust_table_meta.json"
    table.to_csv(csv_path, index=False)
    meta_path.write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    packaged = PRODUCT / "src" / "tfr_lookup" / "data" / "trust_tiers.csv"
    packaged.parent.mkdir(parents=True, exist_ok=True)
    table.to_csv(packaged, index=False)
    print(f"wrote {csv_path} n={meta['n']}")
    print(f"wrote {meta_path}")
    print(f"wrote {packaged}")
    print(f"e1_window_errors_loaded={meta['e1_window_errors_loaded']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
