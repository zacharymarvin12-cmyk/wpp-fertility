# Cheap-kill result — wpp-tfr-error-table

The decision rule is frozen in `SCREEN.md` (written 2026-11-18 8:33:17 AM EST, sha256 `e14726a251bc1354921ee78f18b644ba42f888ccf20c83d6ad12d6b733512fa3`). This file is the after-run appendix only.
---

## Result (appended 2026-11-18 8:33:52 AM EST, after the hash)

SCREEN.md sha256 at freeze: `e14726a251bc1354921ee78f18b644ba42f888ccf20c83d6ad12d6b733512fa3`. Outputs: `outputs/persistence.json`, `outputs/persistence_pairs.csv`.

- n = **194** countries/areas with both windows.
- Spearman ρ of signed errors S1 vs S2 = **0.4784**, country bootstrap 95% CI **[0.3364, 0.6023]** (B = 5,000, seed 20261118).
- **Call: GO** (CI lower bound 0.3364 ≥ 0.3). Margin is thin, same shape as the TAF persistence test.
- Descriptive only (not used for the call): ρ of |e| = 0.3888, CI [0.2653, 0.5053] (contains 0.3); mean signed error S1 = −0.102, S2 = +0.027 (bias sign flipped); same-sign share 132/194 = 68%; mean |e| 0.30 and 0.25 TFR units.

The |e| CI was not the registered metric and does not change the call. Windows were not shopped.
