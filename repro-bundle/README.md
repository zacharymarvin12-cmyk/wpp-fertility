# wpp-tfr paper bundle — self-contained reproduction

**INTERNAL ONLY.** Do not publish, post, or open a public repo. Code licence: **TBD (pending user approval)** (see `NOTICE`).
Paper: *Predictability of UN World Population Prospects TFR Forecast Errors, against WPP 2024 Estimates* (19 Nov 2026).

## Canonical paper

The canonical paper is at the bundle root: `PAPER.md` (source), `PAPER.tex`, `PAPER.pdf` (10 pages, shipped pre-built),
`PAPER.txt`, `header-includes.tex`, with `NUMBER_CHECK.md` (272 rows, 272 MATCH, 19 Nov) and `CRITIC_PAPER_NOTES.md`.
`lab/products/wpp-tfr-error-table/paper/` is the **frozen pre-edit snapshot** (byte-identical at build time; see
`LAB_PAPER_SNAPSHOT.md`). Edit only the root copy, then re-run `run_all.sh` and `tools/make_manifest.sh`.
Citation check: `REFERENCES_CHECK.md` (URLs in PAPER.md re-opened 23 November 2026).

## Cold start (offline after the venv; ~2–3 min run, one core)

```bash
cp -a <this bundle> /tmp/wpp_tfr && cd /tmp/wpp_tfr          # any location works; nothing outside the bundle is read
python3 -m venv .venv && .venv/bin/pip install --require-hashes -r requirements.lock   # CPython 3.13 (3.13.5 used)
./run_all.sh --out-dir ./out_rerun                             # add --no-pdf to skip the optional PDF rebuild
cat out_rerun/SUMMARY.json                                     # "reproduced": true  <=> exit code 0
```

Flags: `--out-dir DIR` (default `./out_rerun`), `--force` (reuse a non-empty DIR), `--no-test`, `--no-pdf`, `--oc` (also re-run
gate zero's outcome-blind operating characteristic, ~13 min), `--python PY`. The out-dir is checked **before** it is created:
the bundle root, `lab/`, `repro/` and `tools/` are refused, and so is a non-empty dir without `--force` (exit 2, nothing created).

## What is frozen, what is recomputed, what is checked

| Result in the paper | Code that recomputes it | Compared with |
|---|---|---|
| Gate zero (GO; partial ρ 0.7033) | frozen `depth_gate0/scripts/run_official.py --official` | `depth_gate0/outputs/official.json` (leaf), `official_pairs.csv` (bytes) |
| E1 (GO; partial 0.531 [0.408, 0.638]) + seen-pair SE | frozen `depth_e1/scripts/run_official.py`, `run_se_boot.py` | `depth_e1/outputs/official.json`, `se_boot.json` |
| E2 (4/4 pairs GO) + SE | frozen `depth_e2_vintages/scripts/…` | `depth_e2_vintages/outputs/official.json`, `se_boot.json` |
| E3 (areas; permutation p 0.002) + SE | frozen `depth_e3_regions/scripts/…` | `official.json`; `se_boot.json` is a v1-schema file, compared after the v2 renames (`tools/compare_e3_seboot_v1.py`) |
| E4 trust table (in-sample product table) | frozen `depth_e4_trust_table/scripts/build_trust_table.py` | `trust_table.csv`, `trust_table_meta.json`, packaged `src/tfr_lookup/data/trust_tiers.csv` |
| Parent held-out pair (ρ 0.7398 [0.6496, 0.8122]), terciles, own-vintage 0.2152, post-hoc 0.60, screen persistence | **new** `repro/parent_recompute.py` (no lab script was ever saved) | `outputs/heldout.json`, `posthoc.json`, `persistence.json`, 3 pair CSVs, `lookup.csv` values |
| E1 post-hoc width vs \|e_F2\| (ρ 0.008327, n 200) | **new** `repro/parent_recompute.py` (frozen depth_e1 code) | `depth_e1/outputs/posthoc_width_vs_abs_e_F2.json` — n, ρ, CI, SE bit-identical (WPP 2019 row order), see below |
| Every number in the paper | **new** `repro/paper_check.py` | root `PAPER.md` tokens via `NUMBER_CHECK.md`, re-derived from the regenerated outputs |
| PDF | `tools/build_pdf.sh` (tectonic on root `PAPER.tex`; pandoc optional) | shipped `PAPER.pdf` (bytes, then text) |

Frozen = everything under `lab/` (code, PREREGs, stage `MANIFEST.sha256` gates, outputs, data). It is never edited: each stage
verifies its own hash manifest before running, and `run_all.sh` checks the bundle `MANIFEST.sha256` before and after the run.
Path relocation (`/workspace/lab` → `<bundle>/lab`) and output redirection happen in memory only (`tools/pathshim`,
`repro/run_frozen.py`, each patch anchor asserted to match exactly once).

Expected result (2026-11-23 10:06–10:09 PM ET cold start, see `REPRO.md`): 7/7 frozen-stage JSONs identical on every
non-machine leaf (only `cpu_s` differs) and 3/3 CSVs byte-identical; E3 `se_boot.json` 97/97 shared numeric leaves identical;
parent recompute 64 checks: 58 identical, 5 ULP, 1 rounded-match, 0 UNVERIFIED, 0 DIFFERENT (E1 post-hoc n/ρ/lo/hi/SE
|diff| 0.000e+00); paper check 272 rows: 166 MATCH, 0 UNVERIFIED, 106 LOGGED, 0 MISMATCH; 136/136 tests pass; PDF
byte-identical (sha256 ddddb2f0…98ea) with tectonic 0.17.0; run_all 174 s.

**Known limits (honest):**
- The E1 post-hoc CI and SE (−0.132271, 0.155554; SE 0.073353; cited in §3.3 and caveat 6) were computed by a bootstrap whose
  driver was never saved. Analyst's forensics (`independent_check/e1_posthoc_forensics.py`, `independent_check/RESULTS.md`)
  found the cause: the frozen `depth_e1` bootstrap resamples row indices, and the post-hoc fed it the F2 errors merged with the
  WPP 2019 80% widths (WPP 2019 country order), not `build_covariate_panel()` (WPP 2017 order; same 200 rows and values, but
  171/200 positions differ, which gives [−0.1383, 0.1542], SE 0.0748). `repro/parent_recompute.py` now uses the WPP 2019 merge
  and reproduces n, ρ, lo, hi and SE **bit-for-bit (|diff| 0.000e+00)**. All 5 paper rows that were UNVERIFIED now MATCH; there are
  0 UNVERIFIED and 0 MISMATCH rows. No paper number changed.
- Parent-table means and pair CSVs match to ≤ 9e-16 (float summation order; reported as ULP), never beyond.
- `depth_e4_trust_table/outputs/se_boot.json` (not cited in the paper) and gate zero `oc.json` (cited only as a planning
  check; re-run with `--oc`) have no default-run stage.
- 106 of 272 number-check rows cite text sources (briefs, RESULTS/REVIEW markdown, dates, structure); they are carried from
  `NUMBER_CHECK.md` as LOGGED, and their tokens are still required to appear in `PAPER.md`.

## Layout

`lab/products/wpp-tfr-error-table/` frozen project snapshot · `lab/i10_fertility_rebound/data/` upstream WPP data (real copies,
`DATA_FROM_I10.sha256`) · `repro/` bundle runners · `tools/` shim, comparers, PDF, manifest · `requirements.lock` hash-pinned
(numpy 2.5.5, pandas 2.3.3, pytest 8.3.4 — the versions that produced the shipped outputs) · `MANIFEST.sha256` every shipped file, including Analyst's `COLDSTART_ANALYST.md` and `independent_check/` (documentation and
forensic scripts; not run by `run_all.sh`; `e1_posthoc_forensics.py` defaults to Analyst's scratch copy: re-run with `ANALYST_BUNDLE_DIR=<bundle>` on a copy, since it
rewrites `independent_check/e1_posthoc_wpp2019.json`) and the
frozen stage `lab/**/MANIFEST.sha256` gates.
