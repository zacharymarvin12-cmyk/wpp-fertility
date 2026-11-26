# REPRO — how this bundle was built and verified (wpp-tfr paper)

Internal only. Code licence TBD (pending user approval). Built 2026-11-23 by Engineer (Lead Innovator task "depth on survivors").

## Environment
- CPython 3.13.5 (`/usr/bin/python3`, Debian 13). The shipped outputs (19 Nov) were produced with the system numpy 2.5.5 /
  pandas 2.3.3 / pytest 8.3.4; `requirements.lock` pins exactly those (hashes from `uv pip compile requirements.in
  --python-version 3.13 --generate-hashes`, uv 0.13.8). No other third-party import (stdlib otherwise).
- Optional: tectonic 0.17.0 for the PDF (`tools/build_pdf.sh`); pandoc 3.14 only for an informational md→tex diff.
- One thread (OMP/OPENBLAS/MKL/NUMEXPR_NUM_THREADS=1), nice 19. No network at run time.

## Commands
```bash
python3 -m venv .venv && .venv/bin/pip install --require-hashes -r requirements.lock
./run_all.sh --out-dir ./out_rerun            # [--force] [--no-test] [--no-pdf] [--oc] [--python PY]
sha256sum -c MANIFEST.sha256                   # every shipped file (run_all.sh also checks it before and after)
tools/make_manifest.sh                         # ONLY after an intended edit of a shipped file
```
Outputs in the out-dir: per-stage JSON/CSV under `depth_*/` and `parent/`, `<stage>.log`, `COMPARE.txt`,
`parent/recompute.json`, `PAPER_CHECK.md` + `paper_check.json`, `tests.txt`, `pdf/`, `timings.tsv`, `SUMMARY.json`.

## How the frozen code is run without editing it
- `lab/` is a byte-identical copy (cmp-checked file by file) of `/workspace/lab/products/wpp-tfr-error-table/` (minus
  `paper/bundle`, caches) and of the upstream data in `/workspace/lab/i10_fertility_rebound/data/` that the code reads
  (feeder csv.gz, `wpp_old/`, `wpp2022/`, `raw/WPP2024_Demographic_Indicators_Medium.csv.gz`, `build_vintages.py`, the
  upstream `DATA.sha256`/`MANIFEST.sha256`). Real copies, no symlinks; sha256 in `DATA_FROM_I10.sha256` and `MANIFEST.sha256`.
  Not shipped: the WPP source tarballs, PDFs and literature under `i10_fertility_rebound/data/raw/` (not read by any stage).
- `tools/pathshim/sitecustomize.py` rewrites `/workspace/lab` → `<bundle>/lab` in imported source **in memory**;
  `repro/run_frozen.py` executes each stage script with output-path patches applied in memory (each anchor must match exactly
  once or it aborts). Each stage's own `MANIFEST.sha256` gate still verifies the bytes on disk, so a changed file is refused.
- With `$BUNDLE_TRACE` set, an audit hook logs every attempted open under `/workspace/lab` outside the bundle.

## New code (not in the lab; written for this bundle)
- `repro/parent_recompute.py`: the parent table outputs and the E1 post-hoc file have no saved script. It re-derives them from
  the bundled feeder (pure-Python Spearman as in `tests/test_table.py`; country bootstrap with `random.Random(seed).randrange`,
  percentile by sorted index `int(0.025B)`, `int(0.975B)`, the rule recorded in `outputs/posthoc.json`). Found 2026-11-23 by
  testing candidate rules against the frozen JSON; the held-out CI reproduces bit-for-bit only with this rule.
- `repro/paper_check.py`: re-derives the 272 `NUMBER_CHECK.md` rows from the regenerated outputs (see README).
- `tools/compare_outputs.py` (shared with the vfc bundle), `tools/compare_e3_seboot_v1.py`, `tools/build_pdf.sh`,
  `tools/make_manifest.sh`.

## Verification log
See "Cold start" below (filled from the run; logs in `/workspace/scratch_coldstart/eng/wpp_tfr/`).

## Cold start (2026-11-23, 7:37–7:40 PM ET)
Fresh copy `/tmp/wpp_tfr_cold1`, `/workspace/lab` hidden behind an empty tmpfs (`bwrap --tmpfs /workspace/lab`), core 7,
nice 19, fresh venv from `requirements.lock`, `BUNDLE_TRACE` audit hook on. Logs: `/workspace/scratch_coldstart/eng/wpp_tfr/`
(`cold.sh`, `cold.log`, `cold_out/`).
- Positive control: with the lab hidden, opening `/workspace/lab/products/wpp-tfr-error-table/outputs/heldout.json` failed
  (FileNotFoundError) and the hook logged it (1 trace line). The real run logged **0** opens outside the bundle.
- copy + venv + install 7.5 s; `run_all.sh` 161.5 s; exit 0; `SUMMARY.json` "reproduced": true.
- Frozen stages: gate0 17 s, E1 16 + 4 s, E2 33 + 13 s, E3 22 + 23 s, E4 2 s. 7/7 JSONs leaf-identical (only `cpu_s` differs),
  3/3 CSVs byte-identical, E3 `se_boot.json` 97/97 shared numeric leaves identical (v1 schema, see README).
- Parent recompute: 64 checks, 55 IDENTICAL, 5 ULP (≤ 9e-16), 1 ROUNDED-MATCH (lookup.csv, 3,176 values), 3 UNVERIFIED
  (E1 post-hoc lo/hi/se), 0 DIFFERENT. Held-out ρ 0.7398217729775414 and CI [0.649568777349897, 0.8121503924980591]
  bit-identical; post-hoc partial 0.6031 [0.4646, 0.7171] bit-identical.
- Paper check: 272 rows; 161 MATCH (157 from regenerated outputs + 4 frozen-file sha256); 5 UNVERIFIED; 106 LOGGED; 0 MISMATCH;
  every token found in the root `PAPER.md`.
- Tests: 136/136 passed (product 21, gate0 23, E1 21, E2 26, E3 23, E4 22).
- PDF: tectonic 0.17.0 rebuild of root `PAPER.tex` byte-identical to the shipped `PAPER.pdf` (sha256 ddddb2f0…98ea, 10 pages);
  pandoc 3.14 md→tex differs from `PAPER.tex` by 102 diff lines (the 19 Nov hand post-edits; informational). With neither tool
  on PATH, `tools/build_pdf.sh` printed the shipped path + sha and exited 0.
- `sha256sum -c MANIFEST.sha256` 315/315 OK after the run; 0 symlinks shipped (the 4 in the cold copy are the venv's own links).
- `--out-dir` guard: `lab/guard_x`, `repro/guard_x`, `tools/guard_x`, `.`, `lab`, non-empty `out_rerun` → exit 2, nothing created;
  a valid new nested dir and `--force` on a non-empty dir pass the guard (stopped at the venv check before any mkdir).
- Originals: 380 files under `products/wpp-tfr-error-table/` (bundle excluded) and `i10_fertility_rebound/` hashed before and
  after: 0 changes.
- After the cold start only README.md and REPRO.md were edited (this section); MANIFEST.sha256 regenerated for them.

## E1 post-hoc fix and cold start (2026-11-23, 10:06–10:09 PM ET)
The section above is kept as run. Since then: `repro/parent_recompute.py` builds the E1 post-hoc input from
`future_window_frame(load_feeder())` merged with `pi_width_frame(2019, '2020-2025', 80)` (WPP 2019 row order, as Analyst found;
`independent_check/RESULTS.md`), instead of `build_covariate_panel()` (WPP 2017 order). `repro/paper_check.py` is unchanged.
`tools/make_manifest.sh` now excludes only the root `MANIFEST.sha256`, so the 5 frozen stage gates `lab/**/MANIFEST.sha256` and
Analyst's `COLDSTART_ANALYST.md` + `independent_check/` (15 files) are hashed: 337 files. Logs: `/workspace/scratch_coldstart/eng/wpp_tfr_polish/`.
- Fresh copy `sha256sum -c` 337/337 before the run and 337/337 after; 0 symlinks shipped.
- Positive control logged 1 open; the real run logged **0** opens outside the bundle.
- copy + venv + install 7.6 s; `run_all.sh` 173.5 s; exit 0; `"reproduced": true`. Stages: gate0 18 s, E1 17 + 4 s,
  E2 35 + 14 s, E3 24 + 24 s, E4 3 s.
- 7/7 JSONs leaf-identical (only `cpu_s`), 3/3 CSVs byte-identical, E3 `se_boot.json` 97/97.
- Parent recompute: 64 checks, 58 IDENTICAL, 5 ULP, 1 ROUNDED-MATCH, **0 UNVERIFIED**, 0 DIFFERENT. E1 post-hoc n, ρ, lo, hi,
  SE all IDENTICAL: |diff| 0.000e+00 (lo −0.1322712527763284, hi 0.15555420932040342, SE 0.0733525972872473).
- Paper check: 272 rows; 166 MATCH (162 re-derived + 4 frozen-file sha256); **0 UNVERIFIED**; 106 LOGGED; 0 MISMATCH.
- Tests 136/136 (product 21, gate0 23, E1 21, E2 26, E3 23, E4 22). PDF rebuild byte-identical (ddddb2f0…98ea, 10 pages).
- `--out-dir` guard 6/6 refused (exit 2, nothing created); no-tool PDF step skipped cleanly (exit 0).
- Originals (`products/wpp-tfr-error-table/` without the bundle, plus `i10_fertility_rebound/`): all 380 earlier hashes
  unchanged; the only difference is one added file, `paper/REFERENCES_CHECK.md` (Writer, 8:16 PM ET; same sha as the bundle copy).
- After the run only README.md, REPRO.md and MANIFEST.md were edited, then MANIFEST.sha256 was regenerated.
