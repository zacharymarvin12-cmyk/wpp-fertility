# Errata — E1 80%-width CI upper bound printed as 0.639

The source value `partial_abs_given_logwidth80_hi` in
`repro-bundle/lab/products/wpp-tfr-error-table/depth_e1/outputs/official.json:30`
is `0.6384562882856823`. The correct 3-decimal print is **0.638**
(one-stage half-up). The printed form **0.639** is a two-stage rounding
(`0.638456 → 0.6385 → 0.639`) and is wrong at 3 decimal places.

Reader-facing copies of the CI string `[0.408, 0.639]` were corrected to
`[0.408, 0.638]` in this commit (public `paper/PAPER.*`,
`repro-bundle/PAPER.*`, `repro-bundle/lab/.../paper/PAPER.*`,
`tiers.py:14`, `depth_e5_level_baseline/RESULTS.md:16`,
`paper/E5_NUMBER_CHECK.md:34` and `:41`).

The files below are frozen records (pre-registration, dated review,
independent-check output, or other snapshot records). They were **not**
edited. Each line still shows the old printed value 0.639; the correct
print is 0.638, from the source value above.

| File:line | Old value | Correct print | Notes |
|---|---|---|---|
| `depth_e5_level_baseline/PREREG.md:5` | 0.639 | 0.638 | Pre-registration (CI string `[0.408, 0.639]`) |
| `repro-bundle/CRITIC_BUNDLE_REVIEW.md:18` | 0.639 | 0.638 | Dated Critic review (records the 2 non-blocking two-stage flags) |
| `repro-bundle/CRITIC_BUNDLE_REVIEW.md:27` | 0.639 | 0.638 | Same review; also states the 4-d.p. form `[0.4083, 0.6385]`, which is correct |
| `repro-bundle/CRITIC_BUNDLE_REVIEW.md:37` | 0.639 | 0.638 | Same review, non-blocking editorial note |
| `repro-bundle/NUMBER_CHECK.md:14` | 0.639 | 0.638 | Snapshot number-check (CI string) |
| `repro-bundle/NUMBER_CHECK.md:41` | 0.639 | 0.638 | Conflict #6 (already logs that one-stage 3 d.p. is 0.638) |
| `repro-bundle/NUMBER_CHECK.md:148` | 0.639 | 0.638 | Same conflict, table row |
| `repro-bundle/independent_check/RESULTS.md:16` | 0.639 | 0.638 | Dated indep-check summary (`2 MISMATCH` on the then-printed 0.639) |
| `repro-bundle/independent_check/RESULTS.md:17` | 0.639 | 0.638 | Same, `PAPER.tex` |
| `repro-bundle/independent_check/RESULTS.md:18` | 0.639 | 0.638 | Same, strict parent_recompute mode |
| `repro-bundle/independent_check/RESULTS.md:62` | 0.639 | 0.638 | Section 3.1 heading |
| `repro-bundle/independent_check/RESULTS.md:64` | 0.639 | 0.638 | CI string in that section |
| `repro-bundle/independent_check/RESULTS.md:66` | 0.639 | 0.638 | Documents `|0.639 − 0.638456|` |
| `repro-bundle/independent_check/RESULTS.md:67` | 0.639 | 0.638 | Origin note (`0.638456 → 0.6385 → 0.639`) |
| `repro-bundle/independent_check/RESULTS.md:93` | 0.639 | 0.638 | Optional-hygiene note |
| `repro-bundle/independent_check/INDEP_NUMBER_CHECK_PAPER_md.md:27–28` | 0.639 | 0.638 | Dated checker table (`PAPER.md` L131, L141) |
| `repro-bundle/independent_check/INDEP_NUMBER_CHECK_PAPER_md.csv:404–408, 437–441` | 0.639 | 0.638 | Same, CSV |
| `repro-bundle/independent_check/INDEP_NUMBER_CHECK_PAPER_md_strict_parent_recompute.md:30–31` | 0.639 | 0.638 | Same, strict mode |
| `repro-bundle/independent_check/INDEP_NUMBER_CHECK_PAPER_md_strict_parent_recompute.csv:404–408, 437–441` | 0.639 | 0.638 | Same, CSV |
| `repro-bundle/independent_check/INDEP_NUMBER_CHECK_PAPER_tex.md:26–27` | 0.639 | 0.638 | Same, `PAPER.tex` |
| `repro-bundle/independent_check/INDEP_NUMBER_CHECK_PAPER_tex.csv:396–400, 427–431` | 0.639 | 0.638 | Same, CSV |
| `repro-bundle/independent_check/indep_number_check.py:19` | 0.639 | 0.638 | Checker comment (example of two-stage rounding) |
| `repro-bundle/lab/products/wpp-tfr-error-table/DEPTH_PLAN.md:91, 119` | 0.639 | 0.638 | Snapshot depth plan (CI string) |
| `repro-bundle/lab/products/wpp-tfr-error-table/E3_V1_TO_V2.diff:29, 83` | 0.639 | 0.638 | Dated diff |
| `repro-bundle/lab/products/wpp-tfr-error-table/PAPER_BRIEF.md:23, 31` | 0.639 | 0.638 | Snapshot brief |
| `repro-bundle/lab/products/wpp-tfr-error-table/README.md:96` | 0.639 | 0.638 | Snapshot README |
| `repro-bundle/lab/products/wpp-tfr-error-table/REVIEW_E1_RESULT.md:8` | 0.639 | 0.638 | Dated E1 review |
| `repro-bundle/lab/products/wpp-tfr-error-table/depth_e2_vintages/PREREG.md:10, 37` | 0.639 | 0.638 | Pre-registration |
| `repro-bundle/lab/products/wpp-tfr-error-table/depth_e3_regions/PREREG.md:10` | 0.639 | 0.638 | Pre-registration |
| `repro-bundle/lab/products/wpp-tfr-error-table/depth_e4_trust_table/PRODUCT.md:20, 26` | 0.639 | 0.638 | Snapshot product note |
| `repro-bundle/lab/products/wpp-tfr-error-table/depth_e4_trust_table/outputs/trust_table_meta.json:8` | 0.639 | 0.638 | Frozen `e1_note` (origin of the two-stage print) |
| `repro-bundle/lab/products/wpp-tfr-error-table/depth_e4_trust_table/src/depth_e4/analyze.py:38` | 0.639 | 0.638 | Snapshot source that writes `e1_note` |
| `repro-bundle/lab/products/wpp-tfr-error-table/paper/NUMBER_CHECK.md:14, 41, 148` | 0.639 | 0.638 | Snapshot number-check (same conflict #6) |

Incidental hits that are **not** this CI bound (left unchanged, not this typo):
`repro-bundle/lab/products/wpp-tfr-error-table/src/tfr_lookup/data/lookup.csv:402`
and `.../outputs/persistence_pairs.csv:99` contain the distinct value
`0.63944` (Lebanon S2 signed/absolute error), not the 3-decimal print of
`0.6384562882856823`.

Date of this erratum: 29 November 2026 (America/New_York).
