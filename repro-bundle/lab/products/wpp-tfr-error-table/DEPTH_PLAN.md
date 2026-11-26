# DEPTH plan — predictability of UN WPP TFR forecast errors (after gate zero)

**Written:** 2026-11-19, America/New_York. Internal only. $0, free public data, `nice -n 19`, single-core, outside `cpu.lock`.
**Status (updated 2026-11-19, afternoon ET):** Gate zero is GO. E1 is **ACCEPT GO** (manifest v2 `90bb04bf…`; official ran once; see `depth_e1/RESULTS_E1.md` and `REVIEW_E1_RESULT.md`). The body below is the original E1 plan as written before that run. Remaining DEPTH items: after Critic's REVISE of the E2–E4 v1 plans, E2 and E3 were hashed **v2**, run once, and **ACCEPT** (see `REVIEW_E2_E3_RESULT.md`). E4 is a **product table** (not a test), labelled in-sample. See the E2–E4 section at the end of this file.

Gate-zero result (already run): after controlling for years since the last census or included DHS and for the TFR level, the partial Spearman of e_F1 vs e_F2 was 0.7033 [0.6032, 0.7861], n = 196. That is not re-estimated here.

## The E1 question (strongest cheap baseline)

A demographer’s first objection to “past error still predicts future error” is that the **UN’s own probabilistic projection intervals already widen** for exactly the countries that were hard to forecast. Those intervals are the WPP 80% and 95% TFR prediction intervals from the Bayesian hierarchical TFR model (Alkema et al. 2011; used in official WPP probabilistic products from the 2012 revision onward).

**E1 test:** does past |error| add out-of-sample skill for future |error| **after controlling for the UN PI width** at the same horizon as the future forecast?

- **KILL** if that skill is not there: if the country-bootstrap 95% CI lower bound on the partial Spearman is **< 0.1**.
- **GO** otherwise (including `lo == 0.1`).

## Feasibility — not a plan blocker

On-disk CRAN `wpp*` packages under `/workspace/lab/i10_fertility_rebound/data/wpp_old/` were opened (package `DESCRIPTION` and the `tfrproj*` text tables). No new population.un.org fetch was required. `https://population.un.org/robots.txt` (followed, Crawl-delay 10; the on-disk path was used anyway).

| Vintage | 80%/95% TFR PIs in the package? | TFR PI period grid | Usable as a forecast PI for F2 (realized 2021–2023)? |
|---------|----------------------------------|--------------------|------------------------------------------------------|
| WPP **2010** | **No.** Only `tfrprojMed` / High / Low (±½ child variants). | 2010-2015, … | No PIs. |
| WPP **2012** | Yes: `tfrproj80l/u`, `tfrproj95l/u`. | Starts **2010-2015** | The 2012 vintage predates 2021, but the future *forecast* being scored is the WPP **2019** medium projection of 2020-2025, so 2012 PIs are the wrong vintage. |
| WPP **2015** | Yes, same objects. | Starts 2015-2020 | Same vintage mismatch. |
| WPP **2017** | Yes. | Starts 2015-2020 (includes 2020-2025) | Same vintage mismatch. May be a sensitivity (longer-horizon 2017 PIs of 2020-2025), not the primary width. |
| WPP **2019** | Yes. | Starts **2020-2025** | **Yes.** Period-matched to the F2 forecast (WPP 2019 `proj` of 2020-2025). The 2019 vintage predates the F2 realized years 2021–2023. |
| WPP 2022 / 2024 | Later packages exist (and 2022 files are partly on disk) | Annual and 5-year forms | **No** for this test: those vintages do not predate the 2021–2023 realized window. |

**Primary PI (frozen in E1_PREREG.md):** WPP **2019** 80% TFR prediction-interval width for the **five-year period 2020-2025**, `width_80 = tfrproj80u − tfrproj80l`, control = `log(width_80)` (natural log). All 201 countries with `country_code < 900` in the 2019 tables have `width_80 > 0` (min 0.232, median 0.447, max 0.686). The 95% width for the same period is a registered sensitivity.

**Presence intersection (no error subtraction):** the F1/F2 universe with both forecasts and both realized series present is 200 countries; all 200 have a positive WPP 2019 80% width for 2020-2025. Planned **n = 200**.

This is **not** a plan blocker: PIs exist for the vintage whose future errors use new realized outcomes (WPP 2019 → 2020-2025, realized 2021–2023).

**Labeled limitation:** the published PI is for the five-year period 2020-2025, while F2 realized TFR is the three-year mean of WPP 2024 annual estimates for 2021–2023 (same period-length gap already disclosed on the parent product). E1 uses the UN’s published 5-year PI, not a 3-year interval the UN did not publish in the 2019 package.

## Estimand, headlines, and what is dropped

- **Primary:** partial Spearman of **future |e_F2|** on **past |e_F1|**, controlling for `log(WPP 2019 80% TFR PI width, 2020-2025)`. Country bootstrap, B = 5,000, seed 20261119, percentile CI. Same F1/F2 window definitions as gate zero and the parent product. F2’s realized years 2021–2023 were not used in F1 or in the screen.
- **Co-headline (shared-revision lesson):** partial Spearman of **signed** e_F1 and e_F2 given the WPP 2024 (2016–2020 mean) minus WPP 2022 5-year 2015-2020 revision term, same B and seed. Already seen post-hoc / gate-zero official as about 0.60 [0.46, 0.72]; the E1 script will re-emit it and will not use it as the call.
- **Sensitivities, not the call:** 95% PI width; recency-only and TFR-level controls from gate zero; triple / revision-plus-width partials on |error|.
- **Dropped from every headline:** the non-independent **e_F1 / e_S2** pair (Spearman 0.95; F1 shares S2’s 2016–2020 realized years). It may be logged as a diagnostic flag, never as a held-out or E1 result. F2 vs S1 / F2 vs S2 may be logged the same way; they are not headlines.

## Power screen (run first; outcome-blind)

`tools/power_screen.py generic` was run under `nice -n 19` **before** any E1 future-window error was computed.

- Planned n = 200. SE = 1/sqrt(n − 4) = 1/sqrt(196) = **0.071429** (Fisher-z / rank-correlation Wald SE at ρ = 0, one control).
- **MDE (2.8 × SE) = 0.200.** CI half-width (1.96 × SE) = 0.140.
- Against the registered line **0.1**, the tool reports factor **2.00** and verdict **RESCOPE** (suggested line_for_mde = 0.2). Factor equals the tool’s default max rescope factor of 2; it is not KILL-UNDERPOWERED.
- Under the **registered** rule (GO iff CI-lo ≥ 0.1), a separate Wald simulation with the same SE and the tool’s `branch_probs` (seed 20261116, 10,000 draws) gives P(GO) ≈ 0.0002, 0.025, 0.294, 0.803, 0.990, 1.00 at true partial ρ = 0, 0.1, 0.2, 0.3, 0.4, 0.5. The point estimate needed for lo ≥ 0.1 is 0.24. Eighty-percent power under this rule is near a true partial of about 0.30, not 0.10.

The Lead’s KILL line (**CI-lo < 0.1**) is **kept** in E1_PREREG.md as assigned. The power-screen RESCOPE is disclosed for Critic; we are not widening the line to 0.2 in v1. A post-CLEAR threshold change would be a hashed v2 amendment **before** any official run.

## Prior art (only sources opened this pass)

No opened source already shows country-level persistence of TFR forecast errors **beyond UN PI width**. Closest work evaluates **average PI calibration** or **ex-post accuracy**, not the E1 partial.

1. **Alkema, L., Raftery, A. E., Gerland, P., Clark, S. J., Pelletier, F., Buettner, T., and Heilig, G. K. (2011).** “Probabilistic Projections of the Total Fertility Rate for All Countries.” *Demography* 48:815–839. Opened: on-disk `.../data/raw/lit/alkema2011.txt` (PDF also on disk). This is the Bayesian hierarchical TFR model behind WPP probabilistic TFR PIs. Out-of-sample projections from 1975–1980 and from 1990–1995 are described as “reasonably well calibrated,” with some overprediction in later periods. Table 3 reports MSE and the share of left-out UN estimates above/below the 80% and 95% PIs (e.g., from 1975–1980, 1980–1985: 0.11 above and 0.11 below the 80% PI; by 1995–2000, 0.07 above and 0.21 below). This is **pooled coverage**, not a test of whether a country’s past |error| predicts its future |error| after controlling for PI width. Full-text search of the opened file: no hits on persist / past error.

2. **Raftery, A. E., Li, N., Ševčíková, H., Gerland, P., and Heilig, G. K. (2012).** “Bayesian probabilistic population projections for all countries.” *PNAS* 109(35):13915–13921. doi:10.1073/pnas.1211452109. Opened: `https://pmc.ncbi.nlm.nih.gov/articles/PMC3435191/` (HTTP 200), after `https://pmc.ncbi.nlm.nih.gov/robots.txt` (Allow `/articles/`). Out-of-sample validation for 159 countries, 1990–2010 (model fit on 1950–1990): TFR MARE 0.123, SAPE 1.16, **80% PI coverage 72%, 95% PI coverage 87%** (Table 1). Intervals were slightly too narrow on average. Again, average coverage / dispersion, not residual persistence given width. Full-text search of the opened page: 0 hits on persist, previous error, autocorrel, or past error.

3. **Raftery, A. E., Alkema, L., and Gerland, P. (2014).** “Bayesian Population Projections for the United Nations.” *Statistical Science* 29(1):58–68. Opened: on-disk `.../data/raw/lit/raftery2014.txt`. Describes the UN implementation and reports that “the projection intervals were reasonably well calibrated” in earlier work. No country-level residual-persistence-given-width test in the opened file.

4. **Keilman, N. (1997).** “The Accuracy of the United Nation’s World Population Projections.” Statistics Norway Documents 97/4, March 1997. Opened: `https://www.ssb.no/a/histstat/doc/doc_199704.pdf` (HTTP 200), after `https://www.ssb.no/robots.txt` (the histstat path is not disallowed). Ex-post comparison of UN projections from the 1950s–1980s with outcomes 1950–1990, for seven major regions and a few large countries, on total population, age structure, and crude birth and death rates — **before** probabilistic TFR PIs existed. Accuracy improved over time (better base populations; less surprising fertility decline). Long-term (10–15 year) crude birth-rate errors were “still at a relatively high level up to the period 1980-85,” with regional heterogeneity. Full-text search of the extracted PDF text: 0 hits on persist, autocorrel, serial, or prediction interval. This is the Keilman-type ex-post evaluation opened here; it does not test skill beyond PI width.

5. **United Nations, Department of Economic and Social Affairs, Population Division (2024).** *World Population Prospects 2024: Methodology of the United Nations population estimates and projections.* UN DESA/POP/2024/DC/NO.10, July 2024. Opened: on-disk `.../data/raw/meth.txt` (and the accompanying methodology PDFs in the same folder). The report describes the probabilistic TFR model and 80%/95% intervals. A full-text search for forecast error, projection error, MAPE, mean absolute error, and “persistence of error” did not find an ex-post evaluation of previous WPP TFR forecast errors or a persistence-beyond-width test (the only “accuracy of the” hit in that search was about age reporting in censuses). Negative claim recorded against that search of the opened file.

**Closest prior art:** Alkema et al. (2011) and Raftery et al. (2012) on **out-of-sample calibration of the same class of TFR / population PIs**. They ask whether intervals have the right average coverage, not whether leftover country-level |error| remains predictable after width is controlled. That is the novelty gap E1 is built to close — or to kill.

A later paper that already ran this exact residual-persistence test would still be a novelty risk; none of the files opened in this pass did.

## Process (lean)

1. E1_PREREG.md is at this product root. Implementation and tests live in `depth_e1/`.
2. Manifest **v1** hashes E1_PREREG.md plus `depth_e1` src, scripts, and tests (full-file sha256). DEPTH_PLAN.md is not in the hashed set.
3. Unit tests (decide() best-case / near-miss, blindness, manifest) are run after the hash. **The official E1 path is not run.** No future-window error is computed.
4. If Critic requires changes, re-hash as **v2** with a logged diff **before** any official run. No rescue after a first official score.
5. Code-enforced blindness: `future_window_frame` / |e_F2| refuses until the manifest verifies.

## Assumptions (also in the prereg)

As-of and recency conventions from gate zero apply only to sensitivities that use them. Primary E1 does not drop the four countries that lacked pre-2019 census/DHS recency. TFR PI width is the published 5-year 2020-2025 80% width, even though realized F2 is a 3-year mean. `log` is the natural log. WPP 2010 Sudan code 736 is remapped to 729, as in gate zero, if that feeder path is used.


---

## Remaining DEPTH items (E2–E4) — v2 accepted; official E2 and E3 run once

Critic's 2026-11-19 plan review (`REVIEW_E2_E4_PLAN.md`) blocked all three v1 plans: the 2019→2021–23 window was already scored in aggregate by E1 (raw |e| Spearman 0.517; partial 0.531 [0.408, 0.639], n=200), so none of them is a test of a new unseen window. Each is labelled a **secondary analysis of a seen window** (“same 2021–23 window as E1 (seen in aggregate)”). All errors are **against WPP 2024 estimates**. Official E2 and E3 then ran once and were **ACCEPT** (`REVIEW_E2_E3_RESULT.md`), with the wording fixes below applied to RESULTS (hashed files untouched). E4 is not an official test and was not run as one.

The official-run token remains: real-feeder errors for 2021–2023 require a verified manifest **and** the token; a verifying manifest alone does not unlock.

### E2 v2 — downgrade-only robustness panel for E1 (`depth_e2_vintages/`)

This is **robustness**, not an independent replication, on the same 2021–23 window as E1 (seen in aggregate), against WPP 2024 estimates. Official call: `E1_ROBUST_TO_VINTAGE` (E1 is not downgraded). All four panel pairs met the 0.1 line (4/4 GO); next to that 4/4, the Spearman of |e| between the WPP 2017 and WPP 2019 forecasts of 2020–2025 is **0.69 [0.59, 0.78]**, n = 200, so the pairs are not independent. Per-pair partials 0.38–0.71, every 95% CI above 0.25. Do not write “replicated across vintages.”

**Critic's safe line (verbatim):** "E1's result did not depend on which earlier UN forecast defined past error: in all four alternative vintage pairs, past miss size still predicted 2021–23 miss size after accounting for the UN's own uncertainty width (partial Spearman 0.38–0.71, every 95% CI above 0.25; same 2021–23 window as E1, against WPP 2024 estimates, so a robustness check rather than an independent replication)."

- Manifest v2: `226f3475d9f0a49f3ec38e732f2c7324c6f66821d8f7c8d7dc2f403f8ca99127`. Official ran once, 2026-11-19 14:37:23–14:37:55 EST (America/New_York). official.json sha256 `2404219ca71191f612e91be959083ba95be2dba795966ebf1b1b72273a14bbbf`. Results: `depth_e2_vintages/RESULTS_E2.md`.

### E3 v2 — descriptive area heterogeneity, no verdict (`depth_e3_regions/`)

Secondary analysis of a seen window (same 2021–23 window as E1, seen in aggregate), against WPP 2024 estimates. No verdict word. Per-area partials with CIs, plus one area-label permutation heterogeneity test (range of the four large-area point partials, B = 5,000, seed 20261119). Never write “no persistence in Europe.”

**Critic's safe line (verbatim):** "On the same 2021–23 window, the pattern was clear in Africa, Asia and Latin America and the Caribbean (partial Spearman 0.59–0.76), but not detectable in Europe (0.14, 95% CI −0.21 to 0.45, n=39), where misses were smaller and more uniform; the areas differed more than chance would suggest (permutation p=0.002), though per-area samples are small."

**Europe wording (verbatim):** "In Europe, how large a country's past miss was did not detectably predict how large its next miss would be (n=39, wide CI), although misses tended to repeat in the same direction; European misses were also smaller and more uniform, which limits ranking."

The heterogeneity permutation also reflects between-area differences in the spread of |e| and PI width, not only differences in persistence.

**Post-hoc descriptive note (Critic, /tmp copy; not a cause):** Europe's misses were smaller and more uniform (past |e| IQR 0.126 vs 0.18–0.29 elsewhere; future |e| IQR 0.145 vs 0.27–0.34; 80% PI width IQR 0.020; signed Spearman 0.59). Say this about miss sizes, not TFR; range restriction is a plausible reason the |e| ranking is weaker, not a proven cause. Report the Europe revision-controlled partial −0.26 [−0.54, 0.10] and do not interpret the sign.

- Manifest v2: `21d107b924cae31f6494e7b9394905afab121e204d41da69c836dd49d75a86c2`. Official ran once, 2026-11-19 14:38:00–14:38:22 EST (America/New_York). official.json sha256 `d48f0856a8c336e1ac6371684856d70a919104cded7f72e341aa8e18d0b604be`. Results: `depth_e3_regions/RESULTS_E3.md`. Diff: `E3_V1_TO_V2.diff`.

### E4 — product table, not a test (`depth_e4_trust_table/`)

v1 is withdrawn as a kill-test (`MANIFEST_v1_SUPERSEDED.sha256`, digest `dccf9cf557006bbcc091d8e5c8e268b272acafaa90864c6e446d8c93fbc5a768`). The table is a past-only tercile of |e_F1| against WPP 2024 estimates (tier 1 = smaller past miss), labelled **in-sample** on a seen window. It does not score 2021–23 errors. In-sample citations: E1 association 0.517 raw / 0.531 [0.408, 0.639] partial, n=200; S1→S2 tier analogue Spearman **0.361 [0.233, 0.480]**, n=195. Not a new unseen-window validation.

- Artifacts: `depth_e4_trust_table/outputs/trust_table.csv`, `outputs/trust_table_meta.json`, packaged `src/tfr_lookup/data/trust_tiers.csv`, `PRODUCT.md`.
- Unhashed, unrun validation on a future WPP release, with KILL line CI-lo < 0.1: `VALIDATION_FUTURE_WPP.md`.
