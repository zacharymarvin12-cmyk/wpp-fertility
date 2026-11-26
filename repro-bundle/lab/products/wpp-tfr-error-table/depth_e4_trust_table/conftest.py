"""Test path setup (E4 is not a live hashed official test)."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PRODUCT = ROOT.parent
for p in (ROOT / "src", PRODUCT / "depth_gate0" / "src", PRODUCT / "depth_e1" / "src"):
    sys.path.insert(0, str(p))
