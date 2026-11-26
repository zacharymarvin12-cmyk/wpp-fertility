# AMENDMENTS (append-only) — E5. Base: PREREG.md a77a82daa4c44ea8…

## A1 — Wed Nov 25 2026 2:14 PM ET — Lab Lead, per Critic (CRITIC_DEPTH_GAPS_TRIAGE.md, E5 section); before any real run
- PREREG (e) KILL wording is split. A KILL with point ≤ 0.265 (half of E1's 0.531) keeps "largely explained by TFR level". A KILL with point > 0.265 says: "residual persistence ≥ 0.1 is not shown once level is controlled (partial ρ X [lo, hi]); point estimate remains substantial and width/level are collinear (ρ 0.89), so this is not evidence that level explains it." GO wording also carries partial ρ X [lo, hi].
- The call rule is unchanged. PREREG.md is unchanged (a77a82da…).
- Code: src/decide_e5.py 0983defa9109…, src/e5.py b6536d87e4d1…, tests/test_decide_e5.py 4e94ab986f75… (16/16 pass).
