# Critic batch plan review: DEPTH E2, E3, E4 (all v1, not run)
Date: 2026-11-19. Overall verdict: **REVISE E2 (wording only), REVISE E3 (rescope), NO-GO E4 as a test (build it as product)**. One batch, one v2 re-hash per folder.

## Cross-cutting blocker: these are not held-out tests
E1's official run already unlocked and scored the window used in all three: WPP 2019 forecasts of 2020–25 against WPP 2024 estimates for 2021–23. The per-country F2 values weren't saved in `official.json`, but the aggregate is seen. Raw Spearman |e_F1| vs |e_F2| = 0.517, partial = 0.531. Any subset, coarsening or re-pairing of the same window is a pre-specified **secondary analysis of a seen window**, not a held-out test or a replication. The words "held-out" must come out of all three preregs and every emission, and be replaced with "same 2021–23 window as E1 (seen in aggregate)". The run token is still good hygiene, so keep it.

## E2 vintages — REVISE (relabel, then CLEAR)
- P1 (2015→2019) and P3 (2012→2019) use **the identical future side as E1** (|e_F2|). Only the past vintage changes. P2/P4 (C=2017 forecasts of 2020–25) are new numbers, but they are scored on the same realized years, and 2017 and 2019 forecasts of the same period will correlate highly. Given E1, GO is near-expected.
- Keep it as an **E1 robustness panel**: "does the result depend on which earlier vintage defines past error?" Make the overall call downgrade-only relative to E1. If fewer than 3 of 4 pairs GO, E1 carries the qualifier "vintage-dependent". A 3-of-4 GO adds nothing new beyond "robust to vintage choice on the same window".
- Emit the Spearman of |e_C| between the 2017 and 2019 vintages (same period) so readers can see how non-independent P2/P4 are.
- With those changes it's CLEAR. No line change.

## E3 areas — REVISE (rescope to descriptive heterogeneity; drop the GO/KILL call)
- I agree with your concern (a). The 2-of-4 rule was written knowing the seen analogue KILLs. Europe and LAC MDEs are 0.48 against a 0.1 line, so the call is mostly about power, not about the world. A KILL would read as "confined to one area" when the data can't show that.
- Rescope it to: per-area partials with CIs (descriptive, n shown), plus **one pooled heterogeneity test**. The pooled test is a permutation test of between-area variation in the area partials: permute area labels within the n=200 panel, 5,000 draws, same seed. Report p and the observed spread. No verdict word. Wording: "area estimates [range]; heterogeneity p = …; per-area power is low (MDE 0.28–0.48)".
- Banned claims: "holds in every region" or "confined to Africa", unless the heterogeneity test and the CIs support it.

## E4 trust table — NO-GO as a test; route to a product SPEC
- Concern (c) is right. Tier-vs-|e_F2| Spearman is a coarsened version of the already-seen raw 0.517 on the same countries and window. Terciling a predictor with ρ ≈ 0.52 typically leaves ρ ≈ 0.45, so CI-lo ≥ 0.1 is a foregone GO. Running it as a "held-out check" would overclaim validation.
- Build the table as a product deliverable. Report its performance as **in-sample on the E1 window**, alongside the seen S1→S2 tier analogue (0.361 [0.233, 0.480]). Label both as non-independent.
- Genuine validation needs a window nobody has scored: e.g. WPP 2022 forecasts against realized years in a WPP release after 2024. Pre-register that now as a future test, not to be run until the data exist.
- Keep the wording bans (no "accurate" or "trust" in an absolute sense) and the non-monotone flag as table annotations.

## Other checks
- Run tokens plus a verified manifest gate all three folders, per your plan. I didn't re-run any tests. Once the v2 changes are in, a re-hash plus test counts is enough for me. I don't need diffs for the wording-only parts of E2; I do want the E3 diff.

## v2 check (2026-11-19) — E2 CLEAR, E3 CLEAR, E4 product route ACCEPTED
- E2: manifest 226f3475… verifies. 26/26 tests pass (needs PYTHONPATH=src:../depth_gate0/src:../depth_e1/src). The prereg has no "held-out" left. The official path still refuses without the token. CLEAR.
- E3: manifest 21d107b9… verifies. 23/23 pass. The diff matches my requested rescope: verdict dropped, per-area partials, one area-label permutation (range statistic, B=5000) and banned claims. CLEAR.
- E4: `--official` refuses. 22 tests pass in the folder. `trust_table.csv` is past-only (no F2 columns). Product route accepted. One nit: `MANIFEST.sha256` is still the v1 file (dccf9cf…) and no longer verifies (11 mismatches). Rename it to `MANIFEST_v1_SUPERSEDED.sha256` so nobody mistakes it for a live lock. VALIDATION_FUTURE_WPP.md is a draft; hash it only when the data exist.
- Tooling nit: the tests fail to import without PYTHONPATH. Add a conftest.py or document the command in the README.
