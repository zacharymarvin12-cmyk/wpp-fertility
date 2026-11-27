# NUMBER_CHECK — wpp-tfr E5 addendum (extract only; no recompute).

Script: `number_check.py`. Authority for E5 numbers: `depth_e5_level_baseline/outputs/official.json` (sha256 `a2f1d611e79f3ad28a3b7b6ccbc8b4d59485bbf8259a5ac9d05ce850def4a4a8`). Displayed values are checked against RESULTS.md and ADDENDUM.md. Rounding is half-up via `decimal.Decimal`. No estimate was recomputed.

**Result: 62 yes / 0 no / 62 checks.**

## Note on the safe line

The reviewer-accepted safe line (E5 result check, 25 November 2026, 2:17 PM ET), which was asked to be carried verbatim, is **not** the registered RESULTS.md / official.json wording. The numbers in both lines agree: partial ρ 0.53 [0.41, 0.64] (from 0.530 [0.406, 0.638]) and level ρ 0.04 (from 0.039). ADDENDUM.md quotes both strings verbatim. This is a documented prose difference, not a numeric mismatch, and was not 'fixed'.

| # | quantity | file | key | raw / source | displayed / expected | match | note |
|---|----------|------|-----|----------------|----------------------|-------|------|
| 1 | official.json sha256 | `official.json` | sha256(file) | a2f1d611e79f3ad28a3b7b6ccbc8b4d59485bbf8259a5ac9d05ce850def4a4a8 | a2f1d611e79f3ad28a3b7b6ccbc8b4d59485bbf8259a5ac9d05ce850def4a4a8 | yes |  |
| 2 | official.sha256 content | `official.sha256` | first field | a2f1d611e79f3ad28a3b7b6ccbc8b4d59485bbf8259a5ac9d05ce850def4a4a8 | a2f1d611e79f3ad28a3b7b6ccbc8b4d59485bbf8259a5ac9d05ce850def4a4a8 | yes |  |
| 3 | bundle MANIFEST.sha256 file sha | `MANIFEST.sha256` | sha256(file) | 3a0bddc3cd5158e11f775cf688134c9cfd6b397049c4c76b6843ed553d901907 | 3a0bddc3cd5158e11f775cf688134c9cfd6b397049c4c76b6843ed553d901907 | yes |  |
| 4 | bundle MANIFEST entry count | `MANIFEST.sha256` | line count | 337 | 337 | yes |  |
| 5 | PREREG.md sha256 | `PREREG.md` | sha256(file) | a77a82daa4c44ea8ab2476ca8ff9d3fc1b6df23720c40bef0bbaf09462b6581e | a77a82daa4c44ea8ab2476ca8ff9d3fc1b6df23720c40bef0bbaf09462b6581e | yes |  |
| 6 | n | `official.json` | n | 200 | 200 | yes |  |
| 7 | excluded_missing | `official.json` | excluded_missing | 0 | 0 | yes |  |
| 8 | B | `official.json` | B | 5000 | 5000 | yes |  |
| 9 | seed | `official.json` | seed | 20261119 | 20261119 | yes |  |
| 10 | call | `official.json` | call | GO | GO | yes |  |
| 11 | primary_partial.rho 3dp | `official.json` | primary_partial.rho 3dp | 0.5303710687035313 | 0.530 | yes | rounded=0.530 |
| 12 | primary_partial.lo 3dp | `official.json` | primary_partial.lo 3dp | 0.4059291881049362 | 0.406 | yes | rounded=0.406 |
| 13 | primary_partial.hi 3dp | `official.json` | primary_partial.hi 3dp | 0.6384032410329693 | 0.638 | yes | rounded=0.638 |
| 14 | primary_partial.rho 2dp (safe line) | `official.json` | primary_partial.rho 2dp (safe line) | 0.5303710687035313 | 0.53 | yes | rounded=0.53 |
| 15 | primary_partial.lo 2dp (safe line) | `official.json` | primary_partial.lo 2dp (safe line) | 0.4059291881049362 | 0.41 | yes | rounded=0.41 |
| 16 | primary_partial.hi 2dp (safe line) | `official.json` | primary_partial.hi 2dp (safe line) | 0.6384032410329693 | 0.64 | yes | rounded=0.64 |
| 17 | delta.rho_past 3dp | `official.json` | delta.rho_past 3dp | 0.5170571203244646 | 0.517 | yes | rounded=0.517 |
| 18 | delta.rho_level 3dp | `official.json` | delta.rho_level 3dp | 0.03886244016269179 | 0.039 | yes | rounded=0.039 |
| 19 | delta.rho_level 2dp (safe line) | `official.json` | delta.rho_level 2dp (safe line) | 0.03886244016269179 | 0.04 | yes | rounded=0.04 |
| 20 | delta.est 3dp | `official.json` | delta.est 3dp | 0.4781946801617728 | +0.478 | yes | rounded=+0.478 |
| 21 | delta.lo 3dp | `official.json` | delta.lo 3dp | 0.3120347595269597 | +0.312 | yes | rounded=+0.312 |
| 22 | delta.hi 3dp | `official.json` | delta.hi 3dp | 0.6368155931228856 | +0.637 | yes | rounded=+0.637 |
| 23 | delta.label | `official.json` | delta.label | PAST_BETTER | PAST_BETTER | yes |  |
| 24 | rho_logwidth_level 3dp | `official.json` | rho_logwidth_level 3dp | 0.8931051060933983 | 0.893 | yes | rounded=0.893 |
| 25 | secondary_rel_partial.rho 3dp | `official.json` | secondary_rel_partial.rho 3dp | 0.5315193260829335 | 0.532 | yes | rounded=0.532 |
| 26 | secondary_rel_partial.lo 3dp | `official.json` | secondary_rel_partial.lo 3dp | 0.403194829159381 | 0.403 | yes | rounded=0.403 |
| 27 | secondary_rel_partial.hi 3dp | `official.json` | secondary_rel_partial.hi 3dp | 0.643733135381095 | 0.644 | yes | rounded=0.644 |
| 28 | RESULTS table primary 0.530 | `RESULTS.md` | string present | 0.530 | present | yes |  |
| 29 | RESULTS table CI [0.406, 0.638] | `RESULTS.md` | string present | [0.406, 0.638] | present | yes |  |
| 30 | RESULTS table rho_past 0.517 | `RESULTS.md` | string present | 0.517 | present | yes |  |
| 31 | RESULTS table rho_level 0.039 | `RESULTS.md` | string present | 0.039 | present | yes |  |
| 32 | RESULTS table Δ +0.478 | `RESULTS.md` | string present | +0.478 | present | yes |  |
| 33 | RESULTS table Δ CI [+0.312, +0.637] | `RESULTS.md` | string present | [+0.312, +0.637] | present | yes |  |
| 34 | RESULTS table PAST_BETTER | `RESULTS.md` | string present | PAST_BETTER | present | yes |  |
| 35 | RESULTS table n 200 | `RESULTS.md` | string present | \| 200 \| | present | yes |  |
| 36 | RESULTS rho_logwidth 0.893 | `RESULTS.md` | string present | 0.893 | present | yes |  |
| 37 | RESULTS secondary 0.532 | `RESULTS.md` | string present | 0.532 | present | yes |  |
| 38 | RESULTS secondary CI [0.403, 0.644] | `RESULTS.md` | string present | [0.403, 0.644] | present | yes |  |
| 39 | RESULTS official sha prefix a2f1d611 | `RESULTS.md` | string present | a2f1d611 | present | yes |  |
| 40 | RESULTS registered wording | `RESULTS.md` | string present | Past miss size still predicted future miss size after accounting for both the... | present | yes |  |
| 41 | Safe line vs RESULTS.md prose | `RESULTS.md` | verbatim reviewer-accepted safe line | absent from RESULTS.md (registered wording used instead) | absent | yes | NOT a numeric mismatch; the reviewer-accepted safe line was carried verbatim. Rounded partial 0.53 [0.41,... |
| 42 | ADDENDUM reviewer-accepted safe line verbatim | `ADDENDUM.md` | string present | Post-hoc, on the same seen window: adding the TFR level known at forecast tim... | present | yes |  |
| 43 | ADDENDUM registered wording verbatim | `ADDENDUM.md` | string present | Past miss size still predicted future miss size after accounting for both the... | present | yes |  |
| 44 | ADDENDUM primary 0.530 [0.406, 0.638] | `ADDENDUM.md` | string present | 0.530 [0.406, 0.638] | present | yes |  |
| 45 | ADDENDUM ρ past 0.517 | `ADDENDUM.md` | string present | 0.517 | present | yes |  |
| 46 | ADDENDUM ρ level 0.039 | `ADDENDUM.md` | string present | 0.039 | present | yes |  |
| 47 | ADDENDUM Δ +0.478 [+0.312, +0.637] | `ADDENDUM.md` | string present | +0.478 [+0.312, +0.637] | present | yes |  |
| 48 | ADDENDUM PAST_BETTER | `ADDENDUM.md` | string present | PAST_BETTER | present | yes |  |
| 49 | ADDENDUM n = 200 | `ADDENDUM.md` | string present | n = 200 | present | yes |  |
| 50 | ADDENDUM 0 excluded | `ADDENDUM.md` | string present | 0 excluded | present | yes |  |
| 51 | ADDENDUM B = 5000 | `ADDENDUM.md` | string present | B = 5000 | present | yes |  |
| 52 | ADDENDUM seed 20261119 | `ADDENDUM.md` | string present | seed 20261119 | present | yes |  |
| 53 | ADDENDUM call GO | `ADDENDUM.md` | string present | Call: GO | present | yes |  |
| 54 | ADDENDUM official sha | `ADDENDUM.md` | string present | a2f1d611e79f3ad28a3b7b6ccbc8b4d59485bbf8259a5ac9d05ce850def4a4a8 | present | yes |  |
| 55 | ADDENDUM MANIFEST sha | `ADDENDUM.md` | string present | 3a0bddc3cd5158e11f775cf688134c9cfd6b397049c4c76b6843ed553d901907 | present | yes |  |
| 56 | ADDENDUM 337 entries | `ADDENDUM.md` | string present | 337 entries | present | yes |  |
| 57 | ADDENDUM secondary 0.893 | `ADDENDUM.md` | string present | 0.893 | present | yes |  |
| 58 | ADDENDUM secondary partial 0.532 [0.403, 0.644] | `ADDENDUM.md` | string present | 0.532 [0.403, 0.644] | present | yes |  |
| 59 | ADDENDUM PREREG prefix a77a82da | `ADDENDUM.md` | string present | a77a82da | present | yes |  |
| 60 | reviewer-accepted safe line (review record) | the internal reproducibility-check record | verbatim safe line | Post-hoc, on the same seen window: adding the TFR level known at forecast tim... | present | yes |  |
| 61 | official.json wording == registered wording | `official.json` | wording | Past miss size still predicted future miss size after accounting for both the... | matches REGISTERED | yes |  |
| 62 | synthetic flag is false | `official.json` | synthetic | False | False | yes |  |

Re-run: `OMP_NUM_THREADS=1 nice -n 19 python3 number_check.py` from this directory.

