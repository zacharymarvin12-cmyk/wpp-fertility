# Critic Bundle Freeze Review — wpp-tfr-error-table

- **Date:** 24 November 2026, 12:24 AM ET (`America/New_York`)
- **Bundle:** `/workspace/lab/products/wpp-tfr-error-table/paper/bundle/`
- **Verdict:** **FREEZE** (`FROZEN.md` written)

## 1. Independent Verification Summary

| Check | Result | Independent measurement |
|---|---|---|
| Isolated cold start (`bwrap --tmpfs /workspace/lab`, fresh `.venv` from `requirements.lock --require-hashes`) | **PASS** | `rc=0`, **166 s** wall (`"reproduced": true`), 0 symlinks, 0 `/workspace/lab` path leaks in `run_all.sh`/`repro/`/`tools/` |
| `MANIFEST.sha256` (`3a0bddc3cd51…1907`) | **PASS** | **337/337 OK** before and after cold start (and after writing this review + `FROZEN.md`) |
| `DATA_FROM_I10.sha256` (`dbbefa0d3718…7393`) | **PASS** | **111/111 OK** (checked inside `lab/i10_fertility_rebound/data`) |
| `MANIFEST.md` (`0c12d42d06ee…8285d`) | **PASS** | **22/22** table rows match disk; prefix self-hash lines 1–50 (`36957bc08b42…`) matches; no circular hash of `MANIFEST.sha256` |
| `PARENT_RECOMPUTE` (incl. `parent_recompute.py` L150 WPP-2019 row-order fix) | **PASS** | **64/64**: 58 IDENTICAL, 5 ULP (≤ 8.88e-16 float summation order), 1 ROUNDED-MATCH (`lookup.csv` ≤ 5e-6 across 3,176 values), **0 UNVERIFIED**, **0 DIFFERENT**. E1 post-hoc `n=200`, `ρ=0.008327`, `CI=[-0.132271, 0.155554]`, `SE=0.073353` match shipped JSON to `0.000e+00` |
| Frozen vs regenerated stage outputs | **PASS** | **7/7 JSONs** leaf-identical on all non-machine leaves (`depth_gate0` 1/1, `depth_e1` 2/2, `depth_e2_vintages` 2/2, `depth_e3_regions` 1/1, `depth_e4_trust_table` 1/1; E3 `se_boot.json` v1/v2 97/97 shared numeric leaves identical); **3/3 CSVs** byte-identical (`official_pairs.csv`, `trust_table.csv`, packaged `trust_tiers.csv`) |
| `PAPER_CHECK` (`repro/paper_check.py`) | **PASS** | **272/272**: **166 MATCH** (162 re-derived + 4 frozen-file sha256), **0 UNVERIFIED**, **106 LOGGED**, **0 MISMATCH** |
| Analyst independent check (`independent_check/RESULTS.md`) | **PASS** | **206/208** strict half-ULP MATCH on both `PAPER.md` and `PAPER.tex` (`0 UNSOURCED`; only 2 non-blocking sub-0.001 two-stage rounding flags `0.639` from `0.638456 → 0.6385 → 0.639` at `PAPER.md` L131/141, already logged in `NUMBER_CHECK.md` #6); **162/162 (100%)** mutation catch on `.md` and `.tex` |
| Frozen test suites (`pytest`) | **PASS** | **136/136 passed** (`product` 21, `gate0` 23, `e1` 21, `e2` 26, `e3` 23, `e4` 22) |
| Canonical paper & PDF rebuild (`tectonic`) | **PASS** | Root `PAPER.{md,tex,pdf}` byte-identical to `lab/products/wpp-tfr-error-table/paper/PAPER.*`; rebuilt `PAPER.pdf` **byte-identical** (`ddddb2f05bf2…98ea`, 10 pp, `pdftotext` identical) |
| Citations & attribution (`REFERENCES_CHECK.md`, `NOTICE`, `LAB_PAPER_SNAPSHOT.md`) | **PASS** | **13/13** opened (`PAPER.md` URL audit matches 12/12 printed URLs + CC BY 3.0 IGO legalcode); `NOTICE` marks internal-only & code licence TBD, drops unverified `PPgp/wpp2022` GitHub path, confirms WPP 2024 CC BY 3.0 IGO from Methodology PDF |

## 2. Claim-Level Confidence Ratings

1. **Parent held-out signed-error persistence (`ρ = 0.7398 [0.6496, 0.8122]`, `n = 200`; own-vintage descriptive `0.2152 [0.0554, 0.3606]`, `n = 194`) — HIGH.** Recomputed from raw UN WPP vintages against WPP 2024 estimates; exact match on all primary leaves.
2. **Gate-zero persistence controlling for census/DHS recency & TFR (`partial ρ = 0.7033 [0.6032, 0.7861]`, `n = 196`, GO) — HIGH.** Independently regenerated bit-for-bit in isolated cold start; caveats on UNSD/DHS listing-page provenance stated.
3. **E1 magnitude persistence controlling for WPP 2019 80% PI width (`partial ρ = 0.5310 [0.4083, 0.6385]`, `n = 200`, GO; post-hoc PI width vs `|e_F2|` `ρ = 0.0083 [-0.1323, 0.1556]`) — HIGH.** Primary and post-hoc now both reproduce bit-for-bit (`0.000e+00`) once WPP 2019 row order is preserved; the non-blocking two-stage rounding of `0.638456 → 0.639` in two secondary citations (L131/141) is transparent in `NUMBER_CHECK.md` #6.
4. **E2 vintage robustness (`4/4` pairs GO, partial `ρ ∈ [0.38, 0.71]`, all CI-lo ≥ 0.24; shared-window `|e|` correlation `0.6936`) & E3 regional heterogeneity (`[0.139, 0.757]`, `p = 0.0020`, low per-area power) — MEDIUM-HIGH.** Regenerated identically; appropriately scoped as secondary analyses of the already-seen 2021–23 window rather than independent new-window replications.
5. **E4 trust-tier lookup table (`q1 = 0.1150`, `q2 = 0.2434`, `67/66/67` split) — MEDIUM.** Byte-identical CSVs and correct in-sample framing ("in-sample product table, not an unseen-window validation"); real out-of-sample test awaits a future WPP release.

## 3. Safe One-Line Claim

Against UN WPP 2024 TFR estimates across 200 countries, country-level WPP forecast errors persist strongly across adjacent 5-year horizons (`ρ = 0.74 [0.65, 0.81]`) and remain substantial in magnitude after controlling for WPP 2019 80% interval width (`partial ρ = 0.53 [0.41, 0.64]`), while WPP's own interval width shows no standalone correlation with realized future error magnitude (`ρ = 0.01 [-0.13, 0.16]`); all vintage, regional, and tier-table breakdowns are secondary/in-sample analyses of the same 2021–23 window.

## 4. Non-Blocking Editorial Note

If `PAPER.md`/`PAPER.tex` are ever re-typeset for another reason, changing the two 3-d.p. secondary citations of `0.639` (`PAPER.md` L131, L141) to direct-rounded `0.638` clears the last sub-0.001 two-stage rounding note. Not a freeze blocker.
