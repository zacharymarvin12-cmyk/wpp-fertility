# Pre-registration — depth gate zero: WPP TFR error persistence after data-quality and TFR-level controls

**Product:** `wpp-tfr-error-table` (paper groundwork, internal only)
**Gate:** zero only. This document is hashed before the official run. No edits after the hash.
**Written:** 2026-11-19, America/New_York.
**Budget:** $0. Free public data only. Single-core, `nice -n 19`, outside `cpu.lock`. `OMP_NUM_THREADS=1` in the official invocation.

## Question

Does a country's past UN World Population Prospects (WPP) total fertility rate (TFR) forecast error still predict its future error after controlling for data quality (years since the last census or DHS survey) and the TFR level itself?

## Why this is gate zero

Lab lesson 2026-11-19: gate zero is the cheapest standard correction a practitioner would apply; promote the claim only if the effect survives it. Persistence of signed TFR errors could be only “high-TFR / no-recent-census countries are always hard.” The quality and TFR-level partial is that correction.

## Estimand (primary)

The **partial Spearman rank correlation** of past-window signed error (`e_F1`) and future-window signed error (`e_F2`), controlling for (1) years since the most recent census or included DHS on or before the as-of date and (2) the TFR level.

Procedure, frozen:

1. Rank `e_F1`, `e_F2`, years-since, and TFR level separately (average ranks for ties, 1-based).
2. Residualize the ranks of `e_F1` and of `e_F2` on an intercept plus the ranks of the two controls (ordinary least squares). A constant control column is dropped.
3. The estimand is the Pearson correlation of those two residual series.

**TFR level** is the past window's realized TFR (mean of WPP 2024 annual estimates for 2016–2020). **Disclosure:** that same series is subtracted when forming `e_F1 = forecast − realized`. The control is still the registered “TFR level”; the mechanical overlap is accepted and labeled, not removed by swapping the level definition after seeing a score.

## Decision rule

Implemented only in `depth_g0.decide.decide` and unit-tested.

- **KILL** if the country-bootstrap 95% CI **lower bound** on the primary partial ρ is **< 0.2**.
- **GO** otherwise, including exact equality `lo == 0.2`.
- **NOT_EVALUABLE** if `n < 100` or the lower bound is missing or non-finite.

No ITERATE arm is registered for this gate. The revision-term partial, single-control partials, the raw Spearman, and the held-out-vs-screen correlations are **co-headlines or sensitivities**. They do not change the call.

## Windows (same definitions as the parent `wpp-tfr-error-table` product)

Signed error: `e = forecast − realized` (positive = fertility over-forecast).

Universe: UN locations with numeric `country_code` < 900 in `/workspace/lab/i10_fertility_rebound/data/wpp_vintages_tfr_medium_long.csv.gz` (countries and areas, not regional aggregates). A country enters the pair if both windows have a forecast and a realized value.

- **Past, F1:** e(WPP **2017** medium-variant `proj` of **2015-2020**), realized = mean of WPP 2024 annual `est` years **2016, 2017, 2018, 2019, 2020**.
- **Future, F2:** e(WPP **2019** medium-variant `proj` of **2020-2025**), realized = mean of WPP 2024 annual `est` years **2021, 2022, 2023** (3-year mean, partial, COVID-affected).

**Held-out-not-held-out lesson (2026-11-18):** F2's realized years 2021–2023 were not used in F1 or in the parent screen (S1 realized 2011–2015, S2 realized 2016–2020). F1 shares S2's realized years. That is disclosed, not repaired in the primary pair. The official script rebuilds both errors from the feeder; it does not read `lookup.csv` or `heldout_pairs.csv`.

**Already seen, disclosed, not the official call:** parent held-out raw Spearman of e_F1 vs e_F2 was 0.7398, bootstrap 95% CI [0.6496, 0.8122], n = 200, B = 5000, seed 20261119. The official run recomputes the raw Spearman with the same B and seed on the primary analytic sample (which may drop countries missing recency).

## Shared-realized-revision co-headline (lesson 2026-11-18 SHIP)

Both windows are scored against WPP 2024 estimates. A later revision that shifts a country's level moves both errors. The **co-headline** is the partial Spearman of e_F1 and e_F2 controlling for the **revision term**: (WPP 2024 2016–2020 annual mean) minus (WPP 2022 5-year estimate of 2015-2020), same bootstrap B and seed as the primary.

**Already seen post-hoc, disclosed:** parent post-hoc partial ρ given the revision term was 0.6031 [0.4646, 0.7171] (B = 2,000, seed 1, n = 200); Spearman of the revision term with e_F1 was −0.5855 and with e_F2 was −0.5883. The official co-headline recomputes these with B = 5,000 and seed 20261119. The already-seen figures are not the official numbers and do not set the call.

Sensitivities (not the call): recency-only partial; TFR-level-only partial; triple partial (recency + TFR level + revision term).

## Held-out vs screen correlation (must be reported)

Screen windows, already scored in the parent product against WPP 2024 annual estimates:

- **S1:** WPP 2010 `proj` of 2010-2015, realized mean 2011–2015.
- **S2:** WPP 2015 `proj` of 2015-2020, realized mean 2016–2020.

The official script emits Spearman(e_F1, e_S2), Spearman(e_F1, e_S1), Spearman(e_F2, e_S2), and Spearman(e_F2, e_S1) on countries with both series. **Already seen:** Spearman(e_F1, e_S2) = 0.945 (n = 200). If any of these correlations has absolute value **≥ 0.7**, the run flags `not_independently_held_out` for that pair. The flag is reported; it does not change the primary call.

## Recency (data quality)

**As-of date:** 1 July 2019, the mid-year conventional date at the WPP 2019 vintage. **ASSUMPTION:** this is not a publication date independently opened in this run; it is a labeled mid-year convention.

For each country, take every census date parsed from the opened UNSD “Census dates for all countries” page (1990, 2000, 2010, 2020, and 2030-round cells, plus mid-round / housing-census continuation rows) and every included DHS survey date parsed from the opened DHS Program “Available Datasets” page. Keep dates **on or before** 2019-07-01. `years_since = (as_of − last_date).days / 365.25`.

**Census date parsing (frozen):**

- Missing (`-`, empty) and **planned / unconfirmed** cells (the entire cell is parenthetical or bracketed: `(...)`, `(2026)`, `(11 August 2031)`, `[2023]`) are dropped.
- Markers `(P)`, `(H)`, and numeric footnotes are stripped; a housing-census `(H)` date is still a census date (labeled choice).
- A date range uses the **end** date.
- Month-only strings use day **15**. Year-only strings use **30 June**. A year-span with no month (e.g. `1985-1989`) uses **31 December** of the last year. These day conventions are labeled assumptions.
- The typo `Octoer` on the opened UNSD page is read as October.

**Included DHS types (frozen):** Standard DHS, Interim DHS, and Continuous DHS only. SPA, MIS, AIS, mortality, and special surveys are excluded. **ASSUMPTION:** the listing's type label is used as published; a survey is dated at **30 June of the ending year** of its label (`2017-18` → 2018-06-30; `1999-00` → 2000-06-30). Fieldwork month is not on the opened listing.

**Matching:** source names are normalized (accents stripped, punctuation collapsed) and mapped to WPP `country_code` via every spelling in the feeder, plus a frozen alias table in `src/depth_g0/match_names.py`. Recency is stored by country code, not by a single WPP name string.

**WPP code remap (frozen):** if a normalized name's latest-vintage code differs from an earlier vintage's code, the earlier code is rewritten to the latest. This applies to WPP 2010 **Sudan** (code 736) → later **729**. South Sudan (728) is a different normalized name and is not remapped. The mapping is emitted.

**Missing recency:** countries in the F1/F2 universe with no census or included DHS dated on or before as-of are **dropped** from the primary sample. No imputation from predecessor entities (for example, Netherlands Antilles dates are not assigned to Curaçao). The count dropped is emitted. If remaining `n < 100`, the call is NOT_EVALUABLE.

**Tie-break:** if a census and a DHS fall on the same day, `last_source` is recorded as `census`.

## Bootstrap and seed

Country bootstrap, B = **5,000**, seed **20261119** (`numpy.random.default_rng`), resample countries with replacement, **recompute ranks and residualization on each draw**. 95% CI = the 2.5 and 97.5 percentiles with NumPy's linear interpolation (`np.percentile`). The same B and seed are used for the raw Spearman and for every registered partial.

## Code-enforced blindness

No future-window (F2) signed error is computed, written, or printed until `MANIFEST.sha256` verifies. `depth_g0.wpp_io.future_window_frame` raises `BlindnessError` unless `official_unlocked()` is true. `scripts/run_official.py --official` refuses (exit 3) if the manifest is missing or does not verify; without `--official` it refuses (exit 2). Outcome-blind OC and unit tests do not call the unlocked F2 path on real outcomes. The official script does not read the parent product's packaged error CSVs.

Presence counts (forecasts and realized series exist) and past-window / screen / revision-term construction are allowed before the hash because they do not form e_F2.

## Manifest

`scripts/write_manifest.py` writes `MANIFEST.sha256` as full-file SHA-256 of **PREREG.md** and every regular file under **src/**, **scripts/**, and **tests/** (excluding `__pycache__`). Data, outputs, and the manifest file itself are not hashed. The official run verifies every listed hash and emits the SHA-256 of the manifest file bytes as `manifest_hash`. No edits to hashed files after the manifest is written.

## Outcome-blind operating characteristic

Before the official run, `scripts/run_oc.py` simulates synthetic panels (n = 200, two Gaussian covariates, residual correlation on a grid {0, 0.2, 0.3, 0.4, 0.5, 0.6}, n_reps = 200, inner B = 1,000, seed 20261119) and reports Monte Carlo P(GO) / P(KILL) under the registered `decide()` rule, plus a **Wald approximation** P(GO) with SE = 1/sqrt(n−3). The OC **does not load or compute F2 errors**. OC numbers are recorded in `outputs/oc.json` and RESULTS.md; they are not written back into this PREREG after the hash.

## Unit tests

Must include, and must pass before the official run:

- `decide()` **best-case passes** (including `lo == 0.2` → GO) and **near-miss fails** (`lo == 0.199` → KILL), plus null KILL and NOT_EVALUABLE.
- Partial Spearman recovers a known residual correlation; bootstrap is seed-reproducible.
- Census and DHS parsers: range end dates, planned cells skipped, `Mayotte` not parsed as month May, mid-round dates (`12-26 August 2011`) are not countries and do not swallow the next country, Standard/Continuous DHS included, SPA/MIS excluded.
- Recency uses the latest pre-as-of date (Kenya 2019 census after as-of is ignored).
- Official path refuses without a verified manifest; `future_window_frame` refuses when locked.
- Manifest lists PREREG + src + scripts + tests and not data/ or outputs/.

## Emissions (every number the official script prints)

Verdict; primary partial ρ, CI, n, B, seed; raw Spearman ρ and CI; recency-only, TFR-only, revision, and triple partials with CIs; Spearman of the revision term with e_F1 and e_F2; held-out vs screen Spearmans and the ≥0.7 flags; n dropped for missing recency; years-since and TFR-level summaries; last-source counts; census and DHS parse counts; unmatched source names; presence counts; code remap; as-of date; manifest hash; `future_errors_loaded`; CPU seconds.

## Sources actually opened this run (cite only these)

- `https://unstats.un.org/robots.txt` — `Disallow: /wiki/` only. The census-dates path is not disallowed.
- `https://dhsprogram.com/robots.txt` — disallows `/data/zips`, `/hiv_data`, `/spa_data`, `/gps_data`, `/cfide`. The listing used is not disallowed.
- `https://api.dhsprogram.com/robots.txt` — `Disallow: /rest/dhs/`. **The DHS REST API is not used.**
- `https://unstats.un.org/unsd/demographic-social/census/censusdates/` — HTTP 200, page title “Census dates for all countries,” last update 03 February 2026, all rounds 1990–2030. Saved at `data/sources/unsd_censusdates.html`.
- `https://unstats.un.org/unsd/demographic-social/census/` — index, HTTP 200, used only to confirm the census-dates path. The older `censusdates.htm` URL returns 404 and is not a source.
- `https://dhsprogram.com/data/available-datasets.cfm` — HTTP 200, the survey list used. Saved at `data/sources/dhs_available_datasets.html`.
- `https://dhsprogram.com/methodology/survey-search.cfm` and `https://dhsprogram.com/Countries/` — opened, HTTP 200, not the parsed survey list.
- WPP medium-variant TFR vintages already on disk: `/workspace/lab/i10_fertility_rebound/data/wpp_vintages_tfr_medium_long.csv.gz` (vintages 2010, 2012, 2015, 2017, 2019, 2022, 2024; `kind` proj/est). No new population.un.org fetch is required for this gate.

## Assumptions (complete list)

1. As-of date is 1 July 2019 (mid-year convention), not a WPP 2019 release date opened this run.
2. Month-only census dates use day 15; year-only dates use 30 June; monthless year-spans use 31 December of the last year.
3. DHS surveys are dated 30 June of the label's ending year.
4. Only Standard, Interim, and Continuous DHS count as fertility-relevant household surveys.
5. Housing-census `(H)` dates count; planned parenthetical/bracketed cells do not.
6. Countries with no pre-as-of census or included DHS are dropped, not imputed from predecessor territories.
7. TFR level is past-window realized TFR and also enters `e_F1`.
8. Name matching uses the frozen alias table plus every feeder spelling; unmatched territories that are not in the WPP country universe (Pitcairn, Norfolk Island, Svalbard and Jan Mayen Islands on the opened UNSD page) are logged and ignored.
9. A later WPP code for the same normalized name replaces an earlier code (Sudan 736 → 729).

## Wrong-reason artifacts this gate is built to address

- Persistence is only a **data-quality or TFR-level** composition effect (primary controls).
- Persistence is inflated by a **shared WPP 2024 revision** (co-headline partial).
- The “future” window is not independently realized (held-out vs screen correlations, already-seen F1–S2 of 0.945).

## What this gate is not

Not a claim that WPP is inaccurate. Not a public product. Not a test of a new window pair. Not an invitation to re-window, loosen the 0.2 threshold, or impute missing recency after seeing the official score.
