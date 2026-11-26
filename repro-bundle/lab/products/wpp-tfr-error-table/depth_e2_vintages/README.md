# E2 — vintage robustness panel for E1 (secondary analysis of a seen window)

Hashed v2 official test, Critic-cleared. This README is not part of the manifest.

This is a **secondary analysis of a seen window** (the same 2021–23 window as E1, seen in aggregate). Every error is **against WPP 2024 estimates**. It is a downgrade-only robustness panel for E1, not a test of a new unseen window.

## Tests

From this directory:

```
PYTHONPATH=src:../depth_gate0/src:../depth_e1/src python3 -m pytest -q tests
```

A `conftest.py` in this directory (outside the hashed tree) also puts those paths on `sys.path`, so `python3 -m pytest -q tests` from here works without exporting PYTHONPATH.

## Official run

Only after Critic clearance, exactly once, outside `cpu.lock`:

```
cd /workspace/lab/products/wpp-tfr-error-table/depth_e2_vintages/scripts && OMP_NUM_THREADS=1 nice -n 19 python3 run_official.py --official
```

The official runner adds `src` itself. Do not edit hashed files (PREREG.md, src, scripts, tests, MANIFEST.sha256).
