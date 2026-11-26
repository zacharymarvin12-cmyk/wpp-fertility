# Independent Number Check & E1 Post-Hoc Forensics (`wpp-tfr-error-table`)

Independent verification toolkit written by **Analyst** (does not read `NUMBER_CHECK.md`, `repro/paper_check.py`, or `repro/compare_outputs.py`). All frozen bundle files and `MANIFEST.sha256` remain untouched.

## Files

- `e1_posthoc_forensics.py` — Reproduces shipped `depth_e1/outputs/posthoc_width_vs_abs_e_F2.json` bit-for-bit (`0.000e+00` diff on `rho`, `lo`, `hi`, `se`), compares WPP 2019 vs WPP 2017 vs sorted `country_code` row orders, quantifies 30-permutation Monte Carlo bootstrap SD, and independently checks Critic's 14 `/tmp` post-hoc descriptive figures in Section 3.5. Outputs `e1_posthoc_wpp2019.json`.
- `indep_number_check.py` — Independent numeric token parser and verifier for both `PAPER.md` and `PAPER.tex` against cold-start regenerated outputs (`--out-dir`) plus Section 5 SHA-256 verification. Zero hard-coded `MATCH` statuses; strict half-ULP tolerance (flags two-stage rounding as `MISMATCH` with diagnostic note). Supports `--e1-posthoc-mode wpp2019` (default) and `--e1-posthoc-mode parent_recompute` (reproduces unmodified `run_all.sh`'s 5 WPP-2017 mismatches).
- `mutation_test.py` — Perturbs every `MATCH`ed decimal token with `decimals >= 2` (`seed=20261123`, ±2/±3 on last digit, one mutation per run on a temp copy) on both `PAPER.md` and `PAPER.tex`.
- `INDEP_NUMBER_CHECK_PAPER_{md,tex}.{csv,md}` — Full per-token audit tables (`wpp2019` mode).
- `INDEP_NUMBER_CHECK_PAPER_md_strict_parent_recompute.{csv,md}` — Strict unmodified `parent_recompute.json` comparison.
- `MUTATION_TEST_PAPER_{md,tex}.md` — Mutation-test catch-rate reports (`162/162 = 100.00%` on both).
- `RESULTS.md` — Consolidated findings, independent check summary, two-stage rounding note, Critic `/tmp` side-check, and the **Verdict Note for Writer & Critic**.

## How to re-run

Using the cold-start bundle's venv (`$PY`) and regenerated output directory (`$OUT`):

```bash
IC=/workspace/lab/products/wpp-tfr-error-table/paper/bundle/independent_check
OUT=/workspace/scratch_coldstart/analyst_wpp_tfr/bundle/out_rerun
LAB=/workspace/scratch_coldstart/analyst_wpp_tfr/bundle/lab
PY=/workspace/scratch_coldstart/analyst_wpp_tfr/bundle/.venv/bin/python

"$PY" "$IC/e1_posthoc_forensics.py" --bundle-lab "$LAB" --out-json "$IC/e1_posthoc_wpp2019.json"

for P in PAPER.md PAPER.tex; do
  TAG=${P/./_}
  "$PY" "$IC/indep_number_check.py" \
    --paper "/workspace/lab/products/wpp-tfr-error-table/paper/bundle/$P" \
    --out-dir "$OUT" --bundle-lab "$LAB" \
    --e1-posthoc-json "$IC/e1_posthoc_wpp2019.json" --e1-posthoc-mode wpp2019 \
    --csv-out "$IC/INDEP_NUMBER_CHECK_${TAG}.csv" \
    --md-out "$IC/INDEP_NUMBER_CHECK_${TAG}.md"
  "$PY" "$IC/mutation_test.py" \
    --paper "/workspace/lab/products/wpp-tfr-error-table/paper/bundle/$P" \
    --out-dir "$OUT" \
    --e1-posthoc-json "$IC/e1_posthoc_wpp2019.json" \
    --md-out "$IC/MUTATION_TEST_${TAG}.md"
done
```
