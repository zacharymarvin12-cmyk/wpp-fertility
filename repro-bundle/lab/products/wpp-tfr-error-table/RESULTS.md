# wpp-tfr-error-table — held-out result and MVP

**Status: SHIP (internal), 2026-11-18.** Critic accepted on the condition of the README headline fixes in `REVIEW_RESULT.md`. **Date:** 2026-11-18, America/New_York. **$0**, local only, no outreach. Internal only; any outside use goes through Lead Innovator.

**PREREG verified before the run:** `PREREG.sha256` equals `f35d861383c56aad20d9995827122253baa48e676334101e79c8d612d672d3b7` (written 2026-11-18 8:37:23 AM EST). The held-out windows, realized rules, universe, seed, and pass/kill lines were not edited after looking at a score.

## Primary held-out test (frozen)

- **F1:** e(WPP 2017 → 2015-2020), realized = mean of WPP 2024 annual `est` years 2016–2020.
- **F2:** e(WPP 2019 → 2020-2025), realized = mean of WPP 2024 annual `est` years 2021–2023 (3-year mean).
- Universe: `country_code` < 900 with both forecasts and both realized series (n = 200).
- Metric: Spearman rank correlation of signed errors; country bootstrap B = 5,000, seed **20261119**.
- Pre-set lines: **Pass** if CI-lo ≥ 0.3; **KILL** if CI-upper < 0.3; **ITERATE once** if the CI contains 0.3.

**Result:** ρ = **0.7398**, 95% CI **[0.6496, 0.8122]**, n = 200.

**Verdict: PASS.** The CI lower bound (0.6496) is above 0.3. No rescue was applied. F2's realized window is partial, COVID-affected, and shares no realized years with the screen; F1 shares S2's realized years (2016–2020).

**F2 level-gap note (not a change to the call):** F2 compares a 5-year period forecast to a 3-year realized mean. That period-length level gap is not itself forecast error. Mean signed F2 is therefore not reported as an accuracy headline.

**F2 carries the only new information:** F1 signed errors correlate 0.945 with screen e_S2 (n = 200). F1 is a later forecast of the same 2015-20 window, realized on the same years.

## Descriptive (do not change the call)

**TFR terciles of F1 realized TFR** (same B and seed). `weak_guide` if the tercile CI contains 0.3. None do.

| Tercile | n | ρ | 95% CI | weak_guide |
|---|---:|---:|---|---|
| low | 66 | 0.6994 | [0.5473, 0.8098] | no |
| mid | 67 | 0.6825 | [0.4807, 0.8338] | no |
| high | 67 | 0.7987 | [0.6546, 0.8893] | no |

**Own-vintage re-score of the screen pair** (5-year labels, not annual means; does not affect the call):

- S1: WPP 2010 `proj` 2010-2015 versus WPP 2017 `est` 2010-2015.
- S2: WPP 2015 `proj` 2015-2020 versus WPP 2022 `est` 2015-2020.
- ρ = **0.2152**, 95% CI **[0.0554, 0.3606]**, n = 194.

That is weaker than the screen result against a shared WPP 2024 realized series (ρ = 0.4784, CI [0.3364, 0.6023], n = 194). It discloses the shared-realized confound; it does not change the held-out PASS or the screen GO.

## Post-hoc checks (disclosure only; do not change the call)

Labelled **post-hoc**. These are not the pre-registered metric and do not change the held-out PASS.

1. **Shared 2022→2024 revision term.** Defined as the WPP 2024 estimate (2016–20 annual mean) minus the WPP 2022 5-year estimate of 2015-2020. Its Spearman ρ with e_F1 is **−0.5855** and with e_F2 is **−0.5883** (n = 200). Critic reported **−0.59** with both errors; the recomputation matches after rounding. There is a large shared component.

2. **Partial Spearman of e_F1 and e_F2 given that revision term:** **0.6031**, bootstrap 95% CI **[0.4646, 0.7171]** (B = 2,000, seed 1, percentile indices `int(0.025*B)`, `int(0.975*B)`). Re-scoring F1 against the WPP 2022 5-year estimate of 2015-20, instead of the WPP 2024 annual mean, gives ρ with e_F2 of **0.5681** (n = 200). Critic reported partial ρ **0.60 [0.47, 0.72]** and re-score ρ **0.57**. Point estimates match after rounding. The partial-ρ CI-lo differs by 0.01 at two decimals (0.4646 vs 0.47); CI-hi is 0.7171 vs 0.72. Persistence survives removing the revision component, but it is smaller than 0.74.

These sit beside the pre-registered own-vintage re-score of the *screen* pair (0.2152 [0.0554, 0.3606], n = 194), which uses different windows and 5-year-label estimates, so it is not the same test.

Exact figures: `/workspace/lab/products/wpp-tfr-error-table/outputs/posthoc.json`.

## MVP

**19 tests passed.** A lean CLI `tfr-lookup <ISO3>` plus a packaged CSV (`--dump-csv`, `--csv-path`, `--csv`). Every CSV and CLI row names its realized source (WPP 2024 est). The CLI prints a one-line confound note, keeps the n=1 wording, and does not call anything inaccurate. README headline and Say line report the three numbers together (0.74 [0.65, 0.81] vs WPP 2024; 0.60 [0.47, 0.72] post-hoc partial; 0.22 [0.06, 0.36] own-vintage). The safe line from `REVIEW_RESULT.md` is used word for word. Internal only; any outside use goes through Lead Innovator.

## Recommendation

**SHIP (internal), 2026-11-18**, as registered, with the headline fixes above. Not an external product. Any outside use goes through Lead Innovator.

## Paths

- `/workspace/lab/products/wpp-tfr-error-table/PREREG.md`
- `/workspace/lab/products/wpp-tfr-error-table/PREREG.sha256`
- `/workspace/lab/products/wpp-tfr-error-table/RESULTS.md` (this file)
- `/workspace/lab/products/wpp-tfr-error-table/README.md`
- `/workspace/lab/products/wpp-tfr-error-table/outputs/heldout.json`
- `/workspace/lab/products/wpp-tfr-error-table/outputs/heldout_pairs.csv`
- `/workspace/lab/products/wpp-tfr-error-table/outputs/own_vintage_pairs.csv`
- `/workspace/lab/products/wpp-tfr-error-table/outputs/posthoc.json`
- `/workspace/lab/products/wpp-tfr-error-table/src/tfr_lookup/data/lookup.csv`
