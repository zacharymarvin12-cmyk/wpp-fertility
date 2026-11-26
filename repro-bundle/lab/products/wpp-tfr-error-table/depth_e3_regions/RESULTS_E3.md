# E3 results — descriptive area heterogeneity on a seen window (same 2021–23 window as E1, seen in aggregate; against WPP 2024 estimates)

This is a **secondary analysis of a seen window** (the same 2021–23 window as E1, seen in aggregate). Every error in this file is **against WPP 2024 estimates**, not against an independent vital-statistics series. There is **no verdict word**. This analysis does not make a GO or KILL call.

**Headline (Critic's safe line):** "On the same 2021–23 window, the pattern was clear in Africa, Asia and Latin America and the Caribbean (partial Spearman 0.59–0.76), but not detectable in Europe (0.14, 95% CI −0.21 to 0.45, n=39), where misses were smaller and more uniform; the areas differed more than chance would suggest (permutation p=0.002), though per-area samples are small."

This file is the after-run appendix. Hashed files were not edited after the manifest was written. Official numbers are copied from `outputs/official.json` (sha256 `d48f0856a8c336e1ac6371684856d70a919104cded7f72e341aa8e18d0b604be`). There was no re-run and no rescue.

**PREREG / manifest:** `depth_e3_regions/MANIFEST.sha256` digest `21d107b924cae31f6494e7b9394905afab121e204d41da69c836dd49d75a86c2`, verified (`verify_ok=True`) immediately before the official run. Official path ran **once**, outside `cpu.lock`.

**Exact command:**

```
cd /workspace/lab/products/wpp-tfr-error-table/depth_e3_regions/scripts && OMP_NUM_THREADS=1 nice -n 19 python3 run_official.py --official
```

(`python` was not used; `/usr/bin/python3` Python 3.13.5 was used.)

- Start: 2026-11-19 14:38:00 EST (America/New_York)
- End: 2026-11-19 14:38:22 EST (America/New_York)
- Exit code: 0
- Manifest hash in the output: `21d107b924cae31f6494e7b9394905afab121e204d41da69c836dd49d75a86c2`
- Output file: `/workspace/lab/products/wpp-tfr-error-table/depth_e3_regions/outputs/official.json`
- Output sha256: `d48f0856a8c336e1ac6371684856d70a919104cded7f72e341aa8e18d0b604be`
- `cpu_s` = 21.671135541000695
- `future_errors_loaded` = true
- `synthetic` = false
- `analysis_type` = secondary analysis of a seen window; descriptive heterogeneity, no verdict
- `window_label` = same 2021–23 window as E1 (seen in aggregate)
- `realized_source` = WPP 2024 estimates
- `n_primary` = 200
- `n_missing_area` = 0
- `code_remap` = 736 → 729

The estimand within each UN M49 area is the same as E1: the partial Spearman of `|e_F2|` on `|e_F1|` given `log(WPP 2019 80% TFR PI width for 2020–2025)`, against WPP 2024 estimates. All official area CIs use B = 5,000, seed 20261119, NumPy percentile 2.5 / 97.5. SE is the sample standard deviation (ddof=1) of the B replicates. Descriptive revision-controlled partials (given log width and the WPP 2024 minus WPP 2022 revision term) are also emitted, without a call.

---

## Per-area partials (same 2021–23 window as E1, seen in aggregate; against WPP 2024 estimates)

### Africa (in the four-area set), n = 57

- **Partial ρ, against WPP 2024 estimates:** 0.5959629997995415, 95% CI [0.3710223166981862, 0.7592468289820234], SE = 0.09890065064867727, n = 57, B = 5000, seed 20261119.
- Revision-controlled partial: 0.5698478140433664, 95% CI [0.32915355799134827, 0.7438038846153171], SE = 0.10616044326114783, n = 57.

### Asia (in the four-area set), n = 51

- **Partial ρ, against WPP 2024 estimates:** 0.5878632773641346, 95% CI [0.36421902584123517, 0.7528789132472355], SE = 0.10115865856314686, n = 51, B = 5000, seed 20261119.
- Revision-controlled partial: 0.5879835440728888, 95% CI [0.3225817566791796, 0.7683128794323135], SE = 0.11363701552668408, n = 51.

### Europe (in the four-area set), n = 39

**Europe wording (Critic's safe line):** "In Europe, how large a country's past miss was did not detectably predict how large its next miss would be (n=39, wide CI), although misses tended to repeat in the same direction; European misses were also smaller and more uniform, which limits ranking."

Do not write “no persistence in Europe.” The |e| CI includes 0.4, and the pre-registered MDE at this n is 0.48.

- **Partial ρ, against WPP 2024 estimates:** 0.13919167237386937, 95% CI [−0.2057756732553668, 0.45237423281747174], SE = 0.17199481488960047, n = 39, B = 5000, seed 20261119.
- Revision-controlled partial: −0.26472975934030374, 95% CI [−0.5435129867384605, 0.1043346894773255], SE = 0.16782729222480097, n = 39. Report the number; do not interpret the sign.

**Post-hoc descriptive note (Critic, computed in a /tmp copy; not in official.json; not a cause):** Europe's misses were smaller and more uniform than those in the other large areas, which limits ranking. This is a description of miss sizes, not of TFR levels, and it is not presented as the cause of the weaker |e| ranking. Range restriction is a plausible reason the ranking is weaker; it is not proven. Against WPP 2024 estimates, on the same 2021–23 window as E1 (seen in aggregate): the IQR of past |e| is 0.126, against 0.18–0.29 elsewhere; the IQR of future |e| is 0.145, against 0.27–0.34 elsewhere; Europe's 80% PI width is almost constant (median 0.243, IQR 0.020); revision-term SD is 0.06, against 0.12–0.16. The signed error does tend to repeat in Europe (signed Spearman 0.59). Leaving Europe out of the pooled partial raises it to 0.59; dropping LAC lowers it to 0.48. E1's 0.53 is not driven by any single area.

### Latin America and the Caribbean (in the four-area set), n = 38

- **Partial ρ, against WPP 2024 estimates:** 0.757248809450732, 95% CI [0.5487655734494878, 0.8811419502869601], SE = 0.08425294970668547, n = 38, B = 5000, seed 20261119.
- Revision-controlled partial: 0.7129158550507358, 95% CI [0.43952102194567166, 0.8632433060338479], SE = 0.10721873355562737, n = 38.

### Oceania (descriptive; not in the four-area set), n = 13

- **Partial ρ, against WPP 2024 estimates:** 0.27844249546313254, 95% CI [−0.4528166462976814, 0.8704576378046753], SE = 0.33108246407751235, n = 13, B = 5000, seed 20261119.
- Revision-controlled partial: 0.3077484503248785, CI lo/hi and SE were emitted as `NaN`, n = 13.

### Northern America (descriptive; not in the four-area set), n = 2

- **Partial ρ, against WPP 2024 estimates:** 1.0; CI lo/hi and SE were emitted as `NaN`, n = 2, B = 5000, seed 20261119.
- Revision-controlled partial: 1.0; CI lo/hi and SE were emitted as `NaN`, n = 2.

Per-area power is low (pre-registered seen-pair MDEs 0.28–0.48). Oceania and Northern America are descriptive only.

---

## Area-label permutation heterogeneity test (same 2021–23 window as E1, seen in aggregate; against WPP 2024 estimates)

One pre-registered test: permute area labels within the n = 200 primary panel, B = 5,000, seed 20261119. The statistic is the range (max minus min) of the four large-area point partial Spearmans (Africa, Asia, Europe, Latin America and the Caribbean). p is the share of permutations with spread ≥ the observed spread. This is not a decide() call.

- Observed point partials: Africa 0.5959629997995415, Asia 0.5878632773641346, Europe 0.13919167237386937, Latin America and the Caribbean 0.757248809450732.
- `observed_min` = 0.13919167237386937
- `observed_max` = 0.757248809450732
- `observed_range` = 0.6180571370768626
- `observed_spread` = 0.6180571370768626
- `statistic` = range of the four large-area partial Spearmans (max minus min)
- `p_definition` = share of area-label permutations with spread >= observed spread
- **p = 0.002**
- B = 5000, seed 20261119

Emitted `heterogeneity_wording`: area estimates [0.139, 0.757]; heterogeneity p = 0.0020 (B=5000, seed=20261119); per-area power is low (MDE 0.28–0.48).

The heterogeneity permutation also reflects between-area differences in the spread of |e| and PI width, not only differences in persistence. The null is that area labels are exchangeable, so p also picks up those spread differences. The statistic uses the four call areas only (Northern America, n=2, is not in the range).

Emitted `banned_claims`: Do not claim that the pattern holds in every region, or that it is confined to Africa, unless the heterogeneity test and the per-area CIs support that claim.
