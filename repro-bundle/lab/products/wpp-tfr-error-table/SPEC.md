# SPEC: wpp-tfr-error-table (country TFR forecast error, WPP medium variant)

**Status:** FIX applied (Critic `REVIEW_SPEC.md`, 2026-11-18); specs and PREREG only; **no build, no held-out computation this pass.** **Date:** 2026-11-18, America/New_York. **Owner:** Product Lead. **Feeder:** `/workspace/lab/i10_fertility_rebound/` (vintage file on disk). Not a revival of I10’s rebound-vs-persistence test (that loop was **PIVOT**). **Internal $0 artifact only.** Nothing public; no external claim.

## README-plan (first paragraph; also the first paragraph of any later README)

This is an internal, $0 lookup of period-matched, horizon-specific signed TFR forecast errors from UN World Population Prospects medium-variant revisions. A public per-country accuracy page already exists: TopDown Econ, “WPP Projection Accuracy” (https://topdownecon.com/wpp-accuracy), which reports MAPE pooled across 16 revisions (1992–2024). This artifact does not claim to be first, is not an external product, and does not claim that WPP is inaccurate.

## Target user (internal)
Demographers, journalists, and planning staff who already use UN WPP medium-variant fertility for pensions, schools, poverty denominators, or climate scenarios. Headcount of *this table’s* users is unknown; do not infer it from WPP’s user base. Demand for this lookup is unshown.

## Problem
WPP is revised every two years, but a reproducible, horizon-specific, period-matched signed TFR error (forecast − later estimate) is not in the official release. A pooled “accuracy” number hides countries whose last complete window was off by half a child or more. A per-country lookup is useful only if that error **persists** into the next window.

## Demand evidence (pages opened; use ≠ demand for this table)
- UN WPP 2024 home, https://population.un.org/wpp/ (opened): official estimates 1950–present and projections to 2100 for 237 countries or areas. No realized-error table on that page.
- World Bank, “Do you have data on population projections?”, https://datahelpdesk.worldbank.org/knowledgebase/articles/114931-do-you-have-data-on-population-projections (opened): WB projections “mainly based on” UN WPP medium variant, ~200 economies, to 2050.
- World Bank (Dec 2024), *Population Estimates and Projections for the World Bank: Technical Note* (PDF opened): WPP is the source for “roughly two thirds” of WDI economies; “medium scenario projections of UN WPP are directly used” where WB uses WPP estimates; WB population figures are denominators for per capita GNI (lending terms) and poverty counts.

These show WPP medium fertility is an input to widely used series. They are **not** requests for this lookup.

## Best existing tools, and the gap
- **TopDown Econ, “WPP Projection Accuracy”**, https://topdownecon.com/wpp-accuracy (opened): a public per-country table of **MAPE pooled across 16 revisions (1992–2024)** plus a TFR bias tag. Grey; method not documented (`i10_fertility_rebound/LIT_BRIEF.md`). Critic (2026-11-18) judged this gap **thin but enough for an internal $0 artifact**, not for a “first” claim or any external claim.
- Official WPP Excel/CSV/API (opened via the WPP home page): forecasts and estimates, not errors.
- Papers (Alkema et al. 2011; NBER WP 35824): validation of methods, not a shippable lookup.

## Feasibility
High and already on disk: `i10_fertility_rebound/data/wpp_vintages_tfr_medium_long.csv.gz` (WPP 2010, 2012, 2015, 2017, 2019, 2022, 2024). Local CPU, $0. Realized values are later WPP *estimates*, not independent vital-statistics actuals (disclose). Presence-only check this pass (no errors computed): WPP 2017 `proj` 2015-2020 and WPP 2019 `proj` 2020-2025 are on disk (201 countries each); WPP 2024 annual `est` years 2016–2023 are on disk (237 countries; 2023 is the last estimate year; 2024 is `proj`); WPP 2017 `est` of 2010-2015 and WPP 2022 `est` of 2015-2020 are on disk.

## Cheap-kill result (frozen; not the held-out test)
`SCREEN.md` written 2026-11-18 8:33:17 AM EST, sha256 `e14726a251bc1354921ee78f18b644ba42f888ccf20c83d6ad12d6b733512fa3`, **before** ρ was computed. Successive near-term windows, 194 countries: Spearman ρ of signed errors = **0.4784**, 95% CI **[0.3364, 0.6023]** (B = 5,000, seed 20261118). **GO** (CI-lo ≥ 0.3). Margin is thin. Descriptive only: |e| ρ CI contains 0.3; mean signed error flipped from −0.10 (S1) to +0.03 (S2). That screen used **all** 194 countries and is **not** the held-out success test below.

## Shared-realized confound (disclose)
Both the screen windows and the held-out forward window subtract **WPP 2024 estimates** as realized TFR, so a WPP 2024 revision to a country’s level shifts both errors in a pair the same way. This is pre-registered as a confound, not removed.

**Descriptive re-score (does not affect the call):** re-score the screen pair using each vintage’s own later estimates already on disk — WPP **2017 estimates of 2010-2015** (for the S1 period) and WPP **2022 estimates of 2015-2020** (for the S2 period) — and report whether ρ survives. Do not compute this until after the PREREG is hashed and the held-out rule below has been run or waived only as written. Disclosure only.

## Success metric (held-out forward window; frozen in `PREREG.md`; not run this pass)
The T1/T2 pair in the pre-FIX SPEC is **withdrawn**: those forecasts were near-copies of S1/S2 and reused the same realized years, so T1–T2 could not fail independently.

**Replacement, data confirmed on disk (presence only):**
- F1: e(WPP **2017** → **2015-2020**), realized = mean of WPP 2024 annual estimates **2016–2020**.
- F2: e(WPP **2019** → **2020-2025**), realized = mean of WPP 2024 annual estimates **2021–2023** (3-year mean).

Disclosures, fixed now: F2’s realized window is **partial** (three years, not five); it is **COVID-affected**; 2023 is the last WPP 2024 estimate year; F1 **shares S2’s realized years** (2016–2020, WPP 2024). F2’s realized years (2021–2023) were not used in the screen.

Same universe as the screen (numeric `country_code` < 900; a country is in if both windows have a forecast and a realized value). Signed error `e = forecast − realized`. Spearman, country bootstrap B = 5,000, seed **20261119**. **Pass:** CI-lo ≥ 0.3. **KILL:** CI-upper < 0.3. Do not compute F1/F2 until `PREREG.md` is hashed and a package exists. Cold-README: a *non-builder* lab agent looks up one country in ≤15 minutes.

**TFR-tercile ρ (descriptive, pre-registered):** on the held-out pair, split countries into terciles of F1 realized TFR (2016–2020, WPP 2024) and report Spearman ρ of F1 vs F2 signed errors in each tercile, same B and seed. Any tercile whose CI **contains 0.3** gets a `weak_guide` flag. This table does not change the primary pass/kill call except through that flag.

## Pre-set kill criteria (explicit ITERATE branch)
- **KILL** if held-out CI-**upper** < 0.3.
- **ITERATE once** if the held-out CI **contains** 0.3: ship only with a `weak_guide` flag and the thin-margin numbers in the README; do not shop new windows; **the iterate may not change the realized rule or the universe**; a second inconclusive call is **KILL**.
- **KILL** a wording claim that “WPP is inaccurate,” or any “first” claim, or any external (public, hosted, or advertised) claim. TopDown exists; this remains internal only.
- Strongest cheap alternative: TopDown’s pooled MAPE page. A glossary or a re-download of WPP without period-matched signed errors must not pass.

## Smallest MVP (after hashed PREREG and a later build approval)
Internal CSV + `wpp-tfr` CLI + README wrapping the i10 vintage file (no fork). The README **begins with the README-plan paragraph above** (TopDown named first). Columns: country, codes, vintage, period, forecast TFR, realized TFR (source vintage), signed error, |error|, sample size rule. Persistence numbers, the shared-realized confound, forward-window disclosures, tercile `weak_guide` flags, and wording rules in the README and CLI. No web app, no hosting, nothing public.

**Safe line (Critic, 2026-11-18; held-out still pending):** “Across 194 countries, WPP medium-variant TFR forecast errors in 2010-15 and 2015-20 ranked moderately alike (Spearman 0.48, 95% CI 0.34–0.60), measured against WPP 2024 estimates; held-out confirmation is pending.”
