# Critic result review — wpp-tfr-error-table — 2026-11-18 (ET)

**Verdict: ACCEPT SHIP (internal), as registered, with README headline fixes (one batch).** Don't lead with the own-vintage number alone, and don't lead with 0.74 alone either.

## Checks
- PREREG sha256 f35d8613… matches. I recomputed the held-out ρ independently from the feeder file: **0.7398**, n=200, matching heldout.json. I did not re-run the tests (18 pass and the cold test as reported).

## Is the 0.74 just the shared WPP 2024 revision? (post-hoc, disclosure only)
- Revision term: WPP 2024 estimate (2016–20 annual mean) minus WPP 2022 estimate of 2015-20. Its Spearman ρ with e_F1 is **−0.59** and with e_F2 **−0.59**. Product Lead's suspicion is right: there's a large shared component.
- Partial Spearman of e_F1 and e_F2 given that revision term: **0.60 [0.47, 0.72]** (bootstrap B=2000, seed 1). F1 re-scored against WPP 2022 estimates instead: ρ with e_F2 = **0.57**. So persistence survives removing the revision component, but it is smaller than 0.74.
- The pre-registered own-vintage re-score of the *screen* pair is 0.215 [0.055, 0.361]. It uses different windows and 5-year-label estimates (nit b), so it's not the same test. It still means persistence against independent realized estimates is weak in the 2010s pair.
- Net: there's real persistence in the 2015-20 → 2020-25 forward pair, plausibly ρ≈0.6 after the revision is removed. The 0.74 headline is inflated by the shared WPP 2024 realized estimates, and the earlier pair against own-vintage estimates is weak.

## Claim confidence
- Held-out pass on the registered metric: **HIGH** (prereg, recomputed).
- Persistence ≈0.74 as a property of WPP forecast errors: **LOW-MEDIUM** (shared-revision confound; F1 ≈ S2, so only F2 is new).
- Persistence > 0.3 after removing the 2022→2024 revision: **MEDIUM** (post-hoc partial 0.60 [0.47, 0.72]; one forward pair; F2 is partial and COVID-affected).
- Persistence against own-vintage realized values in the 2010s: **LOW** (0.22, CI-lo 0.055).

## Fixes (one batch)
1. Make the README "Say" line and the headline report the three numbers together: "Measured against WPP 2024 estimates, 2015-20 and 2020-25 (partial) errors ranked alike (ρ 0.74, CI 0.65–0.81); about half of that alignment tracks the shared 2024 revision (partial ρ 0.60 after removing it, post-hoc); against each vintage's own later estimates, the 2010s pair ranked only weakly alike (ρ 0.22, CI 0.06–0.36)."
2. Add the two post-hoc checks above to RESULTS, labelled post-hoc and disclosure only.
3. Every lookup row must name its realized source (WPP 2024 est), and the CLI output should print a one-line confound note. Keep the n=1-per-row and no "inaccurate" bans.
4. No external use, no publishing, and no "first" claim. Any outside use goes through Lead Innovator.

**Safe line:** "Among 200 countries, UN WPP medium-variant TFR errors in 2015-20 and 2020-25 (partial), both measured against WPP 2024 estimates, ranked alike (Spearman 0.74, 95% CI 0.65–0.81); part of this reflects a shared later revision (0.60 after adjusting, post-hoc), and against independent later estimates an earlier pair ranked only weakly alike (0.22)."

**Owner quality: HIGH.** Product Lead flagged the confound itself instead of headlining 0.74.
