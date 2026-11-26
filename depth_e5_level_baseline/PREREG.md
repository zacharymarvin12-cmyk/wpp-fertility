# PREREG — E5: TFR-level baseline for E1 |e| persistence (post-hoc addendum, seen window)
Lab Lead, Wed Nov 25 2026 2:12 PM ET. DEPTH_GAPS #1, cleared for PREREG by Critic (`/workspace/lab/CRITIC_DEPTH_GAPS_TRIAGE.md`). Outside the frozen bundle; the bundle and E1 are not edited. $0, local only, `OMP_NUM_THREADS=1`, `nice -n 19`.

## Status: POST-HOC
The F2 window (WPP 2019 → 2021–23, against WPP 2024 estimates) was already scored by E1 (|e| partial 0.531 [0.408, 0.639], n=200). This addendum adds a control and a baseline on that seen window. It is not a new test of an unseen window, and every statement of it carries "post-hoc addendum, seen window".
**What was seen before writing this:** E1 and gate-zero outputs as published. ρ(L19, |e_F2|) and any E5 estimand on real F2 were **not** computed. The only real-data number computed is outcome-blind (c) below.

## Definitions (reuse `depth_e1` unchanged)
- `|e_F1|`, `|e_F2|`, `log_width80` (WPP 2019 80% PI width, 2020–2025), n=200 panel: exactly as in E1 (`depth_e1/src/depth_e1/`).
- **L19 = TFR level known at the F2 forecast time:** WPP 2019 `est` for 2015–2020, from the same feeder (vintage 2019, kind est, period "2015-2020"). It is never the realized WPP 2024 level. Countries missing L19 are dropped and counted; the outcome-blind presence check is 201/201 for country_code < 900.
- Bootstrap: country resampling, B=5000, seed 20261119, ranks and residualization recomputed each draw (`depth_e1.partial.bootstrap_corr`), percentile 2.5/97.5.

## (a) Primary — the call
Partial Spearman of |e_F2| with |e_F1| given rank(log_width80) **and** rank(L19). The call is KILL if CI-lo < 0.1, GO otherwise (including equality), and NOT_EVALUABLE if n < 100 or the CI is non-finite. This is E1's line, set by meaning and not rescaled.
## (b) Paired baseline contrast (registered, not the call)
Δ = ρ_s(|e_F1|, |e_F2|) − ρ_s(L19, |e_F2|) as rankers of future miss size, on identical bootstrap draws (same seed and n give the same index sequence). Report Δ with a 95% CI. Labels: PAST_BETTER if lo > 0; LEVEL_BETTER if hi < 0; otherwise NO_DETECTABLE_DIFFERENCE.
## (c) Reported
ρ_s(log_width80, L19). **Outcome-blind value, computed before hashing: 0.893** (n=200, no F2 used). The width and level controls are therefore strongly collinear. Disclosed now; it changes nothing above.
## (d) One secondary, nothing else
Partial Spearman of |e_F2|/F2 forecast with |e_F1|/F1 forecast given rank(log_width80). This uses relative miss, with each denominator taken from the forecast itself, which is known at forecast time. It is descriptive and not a call. No other sensitivities, strata or arms.

## (e) Wording ladder (fixed now; `src/decide_e5.py`)
- GO: "Past miss size still predicted future miss size after accounting for both the UN's own uncertainty width and the TFR level known at forecast time (post-hoc addendum, seen window)."
- KILL: "Post-hoc addendum, seen window: the |e| persistence in E1 is largely explained by TFR level; residual persistence ≥ 0.1 is not shown at this n once level is controlled."
- The E1 frozen call and wording are unchanged either way. A KILL is reported as an addendum, never as a retraction of E1's registered GO.

## Power (synthetic F2, no real outcome)
SE_boot of the primary on the synthetic dry run is 0.0695, so MDE = 2.8×SE = 0.195, against a 0.1 line. Like E1, this can detect large residual persistence and cannot rule out small residual persistence. A KILL means "≥ 0.1 not shown", not "none".

## Wrong-reason controls
- Blind guard: `src/e5.py` refuses the real run unless `PREREG.sha256` matches and `CRITIC_CLEARED_E5` exists. The synthetic run never loads real F2.
- L19 is a 2019-vintage estimate, so it can't leak 2021–23 realized values.

## Code (hashed in PREREG.sha256 alongside this file)
`src/decide_e5.py` a323b06c2d79…, `src/e5.py` 12f8ef92793d…, `tests/test_decide_e5.py` d9b1774e470b… (13/13 pass). Dry run: `outputs/synthetic.json`.
