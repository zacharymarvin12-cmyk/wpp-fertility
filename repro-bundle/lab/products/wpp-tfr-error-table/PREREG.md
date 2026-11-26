# wpp-tfr-error-table — pre-registration (frozen before any held-out run or build)

**Written:** 2026-11-18 8:37:23 AM EST (America/New_York). This file is hashed **after** every Critic FIX from `REVIEW_SPEC.md` (2026-11-18) was written into `SPEC.md` and into this file. Do not edit the held-out windows, realized rules, universe, seeds, pass/kill lines, or the ITERATE constraints after looking at a held-out score. SHA-256 is recorded in `PREREG.sha256` at the same moment.

**$0**, local only, no outreach, no contact. No held-out errors, correlations, or tercile ρ are computed in this pass. No package is built in this pass.

**Spec:** `SPEC.md`. **Screen (not held-out):** `SCREEN.md`, written 2026-11-18 8:33:17 AM EST, sha256 `e14726a251bc1354921ee78f18b644ba42f888ccf20c83d6ad12d6b733512fa3`. Screen result (ρ = 0.4784, 95% CI [0.3364, 0.6023], n = 194, seed 20261118) used all 194 countries and is **not** the held-out test below.

## README-plan (first paragraph of any README)

This is an internal, $0 lookup of period-matched, horizon-specific signed TFR forecast errors from UN World Population Prospects medium-variant revisions. A public per-country accuracy page already exists: TopDown Econ, “WPP Projection Accuracy” (https://topdownecon.com/wpp-accuracy), which reports MAPE pooled across 16 revisions (1992–2024). This artifact does not claim to be first, is not an external product, and does not claim that WPP is inaccurate.

## Universe and signed error (fixed; the ITERATE branch may not change these)

- **Universe:** UN locations with numeric `country_code` < 900 in `/workspace/lab/i10_fertility_rebound/data/wpp_vintages_tfr_medium_long.csv.gz` (countries and areas, not regional aggregates ≥ 900). A country is included in a pair if both windows of that pair have a forecast and a realized value.
- **Forecast:** WPP medium-variant `kind=proj` 5-year TFR from the named vintage and period label.
- **Signed error:** `e = forecast − realized` (positive = fertility over-forecast).
- An **ITERATE** may not change the realized rule or the universe, and may not shop new windows.

## Shared-realized confound (disclose)

Both errors in a tested pair that use WPP 2024 annual estimates as realized TFR subtract the **same later revision**. A WPP 2024 revision to a country’s level shifts both errors the same way. This confound is disclosed; it is not removed from the primary call.

## Held-out forward window (replaces withdrawn T1/T2; not computed this pass)

The pre-FIX T1/T2 pair (WPP 2012 → 2010-15 and WPP 2017 → 2015-20, realized 2011–15 and 2016–20) is **withdrawn**. Those forecasts were near-copies of the screen’s S1/S2 and reused the same realized years, so T1–T2 could not fail independently.

**Primary held-out pair** (does last window’s error predict the next one?):

- **F1:** e(WPP **2017** → **2015-2020**), realized = mean of WPP 2024 annual `est` years **2016, 2017, 2018, 2019, 2020**.
- **F2:** e(WPP **2019** → **2020-2025**), realized = mean of WPP 2024 annual `est` years **2021, 2022, 2023** (3-year mean).

**Disclosures, fixed now:**
- F2’s realized window is **partial** (three years, not five).
- F2 is **COVID-affected**.
- 2023 is the last WPP 2024 estimate year (2024 is `proj` and is not used).
- F1 **shares S2’s realized years** (2016–2020, WPP 2024 estimates). F2’s realized years (2021–2023) were not used in the screen.

**Data-on-disk confirmation this pass (presence only; no errors computed):** the feeder file contains WPP 2017 `proj` 2015-2020 and WPP 2019 `proj` 2020-2025 (201 countries with a numeric TFR each) and WPP 2024 `est` for every year 2016–2023 (237 countries). The intersection with both forecasts and both realized series present is 200 countries. The forward window **is on disk**.

## Metric, seed, and decision lines (same lines and seed as the pre-FIX SPEC)

- Spearman rank correlation of F1 and F2 signed errors across countries in the universe.
- Country bootstrap 95% CI, B = 5,000, seed **20261119**.
- **Pass:** CI lower bound ≥ 0.3.
- **KILL:** CI upper bound < 0.3.
- **ITERATE once** if the CI **contains** 0.3: ship only with a `weak_guide` flag and the thin-margin numbers in the README; do not shop new windows; **do not change the realized rule or the universe**; a second inconclusive call is **KILL**.
- Do not compute F1, F2, or this ρ until this file is hashed and a later build exists.

## TFR-tercile ρ (descriptive; pre-registered; not computed this pass)

On the held-out pair, split countries into terciles of F1 realized TFR (mean of WPP 2024 estimates 2016–2020). In each tercile, report Spearman ρ of F1 vs F2 signed errors, same B = 5,000 and seed 20261119. **Any tercile whose CI contains 0.3** is flagged `weak_guide`. This table does not change the primary pass/kill call except through that flag.

## Descriptive re-score on each vintage’s own later estimates (does not affect the call)

To probe the shared-realized confound, re-score the **screen** pair (not the held-out call) using later estimates from vintages other than 2024, already on disk:

- For the S1 period (2010-2015): use WPP **2017** `est` of **2010-2015** (5-year label; 201 countries present in the feeder file).
- For the S2 period (2015-2020): use WPP **2022** `est` of **2015-2020** (5-year label; 236 countries present).

Report whether signed-error Spearman ρ of (WPP 2010 → 2010-2015 vs WPP 2017 est) against (WPP 2015 → 2015-2020 vs WPP 2022 est) survives relative to the screen result. **Disclosure only; it does not change the held-out or screen call.** Do not compute this in this pass.

## Wording bans

No “first” claim (TopDown Econ already publishes a per-country table). No external claim (internal $0 artifact only). No claim that “WPP is inaccurate.” Safe line, until a held-out number exists: “Across 194 countries, WPP medium-variant TFR forecast errors in 2010-15 and 2015-20 ranked moderately alike (Spearman 0.48, 95% CI 0.34–0.60), measured against WPP 2024 estimates; held-out confirmation is pending.”
