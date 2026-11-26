# E3 — area heterogeneity on a seen window (no verdict)

Hashed v2 analysis, Critic-cleared. This README is not part of the manifest.

This is a **secondary analysis of a seen window** (the same 2021–23 window as E1, seen in aggregate). Every error is **against WPP 2024 estimates**. It reports per-area partials with CIs and one area-label permutation heterogeneity test. There is no verdict word.

## Tests

From this directory:

```
PYTHONPATH=src:../depth_gate0/src:../depth_e1/src python3 -m pytest -q tests
```

A `conftest.py` in this directory (outside the hashed tree) also puts those paths on `sys.path`, so `python3 -m pytest -q tests` from here works without exporting PYTHONPATH.

## Official run

Only after Critic clearance, exactly once, outside `cpu.lock`:

```
cd /workspace/lab/products/wpp-tfr-error-table/depth_e3_regions/scripts && OMP_NUM_THREADS=1 nice -n 19 python3 run_official.py --official
```

The official runner adds `src` itself. Do not edit hashed files (PREREG.md, src, scripts, tests, MANIFEST.sha256).
