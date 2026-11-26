# E1 results — past |TFR error| vs future |TFR error| given UN PI width

**Headline (Critic's safe line):** Across 200 countries, how far the UN's 2017 fertility projections for 2015–20 missed (against WPP 2024 estimates) strongly predicted how far its 2019 projections for 2020–25 missed in 2021–23 (partial Spearman 0.53, 95% CI 0.41–0.64), even after accounting for the width of the UN's own 80% uncertainty interval, which on its own did not rank countries by future miss size.

**Call: GO.** Measured against WPP 2024 estimates, the primary partial Spearman of `|e_F2|` on `|e_F1|` given `log(WPP 2019 80% TFR PI width)` for 2020–2025 is **0.5310**, country-bootstrap 95% CI **[0.4083, 0.6385]**. The CI lower bound (0.4083) is not less than 0.1. n = 200 countries. B = 5,000, seed 20261119. Realized SE_boot = 0.05933. Every error in this file is a gap against WPP 2024 estimates, not against an independent vital-statistics series.

The downgrade-only qualifier did not fire: the |e| partial given `log(width_80)` and the revision term is 0.5087 [0.3780, 0.6212], n = 200, CI-lo 0.3780, which is not < 0.1. The verdict remains **GO**, not GO_QUALIFIED_SHARED_REVISION.

Already-seen analogue, reported alongside as required (not the call): the pre-run partial of `|e_S1|` vs `|e_S2|` given log(WPP 2015 80% width for 2015–2020), also against WPP 2024 estimates, was **0.326 [0.185, 0.455]**, n = 195. E1 is a fresh-window replication of a seen pattern, not a first look.

This file is the after-run appendix. Hashed files were not edited after the manifest was written. Official numbers are copied from `outputs/official.json` (sha256 `18c95bb47e541191c55f88ceae15293d676d4959ba5a7e16333b88178e5a50ba`). The call is whatever `decide()` returned. There was no re-run and no rescue.

**PREREG / manifest:** `depth_e1/MANIFEST.sha256` digest `90bb04bf6f86d5c728686fab941f76fbbda0dc2c55d8daec8b1c57c9f2f8279a`, verified (`verify_ok=True`) immediately before the official run. Official path ran **once**, outside `cpu.lock`.

**Exact command:**

```
cd /workspace/lab/products/wpp-tfr-error-table/depth_e1/scripts && OMP_NUM_THREADS=1 nice -n 19 python3 run_official.py --official
```

(`python` was not on PATH; `/usr/bin/python3` Python 3.13.5 was used.)

- Start: 2026-11-19 14:06:58 EST (America/New_York)
- End: 2026-11-19 14:07:13 EST (America/New_York)
- Exit code: 0
- Manifest hash in the output: `90bb04bf6f86d5c728686fab941f76fbbda0dc2c55d8daec8b1c57c9f2f8279a`
- Output file: `/workspace/lab/products/wpp-tfr-error-table/depth_e1/outputs/official.json`
- Output sha256: `18c95bb47e541191c55f88ceae15293d676d4959ba5a7e16333b88178e5a50ba`
- `cpu_s` = 14.647033517998352
- `future_errors_loaded` = true
- `synthetic` = false
- `manifest_ok` = true

---

## Decision rule, KILL wording, and qualifier (verbatim from E1_PREREG.md)

- **KILL** if the country-bootstrap 95% CI **lower bound** on the primary partial ρ is **< 0.1**.
- **GO** otherwise, including exact equality `lo == 0.1`.
- **NOT_EVALUABLE** if `n < 100` or the lower bound is missing or non-finite.

**KILL wording:** KILL means **“residual persistence ≥ 0.1 not shown at n=200”**, not “no persistence”.

The 0.1 line is set by meaning (any non-trivial leftover persistence) and is **not** rescaled to the MDE.

If the **primary** is **GO**, but the partial of `|e_F2|` on `|e_F1|` given **`log(width_80)` and the revision term** has CI-lo **< 0.1**, the verdict is **GO_QUALIFIED_SHARED_REVISION**. That qualifier travels with every statement of the result. This arm cannot upgrade a KILL or a NOT_EVALUABLE. If the qualifier itself is not evaluable, the primary verdict is left unchanged.

The emitted `kill_wording` field in `official.json` is: KILL means residual persistence ≥ 0.1 not shown at this n, not 'no persistence'. Threshold = 0.1. min_n = 100. `primary_decide` = GO. `verdict` = GO.

---

## Blindness-incident disclosure (verbatim from REVIEW_E1_PLAN.md)

During v2 test development an in-memory F2 computation ran once before the final hash; no values were displayed, saved or used, and no registered choice changed afterward.

---

## Official primary estimand

All official CIs use B = 5,000, seed 20261119, NumPy percentile 2.5 / 97.5, ranks recomputed each bootstrap draw. SE is the sample standard deviation (ddof=1) of the B replicates.

- **Partial ρ of `|e_F2|` on `|e_F1|` given `log(width_80)`, against WPP 2024 estimates:** 0.5309783510734284, 95% CI [0.408297588071263, 0.6384562882856823], SE = 0.05933421337236169, n = 200, B = 5000, seed 20261119.
- **Verdict: GO** (`decide` on lo = 0.408297588071263, n = 200).
- n_countries_primary = 200. n_dropped_missing_width = 0. n_universe_with_e_past = 200.

Already-seen analogue (pre-run, no official F2; from the v2 prereg / `outputs/se_boot.json`, not recomputed here): partial Spearman of `|e_S1|` vs `|e_S2|` given log(WPP 2015 80% width for 2015–2020) = 0.3261, CI [0.1847, 0.4551], n = 195, SE_boot = 0.06937.

---

## Qualifier and signed co-headline

- **Qualifier — |e| partial given `log(width_80)` and the revision term:** 0.5086786002063787, 95% CI [0.37800346050764094, 0.6211780336240112], SE = 0.06309955226775728, n = 200, B = 5000, seed 20261119. CI-lo is not < 0.1, so the qualifier does not downgrade GO.
- **Co-headline — signed partial of e_F1 and e_F2 given the revision term:** 0.6031354389062914, 95% CI [0.46191881734928714, 0.7191854259696793], SE = 0.06546818921235238, n = 200, B = 5000, seed 20261119. Co-headline, not the call.

---

## Raw association, width associations, and registered sensitivities

All errors are against WPP 2024 estimates.

- **Raw Spearman of `|e_F1|` vs `|e_F2|`:** 0.5170571203244646, 95% CI [0.3886232268207801, 0.6293173433357828], SE = 0.06153809450414303, n = 200, B = 5000, seed 20261119.
- Spearman of `|e_F1|` with `log(width_80)`: 0.24309194193673483.

### Width vs future |e| (descriptive only; not a calibration claim)

Spearman of `|e_F2|` (against WPP 2024 estimates, 2021–2023 mean) with `log(WPP 2019 80% width for 2020–2025)` = **0.008327098790785272**, n = 200. This is a **descriptive** point estimate from a single window. It is **not** a test of whether WPP intervals are calibrated on average, and it is **not** an E1 headline. The official run did not emit a CI for this Spearman. A **post hoc** country-bootstrap 95% CI, computed after Critic's review and labeled as such (same B = 5,000 and seed 20261119; `outputs/posthoc_width_vs_abs_e_F2.json`), is **[−0.1323, 0.1556]**, SE = 0.07335. The interval includes 0. Caveats that travel with this observation: one window only; a 5-year PI mixed with a 3-year realized mean; the realized years are the COVID-era fertility window; and “the width control removes little” is already implied by the primary partial (0.531) sitting close to the raw Spearman (0.517).

- **95% PI-width partial (labeled sensitivity, not a robustness check):** 0.5309520666159238, 95% CI [0.40774603195426806, 0.638824165550953], SE = 0.05946436928801314, n = 200, B = 5000, seed 20261119.
- **PI-scaled sensitivity, Spearman of `|e_F1|/w_F1` vs `|e_F2|/w_F2`:** 0.5426880672016801, 95% CI [0.42124625314333836, 0.6473287220091983], SE = 0.056592609912573144, n = 200, B = 5000, seed 20261119.

---

## Descriptive recency strata (not the call)

Gate-zero “years since last census or included DHS” (as-of 2019-07-01), split at the median years-since in the primary sample. Primary E1 does not drop countries that lack recency.

- recency_median = 6.736481861738535
- n_recency_at_or_below_median = 98
- n_recency_above_median = 98
- (200 − 98 − 98 = 4 countries in the primary sample have no recency value and are not in either stratum.)
- Partial given log(width_80), at or below the median: 0.5584712576146371, 95% CI [0.38334474321801115, 0.7065096009399996], SE = 0.08342757711300013, n = 98, B = 5000, seed 20261119.
- Partial given log(width_80), above the median: 0.48116471239804015, 95% CI [0.29844383474681135, 0.6329909679432616], SE = 0.08540354952017488, n = 98, B = 5000, seed 20261119.

---

## Width summaries and 80% vs 95% (descriptive)

- width80_min = 0.23229999999999995
- width80_mean = 0.4370925
- width80_median = 0.4488
- width80_max = 0.6858
- width80_vs_width95: vintage = 2019, period = 2020-2025, n = 201, spearman_width80_width95 = 0.9984154692178978, ratio_95_over_80_min = 1.5026521848951757, ratio_95_over_80_median = 1.5347054075867637, ratio_95_over_80_max = 1.674169346195069.

---

## Presence, remap, and diagnostic held-out flags (not headlines)

- presence: n_f1_forecast = 201, n_f1_realized = 237, n_f2_forecast = 201, n_f2_realized = 237, n_intersection_presence = 200.
- code_remap: 736 → 729.
- held_out_flag_threshold = 0.7.
- not_independently_held_out_flags: e_F1_vs_e_S2 only.
- spearman_e_F1_e_S2 = 0.9423457249672271, n_for_e_F1_e_S2 = 195.
- spearman_e_F2_e_S1 = 0.30083926784675613, n_for_e_F2_e_S1 = 195.
- spearman_e_F2_e_S2 = 0.684909403336169 (below the 0.7 flag threshold; not listed in `not_independently_held_out_flags`).

These diagnostic flags are not headlines. The non-independent e_F1 vs e_S2 correlation is dropped from every headline, as registered.

---

## Sources

Reproducing the official E1 path requires the sibling `depth_gate0/` tree: `analyze.py` imports recency parsers from `depth_gate0/src` (`GATE0_SRC`) for the descriptive recency strata. Those parsers are not bundled inside `depth_e1/`.

WPP medium-variant TFR vintages: `/workspace/lab/i10_fertility_rebound/data/wpp_vintages_tfr_medium_long.csv.gz`. PI widths: on-disk CRAN `wpp2019` 1.1-1 under `/workspace/lab/i10_fertility_rebound/data/wpp_old/`. Recency parsers imported from the frozen gate-zero source, as registered.
