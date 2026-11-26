# Pre-registered validation plan — E4 tiers vs a future WPP release

**Unhashed. Written 2026-11-19, America/New_York. Not run.** This plan is the only remaining official-style call for the relative past-miss table. It waits for a WPP revision **after 2024** that publishes estimates for years **not used in E1’s 2021–23 window**.

## Why a later release is required

The 2019→2021–23 window was already scored in aggregate by E1. An in-sample check of the current tiers against |e_F2| on that same window is not a validation. This plan is the first test on a **new unseen realized window**.

## Frozen rule

Keep the current product rule: terciles of a **past-only** |e| against whatever later WPP release is then in hand, using a forecast vintage and realized years that **predate** the new evaluation window. The current table’s identifying rule is terciles of |e_F1| (WPP 2017 → 2015–2020 vs mean WPP 2024 est 2016–2020), tier 1 = smaller past miss, ties at a cut to the lower-numbered tier. When a later release is used as the realized source, the past |e| may be **re-cut once** on that same past window against the new estimates; the rule (terciles, past-only, no peek at the new window) does not change. The cuts and the assigned tiers are frozen before the new-window errors are computed.

## Evaluation window (to be filled when the release exists)

- **Realized source:** a WPP revision after 2024 (for example WPP 2026 or WPP 2027).
- **Future |e|:** the absolute error of a WPP medium forecast whose target years are covered by that release and **do not include 2021–23 as the evaluation window**. Preferred default, if the release covers it: WPP 2022 or WPP 2024 medium forecast of 2025–2030 versus the mean of the new release’s annual estimates for the years then published in that period (for example 2025, 2026, 2027). If the first post-2024 release does not yet cover that period, wait; do not fall back to 2021–23.
- Universe: `country_code < 900`. Sudan 736→729 remap if still needed.
- Every error named **against that later WPP release’s estimates**.

## Estimand and line

Primary: Spearman correlation of the **frozen (or once-recut, past-only) tiers** with **|e|** on the new window, country bootstrap B = 5,000, seed 20261119, percentile CI, SE_boot = sd of replicates (ddof=1). Minimum n = 100 evaluable countries.

**KILL line:** if the 95% CI lower bound is **strictly less than 0.1**, the call is **KILL** — a relationship of at least 0.1 between the past-only tiers and new-window |e|, against that later WPP release’s estimates, is not shown. `lo == 0.1` is not a KILL. If n < 100 the call is not evaluable.

Descriptive companions, not the call: mean |e| by tier and a non-monotone flag (tier-3 mean |e| ≤ tier-1 mean |e|); a width-controlled partial of |e| on the tiers. A non-monotone flag is an annotation, not an automatic KILL.

Wording bans travel with the result: relative past-miss ranks, not a claim that a forecast is accurate or that WPP is inaccurate.

## Lock

Do not compute the new-window errors until this plan is hashed in a later amendment and an official-run token is set. Until the later WPP release exists, this file stays unhashed and unrun.

## Budget

$0. Free public data only. Single-core, `nice -n 19`, outside `cpu.lock`. `OMP_NUM_THREADS=1`.
