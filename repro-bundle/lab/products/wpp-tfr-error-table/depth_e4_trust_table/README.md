# E4 — relative past-miss tier table (product artifact, not a test)

This README is not a hashed official-test document. The v1 official-test manifest has been renamed to `MANIFEST_v1_SUPERSEDED.sha256` so it is not mistaken for a live lock.

This is a **secondary analysis of a seen window**, labelled **in-sample**. Every error in the table is **against WPP 2024 estimates**. The builder does not score the 2021–23 window. See `PRODUCT.md` and the unhashed validation plan `VALIDATION_FUTURE_WPP.md`.

## Tests

From this directory:

```
PYTHONPATH=src:../depth_gate0/src:../depth_e1/src python3 -m pytest -q tests
```

A `conftest.py` in this directory also puts those paths on `sys.path`, so `python3 -m pytest -q tests` from here works without exporting PYTHONPATH.

## Build the table (past-only)

```
cd /workspace/lab/products/wpp-tfr-error-table/depth_e4_trust_table && OMP_NUM_THREADS=1 nice -n 19 python3 scripts/build_trust_table.py
```

`scripts/run_official.py --official` refuses: E4 is not an official test.
