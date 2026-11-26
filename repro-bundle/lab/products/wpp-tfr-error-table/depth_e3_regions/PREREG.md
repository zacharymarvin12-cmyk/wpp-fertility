# Pre-registration — E3 v2: descriptive area heterogeneity on a seen window (no verdict)

**Product:** `wpp-tfr-error-table` (DEPTH paper groundwork, internal only)
**Analysis:** E3 only. This is a **secondary analysis of a seen window**, not a test of a new unseen window and not a GO/KILL call. Hashed before any official E3 run. No edits after the hash without a logged amendment.
**Written:** 2026-11-19, America/New_York. **Manifest v2** (v1 was `6456f105aa80ef00eddffeda0d1c129b9c9b6316e78dc7a2f56845a57d4ceff5`).
**Budget:** $0. Free public data only. Single-core, `nice -n 19`, outside `cpu.lock`. `OMP_NUM_THREADS=1` in any official invocation.

## Why this is a secondary analysis of a seen window

E1 already unlocked and scored the window used here: WPP 2019 forecasts of 2020–25 against WPP 2024 estimates for 2021–23. The aggregate is seen (raw |e| Spearman 0.517; width-controlled partial 0.531 [0.408, 0.639], n = 200). An area split of the same window is a pre-specified **secondary analysis of a seen window**. It is labeled **“same 2021–23 window as E1 (seen in aggregate)”**.

The v1 2-of-4 GO/KILL rule is **dropped**. Europe and LAC MDEs are 0.48 against a 0.1 line, so that call would have been mostly about power. A KILL would have been easy to misread as “confined to one area” when the data cannot show that. This v2 has **no verdict word**.

## Question

How does leftover |TFR forecast error| persistence after the UN 2019 80% PI-width control vary across UN areas, on the same 2021–23 window as E1? Every error is **against WPP 2024 estimates**.

## What is reported (no decide() call)

1. **Per-area partials with CIs.** The same estimand as E1, computed within each UN M49 `area_name` from on-disk `wpp2019` `UNlocations.txt`: partial Spearman of `|e_F2|` on `|e_F1|` given `log(WPP 2019 80% TFR PI width for 2020–2025)`. Country bootstrap B = 5,000, seed 20261119, percentile CI, SE_boot = sd of replicates (ddof=1). n is shown for every area. Oceania and Northern America are descriptive (planned n = 13 and 2).

2. **One pooled heterogeneity test.** A permutation test of between-area variation in the **four large-area** point partials (Africa, Asia, Europe, Latin America and the Caribbean). **Permute area labels within the n ≈ 200 primary panel**, **B = 5,000** draws, **seed 20261119**. The statistic is the **range** (max minus min) of those four point partial Spearmans. Report **p** = the share of permutations with spread ≥ the observed spread, and the **observed spread** (and the min/max). This is not a decide() verdict.

Wording that travels with the result: **“area estimates [range]; heterogeneity p = …; per-area power is low (MDE 0.28–0.48)”**.

**Banned claims:** “holds in every region” or “confined to Africa”, unless the heterogeneity test **and** the per-area CIs support that claim.

- **F1:** WPP 2017 medium `proj` of 2015–2020, realized = mean of WPP 2024 annual `est` 2016–2020.
- **F2:** WPP 2019 medium `proj` of 2020–2025, realized = mean of WPP 2024 annual `est` 2021–2023 (same 2021–23 window as E1, seen in aggregate).

Universe: `country_code < 900`. Sudan 736→729 remap. Planned n (presence-only): Africa 57, Asia 51, Europe 39, LAC 38, Oceania 13, Northern America 2.

Revision-controlled per-area partials (given log width **and** the WPP 2024 (2016–2020 mean) minus WPP 2022 5-year 2015–2020 revision term) are emitted as descriptive numbers, without a verdict.

## Power and SE_boot (seen S1/S2; no 2021–2023 errors)

SE_boot is the registered country bootstrap of the same |e| partial given log(WPP 2015 80% width for 2015–2020) on the already-seen screen pair, **within the same areas**, against WPP 2024 estimates. B = 5,000, seed 20261119.

| Area | n (seen) | partial ρ [CI] | SE_boot | MDE (2.8×SE) |
|------|---------:|----------------|--------:|-------------:|
| Africa | 55 | 0.525 [0.293, 0.690] | 0.09933 | 0.278 |
| Asia | 51 | 0.231 [−0.075, 0.507] | 0.14860 | 0.416 |
| Europe | 39 | 0.145 [−0.197, 0.473] | 0.17289 | 0.484 |
| Latin America and the Caribbean | 36 | 0.238 [−0.125, 0.548] | 0.17098 | 0.479 |
| Oceania (descriptive) | 12 | — | 0.293 | — |
| Northern America (descriptive) | 2 | — | — | — |

Per-area power is low (MDE 0.28–0.48 vs a 0.1 association). That is why there is no GO/KILL call. These seen numbers are a calibration of the area-level estimator, not an E3 result on the E1 window.

## Code-enforced lock (hygiene, not a claim of a new unseen window)

Any error scored against WPP 2024 estimates for years 2021–2023 is the **same 2021–23 window as E1 (seen in aggregate)**. `errors_for` still raises `BlindnessError` on a real feeder unless the manifest verifies **and** the official-run token has been set by `scripts/run_official.py --official`. A verifying manifest alone does not unlock. `--synthetic` never loads the real feeder. Tests use toy frames tagged `wpp_source='toy'` only; they must never call `load_feeder()` for an E1-window path. S1/S2 errors, PI widths, presence, area lookup, and the revision term are allowed before the official run.

## Manifest

Full-file SHA-256 of **PREREG.md** and every regular file under **src**, **scripts**, and **tests** (excluding `__pycache__`). DEPTH_PLAN.md, data, outputs, the v1→v2 diff, and the manifest itself are not hashed. **Manifest v2.** Official E3 is **not run** in this step.

## Unit tests

Permutation heterogeneity: p is small when area residual associations differ and large when they are alike; seed-reproducible; emissions contain **no verdict word**. Partial Spearman (known residual, ties, constant control, seed, re-rank per draw). Synthetic dry run emits per-area CIs and a heterogeneity p, and does not emit a verdict. Official path refuses without a verified manifest; a verifying manifest alone does not unlock real-feeder E1-window errors; toy arithmetic is allowed on tagged toy frames.

## Emissions

No verdict, no `primary_decide`, no GO/KILL wording. Window label; analysis type; for every area: partial ρ, CI, SE, n, B, seed, in_the_call_set flag, descriptive revision-controlled partial/CI/SE/n; heterogeneity object (observed spread/range, min, max, per-area point partials, p, B, seed, statistic, p definition) and the travel wording; banned-claims sentence; n_primary; n_missing_area; code remap; manifest hash; `future_errors_loaded`; `realized_source`; CPU seconds.

## Wrong-reason artifacts

(1) Reading a wide Europe or LAC CI as proof that leftover persistence is absent or is “confined to Africa” — banned unless the heterogeneity test and the CIs support it. (2) Presenting this area split as a new unseen-window confirmation of E1. (3) Shared WPP 2024 realized revisions — descriptive revision-controlled partials are emitted, not used as a call.

## What this analysis is not

Not a test of a new unseen window. Not a GO/KILL call. Not a claim that WPP is inaccurate. Not a public product. Not a test of PI calibration. Wording must say **against WPP 2024 estimates** and **same 2021–23 window as E1 (seen in aggregate)**.
