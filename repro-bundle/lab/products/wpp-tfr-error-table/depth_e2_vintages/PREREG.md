# Pre-registration — E2 v2: vintage robustness panel for E1 (secondary analysis of a seen window)

**Product:** `wpp-tfr-error-table` (DEPTH paper groundwork, internal only)
**Analysis:** E2 only. This is a **secondary analysis of a seen window**, not a test of a new unseen window and not a replication of E1. Hashed before any official E2 run. No edits after the hash without a logged amendment.
**Written:** 2026-11-19, America/New_York. **Manifest v2** (v1 was `cc22147f413ca1a82930d8ca3b5193b5952973c0300bd7a5db730d4ba7f6bec9`).
**Budget:** $0. Free public data only. Single-core, `nice -n 19`, outside `cpu.lock`. `OMP_NUM_THREADS=1` in any official invocation.

## Why this is a secondary analysis of a seen window

E1 already unlocked and scored the window used here: WPP 2019 forecasts of 2020–25 against WPP 2024 estimates for 2021–23. The per-country F2 values were not saved in `official.json`, but the aggregate is seen (raw Spearman of |e_F1| vs |e_F2| = 0.517; width-controlled partial = 0.531 [0.408, 0.639], n = 200). Any re-pairing of that window is a pre-specified **secondary analysis of a seen window**. Every mention of this later window is labeled **“same 2021–23 window as E1 (seen in aggregate)”**.

P1 (2015 vs 2019) and P3 (2012 vs 2019) use **the identical future side as E1** (|e_F2|); only the past vintage changes. P2/P4 use WPP 2017 forecasts of 2020–25 scored on the same realized years; 2017 and 2019 forecasts of that period will correlate highly. Given E1, a 3-of-4 pass is near-expected and **does not upgrade E1**.

## Question

Does the E1 leftover |TFR error| result, after controlling for the UN’s same-vintage 80% PI width, depend on which earlier vintage defines past error? Every error is **against WPP 2024 estimates**.

## Estimand

For each pre-registered pair, the **partial Spearman** of later |e| on earlier |e| given `log(same-vintage 80% TFR PI width)` for the later forecast’s period, same procedure as E1: average ranks, OLS residualize on an intercept plus rank(control), Pearson of residuals, country bootstrap B = 5,000, seed 20261119, percentile 2.5/97.5, SE_boot = sd of replicates (ddof=1). Ranks are recomputed each draw. The 0.1 line is unchanged.

**Four panel B→C pairs** on the **same 2021–23 window as E1 (seen in aggregate)** (planned n = 200 each, presence-only):

| id | Earlier forecast | Later forecast | Width control | Note |
|----|------------------|----------------|---------------|------|
| P1 | WPP 2015 → 2015–2020 | WPP 2019 → 2020–2025 | log WPP 2019 80% width, 2020–2025 | later side = |e_F2| |
| P2 | WPP 2015 → 2015–2020 | WPP 2017 → 2020–2025 | log WPP 2017 80% width, 2020–2025 | same realized years as E1 |
| P3 | WPP 2012 → 2015–2020 | WPP 2019 → 2020–2025 | log WPP 2019 80% width, 2020–2025 | later side = |e_F2| |
| P4 | WPP 2012 → 2015–2020 | WPP 2017 → 2020–2025 | log WPP 2017 80% width, 2020–2025 | same realized years as E1 |

Realized values: earlier = mean of WPP 2024 annual `est` 2016–2020; later = mean of WPP 2024 annual `est` 2021–2023. Signed e = forecast − realized; the estimand uses |e|. Universe: `country_code < 900`. Sudan 736→729 remap as in gate zero / E1.

These four pairs are not independent: P1 and P3 share the 2019 later forecast (identical to E1’s future side); P2 and P4 share the 2017 later forecast; P1 and P2 share the 2015 earlier forecast.

**Emitted for dependence:** the Spearman of **|e|** between the **WPP 2017 and WPP 2019** forecasts of **2020–2025**, against the same WPP 2024 2021–2023 realized values, with a country-bootstrap CI (same B and seed). This shows how non-independent P2/P4 are of E1’s future side.

**The E1 pair (WPP 2017 → 2015–20 vs WPP 2019 → 2020–25) is a labeled already-seen reference and is not in the panel rule.** Official E1 already reported that pair’s |e| partial given width as 0.531 [0.408, 0.639], n = 200, against WPP 2024 estimates.

WPP 2022/2024 forecasts of 2020–2025 are not used: those vintages do not predate the 2021–2023 realized window. WPP 2012 is not used as a forecast of 2010–2015.

## Decision rule (downgrade-only relative to E1)

Implemented only in `depth_e2.decide` and unit-tested. This panel **cannot upgrade E1**.

- **Per pair:** **KILL** if that pair’s country-bootstrap 95% CI-lo is **< 0.1**; **GO** otherwise, including `lo == 0.1`; **NOT_EVALUABLE** if `n < 100` or lo is missing or non-finite.
- **Overall, relative to E1:**
  - If **at least 3 of the 4** pairs are GO, the panel label is **E1_ROBUST_TO_VINTAGE**. This records robustness to vintage choice on the same window and **adds nothing that upgrades E1**.
  - If fewer than 3 of 4 pairs are GO and at least 3 are evaluable, the panel label is **E1_QUALIFIED_VINTAGE_DEPENDENT**: **E1 carries the qualifier “vintage-dependent”**.
  - **NOT_EVALUABLE** if fewer than 3 pairs are evaluable and the GO count is below 3.
- **KILL wording (pair):** KILL means **“residual persistence ≥ 0.1 not shown at this n”**, not “no persistence”.

The 0.1 line is set by meaning, the same line as E1, and is not rescaled to the MDE.

### Additional downgrade-only qualifier (cannot upgrade)

If the panel label is E1_ROBUST_TO_VINTAGE, but the |e| partial given `log(width_80)` **and** the WPP 2024 (2016–2020 mean) minus WPP 2022 5-year 2015–2020 revision term has CI-lo **< 0.1** on **at least two** of the pairs that were GO, the label is **E1_ROBUST_TO_VINTAGE_QUALIFIED_SHARED_REVISION**. It cannot upgrade a vintage-dependent label or a NOT_EVALUABLE.

## Power and SE_boot (A→B windows; no 2021–2023 errors)

SE_boot is the registered country bootstrap on **seen A→B pairs** (realized 2011–2015 vs 2016–2020, against WPP 2024 estimates). No 2021–2023 error is used in this screen.

| Seen pair | n | partial ρ [CI] | SE_boot |
|-----------|--:|----------------|--------:|
| 2010→2010–15 vs 2012→2015–20 given log WPP 2012 80% width 2015–20 | 195 | 0.4690 [0.3415, 0.5838] | 0.06197 |
| 2010→2010–15 vs 2015→2015–20 given log WPP 2015 80% width 2015–20 | 195 | 0.3261 [0.1847, 0.4551] | 0.06937 |

Planning SE is the **conservative** seen SE_boot **0.06937**. MDE (2.8 × SE) = **0.194** vs the 0.1 line. The line is kept by meaning.

## Code-enforced lock (hygiene, not a claim of blindness to a new window)

Any error scored against WPP 2024 estimates for years 2021–2023 (period 2020–2025) is the **same 2021–23 window as E1 (seen in aggregate)**. `errors_for` still raises `BlindnessError` on a real feeder unless **both** (a) the manifest verifies and (b) the official-run token has been set by `scripts/run_official.py --official` after that verify. A verifying manifest alone does not unlock. `--synthetic` never loads the real feeder. Tests use toy frames tagged `wpp_source='toy'` only; they must never call `load_feeder()` for an E1-window path. A→B errors, PI widths, presence counts, and the revision term (2016–2020 vs WPP 2022) are allowed before the official run.

## Manifest

`scripts/write_manifest.py` writes `MANIFEST.sha256` as full-file SHA-256 of **PREREG.md** and every regular file under **src**, **scripts**, and **tests** (excluding `__pycache__`). DEPTH_PLAN.md, data, outputs, and the manifest file itself are not hashed. This is **manifest v2**. Official E2 is **not run** in this step.

## Unit tests

Must pass after the v2 hash and before any official run: `decide()` best-case and near-miss, including `lo == 0.1` → GO; `decide_overall` is downgrade-only relative to E1 (3-of-4 → E1_ROBUST_TO_VINTAGE; 2-of-4 → E1_QUALIFIED_VINTAGE_DEPENDENT); revision qualifier downgrade-only on the robust label; partial Spearman (known residual, ties, constant control, seed, re-rank per draw); synthetic dry run: strong ρ → E1_ROBUST_TO_VINTAGE, ρ = 0 and 2 of 4 strong → E1_QUALIFIED_VINTAGE_DEPENDENT, and the 2017-vs-2019 |e| Spearman field is emitted; official path refuses without a verified manifest; a verifying manifest alone does not unlock real-feeder E1-window errors; toy arithmetic is allowed on tagged toy frames.

## Emissions (every number the official script will print, when later run once)

Panel label (E1_ROBUST_TO_VINTAGE, E1_QUALIFIED_VINTAGE_DEPENDENT, or the revision-qualified form) and `primary_decide`; overall wording; window label (“same 2021–23 window as E1 (seen in aggregate)”); for each of P1–P4: partial ρ, CI, SE, n, B, seed, pair verdict, raw Spearman, qualifier partial/CI/SE/n/verdict, vintage labels; counts of GO/KILL/NOT_EVALUABLE pairs; n_go_pairs_qualifier_kill; **Spearman of |e| between WPP 2017 and WPP 2019 forecasts of 2020–2025**, with CI, SE, n; labeled E1 reference emission (not in the panel rule); code remap; manifest hash; `future_errors_loaded`; `realized_source`; CPU seconds.

## Wrong-reason artifacts

(1) Treating a 3-of-4 pass as a confirmation of E1 on a new unseen window — it is not; the future window is already seen in aggregate, and P1/P3 share |e_F2|. (2) Shared WPP 2024 realized revisions — the additional downgrade-only qualifier. (3) Treating the four pairs as independent replications — they are not; the 2017-vs-2019 |e| Spearman is emitted so that dependence is visible.

## What this analysis is not

Not a test of a new unseen window. Not a replication of E1. Not a claim that WPP is inaccurate. Not a public product. Not an invitation to add WPP 2022/2024 as forecast vintages for 2020–2025, or to loosen 0.1 after seeing official scores, or to upgrade E1. Wording must say **against WPP 2024 estimates** and **same 2021–23 window as E1 (seen in aggregate)**.
