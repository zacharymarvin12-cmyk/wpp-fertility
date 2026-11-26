"""Test path setup. Lives next to tests/, not inside the hashed tree."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PRODUCT = ROOT.parent
for p in (ROOT / "src", PRODUCT / "depth_gate0" / "src", PRODUCT / "depth_e1" / "src"):
    sys.path.insert(0, str(p))
