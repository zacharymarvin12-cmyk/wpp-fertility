# Addendum — E5 TFR-level baseline (post-hoc, seen window)

This addendum supplements the paper and does not change any file under the hashed E5 sources (`PREREG.md`, `src/`, `tests/`, `AMENDMENTS.md`). The reproduction snapshot (`repro-bundle/`, 338 entries) had its `MANIFEST.sha256` regenerated on 29 November 2026 for the E1 CI-hi typo fix (print 0.638, not 0.639), the paper_check errata path, and the bundle copy of ERRATA.md; file sha `dbf8dc0f4968a22bf408c3ee5f89cfc3f7a3bafd52035ed9997e9c53e5a0a418`. The lab frozen bundle (`3a0bddc3…`, frozen 24 November 2026, 12:24 AM ET) is unchanged.

Post-hoc, on the same seen window already scored by E1 (WPP 2019 forecasts for 2021–23, against WPP 2024 estimates; not an independent replication). The TFR level known at forecast time is L19 (WPP 2019 `est`, 2015–2020), not the realized WPP 2024 level. Authority: `depth_e5_level_baseline/outputs/official.json` (sha256 `a2f1d611e79f3ad28a3b7b6ccbc8b4d59485bbf8259a5ac9d05ce850def4a4a8`). PREREG `a77a82da…` + A1 (wording split landed before the run). n = 200, 0 excluded, B = 5000, seed 20261119. Call: GO. Primary partial |e| given log width + L19 is 0.530 [0.406, 0.638]; ρ(past |e|, future |e|) = 0.517; ρ(L19, future |e|) = 0.039; paired Δ = past − level +0.478 [+0.312, +0.637] PAST_BETTER. E1's frozen call and wording are unchanged. Secondaries (c) ρ(log width, L19) = 0.893 and (d) relative-error partial 0.532 [0.403, 0.644] stay in the E5 folder.

**Reviewer-accepted safe line** (verbatim; E5 result check, 25 November 2026, 2:17 PM ET; rerun byte-identical to official.json):

> Post-hoc, on the same seen window: adding the TFR level known at forecast time leaves E1's |e| persistence unchanged (partial ρ 0.53 [0.41, 0.64]); level alone barely ranks future miss size (ρ 0.04).

**Registered GO wording** (verbatim from official.json / RESULTS.md; not the same prose as the reviewer-accepted safe line; the rounded partial is the same):

> Past miss size still predicted future miss size after accounting for both the UN's own uncertainty width and the TFR level known at forecast time (partial rho 0.53 [0.41, 0.64]; post-hoc addendum, seen window).

**Sources (read-only authorities in this package):**
- `depth_e5_level_baseline/RESULTS.md`
- `depth_e5_level_baseline/outputs/official.json` and `outputs/official.sha256`
- `depth_e5_level_baseline/PREREG.md`, `AMENDMENTS.md` (A1), `CRITIC_CLEARED_E5` (pre-registration unlock token; filename retained because the official runner requires it)
- Internal reproducibility check (accepted): E5 result check, 25 November 2026, 2:17 PM ET
- Snapshot pointer: `repro-bundle/MANIFEST.sha256` (file sha `dbf8dc0f4968a22bf408c3ee5f89cfc3f7a3bafd52035ed9997e9c53e5a0a418`, regenerated 29 November 2026; 338 entries). The lab frozen bundle (`3a0bddc3…`) is unchanged.

See `NUMBER_CHECK.md` for the extraction check of every number above against official.json / RESULTS.md.
