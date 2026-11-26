#!/usr/bin/env python3
"""Write the full-file sha256 manifest and print its file hash."""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from depth_g0.manifest import verify_manifest, write_manifest  # noqa: E402


def main() -> int:
    path = write_manifest()
    ok, issues, digest = verify_manifest()
    text = path.read_text(encoding="utf-8")
    print(text)
    print(f"manifest_path={path}")
    print(f"manifest_hash={digest}")
    print(f"verify_ok={ok}")
    if issues:
        print("issues:")
        for i in issues:
            print(" ", i)
        return 1
    # Confirm the printed hash is sha256 of the file bytes
    raw = hashlib.sha256(path.read_bytes()).hexdigest()
    assert raw == digest
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
