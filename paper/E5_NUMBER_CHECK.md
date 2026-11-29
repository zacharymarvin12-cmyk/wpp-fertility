# Number check — wpp-tfr-error-table living PAPER.md, E5 post-hoc addendum (outside bundle)

25 November 2026 (America/New_York). Packaging of the living-paper E5 addendum section, after independent review.

**Scope.** Checks only the appended Section 6 in living `paper/PAPER.md`. The frozen bundle copy is not edited. E1's frozen call and wording are unchanged. Secondaries (c) and (d) are not printed in the paper.

**Authorities.** `depth_e5_level_baseline/outputs/official.json` (sha256 `a2f1d611e79f3ad28a3b7b6ccbc8b4d59485bbf8259a5ac9d05ce850def4a4a8`); registered GO wording also in `depth_e5_level_baseline/RESULTS.md` (identical to official.json `wording`); Reviewer-accepted safe line from the accepted `addendum_e5/ADDENDUM.md`. Numbers in the paper were copied from the accepted ADDENDUM.md. Rounding is decimal half-up, matching `addendum_e5/NUMBER_CHECK.md`. No estimate was recomputed.

| Claim in living PAPER.md §6 | Source | Field | Exact value | Display | Status |
|---|---|---|---|---|---|
| primary partial 0.530 | `official.json` | `primary_partial.rho` | 0.5303710687035313 | 0.530 | MATCH |
| primary lo 0.406 | `official.json` | `primary_partial.lo` | 0.4059291881049362 | 0.406 | MATCH |
| primary hi 0.638 | `official.json` | `primary_partial.hi` | 0.6384032410329693 | 0.638 | MATCH |
| safe-line partial 0.53 | `official.json` | `primary_partial.rho` | 0.5303710687035313 | 0.53 | MATCH |
| safe-line lo 0.41 | `official.json` | `primary_partial.lo` | 0.4059291881049362 | 0.41 | MATCH |
| safe-line hi 0.64 | `official.json` | `primary_partial.hi` | 0.6384032410329693 | 0.64 | MATCH |
| ρ past 0.517 | `official.json` | `delta.rho_past` | 0.5170571203244646 | 0.517 | MATCH |
| ρ level 0.039 | `official.json` | `delta.rho_level` | 0.03886244016269179 | 0.039 | MATCH |
| Reviewer gloss level ρ 0.04 | `official.json` | `delta.rho_level` | 0.03886244016269179 | 0.04 | MATCH |
| Δ +0.478 | `official.json` | `delta.est` | 0.4781946801617728 | +0.478 | MATCH |
| Δ lo +0.312 | `official.json` | `delta.lo` | 0.3120347595269597 | +0.312 | MATCH |
| Δ hi +0.637 | `official.json` | `delta.hi` | 0.6368155931228856 | +0.637 | MATCH |
| Δ label PAST_BETTER | `official.json` | `delta.label` | PAST_BETTER | PAST_BETTER | MATCH |
| n = 200 | `official.json` | `n` | 200 | 200 | MATCH |
| 0 excluded | `official.json` | `excluded_missing` | 0 | 0 | MATCH |
| B = 5000 | `official.json` | `B` | 5000 | 5000 | MATCH |
| seed 20261119 | `official.json` | `seed` | 20261119 | 20261119 | MATCH |
| Call: GO | `official.json` | `call` | GO | GO | MATCH |
| registered GO wording verbatim | `official.json wording / RESULTS.md` | `wording` | verbatim | verbatim | MATCH |
| Reviewer-accepted safe line verbatim as gloss | `accepted ADDENDUM.md` | `safe line` | verbatim | verbatim | MATCH |
| order: registered wording then reviewer gloss | packaging review | `lead with registered GO wording` | order | registered first | MATCH |
| official.json sha256 in addendum | `official.json` | `sha256(file)` | a2f1d611e79f3ad28a3b7b6ccbc8b4d59485bbf8259a5ac9d05ce850def4a4a8 | a2f1d611e79f3ad28a3b7b6ccbc8b4d59485bbf8259a5ac9d05ce850def4a4a8 | MATCH |
| PREREG prefix a77a82da | `depth_e5_level_baseline/PREREG.md` | `sha256 prefix` | a77a82da | a77a82da… | MATCH |
| E1 0.531 [0.408, 0.638] not restated in the addendum | `map A freeze rule` | `do not restate E1 numbers from E5` | absent | absent | MATCH |
| secondaries (c)(d) stay in the E5 folder, not in the paper section | `map A` | `secondaries folder-only` | absent | absent | MATCH |
| pointer to E5 folder | `map A` | `pointer` | depth_e5_level_baseline/ | present | MATCH |
| two limits (same window; not a replication) | `map A / ADDENDUM.md` | `limits` | present | present | MATCH |

**Logged, not a mismatch**

- The string 0.517 already appears in §4 Limitations as E1's raw Spearman ("raw 0.517; partial 0.531 [0.408, 0.638]"). E5 `delta.rho_past` 0.517057… also rounds half-up to 0.517. The addendum table sources 0.517 from E5 official.json, not from a restatement of E1's registered partial.
- Secondaries (c) ρ(log width, L19) = 0.893 and (d) relative-error partial 0.532 [0.403, 0.644] remain only in `depth_e5_level_baseline/` / `addendum_e5/`, as the map requires.
- The frozen bundle `PAPER.md` and `NUMBER_CHECK.md` were not edited.

## Counts

- **MATCH:** 27
- **LOGGED:** 3
- **UNSUPPORTED:** 0
- **MISMATCH:** 0
