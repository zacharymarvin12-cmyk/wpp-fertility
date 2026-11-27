# Predictability of UN World Population Prospects TFR Forecast Errors, against WPP 2024 Estimates

**Zachary Marvin**  
19 November 2026 (America/New_York)  
Paper and figures: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code in this package: [MIT](https://opensource.org/licenses/MIT). Copyright © 2026 Zachary Marvin.

This note records pre-registered and secondary tests of whether UN *World Population Prospects* (WPP) medium-variant total fertility rate (TFR) forecast errors persist from one vintage to the next, **against WPP 2024 estimates**. It is not a claim that WPP is inaccurate, not a public product, and not a policy recommendation.

**Review status.** Parent signed-error table: internal reproducibility check (accepted), 18 November 2026. Gate zero: official GO; output independently reproduced in an internal reproducibility check (not a full result review). E1: internal reproducibility check (accepted, GO). E2: internal reproducibility check (accepted; `E1_ROBUST_TO_VINTAGE`). E3: internal reproducibility check (accepted; descriptive, no verdict). E4 is an in-sample product table, not a test; it has not been validated on an unseen window (validation planned on a future WPP release; Section 3.6).

## Abstract

> Across 200 countries, how far the UN's 2017 fertility projections for 2015–20 missed (against WPP 2024 estimates) strongly predicted how far its 2019 projections for 2020–25 missed in 2021–23 (partial Spearman 0.53, 95% CI 0.41–0.64), even after accounting for the width of the UN's own 80% uncertainty interval, which on its own did not rank countries by future miss size.

> E1's result did not depend on which earlier UN forecast defined past error: in all four alternative vintage pairs, past miss size still predicted 2021–23 miss size after accounting for the UN's own uncertainty width (partial Spearman 0.38–0.71, every 95% CI lower bound at or above 0.24; same 2021–23 window as E1, against WPP 2024 estimates, so a robustness check rather than an independent replication).

> On the same 2021–23 window, the pattern was clear in Africa, Asia and Latin America and the Caribbean (partial Spearman 0.59–0.76), but not detectable in Europe (0.14, 95% CI −0.21 to 0.45, n=39), where misses were smaller and more uniform; the areas differed more than chance would suggest (permutation p=0.002), though per-area samples are small.

E2, E3, and the E4 in-sample labels are **secondary analyses of a seen window** — the same 2021–23 window as E1 (seen in aggregate). They are not tests of a new unseen window. Every error in this note is a gap **against WPP 2024 estimates**, not against an independent vital-statistics series.

## 1. Introduction

The United Nations Department of Economic and Social Affairs (UN DESA) publishes WPP estimates and projections, including TFR, in successive vintages. A public pooled-MAPE page already exists (TopDown Econ, “WPP Projection Accuracy”). This note does not claim to be first. Novelty is only that the associations reported here were not found in the opened sources listed in Section 5.

The laboratory previously built an internal per-country lookup of signed TFR forecast errors, measured against WPP 2024 estimates. The parent result, on signed errors (not the E1 absolute-error partial), is:

> Among 200 countries, UN WPP medium-variant TFR errors in 2015-20 and 2020-25 (partial), both measured against WPP 2024 estimates, ranked alike (Spearman 0.74, 95% CI 0.65–0.81); part of this reflects a shared later revision (0.60 after adjusting, post-hoc), and against independent later estimates an earlier pair ranked only weakly alike (0.22).

Do not substitute this 0.74 signed figure for the E1 |e| partial 0.53 below.

A pre-registered gate-zero test then asked whether past signed TFR forecast error still ranks with future signed error after controlling for years since the last census or included DHS and for the TFR level, against WPP 2024 estimates. The official call is GO; output independently reproduced in an internal reproducibility check (not a full result review). The following wording is taken from the official results file and is not stronger than that file:

> Past signed TFR forecast error still ranks with future error after the registered quality and TFR-level controls (partial ρ 0.70, CI-lo 0.60). The shared-revision co-headline remains positive (0.60, CI-lo 0.46). This is gate zero only, internal paper groundwork, not a claim that WPP is inaccurate, and not a public product. F1 is not independently held out from screen S2 (ρ = 0.95); F2's realized years are new.

The primary DEPTH question (E1) is whether absolute miss size, |e|, persists after accounting for the width of the UN's own 80% prediction interval, against WPP 2024 estimates. E2 asks whether that leftover persistence depends on which earlier vintage defines past error; E3 describes variation across UN areas; E4 packages a tercile of past |e| as an in-sample product table. E2, E3, and E4 reuse the same 2021–23 window that E1 already scored in aggregate. They are labeled throughout as secondary analyses of a seen window, not as tests of a new unseen window, and E2 is robustness rather than an independent replication.

## 2. Data and methods

**Universe and error definition.** The universe is UN locations with a numeric `country_code` less than 900 that have both the relevant forecast and realized series. Sudan code 736 is remapped to 729. The E1, E2, and E4 panels have n = 200 countries. Signed error is forecast minus realized, **against WPP 2024 estimates**. Absolute error |e| is the absolute value of that gap. F2 compares a five-year period forecast to a three-year realized mean; that period-length level gap is not itself forecast error.

**Windows (against WPP 2024 estimates unless an own-vintage re-score is labeled as such).**

- **F1** (past): WPP 2017 medium-variant projection of 2015–2020, realized as the mean of WPP 2024 annual estimates for 2016–2020.
- **F2** (future): WPP 2019 medium-variant projection of 2020–2025, realized as the mean of WPP 2024 annual estimates for 2021–2023 (partial; COVID-era fertility). F2's realized years were not used in the parent screen; F1 shares the screen pair's S2 realized years (2016–2020).
- The already-seen screen analogue used in E1 and E4 is the S1→S2 pair, with the E1 width control evaluated as log(WPP 2015 80% width for 2015–2020), against WPP 2024 estimates.

**Width control.** The primary E1 covariate, also used in E2 and E3, is log of the WPP 2019 80% TFR prediction-interval width for 2020–2025, taken from the on-disk CRAN *wpp2019* extract. Those intervals come from the WPP probabilistic TFR method (Alkema et al., 2011). Coverage of the intervals is not tested in this note.

**Revision term.** The shared-revision covariate is the WPP 2024 estimate (2016–2020 annual mean) minus the WPP 2022 estimate of 2015–2020. Revision-controlled partials remain positive in the official samples, but that does not make the realized source independent: both windows' realized values still come from one WPP 2024 release.

**Recency (gate zero).** Years since the last census or included DHS, as of 2019-07-01, were parsed from the opened UN Statistics Division census-dates page (last update 03 February 2026) and the DHS Program “Available Datasets” page. The DHS REST API was not used. Four countries in the F1/F2 universe of 200 had no census or included DHS dated on or before that as-of date and were dropped from the gate-zero primary sample (n = 196): China, Taiwan Province of China; Curaçao; Lebanon; and Western Sahara. Predecessor dates were not imputed.

**Estimands and uncertainty.** Unless noted, the association is a Spearman rank correlation, or a partial Spearman given the named covariates (years since the last census or included DHS, and TFR level, for gate zero; log width, and optionally the revision term, for E1–E3). Official confidence intervals are country-bootstrap percentile intervals, B = 5,000, seed 20261119, with ranks recomputed in each draw. A parent post-hoc revision partial uses B = 2,000 and seed 1, and is labeled post hoc.

**Decision rules.** Gate zero: KILL if the country-bootstrap 95% CI lower bound on the signed partial is less than 0.2 (minimum n = 100); the official call is GO. E1: KILL if the CI lower bound on the |e| partial given log width is less than 0.1; the official call is GO. Equality of the lower bound with the line is not a KILL. A KILL, or a wide CI that includes small values, means the pre-registered relationship of at least the stated size was not shown at this n, not “no persistence.” E2 is a downgrade-only robustness panel for E1 on the same 2021–23 window as E1 (seen in aggregate): at least three of four evaluable pairs GO yields `E1_ROBUST_TO_VINTAGE` and does not upgrade E1. E3 has no verdict word. E4 is not a test.

**Blindness-incident disclosure (verbatim from `REVIEW_E1_PLAN.md` / `RESULTS_E1.md`):** During v2 test development an in-memory F2 computation ran once before the final hash; no values were displayed, saved or used, and no registered choice changed afterward.

## 3. Results

### 3.1 Parent signed-error table (internal reproducibility check: accepted)

The parent safe line is quoted in Section 1. Exact official figures, all against WPP 2024 estimates except the labeled own-vintage re-score, are as follows. The primary signed Spearman of e_F1 and e_F2 is 0.7398, 95% CI [0.6496, 0.8122], n = 200, B = 5,000, seed 20261119 (PASS; the pre-set pass line was CI-lo ≥ 0.3). A post-hoc partial Spearman given the 2022→2024 revision term is 0.60 [0.46, 0.72], n = 200, B = 2,000, seed 1. An own-vintage re-score of an earlier screen pair, against each vintage's own later estimates rather than WPP 2024, is 0.2152 [0.0554, 0.3606], n = 194. These three rounded figures are the 0.74, 0.60, and 0.22 in the parent safe line. They are signed-error results and are not the E1 |e| partial.

### 3.2 Gate zero (official GO; output independently reproduced in an internal reproducibility check, not a full result review)

After controlling for years since the last census or included DHS and for the TFR level, the official partial Spearman of past versus future signed TFR forecast error, against WPP 2024 estimates, is 0.7033, country-bootstrap 95% CI [0.6032, 0.7861], n = 196, B = 5,000, seed 20261119. The official call is GO (the KILL line was CI-lo < 0.2). An internal reproducibility check reproduced `official.json` identically on every key except timing (0.7033 [0.6032, 0.7861], n = 196). The raw Spearman is 0.7331 [0.6432, 0.8095], n = 196. The shared-revision co-headline is 0.5991 [0.4559, 0.7162], n = 196. Four countries were dropped for missing recency, as named in Section 2. The RESULTS wording quoted in Section 1 travels with this result.

### 3.3 E1 primary (internal reproducibility check: accepted, GO)

> Across 200 countries, how far the UN's 2017 fertility projections for 2015–20 missed (against WPP 2024 estimates) strongly predicted how far its 2019 projections for 2020–25 missed in 2021–23 (partial Spearman 0.53, 95% CI 0.41–0.64), even after accounting for the width of the UN's own 80% uncertainty interval, which on its own did not rank countries by future miss size.

Exact official figures, against WPP 2024 estimates, n = 200, B = 5,000, seed 20261119, are as follows. The primary partial Spearman of |e_F2| on |e_F1| given log(WPP 2019 80% width for 2020–2025) is 0.530978 [0.408298, 0.638456], SE = 0.05933. The official call is GO (the KILL line was CI-lo < 0.1). The raw |e| Spearman is 0.517057 [0.388623, 0.629317]. Reviewer confidence in the primary claim is HIGH.

Adding the revision term does not drop leftover persistence below the line: the |e| partial given log(width) and the revision term is 0.508679 [0.378003, 0.621178], n = 200. The qualifier did not fire. Reviewer confidence that this is “not an artifact of the shared WPP 2024 realized series” is MEDIUM. Both windows' realized values still come from one WPP 2024 release; keep “against WPP 2024 estimates” in every statement, and do not claim gaps against independent truth. The signed partial of e_F1 and e_F2 given the revision term (a co-headline, not the call) is 0.603135 [0.461919, 0.719185], n = 200.

The already-seen analogue, reported next to E1 as context and not as a second independent test, is the pre-run partial of |e_S1| versus |e_S2| given log(WPP 2015 80% width for 2015–2020), against WPP 2024 estimates: 0.326 [0.185, 0.455], n = 195, SE_boot = 0.06937. The reviewer treats E1 as replicating and strengthening a seen pattern (HIGH) and not as a first look.

The UN's 2019 80% prediction-interval width did not rank countries by future miss size in this window. The Spearman of |e_F2| with log(WPP 2019 80% width) is 0.008327, n = 200. A **post-hoc** country-bootstrap 95% CI is [−0.132271, 0.155554], SE = 0.073353, B = 5,000, seed 20261119. This is a supporting observation only (reviewer: MEDIUM). It is not a headline and not a calibration claim. Coverage was not tested. The caveats that travel with it are: one window; a five-year prediction interval mixed with a three-year realized mean; and COVID-era realized years. This note never says that WPP intervals are miscalibrated or calibrated on average.

### 3.4 E2: vintage robustness — secondary analysis of a seen window (internal reproducibility check: accepted)

This section is a **secondary analysis of a seen window**: the same 2021–23 window as E1 (seen in aggregate), against WPP 2024 estimates. It is robustness, not an independent replication.

> E1's result did not depend on which earlier UN forecast defined past error: in all four alternative vintage pairs, past miss size still predicted 2021–23 miss size after accounting for the UN's own uncertainty width (partial Spearman 0.38–0.71, every 95% CI lower bound at or above 0.24; same 2021–23 window as E1, against WPP 2024 estimates, so a robustness check rather than an independent replication).

The official call is `E1_ROBUST_TO_VINTAGE` (E1 is not downgraded). All four panel pairs GO (4/4), next to the Spearman of |e| between the 2017 and 2019 vintages of 2020–2025, 0.6936 [0.5869, 0.7798], n = 200. That 0.69 shows the pairs are not independent. The revision qualifier did not fire. Reviewer confidence is HIGH as robustness on a seen window.

Table 1 reports the width-controlled partial Spearmans, all n = 200, B = 5,000, seed 20261119, against WPP 2024 estimates. The lowest CI-lo is P3, 0.246.

**Table 1.** E2 panel: partial Spearman of later |e| on earlier |e| given log of the later vintage's 80% TFR prediction-interval width for 2020–2025, same 2021–23 window as E1 (seen in aggregate), against WPP 2024 estimates.

| Pair | Early vintage (forecast of 2015–2020) | Late vintage (forecast of 2020–2025) | Partial ρ | 95% CI |
|---|---|---|---:|---|
| P1 | 2015 | 2019 | 0.4368 | [0.3010, 0.5601] |
| P2 | 2015 | 2017 | 0.7109 | [0.6187, 0.7884] |
| P3 | 2012 | 2019 | 0.3804 | [0.2464, 0.5037] |
| P4 | 2012 | 2017 | 0.5329 | [0.4200, 0.6304] |

### 3.5 E3: area description — secondary analysis of a seen window (internal reproducibility check: accepted, no verdict)

This section is a **secondary analysis of a seen window**: the same 2021–23 window as E1 (seen in aggregate), against WPP 2024 estimates. There is no GO or KILL call.

> On the same 2021–23 window, the pattern was clear in Africa, Asia and Latin America and the Caribbean (partial Spearman 0.59–0.76), but not detectable in Europe (0.14, 95% CI −0.21 to 0.45, n=39), where misses were smaller and more uniform; the areas differed more than chance would suggest (permutation p=0.002), though per-area samples are small.

> In Europe, how large a country's past miss was did not detectably predict how large its next miss would be (n=39, wide CI), although misses tended to repeat in the same direction; European misses were also smaller and more uniform, which limits ranking.

Table 2 reports the official per-area |e| partials given log(WPP 2019 80% width for 2020–2025), and the revision-controlled partials, B = 5,000, seed 20261119, against WPP 2024 estimates. Reviewer confidence for the three large areas (n = 38–57, wide CIs, all three lower bounds well clear of zero) is MEDIUM. For Europe, confidence as a claim of absence is LOW. Never write “no persistence in Europe.” The Europe |e| CI includes 0.4, and the pre-registered minimum detectable effect (MDE) at this n is 0.48. The Europe revision-controlled partial, −0.2647 [−0.5435, 0.1043], n = 39, is reported and is not interpreted in sign.

**Table 2.** E3 large-area partial Spearmans of |e_F2| on |e_F1| given log width, same 2021–23 window as E1 (seen in aggregate), against WPP 2024 estimates.

| Area | n | \|e\| partial ρ [95% CI] | Revision-controlled partial [95% CI] |
|---|---:|---|---|
| Africa | 57 | 0.5960 [0.3710, 0.7592] | 0.5698 [0.3292, 0.7438] |
| Asia | 51 | 0.5879 [0.3642, 0.7529] | 0.5880 [0.3226, 0.7683] |
| Latin America and the Caribbean | 38 | 0.7572 [0.5488, 0.8811] | 0.7129 [0.4395, 0.8632] |
| Europe | 39 | 0.1392 [−0.2058, 0.4524], SE = 0.1720 | −0.2647 [−0.5435, 0.1043] |

The four large-area point partials differed more than chance would suggest under exchangeable area labels. The observed range is 0.6181 (0.1392 to 0.7572). The area-label permutation test gives p = 0.0020, B = 5,000, seed 20261119, n_primary = 200. Reviewer confidence is MEDIUM. The heterogeneity permutation also reflects between-area differences in the spread of |e| and PI width, not only differences in persistence. This is one test on a seen window. Per-area samples are small (pre-registered seen-pair MDEs 0.28–0.48). This note does not claim that the pattern holds in every region or that it is confined to Africa.

**Post hoc, descriptive, not a cause** (computed in a temporary copy during an internal reproducibility check; not in `official.json`): European misses were smaller and more uniform, which limits ranking. These figures describe miss sizes, not TFR levels, and are not presented as the cause of the weaker |e| ranking. Range restriction is a plausible reason the ranking is weaker; it is not proven. Past |e| IQR is 0.126 in Europe versus 0.18–0.29 elsewhere; future |e| IQR is 0.145 versus 0.27–0.34; Europe's 80% PI width has median 0.243 and IQR 0.020; the revision-term SD is 0.06 versus 0.12–0.16; the signed Spearman in Europe is 0.59. Leaving Europe out of the pooled partial raises it to 0.59; dropping Latin America and the Caribbean lowers it to 0.48.

### 3.6 E4: in-sample product table — not a test (in-sample, not validated on an unseen window)

**Status.** E4 is an in-sample product table, not a test; it has not been validated on an unseen window (validation planned on a future WPP release). The plan review (`REVIEW_E2_E4_PLAN.md`) accepted the product route and ruled the table no-go as a test. The figures in this subsection are taken from the product build and from already-seen E1 and screen-pair citations, which have already been reviewed.

This is a **secondary analysis of a seen window**, labelled in-sample. A tercile of past |e_F1| (against WPP 2024 estimates) is a coarsening of already-seen associations. The table does not score the 2021–23 window and is not a new unseen-window validation. This note does not report a new tier-versus-|e_F2| Spearman on the E1 window as validation.

The product table has n = 200 countries and cuts q1 = 0.1150, q2 = 0.2434 (67 / 66 / 67 countries in tiers 1, 2, and 3). Tier 1 is a smaller past miss. Tiers are relative past-miss ranks against WPP 2024 estimates, labelled in-sample. This is not a claim that a forecast is accurate, that a country is to be trusted absolutely, or that WPP is inaccurate.

In-sample citations only, both already seen and not independent of E1 or the parent screen: E1 raw Spearman 0.517 and width-controlled partial 0.531 [0.408, 0.639], n = 200, against WPP 2024 estimates; and the seen S1→S2 tier-versus-|e_S2| Spearman 0.361 [0.233, 0.480], n = 195 (means 0.155 < 0.214 < 0.392 on that analogue). E4's 0.361 is a screen-pair analogue, also already seen.

A validation plan on a future WPP release after 2024 (unhashed, not run; intended KILL line CI-lo < 0.1) is on file and is not a result.

## 4. Limitations

The following caveats travel with every result in this note.

1. **Shared WPP 2024 revision.** Every official error subtracts a realized value from the same WPP 2024 estimates release. Persistence is of forecast-versus-WPP-2024-estimate gaps, not gaps against independent vital statistics. The revision-controlled partials stay positive (gate zero 0.60 [0.46, 0.72], n = 196; E1 0.51 [0.38, 0.62], n = 200) but that does not make the realized source independent. Always write **against WPP 2024 estimates**.

2. **Secondary analyses of a seen window.** E1 already scored WPP 2019 → 2021–23 against WPP 2024 estimates in aggregate (raw 0.517; partial 0.531 [0.408, 0.639], n = 200). E2, E3, and the E4 in-sample labels are secondary analyses of a seen window — the same 2021–23 window as E1 (seen in aggregate). They are not tests of a new unseen window. E2 is robustness, not an independent replication (the 0.69 is reported next to the 4/4). E4's 0.361 is a screen-pair analogue, also already seen.

3. **Blindness-incident disclosure (verbatim from `REVIEW_E1_PLAN.md` / `RESULTS_E1.md`):** During v2 test development an in-memory F2 computation ran once before the final hash; no values were displayed, saved or used, and no registered choice changed afterward.

4. **Heterogeneity p is not only persistence.** The heterogeneity permutation also reflects between-area differences in the spread of |e| and PI width, not only differences in persistence.

5. **KILL means not shown.** A KILL (or a wide CI that includes small values) means the pre-registered relationship of at least the stated size was not shown at this n, not “no persistence.” The E1/E2 line is 0.1 on the |e| partial; gate zero's line was 0.2 on the signed partial. Equality of the lower bound with the line is not a KILL. Do not write “no persistence in Europe.”

6. **No calibration claim for width.** The near-zero Spearman of PI width with future |e| (0.008, post-hoc CI [−0.13, 0.16], n = 200) is descriptive only. Coverage was not tested. Nothing here says WPP intervals are miscalibrated or calibrated on average.

Other limits that travel with the result: a single fresh realized window (2021–23, COVID-era fertility); no causal mechanism is identified; novelty is “not found in the opened sources,” not a systematic literature claim; E3 per-area samples are small (MDE 0.28–0.48); F1 is not independently held out from screen S2 (signed ρ ≈ 0.95; they share 2016–2020 realized years). E4 is in-sample, not validated on an unseen window. This note is not a public product, a policy recommendation, or a statement that a country or forecast is to be trusted, or not, absolutely.

## 5. Data sources and reproducibility

Cite only sources that were opened and documented. Local paths are the copies actually used.

- UN DESA, *World Population Prospects 2024*, home page: https://population.un.org/wpp/ (opened; official estimates and projections, not a realized-error table). Licence stated in the methodology and summary reports: CC BY 3.0 IGO.
- UN DESA, WPP 2024 annual demographic indicators, medium variant (ISO3 and realized TFR): https://population.un.org/wpp/assets/Excel%20Files/1_Indicator%20(Standard)/CSV_FILES/WPP2024_Demographic_Indicators_Medium.csv.gz — local copy in this package: `repro-bundle/lab/i10_fertility_rebound/data/raw/WPP2024_Demographic_Indicators_Medium.csv.gz`.
- UN DESA, WPP 2024 Methodology: https://population.un.org/wpp/assets/Files/WPP2024_Methodology.pdf.
- On-disk WPP medium-variant TFR vintage feeder used to score errors: `repro-bundle/lab/i10_fertility_rebound/data/wpp_vintages_tfr_medium_long.csv.gz` (vintages 2010, 2012, 2015, 2017, 2019, 2022, 2024; `kind` proj/est). Built from official WPP / CRAN wpp extracts already on disk; no new population.un.org fetch was required for the official DEPTH runs.
- CRAN *wppYYYY* packages (probabilistic TFR intervals and `UNlocations`), extracted at `repro-bundle/lab/i10_fertility_rebound/data/wpp_old/`: WPP 2010, https://cran.r-project.org/src/contrib/wpp2010_1.2-0.tar.gz; WPP 2012, https://cran.r-project.org/src/contrib/wpp2012_2.2-1.tar.gz; WPP 2015, https://cran.r-project.org/src/contrib/wpp2015_1.1-3.tar.gz; WPP 2017, https://cran.r-project.org/src/contrib/wpp2017_1.2-3.tar.gz; WPP 2019, https://cran.r-project.org/src/contrib/wpp2019_1.1-1.tar.gz (`UNlocations.txt` used for area names).
- UN Statistics Division, “Census dates for all countries” (gate-zero recency): https://unstats.un.org/unsd/demographic-social/census/censusdates/ (opened HTTP 200, last update 03 February 2026). Saved at `depth_gate0/data/sources/unsd_censusdates.html`.
- The DHS Program, “Available Datasets” (gate-zero recency): https://dhsprogram.com/data/available-datasets.cfm (opened HTTP 200). Saved at `depth_gate0/data/sources/dhs_available_datasets.html`. The DHS REST API was not used (`https://api.dhsprogram.com/robots.txt` disallows `/rest/dhs/`).
- Alkema, L., et al. (2011), *Demography* 48:815–839 (WPP probabilistic TFR / prediction-interval method), opened on disk (`data/raw/lit/alkema2011.txt`).
- Existing public per-country MAPE page (prior art, **not** a source of this paper's errors): TopDown Econ, “WPP Projection Accuracy,” https://topdownecon.com/wpp-accuracy (pooled MAPE across 16 revisions, 1992–2024). This project does not claim to be first.

Reproduction snapshot: `repro-bundle/lab/products/wpp-tfr-error-table/`. Official numbers and hashes used in this note:

| Analysis | Official result file | `official.json` or equivalent | sha256 of the official JSON (or product meta) | Manifest digest |
|---|---|---|---|---|
| Parent signed-error table | `RESULTS.md` | `outputs/heldout.json`; post-hoc `outputs/posthoc.json` | see those files (parent run of 18 November 2026) | `PREREG.sha256` = `f35d861383c56aad20d9995827122253baa48e676334101e79c8d612d672d3b7` |
| Gate zero | `depth_gate0/RESULTS.md` | `depth_gate0/outputs/official.json` | `65a055f8a185caa97a8acc4edcb571e53b872d89dd3254cadf92e435b68f4344` | `89c2cb81495422f7b74ff24e2d2ea2de97d6e9248717a9db56c88ce69fce42cd` |
| E1 | `depth_e1/RESULTS_E1.md` | `depth_e1/outputs/official.json`; post-hoc width CI `depth_e1/outputs/posthoc_width_vs_abs_e_F2.json`; seen analogue `depth_e1/outputs/se_boot.json` | `18c95bb47e541191c55f88ceae15293d676d4959ba5a7e16333b88178e5a50ba` | v2 `90bb04bf6f86d5c728686fab941f76fbbda0dc2c55d8daec8b1c57c9f2f8279a` |
| E2 | `depth_e2_vintages/RESULTS_E2.md` | `depth_e2_vintages/outputs/official.json` | `2404219ca71191f612e91be959083ba95be2dba795966ebf1b1b72273a14bbbf` | v2 `226f3475d9f0a49f3ec38e732f2c7324c6f66821d8f7c8d7dc2f403f8ca99127` |
| E3 | `depth_e3_regions/RESULTS_E3.md` | `depth_e3_regions/outputs/official.json` | `d48f0856a8c336e1ac6371684856d70a919104cded7f72e341aa8e18d0b604be` | v2 `21d107b924cae31f6494e7b9394905afab121e204d41da69c836dd49d75a86c2` |
| E4 (product build; in-sample, not validated on an unseen window) | `depth_e4_trust_table/PRODUCT.md` | `depth_e4_trust_table/outputs/trust_table_meta.json`; table `depth_e4_trust_table/outputs/trust_table.csv` | (product meta, not an official test JSON) | v1 manifest superseded; no live official lock |

Independent reviews (in the reproduction snapshot): `REVIEW_RESULT.md` (parent); `REVIEW_E1_RESULT.md`; `REVIEW_E2_E3_RESULT.md`; plan-only `REVIEW_E2_E4_PLAN.md`. Reproducing E1 (and the descriptive recency strata) requires the sibling `depth_gate0/` tree. A number-by-number trace of every figure in this file is in `paper/NUMBER_CHECK.md`.

This note itself is `paper/PAPER.md` in this package.

## 6. Post-hoc addendum: TFR-level baseline (seen window)

This section is a post-hoc addendum (25 November 2026). It does not change E1's frozen call or wording, and it is not an independent replication: it scores the same 2021–23 window already scored by E1 (WPP 2019 forecasts for 2021–23, against WPP 2024 estimates). The TFR level known at forecast time is L19 (WPP 2019 `est`, 2015–2020), not the realized WPP 2024 level. Authority: `depth_e5_level_baseline/outputs/official.json` (sha256 `a2f1d611e79f3ad28a3b7b6ccbc8b4d59485bbf8259a5ac9d05ce850def4a4a8`). PREREG `a77a82da…` + A1. n = 200, 0 excluded, B = 5000, seed 20261119. Call: GO. Standalone files (PREREG, AMENDMENTS, src, tests, and official.json) remain in `depth_e5_level_baseline/`. Secondaries (c) and (d) stay in that folder.

Registered GO wording (verbatim from `depth_e5_level_baseline/RESULTS.md` and official.json `wording`):

> Past miss size still predicted future miss size after accounting for both the UN's own uncertainty width and the TFR level known at forecast time (partial rho 0.53 [0.41, 0.64]; post-hoc addendum, seen window).

Reviewer-accepted safe line, as a gloss (verbatim; E5 result check, 25 November 2026, 2:17 PM ET):

> Post-hoc, on the same seen window: adding the TFR level known at forecast time leaves E1's |e| persistence unchanged (partial ρ 0.53 [0.41, 0.64]); level alone barely ranks future miss size (ρ 0.04).

**Table 3.** E5 TFR-level baseline, same seen window. Authority: `depth_e5_level_baseline/outputs/official.json`.

| Quantity | Estimate | 95% CI | n / call |
|---|---|---|---|
| Partial |e| given log width + L19 | 0.530 | [0.406, 0.638] | 200; GO |
| ρ(past |e|, future |e|) | 0.517 | — | 200 |
| ρ(L19, future |e|) | 0.039 | — | 200 |
| Paired Δ = past − level | +0.478 | [+0.312, +0.637] | PAST_BETTER |
