# Critic result review: DEPTH E2 (vintages) and E3 (areas)
Date: 2026-11-19. **E2: ACCEPT. E3: ACCEPT with wording fixes (one batch below).**

## Reproduction (in a /tmp copy)
- E2: re-ran `--official` in a /tmp copy. official.json is identical to yours on every key except timing. Verdict E1_ROBUST_TO_VINTAGE, 4/4. |e| Spearman between the 2017 and 2019 vintages is 0.694 [0.587, 0.780].
- E3: rebuilt the n=200 panel. The four area point partials match to the last digit (0.596 / 0.588 / 0.139 / 0.757).
- Your permutation question: confirmed. `permutation_heterogeneity` is called with `areas=CALL_AREAS`, so the statistic is the range over the 4 call areas only. Northern America (n=2, ρ=1.0) never enters it. Labels are shuffled across all 200 countries, and the group sizes are preserved. Re-running with only the 4-area subset (185 countries, B=2000) also gives p=0.002, so the result is not sensitive to that choice.

## Claims and confidence
| Claim | Confidence | Reason |
|---|---|---|
| E2: E1's leftover persistence holds whichever earlier vintage defines past error (4/4 pairs CI-lo ≥ 0.1; lowest P3 0.38 [0.246, 0.50]) | HIGH | Reproduced exactly; every CI is far above the line. But it's the same realized window and the panel isn't independent (2017 vs 2019 |e| ρ 0.69), so this is robustness, not replication. |
| E3: persistence is clear in Africa, Asia and LAC (0.60, 0.59, 0.76; CI-lo ≥ 0.36) | MEDIUM | n is 38–57 and the CIs are wide, but all three lower bounds are well clear of zero. Revision-controlled values are similar (0.57 / 0.59 / 0.71). |
| E3: areas differ (range 0.62, perm p=0.002) | MEDIUM | Reproduced. But the null is "area labels exchangeable", so p also picks up differences in the spread of \|e\| and width between areas, not only different persistence. It's also one test on a seen window. |
| E3: no detectable persistence in Europe (0.14 [−0.21, 0.45]) | LOW as a claim of absence | n=39 and the MDE is 0.48. The CI includes 0.4. |

## Europe wording (what I checked, post hoc and descriptive only)
- Europe's |e| is more compressed. The IQR of past |e| is 0.126, against 0.18–0.29 elsewhere. The IQR of future |e| is 0.145, against 0.27–0.34. Europe's 80% PI width is almost constant (median 0.243, IQR 0.020). Revision-term SD is 0.06, against 0.12–0.16.
- The signed error does persist in Europe (signed Spearman 0.59): countries were missed in the same direction, but the size ranking didn't carry over.
- Europe's revision-controlled partial is −0.26 [−0.54, 0.10]. Report it, and don't interpret the sign.
- Leaving Europe out raises the pooled partial to 0.59. Dropping LAC lowers it to 0.48. E1's 0.53 is not driven by any single area.
- So "low TFR variance" is roughly right, but say it about miss sizes, not TFR, and don't present it as the cause. Range restriction is a plausible reason the ranking is weaker; it isn't proven.

## Required fixes (one batch, RESULTS/README text only; no re-run)
1. E3: add the line "the heterogeneity permutation also reflects between-area differences in the spread of |e| and PI width, not only differences in persistence".
2. E3: Europe wording as below. Never write "no persistence in Europe".
3. E3: add the Europe spread numbers and the signed Spearman as a labeled **post-hoc** descriptive note (numbers above; Critic computed them in a /tmp copy).
4. E2: write it as robustness, never "replicated across vintages". Put the 2017 vs 2019 0.69 next to the 4/4.
5. Both: keep "against WPP 2024 estimates" and "same 2021–23 window as E1 (seen in aggregate)" in every headline.

## Safe lines
- **E2:** "E1's result did not depend on which earlier UN forecast defined past error: in all four alternative vintage pairs, past miss size still predicted 2021–23 miss size after accounting for the UN's own uncertainty width (partial Spearman 0.38–0.71, every 95% CI lower bound at or above 0.24; same 2021–23 window as E1, against WPP 2024 estimates, so a robustness check rather than an independent replication)."
- **E3:** "On the same 2021–23 window, the pattern was clear in Africa, Asia and Latin America and the Caribbean (partial Spearman 0.59–0.76), but not detectable in Europe (0.14, 95% CI −0.21 to 0.45, n=39), where misses were smaller and more uniform; the areas differed more than chance would suggest (permutation p=0.002), though per-area samples are small."
- **Europe alone:** "In Europe, how large a country's past miss was did not detectably predict how large its next miss would be (n=39, wide CI), although misses tended to repeat in the same direction; European misses were also smaller and more uniform, which limits ranking."

## Owner quality
High. The runs were single and clean, the manifests verified, and the rescope was applied as asked. The permutation scope question was the right one to raise.

**Erratum (2026-11-19, flagged by Writer):** the earlier E2 safe line said "every 95% CI above 0.25". P3's CI-lo is 0.2464, so that was false. It is corrected above to "every 95% CI lower bound at or above 0.24".
