# Depth gate zero results — WPP TFR error persistence after data-quality and TFR-level controls

**Call: GO.** The primary partial Spearman of past vs future signed TFR forecast error, controlling for years since the last census or included DHS and for the TFR level, is **0.7033**, country-bootstrap 95% CI **[0.6032, 0.7861]**. The CI lower bound (0.6032) is not less than 0.2. n = 196 countries. B = 5,000, seed 20261119.

This file is the after-run appendix. Hashed files were not edited after the manifest was written. Official numbers are copied from `outputs/official.json` (sha256 `65a055f8a185caa97a8acc4edcb571e53b872d89dd3254cadf92e435b68f4344`).

**PREREG / manifest:** `MANIFEST.sha256` file sha256 `89c2cb81495422f7b74ff24e2d2ea2de97d6e9248717a9db56c88ce69fce42cd`, verified before the official run and again after it. `scripts/run_official.py --official` refused with exit 3 before the manifest existed (logged). Official path then ran **once** (`nice -n 19`, `OMP_NUM_THREADS=1`, outside `cpu.lock`). CPU 15.662 s. `future_errors_loaded` = true. As-of date 2019-07-01.

---

## Outcome-blind operating characteristic (reported first)

Run before the hash and before any F2 error was computed: `scripts/run_oc.py` (`outputs/oc.json`, sha256 `e96dcfda873605f8b9799e5e7728e53624d9fc7ec9a9679805267323b2efa4df`). Synthetic residual Spearman panels only, n = 200, two Gaussian covariates, n_reps = 200, inner B = 1,000, seed 20261119, same `decide()` rule (KILL if CI-lo < 0.2). CPU 756.956 s. Wald SE = 1/sqrt(n−3) = 0.071247, labeled a **Wald approximation**.

| True partial ρ | MC P(GO) | MC P(KILL) | MC mean CI-lo | Wald P(GO) |
|---------------:|---------:|-----------:|--------------:|-----------:|
| 0.0 | 0.000 | 1.000 | −0.1230 | 9.34e-07 |
| 0.2 | 0.025 | 0.975 | 0.0640 | 0.0250 |
| 0.3 | 0.310 | 0.690 | 0.1628 | 0.2890 |
| 0.4 | 0.815 | 0.185 | 0.2608 | 0.8015 |
| 0.5 | 0.995 | 0.005 | 0.3663 | 0.9878 |
| 0.6 | 1.000 | 0.000 | 0.4870 | 0.9999 |

MC P(NOT_EVALUABLE) = 0 at every grid point. At a true partial of 0.2 the test almost always kills, as designed (the lower bound must reach 0.2). At 0.4, Monte Carlo P(GO) is 0.815. The official point estimate 0.70 sits in a region where this OC gave P(GO) = 1.

---

## Official call (primary estimand)

- **Partial ρ (years-since + TFR level):** 0.7033215486171774, 95% CI [0.6031584012044904, 0.7861497018686895], n = 196, B = 5000, seed 20261119.
- **Verdict: GO** (`decide(0.6031584012044904, n=196)`).
- Threshold 0.2, min_n 100.
- F1/F2 universe with both errors: 200. Dropped for missing recency: 4. Revision-term sample: 196.

The four universe countries with no census or included DHS dated on or before 2019-07-01, named from the pre-hash recency-coverage check (no F2 used): **China, Taiwan Province of China** (not on the opened UNSD census-dates page); **Curaçao** (only a 2023 census on that page); **Lebanon** (no dated census cells; no included DHS); **Western Sahara** (no dated census cells; no included DHS). Predecessor dates were not imputed.

---

## Raw Spearman and registered co-headline / sensitivities

All CIs use the same B = 5,000 and seed 20261119, percentile 2.5 / 97.5, ranks recomputed each bootstrap draw.

- **Raw Spearman e_F1 vs e_F2:** 0.7331322797744926, CI [0.6431589198937929, 0.8095056496517292], n = 196.
- **Co-headline — partial given the shared 2022→2024 revision term:** 0.5991060171462309, CI [0.45586896968132473, 0.7161655052251421], n = 196.
- Spearman of the revision term with e_F1: −0.5748726980054029.
- Spearman of the revision term with e_F2: −0.5816416505198728.
- Recency-only partial: 0.7372852692965967, CI [0.6475238327005848, 0.8113212838815882], n = 196.
- TFR-level-only partial: 0.7036191613968813, CI [0.6047997960795112, 0.7866315712619667], n = 196.
- Triple partial (recency + TFR level + revision), sensitivity only: 0.4622010584722062, CI [0.302830582224537, 0.6048241978224213], n = 196.

**Already-seen parent figures (not the official numbers):** raw ρ 0.7398 [0.6496, 0.8122], n = 200, same B and seed; post-hoc revision partial 0.6031 [0.4646, 0.7171], B = 2,000, seed 1, n = 200. The official raw and revision-partial on the n = 196 recency-complete sample are close to those disclosures. They do not set the call.

---

## Held-out vs screen correlations (lesson)

- Spearman(e_F1, e_S2) = 0.950443195073651, n = 192. **Flagged** `not_independently_held_out` (≥ 0.7). Already seen in the parent product as 0.945 (n = 200). F1 shares S2's realized years (2016–2020).
- Spearman(e_F1, e_S1) = 0.4489579659821501, n = 192.
- Spearman(e_F2, e_S2) = 0.6904885532616969, n = 192. Not flagged (below 0.7).
- Spearman(e_F2, e_S1) = 0.2956276854619419, n = 192.
- Flags emitted: `["e_F1_vs_e_S2"]` only. F2 realized years 2021–2023 were not used in F1 or the screen. The flag does not change the GO call.

Descriptive screen re-score on this run (not a new screen call): raw S1 vs S2 Spearman 0.4842204923206396, CI [0.3436709454015386, 0.6110225798037607], n = 195 (includes the Sudan 736→729 remap). Parent screen result was 0.4784 [0.3364, 0.6023], n = 194.

---

## Recency and TFR-level summaries (primary n = 196)

- years_since: mean 6.344159018843676, sd 4.400837460525877, min 0.0027378507871321013, median 6.736481861738535, max 32.37234770704997.
- TFR level (F1 realized, 2016–2020 WPP 2024 mean): mean 2.675088163265306, sd 1.3267145358538286, min 0.94216, max 6.705540000000001.
- Last source: census 145, DHS 51.
- Census records parsed: 239. Included DHS surveys (Standard / Interim / Continuous): 340. Countries with any recency mapping: 232.
- Unmatched source names (not in the WPP country universe): Norfolk Island, Pitcairn, Svalbard and Jan Mayen Islands.
- Presence (no error subtraction): F1 forecast 201, F2 forecast 201, F1 realized 237, F2 realized 237, intersection 200.
- Code remap emitted: `{736: 729}` (WPP 2010 Sudan → later Sudan code).

---

## Data sources used (opened this run only)

- UN Statistics Division, “Census dates for all countries,” `https://unstats.un.org/unsd/demographic-social/census/censusdates/` (HTTP 200, last update 03 February 2026), after `https://unstats.un.org/robots.txt` (Disallow `/wiki/` only). Saved at `data/sources/unsd_censusdates.html`.
- The DHS Program, “Available Datasets,” `https://dhsprogram.com/data/available-datasets.cfm` (HTTP 200), after `https://dhsprogram.com/robots.txt` (listing path not disallowed). Saved at `data/sources/dhs_available_datasets.html`. The DHS REST API was not used (`https://api.dhsprogram.com/robots.txt` disallows `/rest/dhs/`).
- UN WPP medium-variant TFR vintages already on disk: `/workspace/lab/i10_fertility_rebound/data/wpp_vintages_tfr_medium_long.csv.gz` (2010, 2012, 2015, 2017, 2019, 2022, 2024).

Assumptions are those frozen in PREREG (as-of 1 July 2019 mid-year convention; month-only day 15; year-only 30 June; DHS dated 30 June of the label's ending year; housing censuses count; planned parenthetical cells do not; TFR level is also the F1 realized series).

---

## What this does and does not say

Past signed TFR forecast error still ranks with future error after the registered quality and TFR-level controls (partial ρ 0.70, CI-lo 0.60). The shared-revision co-headline remains positive (0.60, CI-lo 0.46). This is gate zero only, internal paper groundwork, not a claim that WPP is inaccurate, and not a public product. F1 is not independently held out from screen S2 (ρ = 0.95); F2's realized years are new. No hashed file was changed after the manifest.
