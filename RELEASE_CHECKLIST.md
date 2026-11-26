# Release checklist — wpp-tfr public package (local only)

Prepared 26 November 2026 (America/New_York). This package is a local release candidate. **Nothing has been made public:** no GitHub repository was created or pushed, and no preprint was posted. No sign-ups were made. $0 was spent.

## Checked

- [x] Worked only on a copy under `lab/release/wpp-tfr-public/`. The frozen bundle at the originating `paper/bundle/` and other registered product files were not edited.
- [x] Frozen `MANIFEST.sha256` still verifies at 337/337 OK, file sha256 `3a0bddc3cd5158e11f775cf688134c9cfd6b397049c4c76b6843ed553d901907`, unchanged from the accepted frozen snapshot. A byte-identical copy is `repro-bundle/`.
- [x] Public paper is the accepted living paper (PAPER.md sha `c248ada6…`, accepted PAPER.pdf sha `2cd7f350…`, independent reviewer ACCEPT 26 November 2026) after licence/path/role-name cleanup only. Headline numbers were not changed. Authority hashes: `paper/AUTHORITY_SHA256.txt`.
- [x] E5 addendum and `depth_e5_level_baseline/` (code, tests, official.json sha `a2f1d611…`) are included. Hashed E5 pre-registration files (`PREREG.md`, `src/`, `tests/`, `AMENDMENTS.md`) were not edited, so an official E5 rerun still unlocks.
- [x] Licences: `LICENSE` (MIT, code), `LICENSE-paper` (CC BY 4.0, paper and figures). Copyright holder and author: Zachary Marvin (set 26 November 2026, 11:16 AM ET).
- [x] “INTERNAL ONLY” / “Code licence: TBD” banners removed from public-facing files (`paper/PAPER.md`, `PAPER.tex`, `PAPER.pdf` after rebuild, README, NOTICE, addendum). They remain inside `repro-bundle/` and in hashed `depth_e5_level_baseline/PREREG.md`, because changing those files would break hash verification and official reruns. README states that the package licences supersede those historical markings, and that `paper/PAPER.pdf` (not `repro-bundle/PAPER.pdf`) is the public paper.
- [x] Absolute lab paths, internal role names, and user-facing approval language stripped from the public paper and addendum. Remaining occurrences are documented in the secret-scan section of this file.
- [x] UN WPP terms re-opened 26 November 2026. Redistribution of the shipped WPP files is permitted under CC BY 3.0 IGO with attribution. Data are therefore bundled (offline reproduce). No click-through was accepted. Details and URLs are in `NOTICE` and in “Data terms” below.
- [x] Bibliography re-checked (every HTTP(S) URL in PAPER.md, plus Alkema et al. 2011, which the 23 November check did not URL-verify). See `paper/REFERENCES_CHECK.md` (26 November addendum). 13/13 paper URLs opened; Alkema confirmed via PMC and Crossref.
- [x] Secret scan of this package: see below.
- [x] Cold-start reproduction from a clean temp copy: see “Reproduce result” below (filled after the run).
- [x] E5 extract-only number check script updated to package-relative paths.

## Data terms (26 November 2026)

Opened:

- https://population.un.org/wpp/assets/Files/WPP2024_Methodology.pdf (HTTP 200, 2,903,334 bytes). Copyright: “Copyright © 2024 by United Nations, made available under a Creative Commons license (CC BY 3.0 IGO) http://creativecommons.org/licenses/by/3.0/igo/.”
- https://population.un.org/wpp/assets/downloads.json (HTTP 200). Catalogue footers apply CC BY 3.0 IGO to the 2024 Online Edition, Special Aggregates, the 2022 Online Edition, and archive revisions (footers covering 1992–2024 / 1998–2024).
- https://creativecommons.org/licenses/by/3.0/igo/ and …/legalcode (HTTP 200). The deed allows copying and redistribution in any medium or format, including commercially, with attribution and without implying endorsement.
- https://population.un.org/wpp/copyright and https://population.un.org/wpp/downloads returned HTTP 404 and were not used.
- No click-through terms page was encountered.

Finding: **redistributing the shipped UN WPP data files is permitted** under CC BY 3.0 IGO, with the attribution in `NOTICE`. They are bundled so reproduction can run offline. Saved UNSD census-dates and DHS “Available Datasets” HTML listing pages (not microdata) are included for gate-zero provenance; those sites' own terms apply.

## Secret scan

Command (run on this package, text files, excluding `repro-bundle/` binaries already hashed): see the report appended after the scan. Expected residual hits, none of which are credentials:

- Email `population@un.org` may appear in saved UN HTML/PDF provenance, or not at all if those pages were not shipped as PDFs.
- `repro-bundle/` still contains `/workspace/lab` path strings (frozen code; rewritten in memory by `tools/pathshim` at run time), historical “INTERNAL ONLY” / “Code licence: TBD” banners, and internal review-note file names (`CRITIC_*.md`, `COLDSTART_ANALYST.md`).
- `depth_e5_level_baseline/PREREG.md` (hash-locked) still mentions an internal review path and role names.
- `depth_e5_level_baseline/CRITIC_CLEARED_E5` is a required unlock filename, not a credential.
- (Resolved) Copyright holder and author are now Zachary Marvin in `LICENSE`, `LICENSE-paper`, `NOTICE`, `README.md`, `CITATION.cff`, and the public paper. The hash-locked `repro-bundle/` paper copies still say “Autonomous Research Lab” and were not edited.
- No API keys, tokens, private keys, or passwords should be present.

## User decisions (26 November 2026, 11:16 AM ET)

1. Copyright holder and author line: **Zachary Marvin**. Applied in `LICENSE`, `LICENSE-paper`, `NOTICE`, `README.md`, `CITATION.cff`, and `paper/PAPER.md` / `PAPER.tex` / rebuilt `PAPER.pdf`. `repro-bundle/` was not edited.
2. Target repository: GitHub, proposed name `wpp-tfr-forecast-errors` under `zacharymarvin12-cmyk`. The owner will create the empty repository. This package was initialized as a local git repo on branch `main` with a single initial commit (author `Zachary Marvin <zacharymarvin12-cmyk@users.noreply.github.com>`). **No remote was added and nothing was pushed.**
3. Preprint: the author will submit to arXiv. No arXiv account was created here. An arXiv-ready source tarball is at `/workspace/lab/release/wpp-tfr-arxiv-src.tar.gz`.
4. The file to post is the public `paper/PAPER.pdf` (not `repro-bundle/PAPER.pdf`).

## Author/copyright pass (26 November 2026, after 11:16 AM ET)

- [x] Replaced the copyright-holder placeholder with “Zachary Marvin” and set the paper author line to the same name. `repro-bundle/` and all registered/hashed files were left untouched.
- [x] Added `CITATION.cff` (author Zachary Marvin, title as above, year 2026, licence MIT; note that the paper text is CC BY 4.0) and `.gitignore` (venvs, bytecode, regenerated `out_rerun/` outputs, TeX intermediates). Shipped official `outputs/` under `repro-bundle/` and `depth_e5_level_baseline/outputs/` are not ignored.
- [x] Rebuilt `paper/PAPER.pdf` with tectonic 0.17.0 on `paper/PAPER.tex` (the same route as the earlier public PDF; pandoc is not installed and was not used to regenerate the TeX). sha256 `e8de59fa82860d7aa3e063e8274eda19a090e0235768e7ce65d32cb41e93e340`, 12 pages, PDF author metadata “Zachary Marvin”. `SOURCE_DATE_EPOCH=1795710000` (26 November 2026, 11:20 AM ET).
- [x] Paper number check against official JSON authorities: **0 mismatches** (28 headline/token forms present in `PAPER.md`, `PAPER.tex`, and PDF text, allowing only TeX `{[ ]}` escaping, typographic apostrophes, and line wrapping). E5 extract-only check: 31 MATCH, 0 MISMATCH.
- [x] Secret scan after the author pass: no private keys, API keys, tokens, or passwords. No leftover `<COPYRIGHT HOLDER>` or “Autonomous Research Lab” in public-facing files other than historical mentions in this checklist and the untouched `repro-bundle/`. The commit uses the GitHub noreply address `zacharymarvin12-cmyk@users.noreply.github.com` only as a git author placeholder (not added to paper text).
- [x] No file in the package is larger than 50 MB (largest: WPP 2024 demographic-indicators CSV.gz, 16,557,272 bytes). GitHub would not reject any individual file on the 50 MB warning / 100 MB hard limit.
- [x] Local git repo initialized (see “Local git repo” below). No remote, no push.
- [x] arXiv source tarball written (see “arXiv tarball” below).

## Local git repo

Initialized in `/workspace/lab/release/wpp-tfr-public/` on branch `main`, one initial commit, author `Zachary Marvin <zacharymarvin12-cmyk@users.noreply.github.com>`. No `git remote` was added and nothing was pushed. The commit hash is in `git log` (reported at packaging time; not written back into this file, so the tree can be committed once).

## arXiv tarball

Path: `/workspace/lab/release/wpp-tfr-arxiv-src.tar.gz` (sibling of this package, not inside the git tree).

Contents (at `wpp-tfr-arxiv-src/` in the archive): `PAPER.tex` (standalone; tables are in the TeX; no external figures; no `.bib` — references are inline), `header-includes.tex` (already inlined in `PAPER.tex`, optional), and `00README.txt`.

A clean compile of that source with tectonic 0.17.0 reproduced the official public PDF byte-for-byte (sha256 `e8de59fa82860d7aa3e063e8274eda19a090e0235768e7ce65d32cb41e93e340`, 12 pages).

pdflatex: not the official route. The preamble has an `\ifPDFTeX` fallback, but the source uses Unicode and, under Tectonic/XeTeX, fontspec + DejaVu. pdflatex was not installed here and was not used. arXiv submission may need a Unicode-capable engine (XeLaTeX, LuaLaTeX, or Tectonic) if the site's pdflatex pass fails. That limitation is documented in `00README.txt`.

## Secret-scan result (26 November 2026, 11:05 AM ET)

Searched the package for private keys, AWS-style keys, GitHub/Slack tokens, and `api_key`/`password` assignments: **0 hits**.

Email addresses found (all already public, in third-party provenance; none are a lab or user address):

- CRAN *wppYYYY* package metadata (`DESCRIPTION` / `LICENSE` in `repro-bundle/…/wpp_old/` and `wpp2022/`): `hanas@uw.edu`, `gerland@un.org`, `andreev@un.org`, `li32@un.org`, `gud@un.org`, `spoorenberg@un.org`.
- Saved UNSD census-dates HTML: `censusprogramme@un.org`, `statistics@un.org`.
- Saved DHS “Available Datasets” HTML: `archive@dhsprogram.com`, `immpact@cdc.gov`, `statsenegal@ansd.sn`, `lala.travare@ansd.sn`.
- The string `population@un.org` appears in this checklist as a predicted residual, not as a live address in the public paper.

Public-facing `/workspace` strings (only two, both documented):

- This checklist, describing the frozen snapshot.
- Hash-locked `depth_e5_level_baseline/PREREG.md` (required for the official E5 unlock; not edited).

`repro-bundle/` retains `/workspace/lab` path literals (rewritten in memory at run time), historical “INTERNAL ONLY” / “Code licence: TBD” banners, and internal review-note filenames, as required to keep `MANIFEST.sha256` verifiable.

## Reproduce result

Cold start, 26 November 2026, 11:06–11:10 AM ET, from a clean copy at `/tmp/wpp-tfr-public-cold` (data bundled; no network during the runs; `BUNDLE_TRACE` recorded 0 opens under `/workspace/lab` outside the copy).

- Temp-copy `repro-bundle/MANIFEST.sha256` verified 337/337 before the run (file sha `3a0bddc3…`).
- CPython 3.13.5 venv from `requirements.lock` (wheels served from the local pip cache; versions numpy 2.5.5, pandas 2.3.3, pytest 8.3.4).
- `./run_all.sh --out-dir /tmp/wpp_tfr_out --no-pdf`: exit 0, wall 178 s, `SUMMARY.json` `"reproduced": true`.
  - Frozen stage JSONs identical on every non-machine leaf (gate0 1/1, E1 2/2, E2 2/2, E3 1/1, E4 1/1); CSVs byte-identical; E3 `se_boot.json` 97/97 shared numeric leaves identical.
  - Parent recompute: 64 checks, 58 IDENTICAL, 5 ULP, 1 ROUNDED-MATCH, 0 UNVERIFIED, 0 DIFFERENT.
  - Paper number check (snapshot `PAPER.md`): 272 rows, 166 MATCH, 0 UNVERIFIED, 106 LOGGED, **0 MISMATCH**.
  - Tests: 136/136 passed (product 21, gate0 23, E1 21, E2 26, E3 23, E4 22).
  - Post-run `MANIFEST.sha256` still 337/337 OK (no shipped file changed).
- E5 official rerun (`scripts/run_e5.sh`): **0 leaf mismatches**; rerun `official.json` sha256 `a2f1d611e79f3ad28a3b7b6ccbc8b4d59485bbf8259a5ac9d05ce850def4a4a8`, identical to the shipped authority. Extract-only check: 31 MATCH, 0 MISMATCH. E5 unit tests: 16 passed. `BUNDLE_TRACE` 0 lines.
- Originating frozen bundle after all packaging work: `MANIFEST.sha256` still `3a0bddc3…`, 337/337 OK. Living `PAPER.md` still `c248ada6…` and accepted `PAPER.pdf` still `2cd7f350…`. Neither was edited.
