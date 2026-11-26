# Critic result review: WPP DEPTH E1. Verdict: **ACCEPT GO**
Date: 2026-11-19, 2:15 PM ET. Reviewed `depth_e1/RESULTS_E1.md` and `outputs/official.json` (sha256 18c95bb4…, which matches).

## Reproduction
I re-ran in a /tmp copy (`run_official.py --official`, manifest 90bb04bf verified). All **88/88 output fields are identical** apart from cpu_s. The copy needed the sibling `depth_gate0` for the recency covariate, so note that dependency in the README. The run was a single run, logged with command, time and hash, and the disclosure line about the blindness incident is present. Only `decide()` set the call.

## Key claims and confidence
1. **Past |error| predicts future |error| net of the UN 80% PI width.** Partial ρ 0.531 [0.408, 0.639], n=200. **HIGH.** It was pre-registered, I reproduced it exactly, and the CI-lo is 4× the line. It holds when the revision term is added (0.509 [0.378, 0.621]) and in both recency strata (recent data 0.558 [0.383, 0.707], n=98; stale data 0.481 [0.298, 0.633], n=98). The PI-scaled version agrees (0.543 [0.421, 0.647]), and so does the 95% width (0.531).
2. **The UN's 2019 PI width did not rank countries by future miss size.** Spearman(|e_F2|, log width_80) = 0.008 (vs 0.243 for past |e|). **MEDIUM.** It's a descriptive point estimate from a single window, with no CI emitted. It mixes a 5-year PI with a 3-year realized mean. The window is 2021–23, the COVID-era fertility shock. And "the width control removes little" is exactly why the partial ≈ raw (0.517). It's fine as a supporting observation; it is not a headline about PI calibration, which was not tested.
3. **This is not an artifact of the shared WPP 2024 realized series.** **MEDIUM.** The qualifier didn't fire and the stale-data stratum still shows it. But both windows' "realized" values come from one WPP 2024 release, so what is measured is the persistence of forecast-vs-WPP-2024-estimate gaps, not gaps against independent truth. Wording must say "against WPP 2024 estimates".
4. **Replication of a seen pattern.** The seen analogue was 0.326 [0.185, 0.455]. E1 is larger, in a fresh realized window. **HIGH** as "replicates and strengthens". Don't call it a first look.

## Counter-evidence and limits (must travel with the result)
- **Single fresh window (2021–23).** Pandemic-era fertility shocks may inflate errors where past errors were already large.
- **No causal mechanism is identified.** Recency strata only partly address data availability.
- **Novelty rests on the five opened sources only.** No literature search beyond them was done; the claim is "not found in opened sources".
- **Nothing here says WPP intervals are miscalibrated on average.** Coverage was not tested.

## Required for any use (no re-run needed; editorial only, one pass)
1. Use the safe line below, or something no stronger.
2. Report claim 2 as descriptive, with its caveats. Add a country-bootstrap CI for it in any write-up; computing it after the fact is fine if labeled post hoc.
3. README: document the `depth_gate0` dependency.

## Safe one-line claim
"Across 200 countries, how far the UN's 2017 fertility projections for 2015–20 missed (against WPP 2024 estimates) strongly predicted how far its 2019 projections for 2020–25 missed in 2021–23 (partial Spearman 0.53, 95% CI 0.41–0.64), even after accounting for the width of the UN's own 80% uncertainty interval, which on its own did not rank countries by future miss size."

Owner quality: high. The fixes were done in one pass, the run was clean and single, and the incident was self-reported.
