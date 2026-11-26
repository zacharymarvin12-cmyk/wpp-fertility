# Number check — predictability of UN WPP TFR forecast errors

Internal only, 19 November 2026 (America/New_York). Every number in
`paper/PAPER.md` is listed below. Authority for official estimates is the
cited JSON, checked with a Python script against the on-disk files this
turn. Where a RESULTS or PRODUCT markdown file disagrees with the JSON,
the JSON is used and the conflict is logged. Verbatim Critic safe lines
keep Critic's coarser rounding; the exact official figures sit next to
them in the paper. E3 post-hoc Europe-spread figures are not in
`official.json` and are sourced to `RESULTS_E3.md` / `REVIEW_E2_E3_RESULT.md`.

**Rounding.** Displayed decimals are standard half-up rounding of the JSON
value, except: (i) verbatim safe-line figures, which use Critic's rounding;
(ii) the already-seen 3-decimal E1 interval [0.408, 0.639] in the brief /
E4 citations, whose upper end is a two-stage rounding of 0.638456… (see
conflicts). Hashes must match exactly.

**Rerun:** 2026-11-19 19:16 ET, against the on-disk JSONs.

**Counts:** 272 MATCH, 0 MISMATCH, 0 UNRESOLVED, 272 rows in all.
Token-coverage check of `PAPER.md`: 474 numeric tokens,
0 leftover after mapping to the rows and to compound forms (5,000; 2015–20; dates).

**E4 status.** E4 is kept as an in-sample product table, not a test; it has
not been validated on an unseen window (validation planned on a future
WPP release). Numbers are traced to the product meta/CSV and to already-seen
E1 / screen citations (already reviewed). A result review is not required.

## Conflicts and errata (MD vs JSON, or competing sources)

1. ERRATUM (Critic, 2026-11-19, paper notes item 4): an earlier Critic figure for the parent post-hoc revision partial CI used 0.47 as the lower bound (REVIEW_RESULT.md: 0.60 [0.47, 0.72]; also logged in posthoc.json['difference'] as 0.4646 vs 0.47). The JSON is authoritative. outputs/posthoc.json is 0.6031354389062914 [0.46455214634658765, 0.7170878951427158] (B=2000, seed 1, n=200), which is 0.60 [0.46, 0.72] at 2 d.p. The paper now reports that 2 d.p. JSON interval. The verbatim parent safe line only quotes 0.60 and is unchanged.

2. F1 vs S2 signed Spearman is not a single number across files. gate0 official.json spearman_e_F1_e_S2 = 0.950443195073651 (RESULTS.md states n = 192). Parent heldout.json descriptive_corr_eF1_eS2.rho = 0.9451436285907149 (n = 200). E1 official.json spearman_e_F1_e_S2 = 0.9423457249672271 (n_for_e_F1_e_S2 = 195). The verbatim gate-zero RESULTS wording uses ρ = 0.95, which matches the gate-zero JSON at 2 d.p. The mandatory-caveat '≈ 0.95' covers the same cluster. The paper uses those wordings and does not pick a third value.

3. Dropped-country names: PAPER_BRIEF.md shortens the fourth missing-recency country to 'Taiwan'. depth_gate0/RESULTS.md official naming is 'China, Taiwan Province of China' (not on the opened UNSD census-dates page), plus Curaçao, Lebanon, and Western Sahara. The paper follows the official RESULTS names, not the brief's shortening.

4. E1 width post-hoc CI: depth_e1/RESULTS_E1.md writes [−0.1323, 0.1556], SE = 0.07335. posthoc_width_vs_abs_e_F2.json has lo=-0.1322712527763284, hi=0.15555420932040342, se=0.0733525972872473. The paper uses the JSON / brief 6-decimal interval [−0.132271, 0.155554] and SE 0.073353.

5. E1 already-seen analogue display: RESULTS_E1.md exact line is 0.3261, CI [0.1847, 0.4551], SE_boot = 0.06937. se_boot.json seen_pair: rho=0.32611986480686767, lo=0.18467481136583916, hi=0.455146924498211, n=195, SE_boot=0.06937171305231549. The brief and the paper use 0.326 [0.185, 0.455], which matches the JSON at 3 d.p.

6. E1 3-decimal already-seen CI-hi 0.639 (brief, PRODUCT.md, caveat 2, E4 citations) vs official.json partial_abs_given_logwidth80_hi = 0.6384562882856823. One-stage half-up to 3 d.p. is 0.638; rounding first to 4 d.p. (0.6385) then to 3 d.p. with half-up is 0.639. JSON is authoritative for the official 6 d.p. line (0.638456). The paper keeps the brief's 0.639 only in the already-seen 3-decimal citations.

7. ERRATUM (Critic, 2026-11-19, flagged by Writer; REVIEW_E2_E3_RESULT.md and paper notes item 1): the earlier E2 safe line said 'every 95% CI above 0.25'. Exact lowest CI-lo is P3 0.24643343423835667 (brief 0.246; Table 1 0.2464), so that wording was false. It is corrected in the paper (abstract and §3.4) and in REVIEW_E2_E3_RESULT.md to 'every 95% CI lower bound at or above 0.24'. The exact P3 interval remains in Table 1.

8. E3 Europe post-hoc spread figures (IQRs, PI-width median/IQR, revision-term SDs, signed Spearman 0.59, leave-Europe 0.59, drop-LAC 0.48) are in RESULTS_E3.md and REVIEW_E2_E3_RESULT.md only. They are labeled post hoc, were computed by Critic in a /tmp copy, and are not in official.json. The paper uses those files' figures as written and does not recompute them.

9. E3 permutation p: official.json heterogeneity.p = 0.002; emitted heterogeneity_wording and the brief use 0.0020. Both are the same value. The paper uses 0.002 in the verbatim safe line and 0.0020 in the exact official line.

## Table

| claim | number | source file | field/line | MATCH |
|---|---|---|---|---|
| Paper date (America/New_York) | `19 November 2026` | box clock / user_info | today's date 2026-11-19 — Calendar date of this note, not a results figure. | MATCH |
| $0 spent | `$0` | PAPER_BRIEF.md | line 3 (Internal only. $0, free public data) | MATCH |
| Parent Critic review date | `18 November 2026` | REVIEW_RESULT.md; RESULTS.md | dateline / Status: SHIP (internal), 2026-11-18 | MATCH |
| Parent safe line, signed Spearman (2 d.p.) | `0.74` | outputs/heldout.json; REVIEW_RESULT.md safe line | primary.rho_signed | MATCH |
| Parent safe line, CI-lo (2 d.p.) | `0.65` | outputs/heldout.json; REVIEW_RESULT.md safe line | primary.ci95[0] | MATCH |
| Parent safe line, CI-hi (2 d.p.) | `0.81` | outputs/heldout.json; REVIEW_RESULT.md safe line | primary.ci95[1] | MATCH |
| Parent safe line, post-hoc revision partial (2 d.p.) | `0.60` | outputs/posthoc.json; REVIEW_RESULT.md safe line | partial_spearman_eF1_eF2_given_revision | MATCH |
| Parent safe line, own-vintage earlier pair (2 d.p.) | `0.22` | outputs/heldout.json; REVIEW_RESULT.md safe line | own_vintage_rescore_descriptive.rho_signed | MATCH |
| Parent official signed Spearman (4 d.p.) | `0.7398` | outputs/heldout.json | primary.rho_signed | MATCH |
| Parent official CI-lo (4 d.p.) | `0.6496` | outputs/heldout.json | primary.ci95[0] | MATCH |
| Parent official CI-hi (4 d.p.) | `0.8122` | outputs/heldout.json | primary.ci95[1] | MATCH |
| Parent n | `200` | outputs/heldout.json | primary.n | MATCH |
| Parent B | `5,000` | outputs/heldout.json | primary.B | MATCH |
| Bootstrap seed (official DEPTH and parent primary) | `20261119` | outputs/heldout.json and official JSONs | primary.seed / *_seed | MATCH |
| Parent pass line | `0.3` | outputs/heldout.json; RESULTS.md | primary.pass_line / kill_line threshold 0.3 | MATCH |
| Parent post-hoc revision partial (2 d.p., JSON) | `0.60` | outputs/posthoc.json; paper/CRITIC_PAPER_NOTES.md item 4 | partial_spearman_eF1_eF2_given_revision | MATCH |
| Parent post-hoc CI-lo (2 d.p., JSON) | `0.46` | outputs/posthoc.json; paper/CRITIC_PAPER_NOTES.md item 4 | partial_ci95[0] | MATCH |
| Parent post-hoc CI-hi (2 d.p., JSON) | `0.72` | outputs/posthoc.json; paper/CRITIC_PAPER_NOTES.md item 4 | partial_ci95[1] | MATCH |
| Parent post-hoc n | `200` | outputs/posthoc.json | n | MATCH |
| Parent post-hoc B | `2,000` | outputs/posthoc.json | partial_B | MATCH |
| Parent post-hoc seed | `1` | outputs/posthoc.json | partial_seed | MATCH |
| Own-vintage re-score (4 d.p.) | `0.2152` | outputs/heldout.json | own_vintage_rescore_descriptive.rho_signed | MATCH |
| Own-vintage CI-lo (4 d.p.) | `0.0554` | outputs/heldout.json | own_vintage_rescore_descriptive.ci95[0] | MATCH |
| Own-vintage CI-hi (4 d.p.) | `0.3606` | outputs/heldout.json | own_vintage_rescore_descriptive.ci95[1] | MATCH |
| Own-vintage n | `194` | outputs/heldout.json | own_vintage_rescore_descriptive.n | MATCH |
| Parent PREREG sha256 | `f35d861383c56aad20d9995827122253baa48e676334101e79c8d612d672d3b7` | PREREG.sha256; outputs/heldout.json | prereg_sha256 / file | MATCH |
| Gate zero official partial ρ (4 d.p.) | `0.7033` | depth_gate0/outputs/official.json | partial_quality_tfr_rho | MATCH |
| Gate zero CI-lo (4 d.p.) | `0.6032` | depth_gate0/outputs/official.json | partial_quality_tfr_lo | MATCH |
| Gate zero CI-hi (4 d.p.) | `0.7861` | depth_gate0/outputs/official.json | partial_quality_tfr_hi | MATCH |
| Gate zero n | `196` | depth_gate0/outputs/official.json | partial_quality_tfr_n / n_countries_primary | MATCH |
| Gate zero B | `5,000` | depth_gate0/outputs/official.json | partial_quality_tfr_B | MATCH |
| Gate zero KILL line | `0.2` | depth_gate0/outputs/official.json | threshold | MATCH |
| Gate zero min_n | `100` | depth_gate0/outputs/official.json | min_n | MATCH |
| Gate zero raw Spearman (4 d.p.) | `0.7331` | depth_gate0/outputs/official.json | raw_rho | MATCH |
| Gate zero raw CI-lo | `0.6432` | depth_gate0/outputs/official.json | raw_lo | MATCH |
| Gate zero raw CI-hi | `0.8095` | depth_gate0/outputs/official.json | raw_hi | MATCH |
| Gate zero revision co-headline (4 d.p.) | `0.5991` | depth_gate0/outputs/official.json | partial_revision_rho | MATCH |
| Gate zero revision CI-lo | `0.4559` | depth_gate0/outputs/official.json | partial_revision_lo | MATCH |
| Gate zero revision CI-hi | `0.7162` | depth_gate0/outputs/official.json | partial_revision_hi | MATCH |
| Gate zero RESULTS wording, partial ρ (2 d.p.) | `0.70` | depth_gate0/RESULTS.md § 'What this does and does not say'; official.json | partial_quality_tfr_rho | MATCH |
| Gate zero RESULTS wording, CI-lo (2 d.p.) | `0.60` | depth_gate0/RESULTS.md; official.json | partial_quality_tfr_lo | MATCH |
| Gate zero RESULTS wording, revision co-headline (2 d.p.) | `0.60` | depth_gate0/RESULTS.md; official.json | partial_revision_rho | MATCH |
| Gate zero RESULTS wording, revision CI-lo (2 d.p.) | `0.46` | depth_gate0/RESULTS.md; official.json | partial_revision_lo | MATCH |
| Caveat revision-controlled gate zero (2 d.p. ρ) | `0.60` | depth_gate0/outputs/official.json; PAPER_BRIEF.md mandatory caveat 1 | partial_revision_rho | MATCH |
| Caveat revision-controlled gate zero CI-lo (2 d.p.) | `0.46` | depth_gate0/outputs/official.json; PAPER_BRIEF.md mandatory caveat 1 | partial_revision_lo | MATCH |
| Caveat revision-controlled gate zero CI-hi (2 d.p.) | `0.72` | depth_gate0/outputs/official.json; PAPER_BRIEF.md mandatory caveat 1 | partial_revision_hi | MATCH |
| Countries dropped for missing recency | `4` | depth_gate0/outputs/official.json | n_dropped_missing_recency | MATCH |
| F1/F2 universe size (both errors) | `200` | depth_gate0/outputs/official.json | n_universe_both_errors | MATCH |
| Gate zero official.json sha256 | `65a055f8a185caa97a8acc4edcb571e53b872d89dd3254cadf92e435b68f4344` | depth_gate0/outputs/official.json | sha256 of file | MATCH |
| Gate zero manifest digest | `89c2cb81495422f7b74ff24e2d2ea2de97d6e9248717a9db56c88ce69fce42cd` | depth_gate0/outputs/official.json; depth_gate0/MANIFEST.sha256 | manifest_hash / file sha256 of MANIFEST.sha256 | MATCH |
| Recency as-of date | `2019-07-01` | depth_gate0/outputs/official.json | as_of | MATCH |
| UNSD census-dates last update | `03 February 2026` | PAPER_BRIEF.md data sources; depth_gate0/RESULTS.md data sources | opened page last-update stated in those files | MATCH |
| Sudan remap from-code | `736` | depth_gate0/outputs/official.json (and E1/E2/E3/E4) | code_remap | MATCH |
| Sudan remap to-code | `729` | depth_gate0/outputs/official.json (and E1/E2/E3/E4) | code_remap['736'] | MATCH |
| Universe country_code threshold | `900` | PAPER_BRIEF.md; SPEC.md / PREREGs | country_code < 900 | MATCH |
| F1 vs S2 signed Spearman in RESULTS wording (2 d.p.) | `0.95` | depth_gate0/outputs/official.json; depth_gate0/RESULTS.md | spearman_e_F1_e_S2 | MATCH |
| Caveat signed ρ ≈ 0.95 | `0.95` | PAPER_BRIEF.md mandatory caveats; official JSONs (see conflict) | gate0 spearman_e_F1_e_S2; also heldout descriptive_corr and E1 spearman_e_F1_e_S2 | MATCH |
| E1 safe line, partial Spearman (2 d.p.) | `0.53` | depth_e1/outputs/official.json; REVIEW_E1_RESULT.md safe line | partial_abs_given_logwidth80_rho | MATCH |
| E1 safe line, CI-lo (2 d.p.) | `0.41` | depth_e1/outputs/official.json; REVIEW_E1_RESULT.md safe line | partial_abs_given_logwidth80_lo | MATCH |
| E1 safe line, CI-hi (2 d.p.) | `0.64` | depth_e1/outputs/official.json; REVIEW_E1_RESULT.md safe line | partial_abs_given_logwidth80_hi | MATCH |
| E1 primary n | `200` | depth_e1/outputs/official.json | partial_abs_given_logwidth80_n | MATCH |
| E1 official partial ρ (6 d.p.) | `0.530978` | depth_e1/outputs/official.json | partial_abs_given_logwidth80_rho | MATCH |
| E1 official CI-lo (6 d.p.) | `0.408298` | depth_e1/outputs/official.json | partial_abs_given_logwidth80_lo | MATCH |
| E1 official CI-hi (6 d.p.) | `0.638456` | depth_e1/outputs/official.json | partial_abs_given_logwidth80_hi | MATCH |
| E1 official SE (5 d.p.) | `0.05933` | depth_e1/outputs/official.json | partial_abs_given_logwidth80_se | MATCH |
| E1 KILL line | `0.1` | depth_e1/outputs/official.json | threshold | MATCH |
| E1 raw \|e\| Spearman (6 d.p.) | `0.517057` | depth_e1/outputs/official.json | raw_abs_rho | MATCH |
| E1 raw CI-lo | `0.388623` | depth_e1/outputs/official.json | raw_abs_lo | MATCH |
| E1 raw CI-hi | `0.629317` | depth_e1/outputs/official.json | raw_abs_hi | MATCH |
| E1 qualifier partial (6 d.p.) | `0.508679` | depth_e1/outputs/official.json | partial_abs_given_logwidth80_and_revision_rho | MATCH |
| E1 qualifier CI-lo | `0.378003` | depth_e1/outputs/official.json | partial_abs_given_logwidth80_and_revision_lo | MATCH |
| E1 qualifier CI-hi | `0.621178` | depth_e1/outputs/official.json | partial_abs_given_logwidth80_and_revision_hi | MATCH |
| E1 signed co-headline given revision (6 d.p.) | `0.603135` | depth_e1/outputs/official.json | partial_signed_given_revision_rho | MATCH |
| E1 signed co-headline CI-lo | `0.461919` | depth_e1/outputs/official.json | partial_signed_given_revision_lo | MATCH |
| E1 signed co-headline CI-hi | `0.719185` | depth_e1/outputs/official.json | partial_signed_given_revision_hi | MATCH |
| Caveat E1 revision-controlled (2 d.p. ρ) | `0.51` | depth_e1/outputs/official.json; PAPER_BRIEF.md mandatory caveat 1 | partial_abs_given_logwidth80_and_revision_rho | MATCH |
| Caveat E1 revision-controlled CI-lo (2 d.p.) | `0.38` | depth_e1/outputs/official.json; PAPER_BRIEF.md mandatory caveat 1 | partial_abs_given_logwidth80_and_revision_lo | MATCH |
| Caveat E1 revision-controlled CI-hi (2 d.p.) | `0.62` | depth_e1/outputs/official.json; PAPER_BRIEF.md mandatory caveat 1 | partial_abs_given_logwidth80_and_revision_hi | MATCH |
| E1 seen analogue partial (3 d.p.) | `0.326` | depth_e1/outputs/se_boot.json | seen_pair.seen_rho | MATCH |
| E1 seen analogue CI-lo (3 d.p.) | `0.185` | depth_e1/outputs/se_boot.json | seen_pair.seen_lo | MATCH |
| E1 seen analogue CI-hi (3 d.p.) | `0.455` | depth_e1/outputs/se_boot.json | seen_pair.seen_hi | MATCH |
| E1 seen analogue n | `195` | depth_e1/outputs/se_boot.json | seen_pair.seen_n | MATCH |
| E1 seen analogue SE_boot (5 d.p.) | `0.06937` | depth_e1/outputs/se_boot.json | seen_pair.SE_boot | MATCH |
| E1 width vs \|e_F2\| Spearman (6 d.p.) | `0.008327` | depth_e1/outputs/official.json; depth_e1/outputs/posthoc_width_vs_abs_e_F2.json | spearman_abs_e_F2_logwidth80 / posthoc.rho | MATCH |
| E1 width vs \|e_F2\| post-hoc CI-lo (6 d.p.) | `−0.132271` | depth_e1/outputs/posthoc_width_vs_abs_e_F2.json | lo | MATCH |
| E1 width vs \|e_F2\| post-hoc CI-hi (6 d.p.) | `0.155554` | depth_e1/outputs/posthoc_width_vs_abs_e_F2.json | hi | MATCH |
| E1 width vs \|e_F2\| post-hoc SE | `0.073353` | depth_e1/outputs/posthoc_width_vs_abs_e_F2.json | se | MATCH |
| E1 width vs \|e_F2\| post-hoc n | `200` | depth_e1/outputs/posthoc_width_vs_abs_e_F2.json | n | MATCH |
| E1 width vs \|e_F2\| post-hoc B | `5,000` | depth_e1/outputs/posthoc_width_vs_abs_e_F2.json | B | MATCH |
| Caveat width Spearman (3 d.p.) | `0.008` | depth_e1/outputs/posthoc_width_vs_abs_e_F2.json; PAPER_BRIEF.md caveat 6 | rho | MATCH |
| Caveat width post-hoc CI-lo (2 d.p.) | `−0.13` | depth_e1/outputs/posthoc_width_vs_abs_e_F2.json; PAPER_BRIEF.md caveat 6 | lo | MATCH |
| Caveat width post-hoc CI-hi (2 d.p.) | `0.16` | depth_e1/outputs/posthoc_width_vs_abs_e_F2.json; PAPER_BRIEF.md caveat 6 | hi | MATCH |
| E1 already-seen 3 d.p. raw \|e\| (E4 / caveat citations) | `0.517` | depth_e1/outputs/official.json; PAPER_BRIEF.md | raw_abs_rho | MATCH |
| E1 already-seen 3 d.p. partial (E4 / caveat citations) | `0.531` | depth_e1/outputs/official.json; PAPER_BRIEF.md | partial_abs_given_logwidth80_rho | MATCH |
| E1 already-seen 3 d.p. partial CI-lo | `0.408` | depth_e1/outputs/official.json; PAPER_BRIEF.md | partial_abs_given_logwidth80_lo | MATCH |
| E1 already-seen 3 d.p. partial CI-hi (brief form 0.639) | `0.639` | PAPER_BRIEF.md; depth_e4_trust_table/PRODUCT.md; official.json (see conflict) | partial_abs_given_logwidth80_hi — JSON hi=0.6384562882856823. One-stage 3 d.p. = 0.638; two-stage via 4 d.p. 0.6385 = 0.639. Paper follows the brief/PRODUCT 0.639 in already-seen 3-decimal citations. | MATCH |
| E1 official.json sha256 | `18c95bb47e541191c55f88ceae15293d676d4959ba5a7e16333b88178e5a50ba` | depth_e1/outputs/official.json | sha256 of file | MATCH |
| E1 manifest v2 digest | `90bb04bf6f86d5c728686fab941f76fbbda0dc2c55d8daec8b1c57c9f2f8279a` | depth_e1/outputs/official.json | manifest_hash | MATCH |
| 80% PI (E1 width control and safe line) | `80` | depth_e1/RESULTS_E1.md; REVIEW_E1_RESULT.md; official field names | WPP 2019 80% TFR PI width for 2020–2025 | MATCH |
| 95% CI label (recurring) | `95` | official JSONs (percentile 2.5 / 97.5 country bootstrap) | CI construction | MATCH |
| E2 official call (4/4 pairs GO) | `4/4` | depth_e2_vintages/outputs/official.json | n_pairs_go / n_pairs (4 of 4) | MATCH |
| E2 n_pairs_go | `4` | depth_e2_vintages/outputs/official.json | n_pairs_go | MATCH |
| E2 pairs required in the rule (at least three of four) | `3` | depth_e2_vintages/outputs/official.json; RESULTS_E2.md | n_pairs_required | MATCH |
| E2 \|e\| Spearman 2017 vs 2019 vintages (4 d.p.) | `0.6936` | depth_e2_vintages/outputs/official.json | abs_spearman_e_2017_vs_2019.rho | MATCH |
| E2 2017 vs 2019 CI-lo | `0.5869` | depth_e2_vintages/outputs/official.json | abs_spearman_e_2017_vs_2019.lo | MATCH |
| E2 2017 vs 2019 CI-hi | `0.7798` | depth_e2_vintages/outputs/official.json | abs_spearman_e_2017_vs_2019.hi | MATCH |
| E2 2017 vs 2019 n | `200` | depth_e2_vintages/outputs/official.json | abs_spearman_e_2017_vs_2019.n | MATCH |
| E2 safe line / caveat rounding of 0.6936 | `0.69` | depth_e2_vintages/outputs/official.json; PAPER_BRIEF.md | abs_spearman_e_2017_vs_2019.rho | MATCH |
| E2 safe line, lowest pair point (2 d.p.) | `0.38` | depth_e2_vintages/outputs/official.json; REVIEW_E2_E3_RESULT.md safe line | pairs[P3].rho | MATCH |
| E2 safe line, highest pair point (2 d.p.) | `0.71` | depth_e2_vintages/outputs/official.json; REVIEW_E2_E3_RESULT.md safe line | pairs[P2].rho | MATCH |
| E2 corrected line, every 95% CI lower bound at or above 0.24 | `0.24` | REVIEW_E2_E3_RESULT.md corrected safe line and erratum; paper/CRITIC_PAPER_NOTES.md item 1; official.json pairs[P3].lo | pairs[P3].lo; all four pair lo values are >= 0.24 — Exact P3 lo = 0.24643343423835667 (brief 0.246; Table 1 0.2464). The corrected line is 'every 95% CI lower bound at or above 0.24', which is true of all four pairs. | MATCH |
| E2 P1 partial (4 d.p.) | `0.4368` | depth_e2_vintages/outputs/official.json | pairs[P1].rho | MATCH |
| E2 P1 CI-lo | `0.3010` | depth_e2_vintages/outputs/official.json | pairs[P1].lo | MATCH |
| E2 P1 CI-hi | `0.5601` | depth_e2_vintages/outputs/official.json | pairs[P1].hi | MATCH |
| E2 P1 early vintage | `2015` | depth_e2_vintages/outputs/official.json | pairs[P1].early_vintage | MATCH |
| E2 P1 late vintage | `2019` | depth_e2_vintages/outputs/official.json | pairs[P1].late_vintage | MATCH |
| E2 P2 partial | `0.7109` | depth_e2_vintages/outputs/official.json | pairs[P2].rho | MATCH |
| E2 P2 CI-lo | `0.6187` | depth_e2_vintages/outputs/official.json | pairs[P2].lo | MATCH |
| E2 P2 CI-hi | `0.7884` | depth_e2_vintages/outputs/official.json | pairs[P2].hi | MATCH |
| E2 P2 early vintage | `2015` | depth_e2_vintages/outputs/official.json | pairs[P2].early_vintage | MATCH |
| E2 P2 late vintage | `2017` | depth_e2_vintages/outputs/official.json | pairs[P2].late_vintage | MATCH |
| E2 P3 partial | `0.3804` | depth_e2_vintages/outputs/official.json | pairs[P3].rho | MATCH |
| E2 P3 CI-lo (4 d.p.) | `0.2464` | depth_e2_vintages/outputs/official.json | pairs[P3].lo | MATCH |
| E2 P3 CI-lo (brief 3 d.p.) | `0.246` | depth_e2_vintages/outputs/official.json; PAPER_BRIEF.md | pairs[P3].lo | MATCH |
| E2 P3 CI-hi | `0.5037` | depth_e2_vintages/outputs/official.json | pairs[P3].hi | MATCH |
| E2 P3 early vintage | `2012` | depth_e2_vintages/outputs/official.json | pairs[P3].early_vintage | MATCH |
| E2 P3 late vintage | `2019` | depth_e2_vintages/outputs/official.json | pairs[P3].late_vintage | MATCH |
| E2 P4 partial | `0.5329` | depth_e2_vintages/outputs/official.json | pairs[P4].rho | MATCH |
| E2 P4 CI-lo | `0.4200` | depth_e2_vintages/outputs/official.json | pairs[P4].lo | MATCH |
| E2 P4 CI-hi | `0.6304` | depth_e2_vintages/outputs/official.json | pairs[P4].hi | MATCH |
| E2 P4 early vintage | `2012` | depth_e2_vintages/outputs/official.json | pairs[P4].early_vintage | MATCH |
| E2 P4 late vintage | `2017` | depth_e2_vintages/outputs/official.json | pairs[P4].late_vintage | MATCH |
| E2 official.json sha256 | `2404219ca71191f612e91be959083ba95be2dba795966ebf1b1b72273a14bbbf` | depth_e2_vintages/outputs/official.json | sha256 of file | MATCH |
| E2 manifest v2 digest | `226f3475d9f0a49f3ec38e732f2c7324c6f66821d8f7c8d7dc2f403f8ca99127` | depth_e2_vintages/outputs/official.json | manifest_hash | MATCH |
| E3 Africa partial (4 d.p.) | `0.5960` | depth_e3_regions/outputs/official.json | areas.Africa.rho | MATCH |
| E3 Africa CI-lo | `0.3710` | depth_e3_regions/outputs/official.json | areas.Africa.lo | MATCH |
| E3 Africa CI-hi | `0.7592` | depth_e3_regions/outputs/official.json | areas.Africa.hi | MATCH |
| E3 Africa n | `57` | depth_e3_regions/outputs/official.json | areas.Africa.n | MATCH |
| E3 Africa revision partial | `0.5698` | depth_e3_regions/outputs/official.json | areas.Africa.revision_partial_rho | MATCH |
| E3 Africa revision CI-lo | `0.3292` | depth_e3_regions/outputs/official.json | areas.Africa.revision_partial_lo | MATCH |
| E3 Africa revision CI-hi | `0.7438` | depth_e3_regions/outputs/official.json | areas.Africa.revision_partial_hi | MATCH |
| E3 Asia partial | `0.5879` | depth_e3_regions/outputs/official.json | areas.Asia.rho | MATCH |
| E3 Asia CI-lo | `0.3642` | depth_e3_regions/outputs/official.json | areas.Asia.lo | MATCH |
| E3 Asia CI-hi | `0.7529` | depth_e3_regions/outputs/official.json | areas.Asia.hi | MATCH |
| E3 Asia n | `51` | depth_e3_regions/outputs/official.json | areas.Asia.n | MATCH |
| E3 Asia revision partial | `0.5880` | depth_e3_regions/outputs/official.json | areas.Asia.revision_partial_rho | MATCH |
| E3 Asia revision CI-lo | `0.3226` | depth_e3_regions/outputs/official.json | areas.Asia.revision_partial_lo | MATCH |
| E3 Asia revision CI-hi | `0.7683` | depth_e3_regions/outputs/official.json | areas.Asia.revision_partial_hi | MATCH |
| E3 LAC partial | `0.7572` | depth_e3_regions/outputs/official.json | areas['Latin America and the Caribbean'].rho | MATCH |
| E3 LAC CI-lo | `0.5488` | depth_e3_regions/outputs/official.json | areas['Latin America and the Caribbean'].lo | MATCH |
| E3 LAC CI-hi | `0.8811` | depth_e3_regions/outputs/official.json | areas['Latin America and the Caribbean'].hi | MATCH |
| E3 LAC n | `38` | depth_e3_regions/outputs/official.json | areas['Latin America and the Caribbean'].n | MATCH |
| E3 LAC revision partial | `0.7129` | depth_e3_regions/outputs/official.json | areas['Latin America and the Caribbean'].revision_partial_rho | MATCH |
| E3 LAC revision CI-lo | `0.4395` | depth_e3_regions/outputs/official.json | areas['Latin America and the Caribbean'].revision_partial_lo | MATCH |
| E3 LAC revision CI-hi | `0.8632` | depth_e3_regions/outputs/official.json | areas['Latin America and the Caribbean'].revision_partial_hi | MATCH |
| E3 Europe partial | `0.1392` | depth_e3_regions/outputs/official.json | areas.Europe.rho | MATCH |
| E3 Europe CI-lo | `−0.2058` | depth_e3_regions/outputs/official.json | areas.Europe.lo | MATCH |
| E3 Europe CI-hi | `0.4524` | depth_e3_regions/outputs/official.json | areas.Europe.hi | MATCH |
| E3 Europe n | `39` | depth_e3_regions/outputs/official.json | areas.Europe.n | MATCH |
| E3 Europe SE | `0.1720` | depth_e3_regions/outputs/official.json | areas.Europe.se | MATCH |
| E3 Europe revision partial | `−0.2647` | depth_e3_regions/outputs/official.json | areas.Europe.revision_partial_rho | MATCH |
| E3 Europe revision CI-lo | `−0.5435` | depth_e3_regions/outputs/official.json | areas.Europe.revision_partial_lo | MATCH |
| E3 Europe revision CI-hi | `0.1043` | depth_e3_regions/outputs/official.json | areas.Europe.revision_partial_hi | MATCH |
| E3 safe line, three-area low (2 d.p.) | `0.59` | depth_e3_regions/outputs/official.json; REVIEW_E2_E3_RESULT.md safe line | min(Africa, Asia) point estimates | MATCH |
| E3 safe line, three-area high (2 d.p.) | `0.76` | depth_e3_regions/outputs/official.json; REVIEW_E2_E3_RESULT.md safe line | areas.LAC.rho | MATCH |
| E3 safe line, Europe point (2 d.p.) | `0.14` | depth_e3_regions/outputs/official.json; REVIEW_E2_E3_RESULT.md safe line | areas.Europe.rho | MATCH |
| E3 safe line, Europe CI-lo (2 d.p.) | `−0.21` | depth_e3_regions/outputs/official.json; REVIEW_E2_E3_RESULT.md safe line | areas.Europe.lo | MATCH |
| E3 safe line, Europe CI-hi (2 d.p.) | `0.45` | depth_e3_regions/outputs/official.json; REVIEW_E2_E3_RESULT.md safe line | areas.Europe.hi | MATCH |
| E3 safe line / official permutation p (3 d.p.) | `0.002` | depth_e3_regions/outputs/official.json | heterogeneity.p | MATCH |
| E3 permutation p (4 d.p., as in brief and heterogeneity_wording) | `0.0020` | depth_e3_regions/outputs/official.json heterogeneity_wording; RESULTS_E3.md | heterogeneity.p / heterogeneity_wording | MATCH |
| E3 observed range (4 d.p.) | `0.6181` | depth_e3_regions/outputs/official.json | heterogeneity.observed_range | MATCH |
| E3 n_primary | `200` | depth_e3_regions/outputs/official.json | n_primary | MATCH |
| E3 large-area n range low (brief '38–57') | `38` | depth_e3_regions/outputs/official.json | LAC n (smallest of four call areas) | MATCH |
| E3 large-area n range high | `57` | depth_e3_regions/outputs/official.json | Africa n (largest of four call areas) | MATCH |
| Europe \|e\| CI includes 0.4 (statement) | `0.4` | depth_e3_regions/outputs/official.json; RESULTS_E3.md; PAPER_BRIEF.md | areas.Europe.hi = 0.4524, which includes 0.4 | MATCH |
| Pre-registered Europe MDE | `0.48` | depth_e3_regions/PREREG.md MDE table; RESULTS_E3.md | Europe MDE (2.8×SE) = 0.484, reported as 0.48 | MATCH |
| Pre-registered seen-pair MDE range low | `0.28` | depth_e3_regions/PREREG.md (Africa MDE 0.278); RESULTS_E3.md; official heterogeneity_wording | MDE 0.28–0.48 | MATCH |
| Pre-registered seen-pair MDE range high | `0.48` | depth_e3_regions/PREREG.md (Europe 0.484, LAC 0.479); RESULTS_E3.md | MDE 0.28–0.48 | MATCH |
| E3 official.json sha256 | `d48f0856a8c336e1ac6371684856d70a919104cded7f72e341aa8e18d0b604be` | depth_e3_regions/outputs/official.json | sha256 of file | MATCH |
| E3 manifest v2 digest | `21d107b924cae31f6494e7b9394905afab121e204d41da69c836dd49d75a86c2` | depth_e3_regions/outputs/official.json | manifest_hash | MATCH |
| Post hoc: Europe past \|e\| IQR | `0.126` | depth_e3_regions/RESULTS_E3.md (post-hoc note); REVIEW_E2_E3_RESULT.md | post-hoc /tmp Critic figures, not in official.json — Not independently recomputed this turn; paper matches RESULTS_E3.md and the Critic review exactly. | MATCH |
| Post hoc: other-area past \|e\| IQR low | `0.18` | depth_e3_regions/RESULTS_E3.md; REVIEW_E2_E3_RESULT.md | post-hoc, not in official.json | MATCH |
| Post hoc: other-area past \|e\| IQR high | `0.29` | depth_e3_regions/RESULTS_E3.md; REVIEW_E2_E3_RESULT.md | post-hoc, not in official.json | MATCH |
| Post hoc: Europe future \|e\| IQR | `0.145` | depth_e3_regions/RESULTS_E3.md; REVIEW_E2_E3_RESULT.md | post-hoc, not in official.json | MATCH |
| Post hoc: other-area future \|e\| IQR low | `0.27` | depth_e3_regions/RESULTS_E3.md; REVIEW_E2_E3_RESULT.md | post-hoc, not in official.json | MATCH |
| Post hoc: other-area future \|e\| IQR high | `0.34` | depth_e3_regions/RESULTS_E3.md; REVIEW_E2_E3_RESULT.md | post-hoc, not in official.json | MATCH |
| Post hoc: Europe 80% PI width median | `0.243` | depth_e3_regions/RESULTS_E3.md; REVIEW_E2_E3_RESULT.md | post-hoc, not in official.json | MATCH |
| Post hoc: Europe 80% PI width IQR | `0.020` | depth_e3_regions/RESULTS_E3.md; REVIEW_E2_E3_RESULT.md | post-hoc, not in official.json | MATCH |
| Post hoc: Europe revision-term SD | `0.06` | depth_e3_regions/RESULTS_E3.md; REVIEW_E2_E3_RESULT.md | post-hoc, not in official.json | MATCH |
| Post hoc: other-area revision-term SD low | `0.12` | depth_e3_regions/RESULTS_E3.md; REVIEW_E2_E3_RESULT.md | post-hoc, not in official.json | MATCH |
| Post hoc: other-area revision-term SD high | `0.16` | depth_e3_regions/RESULTS_E3.md; REVIEW_E2_E3_RESULT.md | post-hoc, not in official.json | MATCH |
| Post hoc: Europe signed Spearman | `0.59` | depth_e3_regions/RESULTS_E3.md; REVIEW_E2_E3_RESULT.md | post-hoc, not in official.json | MATCH |
| Post hoc: pooled partial leaving Europe out | `0.59` | depth_e3_regions/RESULTS_E3.md; REVIEW_E2_E3_RESULT.md | post-hoc, not in official.json | MATCH |
| Post hoc: pooled partial dropping LAC | `0.48` | depth_e3_regions/RESULTS_E3.md; REVIEW_E2_E3_RESULT.md | post-hoc, not in official.json | MATCH |
| E4 table n | `200` | depth_e4_trust_table/outputs/trust_table_meta.json | n | MATCH |
| E4 q1 (4 d.p.) | `0.1150` | depth_e4_trust_table/outputs/trust_table_meta.json | q1 | MATCH |
| E4 q2 (4 d.p.) | `0.2434` | depth_e4_trust_table/outputs/trust_table_meta.json | q2 | MATCH |
| E4 n_tier1 | `67` | depth_e4_trust_table/outputs/trust_table_meta.json | n_tier1 | MATCH |
| E4 n_tier2 | `66` | depth_e4_trust_table/outputs/trust_table_meta.json | n_tier2 | MATCH |
| E4 n_tier3 | `67` | depth_e4_trust_table/outputs/trust_table_meta.json | n_tier3 | MATCH |
| E4 tier counts written 67 / 66 / 67 | `67 / 66 / 67` | depth_e4_trust_table/outputs/trust_table_meta.json; trust_table.csv | n_tier1 / n_tier2 / n_tier3 | MATCH |
| E4 S1→S2 tier Spearman (3 d.p.) | `0.361` | depth_e4_trust_table/outputs/trust_table_meta.json | s1s2_tier_spearman | MATCH |
| E4 S1→S2 tier CI-lo | `0.233` | depth_e4_trust_table/outputs/trust_table_meta.json | s1s2_tier_lo | MATCH |
| E4 S1→S2 tier CI-hi | `0.480` | depth_e4_trust_table/outputs/trust_table_meta.json | s1s2_tier_hi | MATCH |
| E4 S1→S2 n | `195` | depth_e4_trust_table/outputs/trust_table_meta.json | s1s2_n | MATCH |
| E4 S1→S2 mean \|e\| tier 1 | `0.155` | depth_e4_trust_table/outputs/trust_table_meta.json | s1s2_mean_abs_t1 | MATCH |
| E4 S1→S2 mean \|e\| tier 2 | `0.214` | depth_e4_trust_table/outputs/trust_table_meta.json | s1s2_mean_abs_t2 | MATCH |
| E4 S1→S2 mean \|e\| tier 3 | `0.392` | depth_e4_trust_table/outputs/trust_table_meta.json | s1s2_mean_abs_t3 | MATCH |
| E4 future-validation planned KILL line (unhashed, not run) | `0.1` | depth_e4_trust_table/VALIDATION_FUTURE_WPP.md; PAPER_BRIEF.md | intended CI-lo < 0.1 on a future WPP release; not a result | MATCH |
| F1 past vintage / safe-line 2017 projections | `2017` | outputs/heldout.json; official JSONs / RESULTS | F1 = WPP 2017 proj 2015-2020 | MATCH |
| F1 target period start | `2015` | outputs/heldout.json primary.F1 | 2015-2020 | MATCH |
| F1 target period end / F1 realized end | `2020` | outputs/heldout.json primary.F1 | 2015-2020 / realized 2016-2020 | MATCH |
| F1 realized years start | `2016` | outputs/heldout.json primary.F1 | mean of WPP 2024 est 2016-2020 | MATCH |
| F2 late vintage / safe-line 2019 projections | `2019` | outputs/heldout.json primary.F2 | WPP 2019 proj 2020-2025 | MATCH |
| F2 target period start | `2020` | outputs/heldout.json primary.F2 | 2020-2025 | MATCH |
| F2 target period end | `2025` | outputs/heldout.json primary.F2 | 2020-2025 | MATCH |
| F2 realized years start | `2021` | outputs/heldout.json primary.F2 | mean of WPP 2024 est 2021-2023 | MATCH |
| F2 realized years end (3-year mean) | `2023` | outputs/heldout.json primary.F2 | 2021-2023 | MATCH |
| Realized source release | `2024` | all official files; PAPER_BRIEF.md | against WPP 2024 estimates | MATCH |
| Revision term earlier vintage | `2022` | outputs/posthoc.json; gate0/E1 RESULTS | WPP 2022 estimate of 2015-2020 | MATCH |
| WPP 2015 width vintage for S1→S2 analogue | `2015` | depth_e1/outputs/se_boot.json; RESULTS_E1.md | log(WPP 2015 80% width for 2015–2020) | MATCH |
| Screen-pair shared realized years start | `2016` | outputs/heldout.json; RESULTS.md | F1 shares S2 realized years 2016–2020 | MATCH |
| Safe-line window shorthand 2015–20 | `2015–20` | REVIEW_E1_RESULT.md safe line; heldout.json F1 2015-2020 | typographic form of 2015–2020 | MATCH |
| Safe-line window shorthand 2020–25 | `2020–25` | REVIEW_E1_RESULT.md / parent safe line; heldout.json F2 2020-2025 | typographic form of 2020–2025 (F2 also 2020-25 in parent safe line) | MATCH |
| Seen-window shorthand 2021–23 | `2021–23` | official window_label / heldout.json F2 realized 2021-2023 | typographic form of 2021–2023 | MATCH |
| Parent safe line 2015-20 (hyphen form) | `2015-20` | REVIEW_RESULT.md safe line | verbatim safe line | MATCH |
| Parent safe line 2020-25 (hyphen form) | `2020-25` | REVIEW_RESULT.md safe line | verbatim safe line | MATCH |
| Feeder vintage list includes 2010 | `2010` | PAPER_BRIEF.md data sources; depth_gate0/RESULTS.md | wpp_vintages_tfr_medium_long.csv.gz vintages | MATCH |
| Feeder vintage list includes 2012 | `2012` | PAPER_BRIEF.md data sources; depth_gate0/RESULTS.md | wpp_vintages_tfr_medium_long.csv.gz vintages | MATCH |
| Feeder vintage list includes 2015 | `2015` | PAPER_BRIEF.md data sources; depth_gate0/RESULTS.md | wpp_vintages_tfr_medium_long.csv.gz vintages | MATCH |
| Feeder vintage list includes 2017 | `2017` | PAPER_BRIEF.md data sources; depth_gate0/RESULTS.md | wpp_vintages_tfr_medium_long.csv.gz vintages | MATCH |
| Feeder vintage list includes 2019 | `2019` | PAPER_BRIEF.md data sources; depth_gate0/RESULTS.md | wpp_vintages_tfr_medium_long.csv.gz vintages | MATCH |
| Feeder vintage list includes 2022 | `2022` | PAPER_BRIEF.md data sources; depth_gate0/RESULTS.md | wpp_vintages_tfr_medium_long.csv.gz vintages | MATCH |
| Feeder vintage list includes 2024 | `2024` | PAPER_BRIEF.md data sources; depth_gate0/RESULTS.md | wpp_vintages_tfr_medium_long.csv.gz vintages | MATCH |
| CRAN wpp2010 package version | `1.2-0` | PAPER_BRIEF.md data sources | PAPER_BRIEF.md CRAN wpp2010_1.2-0.tar.gz | MATCH |
| CRAN wpp2012 package version | `2.2-1` | PAPER_BRIEF.md data sources | PAPER_BRIEF.md CRAN wpp2012_2.2-1.tar.gz | MATCH |
| CRAN wpp2015 package version | `1.1-3` | PAPER_BRIEF.md data sources | PAPER_BRIEF.md CRAN wpp2015_1.1-3.tar.gz | MATCH |
| CRAN wpp2017 package version | `1.2-3` | PAPER_BRIEF.md data sources | PAPER_BRIEF.md CRAN wpp2017_1.2-3.tar.gz | MATCH |
| CRAN wpp2019 package version | `1.1-1` | PAPER_BRIEF.md data sources | PAPER_BRIEF.md CRAN wpp2019_1.1-1.tar.gz | MATCH |
| Alkema et al. year | `2011` | PAPER_BRIEF.md data sources | Alkema, L., et al. (2011) | MATCH |
| Alkema et al. journal pagination | `48:815–839` | PAPER_BRIEF.md data sources | Demography 48:815–839 | MATCH |
| TopDown Econ pooled revisions count | `16` | PAPER_BRIEF.md; README.md line 1 | pooled MAPE across 16 revisions (1992–2024); prior art, not this paper's errors | MATCH |
| TopDown Econ revision-year start | `1992` | PAPER_BRIEF.md; README.md line 1 | 1992–2024 prior-art span | MATCH |
| TopDown Econ revision-year end | `2024` | PAPER_BRIEF.md; README.md line 1 | 1992–2024 prior-art span | MATCH |
| WPP licence CC BY 3.0 IGO | `3.0` | PAPER_BRIEF.md data sources | CC BY 3.0 IGO | MATCH |
| Opened source HTTP status (UNSD and DHS pages) | `200` | PAPER_BRIEF.md; depth_gate0/RESULTS.md | opened HTTP 200 | MATCH |
| Alkema local path mention year already covered; depth_e4 VALIDATION mentions WPP after 2024 | `2024` | VALIDATION_FUTURE_WPP.md; PAPER_BRIEF.md | future release after 2024 (unhashed, not run) | MATCH |
| F1 target window (full) | `2015–2020` | outputs/heldout.json primary.F1 | 2015-2020 | MATCH |
| F1 realized window (full) | `2016–2020` | outputs/heldout.json primary.F1; posthoc revision term | 2016-2020 | MATCH |
| F2 target / width-control window (full) | `2020–2025` | outputs/heldout.json primary.F2; E1 width field | 2020-2025 | MATCH |
| F2 realized window (full) | `2021–2023` | outputs/heldout.json primary.F2 | 2021-2023 | MATCH |
| TopDown prior-art span (full) | `1992–2024` | PAPER_BRIEF.md; README.md line 1 | 1992–2024 | MATCH |
| Calendar year 2026 (paper date, parent review date, census last update) | `2026` | user_info today; REVIEW_RESULT.md 2026-11-18; PAPER_BRIEF.md / RESULTS census last update 03 February 2026 | calendar year, not a results figure | MATCH |
| Document heading Section 1 Introduction | `1` | paper/PAPER.md (structural) | section number, not a results figure | MATCH |
| Document heading Section 2 Data and methods | `2` | paper/PAPER.md (structural) | section number, not a results figure | MATCH |
| Document heading Section 3 Results (and 3.x) | `3` | paper/PAPER.md (structural) | section number, not a results figure | MATCH |
| Document heading Section 4 Limitations | `4` | paper/PAPER.md (structural) | section number, not a results figure | MATCH |
| Document heading Section 5 Data sources | `5` | paper/PAPER.md (structural) | section number, not a results figure | MATCH |
| Document heading Subsection 3.1 Parent table | `3.1` | paper/PAPER.md (structural) | section number, not a results figure | MATCH |
| Document heading Subsection 3.2 Gate zero | `3.2` | paper/PAPER.md (structural) | section number, not a results figure | MATCH |
| Document heading Subsection 3.3 E1 | `3.3` | paper/PAPER.md (structural) | section number, not a results figure | MATCH |
| Document heading Subsection 3.4 E2 | `3.4` | paper/PAPER.md (structural) | section number, not a results figure | MATCH |
| Document heading Subsection 3.5 E3 | `3.5` | paper/PAPER.md (structural) | section number, not a results figure | MATCH |
| Document heading Subsection 3.6 E4 (also referenced in review-status line) | `3.6` | paper/PAPER.md (structural) | section number, not a results figure | MATCH |
| Table 1 label | `1` | paper/PAPER.md (structural) | E2 table number | MATCH |
| Table 2 label | `2` | paper/PAPER.md (structural) | E3 table number | MATCH |
| E4 tier 1 label | `1` | depth_e4_trust_table/PRODUCT.md; meta n_tier1 | tier 1 = smaller past miss | MATCH |
| E4 tier 2 label | `2` | depth_e4_trust_table/PRODUCT.md | tercile 2 | MATCH |
| E4 tier 3 label | `3` | depth_e4_trust_table/PRODUCT.md | tercile 3 | MATCH |
| Manifest label v2 (E1/E2/E3) | `v2` | official.json manifest_hash rows; PAPER_BRIEF.md | v2 manifest digests | MATCH |
| E4 superseded v1 manifest label | `v1` | depth_e4_trust_table/MANIFEST_v1_SUPERSEDED.sha256; REVIEW_E2_E4_PLAN.md | v1 manifest withdrawn as a test | MATCH |
| Limitation numbering 1–6 | `6` | PAPER_BRIEF.md mandatory caveats (six items) | six mandatory caveats, echoed as numbered 1–6 | MATCH |

## Token-coverage leftovers

None. Every numeric token in `PAPER.md` maps to a row above or to a
compound already checked (for example `5,000`, `2015–20`, `19 November 2026`).

