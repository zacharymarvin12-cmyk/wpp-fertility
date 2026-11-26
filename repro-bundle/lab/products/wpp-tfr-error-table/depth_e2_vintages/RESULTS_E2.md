# E2 results — downgrade-only vintage robustness panel for E1 (same 2021–23 window as E1, seen in aggregate; against WPP 2024 estimates)

This is a **secondary analysis of a seen window** (the same 2021–23 window as E1, seen in aggregate). Every error in this file is **against WPP 2024 estimates**, not against an independent vital-statistics series.

**Headline (Critic's safe line):** "E1's result did not depend on which earlier UN forecast defined past error: in all four alternative vintage pairs, past miss size still predicted 2021–23 miss size after accounting for the UN's own uncertainty width (partial Spearman 0.38–0.71, every 95% CI above 0.25; same 2021–23 window as E1, against WPP 2024 estimates, so a robustness check rather than an independent replication)."

**Panel call: E1_ROBUST_TO_VINTAGE** (robustness, not an independent replication). E1 is **not downgraded**. All four pre-registered panel pairs met the 0.1 line (4/4 GO, 0 KILL, 0 not evaluable); next to that 4/4, the Spearman of |e| between the WPP 2017 and WPP 2019 forecasts of 2020–2025 is **0.69 [0.59, 0.78]**, n = 200, against WPP 2024 estimates (same 2021–23 window as E1, seen in aggregate), so the pairs are not independent. The shared-revision qualifier did not fire (`n_go_pairs_qualifier_kill` = 0), so the overall verdict is not `E1_ROBUST_TO_VINTAGE_QUALIFIED_SHARED_REVISION`. This does not upgrade E1.

This file is the after-run appendix. Hashed files were not edited after the manifest was written. Official numbers are copied from `outputs/official.json` (sha256 `2404219ca71191f612e91be959083ba95be2dba795966ebf1b1b72273a14bbbf`). The call is whatever `decide_overall` / `apply_shared_revision_qualifier` returned. There was no re-run and no rescue.

**PREREG / manifest:** `depth_e2_vintages/MANIFEST.sha256` digest `226f3475d9f0a49f3ec38e732f2c7324c6f66821d8f7c8d7dc2f403f8ca99127`, verified (`verify_ok=True`) immediately before the official run. Official path ran **once**, outside `cpu.lock`.

**Exact command:**

```
cd /workspace/lab/products/wpp-tfr-error-table/depth_e2_vintages/scripts && OMP_NUM_THREADS=1 nice -n 19 python3 run_official.py --official
```

(`python` was not used; `/usr/bin/python3` Python 3.13.5 was used.)

- Start: 2026-11-19 14:37:23 EST (America/New_York)
- End: 2026-11-19 14:37:55 EST (America/New_York)
- Exit code: 0
- Manifest hash in the output: `226f3475d9f0a49f3ec38e732f2c7324c6f66821d8f7c8d7dc2f403f8ca99127`
- Output file: `/workspace/lab/products/wpp-tfr-error-table/depth_e2_vintages/outputs/official.json`
- Output sha256: `2404219ca71191f612e91be959083ba95be2dba795966ebf1b1b72273a14bbbf`
- `cpu_s` = 31.45338383499984
- `future_errors_loaded` = true
- `synthetic` = false
- `window_label` = same 2021–23 window as E1 (seen in aggregate)
- `realized_source` = WPP 2024 estimates
- `planned_n` = 200
- `threshold` = 0.1
- `n_pairs_required` = 3
- `code_remap` = 736 → 729

---

## Decision rule (verbatim sense of the v2 prereg; same 2021–23 window as E1, seen in aggregate; against WPP 2024 estimates)

Per-pair **KILL** if the country-bootstrap 95% CI lower bound on the |e| partial given same-vintage later 80% PI width is **< 0.1** (min_n = 100). `lo == 0.1` is not a KILL. **KILL wording** (emitted): KILL means residual persistence ≥ 0.1 not shown at this n, not 'no persistence'.

Overall is downgrade-only versus E1: at least 3 of 4 evaluable panel pairs GO → `E1_ROBUST_TO_VINTAGE` (does not upgrade E1); fewer than 3 GO (and at least 3 evaluable) → `E1_QUALIFIED_VINTAGE_DEPENDENT` (E1 carries “vintage-dependent”). The shared-revision qualifier can only downgrade `E1_ROBUST_TO_VINTAGE` → `E1_ROBUST_TO_VINTAGE_QUALIFIED_SHARED_REVISION`.

Emitted `overall_wording`: This is a downgrade-only robustness panel for E1 on the same 2021–23 window as E1 (seen in aggregate). E1_ROBUST_TO_VINTAGE means at least 3 of 4 pairs met the 0.1 line and does not upgrade E1. E1_QUALIFIED_VINTAGE_DEPENDENT means fewer than 3 of 4 pairs met the line, so E1 carries the qualifier vintage-dependent.

Emitted overall fields: `verdict` = E1_ROBUST_TO_VINTAGE; `primary_decide` = E1_ROBUST_TO_VINTAGE; `n_pairs_go` = 4; `n_pairs_kill` = 0; `n_pairs_not_evaluable` = 0; `n_go_pairs_qualifier_kill` = 0.

All official CIs use B = 5,000, seed 20261119, NumPy percentile 2.5 / 97.5. SE is the sample standard deviation (ddof=1) of the B replicates. Early realized years are the mean of WPP 2024 annual estimates 2016–2020; late realized years are the mean of WPP 2024 annual estimates 2021–2023 (same 2021–23 window as E1, seen in aggregate). P1 and P3 share the E1 future side `|e_F2|`.

---

## Panel pairs (the call; same 2021–23 window as E1, seen in aggregate; against WPP 2024 estimates)

### P1 — WPP 2015 (2015–2020) vs WPP 2019 (2020–2025), PI vintage 2019

- **Partial ρ of late |e| on early |e| given log(WPP 2019 80% width for 2020–2025), against WPP 2024 estimates:** 0.436782722335019, 95% CI [0.3009998934054837, 0.5601117839480946], SE = 0.06524658881156876, n = 200, B = 5000, seed 20261119.
- Raw Spearman of |e|: 0.4235576566096577.
- Pair verdict: **GO**.
- Qualifier — |e| partial given log(width) and the revision term: 0.4200836774848365, 95% CI [0.2770008914333174, 0.5459358611979671], SE = 0.06822553589116398, n = 200. `qualifier_verdict` = GO (does not downgrade).

### P2 — WPP 2015 (2015–2020) vs WPP 2017 (2020–2025), PI vintage 2017

- **Partial ρ, against WPP 2024 estimates:** 0.710861865998624, 95% CI [0.618667582380169, 0.7884434456927109], SE = 0.043162551120068934, n = 200, B = 5000, seed 20261119.
- Raw Spearman of |e|: 0.7024013368344235.
- Pair verdict: **GO**.
- Qualifier: 0.7063642786639857, 95% CI [0.6136278206545364, 0.7858653168957953], SE = 0.043558928480142416, n = 200. `qualifier_verdict` = GO.

### P3 — WPP 2012 (2015–2020) vs WPP 2019 (2020–2025), PI vintage 2019

- **Partial ρ, against WPP 2024 estimates:** 0.38036658976909365, 95% CI [0.24643343423835667, 0.5036987765492478], SE = 0.06624710671265778, n = 200, B = 5000, seed 20261119.
- Raw Spearman of |e|: 0.36827659501862453.
- Pair verdict: **GO**.
- Qualifier: 0.37685713038942376, 95% CI [0.23145236786336046, 0.49977794847407614], SE = 0.06858988767771516, n = 200. `qualifier_verdict` = GO.

### P4 — WPP 2012 (2015–2020) vs WPP 2017 (2020–2025), PI vintage 2017

- **Partial ρ, against WPP 2024 estimates:** 0.5329125891133758, 95% CI [0.4200410749446971, 0.6304093166963071], SE = 0.054005735788234845, n = 200, B = 5000, seed 20261119.
- Raw Spearman of |e|: 0.5333947848927042.
- Pair verdict: **GO**.
- Qualifier: 0.5355006609598316, 95% CI [0.4159731572426168, 0.634868774784301], SE = 0.055662272272718014, n = 200. `qualifier_verdict` = GO.

---

## Spearman of |e| between the 2017 and 2019 vintages (same 2021–23 window as E1, seen in aggregate; against WPP 2024 estimates)

Emitted field `abs_spearman_e_2017_vs_2019`. Spearman of |e| for WPP 2017 vs WPP 2019 forecasts of 2020–2025, same realized years (mean of WPP 2024 estimates 2021–2023), against WPP 2024 estimates, same 2021–23 window as E1 (seen in aggregate):

- **ρ = 0.693595360080522**, 95% CI **[0.5868732745426412, 0.7797913743456442]**, SE = 0.04895248862620489, n = 200, B = 5000, seed 20261119.

Emitted label: Spearman of |e| between WPP 2017 and WPP 2019 forecasts of 2020–2025, against WPP 2024 estimates (same 2021–23 window as E1, seen in aggregate).

---

## Already-seen E1 reference pair (not in the panel call; same 2021–23 window as E1, seen in aggregate; against WPP 2024 estimates)

`in_the_call` = false. Label: already-seen E1 pair; not in the E2 panel call. WPP 2017 (2015–2020) vs WPP 2019 (2020–2025), PI vintage 2019 — the E1 estimand, re-emitted here as a labeled reference.

- Partial ρ: 0.5309783510734284, 95% CI [0.408297588071263, 0.6384562882856823], SE = 0.05933421337236169, n = 200, B = 5000, seed 20261119.
- Raw Spearman of |e|: 0.5170571203244646.
- Reference pair `verdict` = GO (not used in the E2 overall rule).
- Qualifier: 0.5086786002063787, 95% CI [0.37800346050764094, 0.6211780336240112], SE = 0.06309955226775728, n = 200. `qualifier_verdict` = GO.

These match the official E1 numbers. They are not a new unseen-window confirmation.
