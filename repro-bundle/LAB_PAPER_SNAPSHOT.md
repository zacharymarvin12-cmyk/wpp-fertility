# Which paper copy is canonical

- **Canonical paper:** the bundle-root files `PAPER.md`, `PAPER.tex`, `PAPER.pdf`, `PAPER.txt`, `header-includes.tex`, and its
  number check `NUMBER_CHECK.md` (+ `CRITIC_PAPER_NOTES.md`). Any future edit goes to these root files only, and must re-run every
  derived report on the new sha (`run_all.sh` re-checks the numbers against regenerated outputs and rebuilds the PDF), then
  `tools/make_manifest.sh` (RULES.md bundled-paper rule).
- **Frozen pre-edit snapshot:** `lab/products/wpp-tfr-error-table/paper/` is the lab copy as of the bundle build
  (2026-11-23), kept byte-identical to the original project and hashed in `MANIFEST.sha256`. Do not edit it.
- At build time the two copies are identical (sha256, 2026-11-23):
  PAPER.md `db3d46bcf1878b9a507f6995a9ea417732742579aab04f64dd4750b6a247339c`, PAPER.tex `c829acb7e4e55e045b9c38911d37f2127268c8f530f0ddf0204a330025ca8a8c`, PAPER.pdf `ddddb2f05bf226ddaf2f35590d2b363d3e4fed8dce6e737a1098d836529698ea`, NUMBER_CHECK.md `0c88e979c377e6bc841a3e64ada41e35ff60f77e7944e4e8e8a3843d2046355f`.
