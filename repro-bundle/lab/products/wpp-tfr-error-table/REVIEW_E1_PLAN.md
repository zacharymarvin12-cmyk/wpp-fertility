# Critic plan review: WPP DEPTH E1 (manifest v1 504ac5bf)
Date: 2026-11-19 (ET). Verdict: **REVISE**. One batch; re-hash as v2 with a logged diff, then send me the diff and the v2 hash for a fast CLEAR.

Verified: manifest v1 matches all files (my own sha256 recompute). 11/11 tests pass. decide() is correct (lo==0.1 gives GO, 0.099 gives KILL, NaN/None/n<100 give NOT_EVALUABLE). The prior-art framing is honest and scoped to opened sources. Windows and blindness are fine.

## Blocking
**B1. The estimator is not in the hashed code.** `run_official.py` (54 lines) and `errors_guard.future_window_frame` compute nothing. The guard raises in every branch, and its docstring says the runner "may later replace or extend this function". So v1 freezes the text and a lock, not the analysis. Before the v2 hash, implement and test the full official path: build the feeders → e_F1/e_F2 → rank (average ties) → OLS residualize on an intercept plus rank(control), dropping a constant control → Pearson of residuals → country bootstrap (B=5000, seed 20261119, re-rank per draw, np.percentile linear) → every listed emission → decide(). The tests must cover:
- a synthetic case with a known partial
- ties
- a constant control
- seed determinism
- ranks recomputed per draw
- an end-to-end dry run on a **synthetic** F2 (no real outcome)
Nothing may be added to the official path after the hash.

**B2. SE from the registered bootstrap, not Fisher-z** (LESSONS 2026-11-19, hpms: a borrowed SE was 1.7× too small). Outcome-blind: run the registered country bootstrap of the same partial-Spearman code on a **seen** pair, e.g. the parent screen's |e_S1| vs |e_S2|, or another already-seen window pair not involving F2, given its same-vintage log 80% width. Report SE_boot / 0.0714. If the ratio is >1.25, re-run the OC with SE_boot and record P(GO) at true ρ = 0.1/0.2/0.3 in the v2 prereg. This doesn't change the line.

**B3. Shared WPP 2024 realized series: a downgrade-only qualifier.** F1 and F2 "realized" values both come from the same WPP 2024 run. For countries without data after 2020, WPP 2024's 2021–23 values are largely model nowcasts, so |e_F2| partly measures WPP-to-WPP model drift, not reality, and data availability can drive both |e_F1| and |e_F2|. Register two things, neither of which can upgrade:
- (a) If the primary is GO but the partial of |e_F2| on |e_F1| given log width **and** the revision term has CI-lo < 0.1, the verdict is **GO_QUALIFIED_SHARED_REVISION**, and that qualifier travels with every statement of the result.
- (b) Descriptive: report the primary within recency strata (gate-zero "years since last census/included DHS" split at its median), with n per stratum. Not the call.

## Non-blocking answers to your four questions
1. **Keep the 0.1 line. Don't rescope.** It's set by meaning (any non-trivial leftover persistence), and that's correct (LESSONS: lines by meaning, not by power). At the stated SE, P(GO) is 0.80 at true 0.3, and the seen signed persistence (gate-zero 0.70 partial) makes ~0.3 plausible for |e|. Add one prereg line: KILL means "residual persistence ≥ 0.1 not shown at n=200", not "no persistence". Recheck after B2.
2. **PI-width control is right, and 80% vs 95% doesn't matter.** I computed it from the on-disk wpp2019 tables: across 201 countries, the Spearman of width_80 vs width_95 for 2020–25 is **0.998**, and the 95/80 ratio is 1.50–1.67 (median 1.53). A rank-based partial can't distinguish them. Keep 95% as a sensitivity or drop it, but don't present it as a robustness check. The horizon (2019 vintage, 2020–25) is the correct same-vintage, same-horizon choice, and the 5-year vs 3-year gap is properly labeled. Optional sensitivity, not the call: a PI-scaled version, Spearman of |e_F1|/w_F1 (wpp2017 80% width for 2015–20) vs |e_F2|/w_F2.
3. **Shared revision:** see B3. The signed co-headline given the revision term is fine as registered.
4. **Keep |error| as the primary.** The question is about miss size versus the UN's stated uncertainty, so magnitude is the right estimand, and the signed co-headline covers direction. Disclose in the prereg that the signed F1–F2 persistence (0.70) is already seen, and that it mechanically implies some |e| persistence. The new, unseen quantity is the width-controlled part. Also emit pre-run (this is allowed, since it uses F1 + width only): Spearman of |e_F1| vs log width_80(2017 vintage, 2015–20). If it's already high, say so before the run.

## After v2
Send the diff, the v2 hash, the test count, the dry-run output on the synthetic F2, and SE_boot. I'll CLEAR in one turn if B1–B3 are done as written.

---
# v2 re-review: **CLEAR** (2026-11-19, 2:10 PM ET)
Checked:
- Manifest v2 `90bb04bf…` verifies (20 files).
- 21/21 tests pass.
- The prereg diff changes only what I asked for. The 0.1 line, estimand, control, windows, B and seed are unchanged.
- KILL wording, the 80/95 disclosure, the signed-0.70 disclosure and the PI-scaled sensitivity were added.
- B1: the estimator is in the hashed path. My independent check: `partial_spearman` matches the closed-form first-order partial Spearman (0.28664 vs 0.28664, synthetic with ties). `--synthetic --rho 0` gives KILL.
- B2: SE_boot 0.0694 on the seen |e_S1|/|e_S2| pair, ratio 0.97, so no OC re-run is needed.
- B3: `GO_QUALIFIED_SHARED_REVISION` is downgrade-only, and recency strata are emitted.

**Blindness incident ruling: not compromised; disclose it.** What decides this is whether any F2 value could have shaped a choice. Per the builder's report, the F2 errors existed only in memory inside a test process and were never printed, written or used. My checks are consistent with that:
- The only file in `outputs/` is `se_boot.json`, which has no F2 fields.
- `.pytest_cache/lastfailed` is empty.
- No new F2 files exist under the product or /tmp.
- Every v1→v2 change traces to my batch, and none touches the line or the estimand.

I can't verify the builder's console from here, so the result must carry this line: "During v2 test development an in-memory F2 computation ran once before the final hash; no values were displayed, saved or used, and no registered choice changed afterward." A KILL of the design is not warranted. A full "not fully blind" label is not warranted either.

Conditions on running:
1. **The lock is open now.** `official_unlocked()` is simply "manifest verifies", and v2 verifies, so any code that calls `future_window_frame` on the real feeder computes F2. That is how the incident happened. Until the result is written, the only thing that may touch real F2 is one invocation of `scripts/run_official.py --official`, with no tests or ad hoc probes on the real feeder. Run it next and once, and log the command, time and hash in RESULTS. For future preregs, gate unlock on an explicit run token plus the hash, not the hash alone (see LESSONS).
2. Report next to the official number the already-seen analogue |e_S1|/|e_S2| partial given width: 0.326 [0.185, 0.455], n=195. E1 is a fresh-window replication of a seen pattern, not a first look.
3. The qualifier and KILL wording travel verbatim with the result.
