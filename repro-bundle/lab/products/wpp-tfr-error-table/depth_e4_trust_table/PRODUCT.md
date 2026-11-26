# E4: relative past-miss tier table (product artifact, not a test)

**Product:** `wpp-tfr-error-table` (internal only)
**Written:** 2026-11-19, America/New_York
**Status:** This is a **product table**, not an official hashed kill-test. The v1 E4 prereg (manifest `dccf9cf557006bbcc091d8e5c8e268b272acafaa90864c6e446d8c93fbc5a768`) is withdrawn as a test. There is no `decide()`, no GO/KILL, and no official run of the 2021–23 window.

## What it is

A country list of **relative past-miss tiers** built from **past-only** information:

- Past error `|e_F1|`: WPP 2017 medium forecast of 2015–2020 versus the mean of WPP 2024 annual estimates 2016–2020.
- Tiers are terciles of that |e| (tier 1 = smaller past miss; ties at a cut go to the lower-numbered tier).
- Every error is **against WPP 2024 estimates**.
- Identifying columns: name, UN country code, ISO3, UN area, forecast, realized, signed and absolute past error, tier, label, WPP 2019 80% PI width for 2020–2025, realized source, tier rule.

The builder **does not score the 2021–23 window** (the same window E1 already scored in aggregate). The official-run token remains in `wpp_io`: real-feeder errors for years 2021–2023 still refuse unless that token is set. The product path never sets it.

## This is a secondary analysis of a seen window

E1 already scored WPP 2019 forecasts of 2020–25 against WPP 2024 estimates for 2021–23 in aggregate (raw |e| Spearman 0.517; width-controlled partial 0.531 [0.408, 0.639], n = 200). The table is a tercile coarsening of that already-seen association, labelled **in-sample**. It is not a test of a new unseen window.

## In-sample performance (already seen; not a new result)

Cite these figures next to the table. Do not recompute a tier-versus-|e_F2| Spearman on the E1 window.

- **E1 association** (continuous, same window, not independent of this table): raw Spearman 0.517; partial 0.531 [0.408, 0.639], n = 200, against WPP 2024 estimates.
- **S1→S2 tier analogue** (screen pair, also already seen): Spearman of |e_S1| terciles with |e_S2| was **0.361 [0.233, 0.480]**, n = 195, against WPP 2024 estimates. Mean |e| was monotone across those tiers (0.155 < 0.214 < 0.392). E1-window monotonicity is also in-sample and is **not computed** in this product build.

## Wording bans

Tiers are **relative past-miss ranks** against WPP 2024 estimates. Not a claim that a forecast is accurate, that a country is to be trusted absolutely, or that WPP is inaccurate. Do not say “trust this country” without “relative” and the realized source.

## Artifacts

- `outputs/trust_table.csv` — the country table
- `outputs/trust_table_meta.json` — cuts, n, and the in-sample citations
- packaged copy: `../src/tfr_lookup/data/trust_tiers.csv`
- CLI: `tfr-lookup --dump-tiers` and the relative past-miss tier line on a country lookup
- Future validation (unhashed, not run): `VALIDATION_FUTURE_WPP.md`

Build with: `cd depth_e4_trust_table && OMP_NUM_THREADS=1 nice -n 19 python3 scripts/build_trust_table.py`
