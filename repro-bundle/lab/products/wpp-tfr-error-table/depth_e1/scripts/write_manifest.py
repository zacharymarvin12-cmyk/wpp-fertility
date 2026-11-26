#!/usr/bin/env python3
"""Write the v2 full-file sha256 manifest and print its file hash."""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from depth_e1.manifest import verify_manifest, write_manifest  # noqa: E402


def main() -> int:
    path = write_manifest()
    ok, issues, digest = verify_manifest()
    print(path.read_text(encoding="utf-8"))
    print(f"manifest_path={path}")
    print(f"manifest_hash={digest}")
    print(f"manifest_version=v2")
    print(f"verify_ok={ok}")
    if issues:
        print("issues:")
        for i in issues:
            print(" ", i)
        return 1
    assert hashlib.sha256(path.read_bytes()).hexdigest() == digest
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
