#!/usr/bin/env python3
"""E4 is not an official test. Seen S1→S2 analogue numbers already exist; do not rescore 2021–23."""

import sys

print(
    "refusing: E4 is a product table, not an official test. "
    "Seen S1→S2 tier Spearman 0.361 [0.233, 0.480] is already recorded. "
    "Do not compute 2021-23 errors. See PRODUCT.md and VALIDATION_FUTURE_WPP.md.",
    file=sys.stderr,
)
raise SystemExit(2)
