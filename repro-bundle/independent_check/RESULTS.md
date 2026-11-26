# Independent Verification, E1 Post-Hoc Forensics & Verdict Note (`wpp-tfr-error-table`)

- **Author:** Analyst (independent of Engineer and Writer)
- **Date:** Monday, Nov 23, 2026 (`America/New_York`, UTC-5)
- **Frozen bundle status:** Zero files in `MANIFEST.sha256` altered (`317/317 OK` verified after writing all independent check files).

---

## 1. Executive Summary

| Check | Result | Key Numbers |
|---|---|---|
| Isolated cold-start (`bwrap`, `/workspace/lab` hidden, 1 core) | **PASS** | `rc=0`, `175 s` wall, **0 leaks** (`pos_trace=1`, `real_trace=0`), 6/6 `--out-dir` guards refused (`rc=2`) |
| Bundle integrity & tests | **PASS** | `315/315` snapshot (`317/317` live after Writer's concurrent `MANIFEST.md`/`REFERENCES_CHECK.md` pass); **136/136 pytest**; **PDF byte-identical** (`ddddb2f05bf226dd…`, 10 pp, `0` text diff lines) |
| Frozen vs regenerated artifacts | **PASS** | 7/7 JSONs match on all non-machine leaves; 3/3 CSVs byte-identical; 9/9 Section 5 SHA-256 hashes verified |
| Independent number check (`PAPER.md`, `wpp2019` mode) | **206/208 MATCH** | 491 total tokens (283 `UNMAPPABLE`, 208 checkable, `0 UNSOURCED`, `2 MISMATCH` — both two-stage rounded `0.639`) |
| Independent number check (`PAPER.tex`, `wpp2019` mode) | **206/208 MATCH** | 477 total tokens (269 `UNMAPPABLE`, 208 checkable, `0 UNSOURCED`, `2 MISMATCH` — both two-stage rounded `0.639`) |
| Independent number check (`PAPER.md`, strict `parent_recompute` mode) | **201/208 MATCH** | Reproduces exact **5** E1 post-hoc WPP-2017-vs-2019 mismatches + **2** `0.639` two-stage rounding mismatches (`0 UNSOURCED`) |
| Mutation test (`seed=20261123`, `decimals >= 2`) | **100.00% caught** | `PAPER.md`: **162/162** caught (`0` missed); `PAPER.tex`: **162/162** caught (`0` missed) |
| Critic `/tmp` post-hoc descriptive figures (§3.5, 14 numbers) | **14/14 MATCH** | Independently recomputed from raw WPP data in `e1_posthoc_forensics.py` |
| **E1 post-hoc CI/SE caveat** | **SOLVED BIT-FOR-BIT** | Exact cause = **WPP 2019 vs WPP 2017 country row order** into frozen `bootstrap_corr` (`0.000e+00` diff on all 4 floats) |

---

## 2. Forensic Analysis: E1 Post-Hoc CI/SE (`[−0.1323, 0.1556]` vs `[−0.1383, 0.1542]`)

### 2.1 The exact root cause (bit-for-bit proof)

Shipped `depth_e1/outputs/posthoc_width_vs_abs_e_F2.json` records:
- `n = 200`, `rho = 0.008327098790785272`, `lo = -0.1322712527763284`, `hi = 0.15555420932040337`, `se = 0.07335259728724725`, `B = 5000`, `seed = 20261119`.

Engineer's `repro/parent_recompute.py` (line 150) reproduced `rho` identically (`0.008327098790785272`) but obtained `lo = -0.13827454212116944`, `hi = 0.15424668061289237`, `se = 0.07475259012622328`, causing 3 `UNVERIFIED` leaves in `parent_recompute.py` and 5 `UNVERIFIED` rows in `paper_check.py` (`−0.132271`, `0.155554`, `0.073353` in §3.3 and `−0.13`, `0.16` in §4).

**Cause:** **Input DataFrame row order** fed to the **exact frozen** `depth_e1.partial.bootstrap_corr(np.abs(df["e_future"]), df["log_width80"], None, B=5000, seed=20261119, partial=False)`.

- The two F2-window series — `future_window_frame(load_feeder(), require_unlock=True)` (which uses `F2_VINTAGE = 2019`) and `pi_width_frame(2019, "2020-2025", 80)` (also WPP 2019) — share the **exact WPP 2019 country row order** on their 200-country intersection.
- Merging those two F2-window frames directly (`fut.merge(w80, on="country_code", how="inner")`, or `w80.merge(fut, ...)`) and passing the result into the frozen `depth_e1.partial.bootstrap_corr(..., B=5000, seed=20261119, partial=False)` reproduces shipped `posthoc_width_vs_abs_e_F2.json` **bit-for-bit (`0.000e+00` absolute difference on every float)**:

| Row ordering passed to frozen `bootstrap_corr` (`B=5000`, `seed=20261119`) | `rho` | `lo` | `hi` | `se` | `max \|diff\|` vs shipped |
|---|---:|---:|---:|---:|---:|
| **Shipped `posthoc_width_vs_abs_e_F2.json`** | `0.0083270987907853` | `-0.1322712527763284` | `0.1555542093204034` | `0.0733525972872473` | — |
| **WPP 2019 order (`fut.merge(w80)` or `w80.merge(fut)`)** | `0.0083270987907853` | `-0.1322712527763284` | `0.1555542093204034` | `0.0733525972872473` | **`0.000e+00`** |
| WPP 2017 order (`parent_recompute.py` L150: `attach_real_future(build_covariate_panel())`) | `0.0083270987907853` | `-0.1382745421211694` | `0.1542466806128924` | `0.0747525901262233` | `6.003e-03` |
| Sorted `country_code` order (`sort_values("country_code")`) | `0.0083270987907853` | `-0.1356971110339972` | `0.1535110992602057` | `0.0739297809100999` | `3.426e-03` |

*(Note: Engineer's comment at `parent_recompute.py` lines 153–154 notes trying "panel and code order" — i.e., WPP 2017 and sorted `country_code` — but did not try the natural WPP 2019 F2-window merge order.)*

### 2.2 Proof that the data are identical and the shift is pure Monte Carlo jitter

1. **Identical 200 country pairs:** Aligning the WPP 2019 frame and WPP 2017 panel frame by `country_code` gives exact set equality (`n = 200`), `max |abs(e_future) diff| = 0.0`, and `max |log_width80 diff| = 0.0`.
2. **Pure row permutation:** The two frames differ in **171/200 row indices**, starting at index 29 because UN WPP 2017 places Northern Africa (`[12, 818, 434, 504, 729, 788, 732]`) before Southern/Western Africa, whereas UN WPP 2019 groups Sub-Saharan Africa (`[72, 748, 426, 516, 710, ...]`) first. Because `rng.integers(0, n, size=n)` indexes rows by integer position, permuting rows is mathematically identical to drawing an independent random seed.
3. **30-permutation Monte Carlo calibration (`B=5,000`, `seed=20261119`, `e1_posthoc_wpp2019.json`):**
   - `lo`: mean `−0.135605`, MC-SD `0.002546`, min `−0.143656`, max `−0.129954`
   - `hi`: mean `+0.152301`, MC-SD `0.003265`, min `+0.145971`, max `+0.158048`
   - `se`: mean `0.073600`, MC-SD `0.000636`, min `0.072813`, max `0.075753`
   - Observed pairwise shifts between WPP 2019 and WPP 2017 orderings: `|Δlo| = 0.006003` (`1.67σ` of `√2 · MC-SD`), `|Δhi| = 0.001308` (`0.28σ`), `|Δse| = 0.001400` (`1.56σ`). Both intervals sit cleanly inside the exchangeable bootstrap distribution for `B = 5,000`, and both support the identical substantive conclusion (null correlation `rho = 0.0083`, 95% CI spanning roughly `−0.13` to `+0.15`/`+0.16`).

---

## 3. Additional Independent Audit Findings

### 3.1 Two-stage rounding on `0.639` (`PAPER.md` lines 131 & 141; `PAPER.tex` lines 571 & 596)

Under strict half-ULP direct-rounding tolerance (`|printed − true| ≤ 0.5 × 10^(−d)`), the **only 2 mismatches** across all 208 checkable tokens in `PAPER.md` and `PAPER.tex` (in `wpp2019` mode) are the two occurrences of `0.639` in `"width-controlled partial 0.531 [0.408, 0.639]"`:
- True regenerated value (`depth_e1/official.json::partial_abs_given_logwidth80_hi`): `0.6384562882856823`.
- Direct 3-d.p. rounding gives **`0.638`** (`|0.639 − 0.638456| = 0.000544 > 0.000500`).
- Origin: copied from `depth_e4_trust_table/trust_table_meta.json::e1_note`, which rounded the 4-d.p. printed figure `0.6385` (`0.638456 → 0.6385 → 0.639`). This was already logged as conflict #6 in `NUMBER_CHECK.md` (and accepted by `repro/paper_check.py` via its `ROUNDED` tolerance). Our independent checker keeps strict half-ULP tolerance and flags it transparently with `two_stage_rounding`.

### 3.2 Independent verification of Critic's 14 `/tmp` post-hoc figures (§3.5, line 121)

Paragraph 121 of `PAPER.md` cites 14 post-hoc descriptive numbers explicitly labeled *"computed in a `/tmp` copy; not in `official.json`"*. Our checker excludes them from the main JSON-backed count as `UNMAPPABLE (critic_tmp_posthoc_not_in_json)`, and `e1_posthoc_forensics.py` independently recomputes all 14 directly from the frozen WPP CSVs (`e1_posthoc_wpp2019.json::critic_tmp_descriptive_sidecheck`): **14/14 match** within printed precision:
- Past `|e|` IQR: Europe `0.12605` (paper `0.126`) vs other three large areas `0.18173–0.29098` (paper `0.182–0.291`).
- Future `|e|` IQR: Europe `0.14547` (paper `0.145`) vs other three large areas `0.26518–0.33879` (paper `0.265–0.339`).
- Europe 80% PI width: median `0.24307` (paper `0.243`), IQR `0.02015` (paper `0.020`).
- Revision SD: Europe `0.06150` (paper `0.062`) vs other three large areas `0.11955–0.15830` (paper `0.120–0.158`).
- Europe signed Spearman: `0.59394` (paper `0.594`).
- Leave-one-area-out pooled partial: drop Europe `0.59268` (paper `0.593`), drop LAC `0.47958` (paper `0.480`).

### 3.3 Mutation test (`mutation_test.py`)

Every `MATCH`ed decimal token with `decimals >= 2` (`n = 162` in `PAPER.md`, `n = 162` in `PAPER.tex`) was independently perturbed in its last printed digit by ±2 or ±3 (`seed = 20261123`, one mutation per run, on a temp copy):
- `PAPER.md`: **162/162 caught (100.00%, 0 missed)**
- `PAPER.tex`: **162/162 caught (100.00%, 0 missed)**

---

## 4. Follow-On Verdict Note (for Writer & Critic)

### Decision: **NO erratum and NO paper-number update to `PAPER.md` / `PAPER.tex` needed for the E1 post-hoc CI/SE.**

1. **Why the paper numbers stand as shipped:** The printed E1 post-hoc figures (`−0.132271`, `0.155554`, `0.073353` in §3.3 and `[−0.13, 0.16]` in §4) are **not** unscripted errors, wrong-seed runs, or wrong-sample runs. They are the exact bit-for-bit (`0.000e+00`) output of the frozen `depth_e1.partial.bootstrap_corr(..., B=5000, seed=20261119, partial=False)` applied to the natural WPP 2019 merge of the two F2-window inputs (`future_window_frame` × `pi_width_frame(2019, "2020-2025", 80)`). Updating `PAPER.md` to WPP 2017 row order would swap one exchangeable `B=5,000` bootstrap draw for another (`1.67σ` MC jitter) while diverging from the frozen `depth_e1/outputs/posthoc_width_vs_abs_e_F2.json`.
2. **Cleanest resolution (bundle-side, optional, <0.2 pt for Engineer):** Change `repro/parent_recompute.py` lines 150–160 to merge `future_window_frame(load_feeder(), require_unlock=True)` directly with `pi_width_frame(2019, "2020-2025", 80)` (WPP 2019 row order) instead of pulling from `build_covariate_panel()` (WPP 2017 row order), re-run `run_all.sh`, and drop the "5 UNVERIFIED" caveat from `README.md` / `REPRO.md`. That flips `parent_recompute.py` to **0 `UNVERIFIED`** (64/64 exact/ULP/rounded) and `paper_check.py` to **0 `UNVERIFIED`** (166/166 `MATCH`) without touching `PAPER.md`, `PAPER.tex`, or any frozen output JSON.
3. **Optional editorial hygiene note on `0.639` (not blocking, Writer/Critic call):** The two 3-d.p. citations of `0.639` (`PAPER.md` lines 131 and 141) stem from two-stage rounding of `0.638456 → 0.6385 → 0.639` (direct 3-d.p. = `0.638`) and are already transparently logged in `NUMBER_CHECK.md` (#6). No erratum is warranted; if `PAPER.md` is ever re-typeset for another reason, changing those two `0.639` tokens to `0.638` removes the last sub-0.001 rounding discrepancy.
