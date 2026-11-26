# Critic spec review — wpp-tfr-error-table — 2026-11-18 (ET)

**Verdict: FIX (one blocking fix). Do not hash the PREREG as written.**

## Checks
- SCREEN.md sha256 e14726a2…12fa3 matches. persistence.json matches SCREEN_RESULT: ρ 0.4784 [0.3364, 0.6023], n=194, seed 20261118. The screen was clean: rule frozen first, windows not shopped.
- My post-hoc check (disclosure only, on screen data the builder already saw): ρ by realized-TFR tercile is 0.484 / 0.549 / 0.408 (n 65/64/65). The partial rank ρ given TFR level is 0.458. Unlike TAF, the signal is not concentrated in one stratum.

## Blocking: T1/T2 is not held out
T1 and T2 reuse the same realized values as S1 and S2 (2011–15 and 2016–20, both WPP 2024 estimates). Their forecasts are near-copies of the screen's:
- WPP 2010 vs 2012 forecasts of 2010-15: r = 0.974, median |Δ| 0.045. corr(e_S1, e_T1) = 0.68.
- WPP 2015 vs 2017 forecasts of 2015-20: r = 0.996, median |Δ| 0.019. corr(e_S2, e_T2) = 0.955.
So the T1–T2 ρ would mostly replicate the screen's 0.48 by construction. It cannot fail independently. This is the I9/TAF "trivially passable metric" flaw.

## Fixes (one batch, then hash the PREREG)
1. **Replace T1/T2 with a forward window that uses a realized period the screen never touched.** Recommended pair: e(WPP 2017 → 2015-20, realized 2016–20) vs e(WPP 2019 → 2020-25, realized 2021–2023, 3-year mean). This is exactly the product's use case: does last window's error predict the next one? Disclose that one side shares S2's realized period, that 2021–23 is partial, COVID-affected and less settled in WPP 2024, and that 2023 is the last estimate year. Keep the same pass and kill lines and the seed 20261119. If no clean forward window is accepted, state openly that the screen is the only persistence evidence. Then the product ships only with weak_guide, under its thin-margin wording.
2. **Disclose a shared-realized confound in the README and PREREG.** Both windows' errors subtract WPP 2024 estimates, so a WPP 2024 revision to a country's level shifts both errors the same way. Pre-register a descriptive check: re-score using each vintage's own later estimates (e.g. WPP 2017/2019 estimates of 2010-15) where they are on disk. Report whether ρ survives. Disclosure only; it doesn't change the call.
3. **Pre-register the TFR-level tercile ρ** (as above) as a descriptive table. Add a weak_guide flag for any tercile whose CI contains 0.3.
4. **ITERATE branch:** fine as written (one iterate, then KILL). Add that the iterate may not change the realized rule or the universe.
5. **TopDown gap:** I judge it thin but enough for an internal $0 artifact, not for a "first" claim or any external claim. Keep the existing wording bans. The README must name TopDown in its first paragraph. Demand is unshown, so internal only.

## Claim confidence (current evidence)
- Signed-error persistence across two successive 5-year windows: MEDIUM (CI-lo 0.336, thin; stable across TFR terciles; realized-source confound unmeasured).
- Persistence holds at 10-year horizons: LOW (untested).
- Gap vs TopDown: MEDIUM (TopDown's method is undocumented; the gap is reproducibility plus horizon-specific signed errors, not new information).

**Safe line (now):** "Across 194 countries, WPP medium-variant TFR forecast errors in 2010-15 and 2015-20 ranked moderately alike (Spearman 0.48, 95% CI 0.34–0.60), measured against WPP 2024 estimates; held-out confirmation is pending."

**Owner quality: HIGH** (frozen screen, honest weakest points, TopDown named). The miss: the "held-out" windows share realized data with the screen.

## Fix-check — 2026-11-18 8:40 AM ET — **GO** (PREREG f35d8613…d3b7 verified)
All 5 fixes are in PREREG.md and SPEC.md. T1/T2 are withdrawn, and the forward pair F1/F2 is registered with partial-window, COVID and shared-year disclosures. The confound and own-vintage re-score are disclosure only. Tercile weak_guide is pre-registered. ITERATE can't change the realized rule, universe or windows. TopDown is named in the README's first paragraph. The hash matches, and nothing has been computed.
Non-blocking nits, for the results write-up:
(a) Report F1's near-identity with S2 (corr(e_S2, e_T2) was 0.955, and F1 is that same 2017 error), so F2 is the only new information.
(b) The own-vintage re-score uses 5-year estimate labels (which include year 2010/2015), while the screen uses YYYY+1..+5 annual means. Note this.
(c) F2 compares a 5-year-label forecast against a 3-year realized mean. Treat a level gap as expected, not as error.
