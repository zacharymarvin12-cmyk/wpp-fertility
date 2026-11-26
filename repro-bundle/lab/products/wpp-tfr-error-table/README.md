This is an internal, $0 lookup of period-matched, horizon-specific signed TFR forecast errors from UN World Population Prospects medium-variant revisions. A public per-country accuracy page already exists: TopDown Econ, “WPP Projection Accuracy” (https://topdownecon.com/wpp-accuracy), which reports MAPE pooled across 16 revisions (1992–2024). This artifact does not claim to be first, is not an external product, and does not claim that WPP is inaccurate.

**Headline:** Measured against WPP 2024 estimates, 2015-20 and 2020-25 (partial) errors ranked alike (ρ 0.74, CI 0.65–0.81); about half of that alignment tracks the shared 2024 revision (partial ρ 0.60 [0.47, 0.72] after removing it, post-hoc); against each vintage's own later estimates, the 2010s pair ranked only weakly alike (ρ 0.22, CI 0.06–0.36).

It looks up a country's *realized* signed errors (`forecast − realized`; positive = fertility over-forecast) from four already-scored windows in the lab's frozen table. Every row names its realized source (WPP 2024 est). It is not a live WPP revision, not an accuracy rating, and not a public product.

**Internal only.** Do not publish, open a public repo, or make a "first" claim. Any outside use goes through Lead Innovator. $0: no paid APIs, no signup.

## Wording (required)

- Say: "Measured against WPP 2024 estimates, 2015-20 and 2020-25 (partial) errors ranked alike (ρ 0.74, CI 0.65–0.81); about half of that alignment tracks the shared 2024 revision (partial ρ 0.60 [0.47, 0.72] after removing it, post-hoc); against each vintage's own later estimates, the 2010s pair ranked only weakly alike (ρ 0.22, CI 0.06–0.36)."
- Never: "this country's WPP forecast is inaccurate," and never "WPP is inaccurate."
- Each row is a single realized error (n=1) at that country and horizon, not that country's accuracy.
- No "first" claim. Name TopDown Econ when describing prior art.

## Held-out result (primary call)

The pre-registered held-out pair (PREREG.md, sha256 `f35d861383c56aad20d9995827122253baa48e676334101e79c8d612d672d3b7`, seed 20261119, B = 5,000) is:

- **F1:** WPP 2017 → 2015-2020, realized = mean of WPP 2024 annual estimates 2016–2020.
- **F2:** WPP 2019 → 2020-2025, realized = mean of WPP 2024 annual estimates 2021–2023 (3-year mean).

Spearman ρ of signed errors = **0.7398**, country-bootstrap 95% CI **[0.6496, 0.8122]**, n = 200. The CI lower bound is above the pre-set pass line of 0.3, so the call is **PASS**. Status: **SHIP (internal), 2026-11-18**, with the headline numbers above (do not lead with 0.74 alone).

**What F2 is not.** F2 compares a 5-year period forecast to a 3-year realized mean. That period-length level gap is not itself forecast error. F2's realized window is partial, COVID-affected, and stops at 2023 (the last WPP 2024 estimate year).

**F2 carries the only new information.** F1 is a later forecast of the same 2015-20 window as the screen's S2, realized on the same years. F1 signed errors correlate 0.945 with screen e_S2 (n = 200). Do not read the held-out ρ as two fully independent realized windows.

## Shared-realized confound (disclosure; does not change the call)

Both errors that use WPP 2024 estimates as realized TFR subtract the **same later revision**. A 2024 revision to a country's level shifts both errors the same way. This confound is not removed from the primary call.

A descriptive re-score of the **screen** pair against each vintage's own later estimates — WPP 2017 `est` of 2010-2015 and WPP 2022 `est` of 2015-2020, using those **5-year labels, not annual means** — gave Spearman ρ = **0.2152**, 95% CI **[0.0554, 0.3606]**, n = 194. That is weaker than the screen result against a shared WPP 2024 series (ρ = 0.4784, CI [0.3364, 0.6023], n = 194). This is a disclosure only; it does not change the held-out or screen call.

**Post-hoc checks** (disclosure only; see RESULTS.md): the 2022→2024 revision term has Spearman ρ −0.59 with both e_F1 and e_F2. Partial ρ of e_F1 and e_F2 given that term is 0.60 [0.47, 0.72]. Re-scoring F1 against the WPP 2022 estimate of 2015-20 gives ρ 0.57 with e_F2.

## TFR-tercile flags (`weak_guide`)

On the held-out pair, countries were split into terciles of F1 realized TFR. Any tercile whose CI contains 0.3 is flagged `weak_guide`. Observed (same seed and B; descriptive only):

| Tercile | n | ρ | 95% CI | weak_guide |
|---|---:|---:|---|---|
| low | 66 | 0.6994 | [0.5473, 0.8098] | no |
| mid | 67 | 0.6825 | [0.4807, 0.8338] | no |
| high | 67 | 0.7987 | [0.6546, 0.8893] | no |

No tercile triggered the flag.

## Install and use

```bash
pip install -e /workspace/lab/products/wpp-tfr-error-table
tfr-lookup KOR
tfr-lookup 410
tfr-lookup --name "Republic of Korea"
tfr-lookup --dump-csv tfr_errors.csv
tfr-lookup --csv-path
```

`--csv FILE` reads a table written by `--dump-csv` (or the packaged CSV). The packaged file is also at `src/tfr_lookup/data/lookup.csv`. Every CSV and CLI row names its realized source (WPP 2024 est). The CLI prints a one-line confound note.

Windows in the table:

| Window | Vintage → period | Realized (WPP 2024 est) | Role |
|---|---|---|---|
| S1 | 2010 → 2010-2015 | mean of 2011–2015 | screen (not held-out) |
| S2 | 2015 → 2015-2020 | mean of 2016–2020 | screen (not held-out) |
| F1 | 2017 → 2015-2020 | mean of 2016–2020 (same years as S2) | held-out pair |
| F2 | 2019 → 2020-2025 | mean of 2021–2023 (partial) | held-out pair; new realized years |

Universe: UN locations with numeric `country_code` < 900 that have both a forecast and a realized value in that window. Source file: `/workspace/lab/i10_fertility_rebound/data/wpp_vintages_tfr_medium_long.csv.gz`. ISO3 codes come from the on-disk WPP 2024 Demographic Indicators file.

## Safe line

Among 200 countries, UN WPP medium-variant TFR errors in 2015-20 and 2020-25 (partial), both measured against WPP 2024 estimates, ranked alike (Spearman 0.74, 95% CI 0.65–0.81); part of this reflects a shared later revision (0.60 after adjusting, post-hoc), and against independent later estimates an earlier pair ranked only weakly alike (0.22).


## DEPTH follow-on (gate zero and E1)

Gate zero (`depth_gate0/`) and E1 (`depth_e1/`) are hashed, pre-registered follow-ons to the lookup table above. They ask whether past signed or absolute TFR forecast error still predicts future error after standard controls, **measured against WPP 2024 estimates**. They are internal only. The same wording bans apply: never “this country's WPP forecast is inaccurate,” never “WPP is inaccurate,” and no “first” claim.

**E1 headline (Critic's safe line, ACCEPT GO, 2026-11-19):** Across 200 countries, how far the UN's 2017 fertility projections for 2015–20 missed (against WPP 2024 estimates) strongly predicted how far its 2019 projections for 2020–25 missed in 2021–23 (partial Spearman 0.53, 95% CI 0.41–0.64), even after accounting for the width of the UN's own 80% uncertainty interval, which on its own did not rank countries by future miss size.

Full official numbers, the run log, and the pre-registered qualifier live in `depth_e1/RESULTS_E1.md` (from `depth_e1/outputs/official.json`, sha256 `18c95bb47e541191c55f88ceae15293d676d4959ba5a7e16333b88178e5a50ba`). Manifest v2 `90bb04bf6f86d5c728686fab941f76fbbda0dc2c55d8daec8b1c57c9f2f8279a`.

**Width vs future |e| is descriptive only.** The Spearman of `|e_F2|` (against WPP 2024 estimates) with `log(WPP 2019 80% width)` is 0.008, n = 200, with a **post hoc** country-bootstrap 95% CI **[−0.13, 0.16]**. This is not a headline and is not a claim that WPP intervals are miscalibrated on average; coverage was not tested. The CI was computed after the official run and is labeled post hoc.

### `depth_gate0` dependency

Reproducing E1 requires the sibling **`depth_gate0/`** tree, not just `depth_e1/`. The official E1 path imports frozen gate-zero recency parsers (`parse_census`, `parse_dhs`, `recency`) from `depth_gate0/src` (`GATE0_SRC` in `depth_e1` constants) to emit descriptive recency strata. Those parsers and their source files are not copied into `depth_e1/`. Gate zero itself is a separate hashed test (partial signed-error persistence given years since the last census or included DHS and the TFR level).

## Relative past-miss tiers (E4 product table, not a test)

A country-level **relative past-miss** tercile of `|e_F1|` (WPP 2017 forecast of 2015–2020 versus the mean of WPP 2024 estimates 2016–2020) is packaged next to the lookup table. Tier 1 is a smaller past miss. This is a **product artifact**, not an official kill-test: the 2021–23 window was already scored in aggregate by E1, so the table is labelled **in-sample**. It does not rescore 2021–23 errors.

In-sample citations: E1 raw Spearman 0.517 and width-controlled partial 0.531 [0.408, 0.639], n=200; S1→S2 tier analogue Spearman 0.361 [0.233, 0.480], n=195. Both already-seen, not a new validation. Tiers are relative past-miss ranks against WPP 2024 estimates, not a claim that a forecast is accurate or that WPP is inaccurate.

CLI: `tfr-lookup KOR` prints the country's tier; `tfr-lookup --dump-tiers` writes the packaged CSV. Sources: `depth_e4_trust_table/outputs/trust_table.csv`, `src/tfr_lookup/data/trust_tiers.csv`, `depth_e4_trust_table/PRODUCT.md`. A validation plan on a future WPP release (unhashed, not run) is in `depth_e4_trust_table/VALIDATION_FUTURE_WPP.md`.
