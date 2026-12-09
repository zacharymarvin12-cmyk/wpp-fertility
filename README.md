# Predictability of UN World Population Prospects TFR Forecast Errors, against WPP 2024 Estimates

Working paper, 19 November 2026 (America/New_York), with a post-hoc TFR-level baseline addendum dated 25 November 2026.

Public release at https://github.com/zacharymarvin12-cmyk/wpp-fertility. Copyright and authorship: Zachary Marvin. The author submits the paper to arXiv separately.

It is not a claim that WPP is inaccurate, not a forecasting product, and not a policy recommendation. Every official error is a gap **against WPP 2024 estimates**, not against an independent vital-statistics series. A public pooled-MAPE page already exists (TopDown Econ, “[WPP Projection Accuracy](https://topdownecon.com/wpp-accuracy)”); this paper does not claim to be first.

## Licences

- **Code** (runners, tests, analysis source): MIT. See `LICENSE`.
- **Paper text and figures** (`paper/`, `addendum_e5/ADDENDUM.md`): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See `LICENSE-paper`.
- **Copyright holder and author:** Zachary Marvin.
- **Third-party data:** United Nations World Population Prospects files are CC BY 3.0 IGO. See `NOTICE` for attributions, URLs, and other third-party listing pages.
- **Third-party wheels** under `tools/offline/wheelhouse/` (optional, for offline installs): redistributed unmodified under their own licences (see `NOTICE`). Most are MIT, BSD, or Apache 2.0. The numpy wheel also bundles OpenBLAS and libgfortran (GPL-3.0-or-later with the GCC Runtime Library Exception) in `numpy.libs/`; see that wheel's `LICENSE.txt`. They are not covered by this package's MIT licence.

## What is in this package

| Path | Role |
|---|---|
| `paper/PAPER.pdf`, `paper/PAPER.md`, `paper/PAPER.tex` | Public paper (licence-cleaned rebuild of the accepted living paper). |
| `ERRATA.md` | 29 Nov 2026 typo erratum (E1 CI-hi print 0.638, not 0.639), list of unedited frozen records, and superseded hashes still cited in those frozen docs. A byte-identical copy also lives at `repro-bundle/ERRATA.md`. |
| `addendum_e5/` | E5 TFR-level baseline addendum, extract-only number check, and this package's checksums. |
| `depth_e5_level_baseline/` | E5 code, tests, pre-registration, and official result JSON (authority for Section 6). |
| `repro-bundle/` | Hash-locked snapshot that reproduces the parent table and gate zero / E1–E4. 338 entries in `MANIFEST.sha256` (file sha `dbf8dc0f…` after the 29 Nov 2026 typo fix, paper_check errata path, and bundle copy of ERRATA.md). The lab frozen bundle (`3a0bddc3…`) is unchanged and is no longer byte-identical to this copy. See “Hash-locked historical text” below. Use `paper/PAPER.pdf`, not `repro-bundle/PAPER.pdf`, as the public paper (the snapshot paper predates the E5 addendum). |
| `tools/offline/wheelhouse/` | Hash-pinned CPython 3.13 / x86_64 Linux wheels for an offline `pip` install. See `tools/offline/README.md`. |
| `NOTICE` | Third-party data and wheel attributions and terms. |

## Headline results

All values below are copied from the official JSON authorities. Display rounding matches the paper (decimal half-up unless the paper prints more digits).

**Parent signed-error table** (`repro-bundle/lab/products/wpp-tfr-error-table/outputs/heldout.json`, sha256 `1d6cbac2a70190671556377ab618e47caec349469c6d9ddb740d99941a0f9ae8`): among 200 countries, signed TFR errors in 2015–20 and 2020–25 (partial), both against WPP 2024 estimates, had Spearman ρ = 0.7398217729775414, country-bootstrap 95% CI [0.649568777349897, 0.8121503924980591], n = 200, B = 5,000, seed 20261119 (paper display: 0.7398 [0.6496, 0.8122]; rounded headline 0.74 [0.65, 0.81]). Call: PASS (pre-set line: CI lower bound ≥ 0.3).

A descriptive own-vintage rescore of an earlier pair (same file) was ρ = 0.21524025224418394, 95% CI [0.055419945960166514, 0.3605933870770636], n = 194 (paper: 0.2152 [0.0554, 0.3606]; rounded 0.22). Post-hoc partial ρ of the two held-out errors given the shared 2024 revision term (`outputs/posthoc.json`): 0.6031354389062914, 95% CI [0.46455214634658765, 0.7170878951427158], n = 200 (paper rounded headline 0.60 [0.47, 0.72]).

**E1** (`depth_e1/outputs/official.json` in the snapshot, sha256 `18c95bb47e541191c55f88ceae15293d676d4959ba5a7e16333b88178e5a50ba`): the primary partial Spearman of future vs past absolute error given log(WPP 2019 80% width) is 0.5309783510734284, 95% CI [0.408297588071263, 0.6384562882856823], n = 200, B = 5,000, seed 20261119 (paper official display 0.530978 [0.408298, 0.638456]; abstract 0.53 [0.41, 0.64]). Raw |e| Spearman 0.5170571203244646. Call: GO.

**E5 post-hoc addendum, same seen window** (`depth_e5_level_baseline/outputs/official.json`, sha256 `a2f1d611e79f3ad28a3b7b6ccbc8b4d59485bbf8259a5ac9d05ce850def4a4a8`): adding the TFR level known at forecast time (L19) leaves |e| persistence essentially unchanged. Primary partial ρ given log width + L19 = 0.5303710687035313, 95% CI [0.4059291881049362, 0.6384032410329693], n = 200 (paper: 0.530 [0.406, 0.638]; rounded 0.53 [0.41, 0.64]). ρ(past |e|, future |e|) = 0.5170571203244646; ρ(L19, future |e|) = 0.03886244016269179 (paper: 0.517 and 0.039). Paired Δ = past − level = 0.4781946801617728, 95% CI [0.3120347595269597, 0.6368155931228856], label PAST_BETTER (paper: +0.478 [+0.312, +0.637]). Call: GO. This is not an independent replication of E1.

Registered E5 wording (verbatim from official.json `wording`):

> Past miss size still predicted future miss size after accounting for both the UN's own uncertainty width and the TFR level known at forecast time (partial rho 0.53 [0.41, 0.64]; post-hoc addendum, seen window).

**E2** (same 2021–23 window; robustness, not an independent replication): 4/4 vintage pairs GO; verdict `E1_ROBUST_TO_VINTAGE`. Partial Spearmans from `depth_e2_vintages/outputs/official.json`: 0.4368 [0.3010, 0.5601], 0.7109 [0.6187, 0.7884], 0.3804 [0.2464, 0.5037], 0.5329 [0.4200, 0.6304] (paper range 0.38–0.71; every CI lower bound at or above 0.24).

**E3** (descriptive areas, same window): Africa 0.5960 [0.3710, 0.7592], n=57; Asia 0.5879 [0.3642, 0.7529], n=51; Latin America and the Caribbean 0.7572 [0.5488, 0.8811], n=38; Europe 0.1392 [−0.2058, 0.4524], n=39. Area-label permutation p = 0.0020, B = 5,000, seed 20261119. Do not write “no persistence in Europe.”

**Gate zero:** official signed partial given recency and TFR level 0.7033 [0.6032, 0.7861], n = 196, from `depth_gate0/outputs/official.json` (exact 0.7033215486171774 [0.6031584012044904, 0.7861497018686895]). Call: GO.

## Limitations

These travel with every result; the full list is Section 4 of the paper.

1. Every official error subtracts a realized value from the same WPP 2024 estimates release. Persistence is of forecast-versus-WPP-2024-estimate gaps, not gaps against independent vital statistics.
2. E2, E3, E4, and E5 are secondary or post-hoc analyses of the same 2021–23 window already scored by E1 in aggregate. They are not tests of a new unseen window.
3. A single fresh realized window (2021–23, COVID-era fertility); F2 compares a 5-year period forecast to a 3-year realized mean; F1 is not independently held out from the screen S2 window (they share 2016–2020 realized years).
4. E3 per-area samples are small. A near-zero association of prediction-interval width with future |e| is descriptive only; coverage was not tested.
5. E4 is an in-sample product table, not a test, and has not been validated on an unseen window.
6. No causal mechanism is identified. Novelty is “not found in the opened sources,” not a systematic literature claim.

## Hash-locked historical text

Most of `repro-bundle/` is left byte-identical so that hash verification and official reruns of the frozen stages still pass. Those files are **not** the public paper, and this package's `LICENSE` / `LICENSE-paper` supersede any historical licence banners they contain. They still include internal role names, review markers, and `/workspace` path literals (including review-note filenames such as `CRITIC_*.md` and `COLDSTART_ANALYST.md`, and frozen source that hard-codes `/workspace/lab`, rewritten in memory at run time by `tools/pathshim`).

The following files in this package's `repro-bundle/` copy were edited on 29 November 2026 (America/New_York) for the E1 CI-hi typo fix (print 0.638, not 0.639) and the paper_check errata path. They are no longer byte-identical to the lab frozen bundle. See `ERRATA.md` for the typo, the frozen records that were not edited, and the superseded hashes still cited in those frozen docs.

- `PAPER.md`, `PAPER.tex`, `PAPER.txt`, and `PAPER.pdf` at the bundle root, and the same four files under `lab/products/wpp-tfr-error-table/paper/`
- `lab/products/wpp-tfr-error-table/src/tfr_lookup/tiers.py`
- `repro/paper_check.py`
- `MANIFEST.sha256` (regenerated in place for those edits, then again to list `ERRATA.md`)
- `ERRATA.md` (a copy of the repo-root errata, so a standalone `cp -a repro-bundle` tree still has it)

These hash-locked files were also left unedited in this package:

- `repro-bundle/lab/products/wpp-tfr-error-table/depth_e2_vintages/outputs/official_run.log` and `depth_e3_regions/outputs/official_run.log` each have a `CMD=` line that begins `cd /workspace/lab/products/wpp-tfr-error-table/...`. Those two logs are part of `MANIFEST.sha256`.
- `depth_e5_level_baseline/PREREG.md`, `AMENDMENTS.md`, and `CRITIC_CLEARED_E5` (outside the snapshot; required for the official E5 unlock). Their contents are not edited in this package.

## How to reproduce

Data and a hash-pinned wheelhouse are bundled, so the main reproduction needs **no network**. Use CPython 3.13. The pinned versions are numpy 2.5.5, pandas 2.3.3, and pytest 8.3.4. The shipped wheels are for CPython 3.13 on x86_64 Linux; on another platform see `tools/offline/README.md`.

```bash
# From the package root (the clone). mktemp avoids clobbering a leftover directory.
ROOT="$(pwd)"
WORKDIR=$(mktemp -d)
cp -a "$ROOT/repro-bundle" "$WORKDIR/wpp_tfr"
cd "$WORKDIR/wpp_tfr"

# 1. Parent table + gate zero + E1–E4. Offline. ~2–3 minutes, one core.
python3 -m venv .venv
.venv/bin/pip install --no-index --find-links "$ROOT/tools/offline/wheelhouse" \
  --require-hashes -r requirements.lock
# Alternative: the plain pip line below NEEDS NETWORK (it downloads from PyPI).
# Only the --no-index --find-links form above is offline.
#   .venv/bin/pip install --require-hashes -r requirements.lock
./run_all.sh --out-dir ./out_rerun --no-pdf
# exit 0 and out_rerun/SUMMARY.json "reproduced": true  <=> headline numbers match
# Expected: 136 tests passed; 0 paper-number mismatches;
# frozen JSON leaves identical except timing fields.
# run_all.sh also checks MANIFEST.sha256 (338 files) before and after; it must stay unchanged.

# 2. E5 addendum (same venv; uses the snapshot's depth_e1 code via a path shim; no network).
# Back at the package root. scripts/run_e5.sh deletes its out-dir first.
cd "$ROOT"
E5OUT=$(mktemp -d)
scripts/run_e5.sh "$WORKDIR/wpp_tfr/.venv/bin/python" "$E5OUT"
python3 addendum_e5/number_check.py
# number_check.py uses only the stdlib, so system python3 is fine.

# 3. Optional: E5 unit tests (16), not part of the 136 tests in step 1.
"$WORKDIR/wpp_tfr/.venv/bin/pytest" -q "$ROOT/depth_e5_level_baseline/tests"
```

`scripts/run_e5.sh` writes a fresh `official.json` and reports whether numeric leaves match `depth_e5_level_baseline/outputs/official.json` (sha256 `a2f1d611…`).

### Public PDF (optional)

The public paper is `paper/PAPER.pdf`. Rebuilding it is not required to check the numbers. The recipe is tectonic 0.17.0 on `paper/PAPER.tex`. pandoc is **not** needed for this rebuild (it is not typically on PATH). A first tectonic use may need the network to fetch a TeX support bundle, unless a cache is already present (see “Offline rebuild” below).

The PDF also needs the system **DejaVu fonts** (Debian/Ubuntu package `fonts-dejavu-core`; the sha below was reproduced with version 2.37-8). `PAPER.tex` sets DejaVu Serif, Sans and Sans Mono via `fontspec`. Without them tectonic fails with “No pages of output”, and a different font version may give a different PDF sha.

```bash
cd paper
SOURCE_DATE_EPOCH=1795710000 tectonic -X compile PAPER.tex
# Expected sha256:
# fe2da3d76b979660ca1cc00fced681b7016a559f07fda55cbef21d73df473c33
# (12 pages; PDF author metadata “Zachary Marvin”).
```

**Offline rebuild (no first-use download).** `tools/offline/build_pdf_offline.sh` rebuilds `paper/PAPER.pdf` with `tectonic -X compile --only-cached`, so tectonic never contacts the network. It needs a pre-filled tectonic cache. The maintainers keep a hashed archive, `wpp-tfr-public_tectonic_cache_20261128.tar.gz` (sha256 `f37b07e39546c791dad143e376d715ab360797e1b17fd753959fadfa2f668b44`, 8.7 MB, 117 files from the tectonic TeX Live bundle v33, plus the compiled LaTeX format file), **outside this repository**: it redistributes TeX Live files under several licences (mostly LPPL) that this package does not inventory, so it is not committed here. **The archive is not publicly distributed**: unless the maintainers hand it to you, use the ordinary online rebuild above (`tectonic -X compile PAPER.tex`, which downloads the TeX support files on first use and reproduces the PDF byte for byte), or fill your own cache with one online compile as described below. `tools/offline/TECTONIC_CACHE_FILES.sha256` lists the sha256 of every file in the archive. To use it, or a cache you filled yourself with one online compile (`TECTONIC_CACHE_DIR=/path/to/cache tectonic -X compile paper/PAPER.tex`):

```bash
# From the package root. Writes only under the scratch directory it prints.
tools/offline/build_pdf_offline.sh /path/to/wpp-tfr-public_tectonic_cache_20261128.tar.gz
# Expected last line: PDF rebuild: BYTE-IDENTICAL, sha256 fe2da3d7...df473c33
# (SOURCE_DATE_EPOCH=1795710000; needs tectonic 0.17.0 and the DejaVu fonts above.)
```

With an archive the script first checks its sha256 (exit 2 on mismatch). With a directory it skips that check, and the PDF sha is the only proof. Exit 5 means the PDF differs in bytes (for example, other font versions).

The snapshot PDF inside `repro-bundle/` is a different, earlier file (10 pages). `run_all.sh` can rebuild it when `--no-pdf` is omitted, if tectonic is on PATH; that step is optional and also needs a support-bundle cache or network on first use, plus the same DejaVu fonts.

**Note on `reproduced: true`:** the PDF step never fails the run. If tectonic or the fonts are missing, `run_all.sh` prints a skip message and still exits 0, and `SUMMARY.json` does not record whether the PDF was rebuilt or skipped. So `"reproduced": true` covers the numbers, tests and MANIFEST check only. The `== PDF rebuild` header prints either way, so read the line under it: `PDF rebuild SKIPPED: ...` means no PDF was built, and `rebuilt ... sha256 ...: BYTE-IDENTICAL to the shipped PAPER.pdf` (or `differs in bytes ...`) means it was.

## Citation

> Zachary Marvin (2026). Predictability of UN World Population Prospects TFR Forecast Errors, against WPP 2024 Estimates. Working paper.

A machine-readable record is in `CITATION.cff`, which includes the public repository URL (https://github.com/zacharymarvin12-cmyk/wpp-fertility). After an arXiv identifier exists, it can be added to the citation.

Data citation: United Nations, Department of Economic and Social Affairs, Population Division (2024). *World Population Prospects 2024, Online Edition*. https://population.un.org/wpp/ (CC BY 3.0 IGO).
