# Pre-registration — E1: past |TFR error| vs future |TFR error| given UN PI width

**Product:** `wpp-tfr-error-table` (DEPTH paper groundwork, internal only)
**Test:** E1 only. This document is hashed before any official E1 run. No edits after the hash without a logged amendment.
**Written:** 2026-11-19, America/New_York. **Manifest v2** (v1 was `504ac5bfd44f484581779d82d984a83db3e82a17b74a4fd62099217964bee759`; v1→v2 diff is logged next to this file).
**Budget:** $0. Free public data only. Single-core, `nice -n 19`, outside `cpu.lock`. `OMP_NUM_THREADS=1` in any official invocation.

## Question

Do the UN’s own probabilistic TFR projection intervals already widen for exactly the countries with large past error? If they do, past |error| should add no out-of-sample skill for future |error| once PI width is controlled. That is the strongest cheap baseline a demographer would raise after gate zero.

## Estimand (primary)

The **partial Spearman rank correlation** of **future absolute signed error** `|e_F2|` with **past absolute signed error** `|e_F1|`, controlling for **`log(WPP 2019 80% TFR prediction-interval width)`** for the **five-year period 2020-2025**.

**Why |error| stays primary:** the question is about miss size versus the UN’s stated uncertainty, so magnitude is the right estimand. The signed-error co-headline covers direction. **Disclosure (already seen):** gate-zero signed partial persistence of e_F1 vs e_F2 given recency and TFR level was **0.7033 [0.6032, 0.7861]**, n = 196. That signed persistence mechanically implies some |e| persistence. The new, unseen quantity is the **width-controlled** |e| partial.

Procedure, frozen, and implemented in the hashed official path (`depth_e1.partial`, `depth_e1.analyze`, `scripts/run_official.py`):

1. Rank `|e_F1|`, `|e_F2|`, and `log(width_80)` separately (average ranks for ties, 1-based).
2. Residualize the ranks of `|e_F1|` and of `|e_F2|` on an intercept plus the rank of the control (ordinary least squares). A constant control column is dropped.
3. The estimand is the Pearson correlation of those two residual series.
4. Country bootstrap (B = 5,000, seed 20261119) resamples countries with replacement and **recomputes ranks and residualization on each draw**. 95% CI = NumPy `percentile` linear interpolation at 2.5 and 97.5. SE_boot is the sample standard deviation (ddof=1) of the B replicates.

**PI width, exact:** from the on-disk CRAN package `wpp2019` (version 1.1-1), files `tfrproj80u` and `tfrproj80l`, column `2020-2025`:

`width_80 = tfrproj80u(2020-2025) − tfrproj80l(2020-2025)`.

`log` is the natural logarithm. Countries with non-positive or missing width are dropped and counted. Presence check (no F2 errors): every country with `country_code < 900` in those tables has `width_80 > 0`. Planned n = 200.

This width is the UN 80% interval around the **same vintage and horizon** as the future forecast (WPP 2019 medium projection of 2020-2025). The 2019 vintage predates the F2 realized years 2021–2023. It is not a WPP 2022/2024 interval.

**80% vs 95% width is moot for a rank-based partial.** Computed from the same on-disk wpp2019 tables (no errors): across 201 countries with `country_code < 900`, Spearman(width_80, width_95) for 2020-2025 is **0.9984**, and the 95/80 ratio ranges from 1.503 to 1.674 (median 1.535). A 95% width partial is still emitted as a labeled sensitivity, **not** as a robustness check.

**Labeled limitation:** the published interval is a five-year (2020-2025) PI; F2 realized TFR is the three-year mean of WPP 2024 annual `est` for 2021, 2022, and 2023. E1 uses the published 5-year PI.

**Optional sensitivity, not the call:** Spearman of `|e_F1| / w_F1` vs `|e_F2| / w_F2`, where `w_F1` is the WPP 2017 80% width for 2015-2020 and `w_F2` is the WPP 2019 80% width for 2020-2025.

## Decision rule

Implemented only in `depth_e1.decide.decide` and `apply_shared_revision_qualifier`, and unit-tested.

- **KILL** if the country-bootstrap 95% CI **lower bound** on the primary partial ρ is **< 0.1**.
- **GO** otherwise, including exact equality `lo == 0.1`.
- **NOT_EVALUABLE** if `n < 100` or the lower bound is missing or non-finite.

**KILL wording:** KILL means **“residual persistence ≥ 0.1 not shown at n=200”**, not “no persistence”.

The 0.1 line is set by meaning (any non-trivial leftover persistence) and is **not** rescaled to the MDE.

### Downgrade-only qualifier (cannot upgrade)

F1 and F2 realized values both come from WPP 2024. For countries without data after 2020, 2021–23 figures are largely model nowcasts, so |e_F2| can partly measure WPP-to-WPP model drift, and data availability can drive both |errors|.

If the **primary** is **GO**, but the partial of `|e_F2|` on `|e_F1|` given **`log(width_80)` and the revision term** has CI-lo **< 0.1**, the verdict is **GO_QUALIFIED_SHARED_REVISION**. That qualifier travels with every statement of the result. This arm cannot upgrade a KILL or a NOT_EVALUABLE. If the qualifier itself is not evaluable, the primary verdict is left unchanged.

The revision term is WPP 2024 (2016–2020 annual mean) minus WPP 2022 5-year 2015-2020, as in gate zero.

### Descriptive recency strata (not the call)

Report the primary partial within strata of gate-zero “years since last census or included DHS” (as-of 2019-07-01), split at the **median** years-since in the primary sample, with n per stratum. These are descriptive. They do not change the call. Primary E1 still does **not** drop countries that lack recency.

No ITERATE arm is registered. Co-headlines and sensitivities do not change the call except for the downgrade-only qualifier above.

## Power screen and SE_boot (outcome-blind; no F2)

v1 used a Fisher-z SE = 1/sqrt(n − 4) = 0.071429 (rounded 0.0714 in the B2 ratio). MDE (2.8 × SE) = 0.200 vs the 0.1 line; tool verdict was RESCOPE. The line was not changed.

**v2 SE_boot (registered country bootstrap, seen pair, no F2):** partial Spearman of **|e_S1| vs |e_S2| given log(WPP 2015 80% TFR PI width for 2015-2020)** — the already-seen screen pair, same-vintage width for the later screen window. B = 5,000, seed 20261119, SE = sd of the bootstrap replicates (ddof=1).

- n = 195
- partial ρ = 0.3261, CI [0.1847, 0.4551]
- **SE_boot = 0.06937**
- **SE_boot / 0.0714 = 0.972**, which is **not** > 1.25
- The OC was **not** re-run. The v1 Wald P(GO) figures under the registered rule still apply at SE ≈ 0.07: P(GO) ≈ 0.025 / 0.29 / 0.80 at true ρ = 0.1 / 0.2 / 0.3.

The seen-pair leftover |e| partial (CI-lo 0.18) is a **seen** calibration of the estimator, not the E1 call. It supports treating a true residual of about 0.3 as plausible.

**Pre-run (allowed; uses F1 + width only, no F2):** Spearman of `|e_F1|` vs log(WPP 2017 80% width for 2015-2020) = **0.2204**, n = 200. The UN’s 2017 intervals already widen somewhat with past |error|, but the association is modest, not large enough that the width control would be expected to absorb all persistence by itself. This number is disclosed before any official F2 run.

## Windows (same definitions as the parent product and gate zero)

Signed error: `e = forecast − realized`. Absolute error is `|e|`.

Universe: UN locations with numeric `country_code < 900` in `/workspace/lab/i10_fertility_rebound/data/wpp_vintages_tfr_medium_long.csv.gz`. A country enters the primary sample if F1 and F2 both have a forecast and a realized value and `width_80` is finite and positive. Planned n from presence only: **200**. WPP 2010 Sudan code 736 is remapped to later code 729, as in gate zero.

- **Past, F1:** e(WPP **2017** medium-variant `proj` of **2015-2020**), realized = mean of WPP 2024 annual `est` years **2016–2020**.
- **Future, F2:** e(WPP **2019** medium-variant `proj` of **2020-2025**), realized = mean of WPP 2024 annual `est` years **2021–2023**.

F2’s realized years were not used in F1 or in the parent screen. F1 shares the screen S2 realized years (2016–2020); that is disclosed. The official script rebuilds errors from the feeder after unlock; it does not read packaged `lookup.csv` or `heldout_pairs.csv`.

## Shared-revision signed co-headline

Partial Spearman of **signed** e_F1 and e_F2 given the revision term, same B and seed as the primary. Co-headline, not the call. Gate-zero official / earlier post-hoc figures (about 0.60 [0.46, 0.72]) are already seen and are not the E1 official number.

The **|e|** partial given width **and** the revision term is the downgrade-only qualifier, not a second headline claim.

## What is not a headline

The non-independent **e_F1 vs e_S2** correlation is **dropped from every headline**. It may be emitted only as a diagnostic flag (`not_independently_held_out` if |ρ| ≥ 0.7). Spearman of e_F2 with e_S1 or e_S2 may be logged the same way and is not a headline.

## Code-enforced blindness

No future-window (F2) signed or absolute error is computed, written, or printed until `depth_e1/MANIFEST.sha256` verifies. `depth_e1.wpp_io.future_window_frame` raises `BlindnessError` unless `official_unlocked()` is true; when unlocked it computes the registered F2 subtraction from the feeder. `scripts/run_official.py --official` refuses (exit 3) if the manifest is missing or does not verify; without `--official` or `--synthetic` it refuses (exit 2). `--synthetic` never loads real F2. PI widths, presence counts, past-window and screen errors, the revision term, SE_boot on the seen pair, and the pre-run |e_F1|–width Spearman are allowed before the hash.

## Manifest

`scripts/write_manifest.py` writes `depth_e1/MANIFEST.sha256` as full-file SHA-256 of **E1_PREREG.md** and every regular file under **depth_e1/src**, **depth_e1/scripts**, and **depth_e1/tests** (excluding `__pycache__`). DEPTH_PLAN.md, data, outputs, the v1→v2 diff, and the manifest file itself are not hashed. This is **manifest v2**. If further changes are required, re-hash as v3 with a logged diff **before** any official run.

## Unit tests

Must include, and must pass after the v2 hash (and before any official run):

- `decide()` **best-case passes** (including `lo == 0.1` → GO) and **near-miss fails** (`lo == 0.099` → KILL), plus null KILL and NOT_EVALUABLE.
- Qualifier is downgrade-only: GO + qualifier lo < 0.1 → GO_QUALIFIED_SHARED_REVISION; KILL cannot be upgraded.
- Partial Spearman: known residual correlation, average ties, constant control equals Spearman, seed-reproducible bootstrap, ranks recomputed each draw.
- End-to-end dry run on a **synthetic** F2 (no real outcome): strong ρ yields GO; ρ = 0 yields KILL.
- Official path refuses without a verified manifest; `future_window_frame` refuses when locked. Toy-feeder arithmetic may be checked with `require_unlock=False`.
- Manifest lists E1_PREREG + src + scripts + tests, and not DEPTH_PLAN, data/, or outputs/.

## Emissions (every number the official script will print, when later run once)

Verdict (including GO_QUALIFIED_SHARED_REVISION when it fires) and the primary `decide()` call; the KILL wording; primary partial ρ, CI, SE, n, B, seed; raw Spearman of `|e_F1|` vs `|e_F2|` and CI; Spearman of `|e_F1|` with `log(width_80)` and of `|e_F2|` with `log(width_80)`; 95% PI-width partial (labeled, not a robustness check); PI-scaled |e|/width Spearman; signed revision co-headline partial and CI; |error| partial given width and revision (qualifier); recency-stratum partials and n at/above the years-since median; n dropped for missing width; width summaries; presence counts; code remap; 80-vs-95 width Spearman (descriptive); manifest hash; `future_errors_loaded`; CPU seconds. Diagnostic held-out flags only, not headlines.

## Sources for the PI tables and the model (opened)

- On-disk `wpp2019` 1.1-1 (and `wpp2010` / `wpp2012` / `wpp2015` / `wpp2017` for vintage feasibility and the seen-pair / pre-run widths) under `/workspace/lab/i10_fertility_rebound/data/wpp_old/`.
- Alkema et al. (2011), *Demography* 48:815–839, opened on disk (`data/raw/lit/alkema2011.txt`).
- Raftery et al. (2012), *PNAS* 109:13915–13921, opened at PMC3435191.
- WPP medium-variant TFR vintages already on disk: `wpp_vintages_tfr_medium_long.csv.gz`.

Prior-art narrative lives in `DEPTH_PLAN.md` (not hashed).

## Wrong-reason artifact this test is built to address

Apparent persistence of |error| is only “the UN already knew those countries were uncertain, and said so with a wider PI.” The primary control is `log(width_80)`. Shared WPP 2024 realized revisions can still induce |e| persistence; that is the downgrade-only qualifier.

## What this test is not

Not a claim that WPP is inaccurate. Not a public product. Not a test of a new window pair. Not a screen or gate-zero re-run. Not an invitation to switch the PI vintage to 2022/2024, to headline e_F1/e_S2, to treat the 95% width as a robustness check, or to loosen 0.1 after seeing the official score.
