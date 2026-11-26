# Cheap-kill screen — wpp-tfr-error-table

**Rule written:** 2026-11-18 8:33:17 AM EST (America/New_York), **before** any persistence coefficient or country-error census is computed. **$0**, local only, no outreach. Feeder: `/workspace/lab/i10_fertility_rebound/` (WPP vintage file already on disk). This is a product screen, not a revival of I10's rebound hypothesis (that loop was **PIVOT**).

## Candidate
An offline, reproducible lookup of UN World Population Prospects (WPP) **medium-variant TFR forecast error by country**, period-matched and horizon-specific, with a persistence gate. Intended users: demographers, journalists, and planning staff who already use WPP for pensions, schools, and climate scenarios.

## Prior art (opened this pass, before the persistence run)
- UN WPP home: https://population.un.org/wpp/ — official estimates and projections, not a realized-error table.
- TopDown Econ, "WPP Projection Accuracy": https://topdownecon.com/wpp-accuracy (opened). A public per-country table of **MAPE pooled across 16 revisions (1992–2024)** for TFR, births, population, and life expectancy, plus a TFR bias tag (Over/Mixed/Under). Grey / method not documented (already noted in `i10_fertility_rebound/LIT_BRIEF.md`). This **is** a per-country error lookup. A product survives only if it has a gap TopDown does not fill: **reproducible, vintage-and-horizon-specific signed error, a downloadable CSV/CLI, and a pre-registered persistence test** so a "this country is usually over-forecast" line is justified. If persistence fails, KILL the per-country table (aggregates-only is not a separate MVP in this screen).
- i10 prior art also opened earlier by Scout: NBER WP 35824, Alkema et al. 2011 validation, WPP methodology. Those are papers, not a shippable lookup.

## Held-out / period-match constraint (bill-line lesson)
Data for both forecast windows and their realized TFRs **must already be on disk**. Realized values are WPP 2024 **estimates** (kind=`est`, annual, through 2023). Do not score a forecast window that is still a WPP 2024 projection (2024 onward). No new UN archive fetch is required for this screen.

## Persistence test (written before the run)

**Universe:** UN locations with numeric `country_code` < 900 in `i10_fertility_rebound/data/wpp_vintages_tfr_medium_long.csv.gz` (countries and areas, not regional aggregates ≥900). A country is included if both windows have a forecast and a realized value.

**Realized TFR** for a UN 5-year label `YYYY-(YYYY+5)`: mean of WPP 2024 annual estimates for calendar years `YYYY+1` through `YYYY+5` (e.g. 2015-2020 → 2016–2020). Those years are estimates in WPP 2024 (2020 is `est`; 2024 is `proj` and is not used).

**Forecast:** WPP medium-variant `kind=proj` 5-year TFR from the named vintage, same period label.

**Signed error:** `e = forecast − realized` (positive = fertility over-forecast).

**Windows (both fully realized, successive near-term 5-year forecasts):**
- S1: WPP **2010** forecast of **2010-2015**, vs realized 2011–2015.
- S2: WPP **2015** forecast of **2015-2020**, vs realized 2016–2020.

**Metric:** Spearman rank correlation of S1 and S2 signed errors across countries, with a country bootstrap 95% CI (B = 5,000, seed 20261118).

**Decision (TAF-style, fixed now):**
- **KILL** the per-country product if the CI **upper** bound is **< 0.3**.
- **GO** (to a SPEC) if the CI **lower** bound is **≥ 0.3**.
- **INCONCLUSIVE / no SPEC this pass** if the CI contains 0.3 (neither GO nor KILL). Do not shop windows after seeing ρ.

A 5–10-year-ahead pair (WPP 2010 → 2015-2020, which is fully realized) has no second fully-realized partner on this disk (WPP 2015 → 2020-2025 is only realized through 2023). It may be logged as descriptive and must not change the call.

## Other kill lines
- **KILL** if a documented, downloadable, horizon-specific signed-error table with a stated method is found at prior-art time (TopDown's undocumented pooled MAPE is not that table).
- No ITERATE around a failed persistence CI-upper < 0.3 by changing windows after the fact.

## What this screen is not
Not a test of I10's rebound rule vs persistence (already **PIVOT**). Not a claim that "WPP is inaccurate." Wording, if later shipped, is "one realized error at this country and horizon," same discipline as the TAF table.
