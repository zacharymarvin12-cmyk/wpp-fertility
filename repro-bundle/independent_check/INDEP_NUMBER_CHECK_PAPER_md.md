# Independent Number Check: `PAPER.md` (e1_posthoc_mode=wpp2019)

- **Total numeric tokens parsed:** 491
- **Checkable tokens:** 208 (`MATCH` = 206, `MISMATCH` = 2, `UNSOURCED` = 0)
- **UNMAPPABLE tokens (excluded by design):** 283
- **Section 5 SHA-256 hashes verified against disk/regenerated JSONs:** 9/9

## UNMAPPABLE breakdown

| Reason | Count |
|---|---:|
| year_or_vintage | 179 |
| prereg_param_or_threshold | 27 |
| confidence_or_pi_level | 26 |
| critic_tmp_posthoc_not_in_json | 14 |
| identifier_or_label | 13 |
| date_or_calendar | 7 |
| external_citation_or_meta | 7 |
| list_item_number | 6 |
| country_code_or_rule | 3 |
| cost_zero | 1 |

## MISMATCH rows

| Line | Section | Token | True value | Diff | Tol | Source | Note |
|---:|---|---|---:|---:|---:|---|---|
| 131 | 3.6 E4: in-sample product table — not a test (in-sample, not validated on an unseen window) | `0.639` | 0.638456 | 0.000544 | 0.000500 | `depth_e1/official.json::partial_abs_given_logwidth80_hi` | two_stage_rounding (0.638456 -> 0.6385 -> 0.639; direct=0.638) |
| 141 | 4. Limitations | `0.639` | 0.638456 | 0.000544 | 0.000500 | `depth_e1/official.json::partial_abs_given_logwidth80_hi` | two_stage_rounding (0.638456 -> 0.6385 -> 0.639; direct=0.638) |

## Section 5 SHA-256 verification

| Hash (prefix) | Status | Matched source |
|---|---|---|
| `f35d861383c56aad…` | MATCH | `parent_PREREG.sha256` |
| `65a055f8a185caa9…` | MATCH | `depth_gate0/outputs/official.json (frozen sha256)` |
| `89c2cb81495422f7…` | MATCH | `depth_gate0/official.json::manifest_hash (regen)` |
| `18c95bb47e541191…` | MATCH | `depth_e1/outputs/official.json (frozen sha256)` |
| `90bb04bf6f86d5c7…` | MATCH | `depth_e1/official.json::manifest_hash (regen)` |
| `2404219ca71191f6…` | MATCH | `depth_e2_vintages/outputs/official.json (frozen sha256)` |
| `226f3475d9f0a49f…` | MATCH | `depth_e2_vintages/official.json::manifest_hash (regen)` |
| `d48f0856a8c336e1…` | MATCH | `depth_e3_regions/outputs/official.json (frozen sha256)` |
| `21d107b924cae31f…` | MATCH | `depth_e3_regions/official.json::manifest_hash (regen)` |
