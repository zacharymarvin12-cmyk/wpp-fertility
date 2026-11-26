# REFERENCES_CHECK — wpp-tfr-error-table paper bundle

Opened 23 November 2026, 8:14–8:15 PM ET (America/New_York), during the NOTICE / citations pass.
Method: `curl -sIL` (and `curl -sL` where a HEAD response was empty or a PDF had to be read). There is no `references.bib`; every HTTP(S) URL in `PAPER.md` (Data sources and reproducibility, §5) is listed below. A source is marked **opened** only if a locator was opened this pass. Unopened or blocked sources would be flagged and are not treated as verified.

Local licence files (R package `DESCRIPTION` / `LICENSE`) were also opened this pass to check the data-terms claims in `NOTICE`. Those are recorded in the notes, not as paper citations.

| # | Citation / claim in PAPER.md | Locator opened this pass | HTTP (curl) | Opened? | Notes |
|---:|---|---|---|---|---|
| 1 | UN DESA, *World Population Prospects 2024*, home page (official estimates and projections, not a realized-error table) | https://population.un.org/wpp/ | 200 | **opened** | `curl -sIL`, HTTP/2 200, `text/html`, 8:14 PM ET. |
| 2 | Licence of WPP 2024 stated in the methodology and summary reports as CC BY 3.0 IGO | https://population.un.org/wpp/assets/Files/WPP2024_Methodology.pdf | 200 | **opened** | `curl -sIL` HTTP/2 200, `application/pdf`, 2,903,334 bytes. PDF downloaded to `[temporary local copy, not shipped]` (not into the bundle). `pdfinfo`: 86 pages, title “World Population Prospects 2024: Methodology of the United Nations population estimates and projections”. `pdftotext` p. (copyright block): “Copyright © 2024 by United Nations, made available under a Creative Commons license (CC BY 3.0 IGO)” and `http://creativecommons.org/licenses/by/3.0/igo/`. This is the verification of the paper’s CC BY 3.0 IGO sentence. A guessed `/wpp/copyright` and `/wpp/downloads` path each returned HTTP 404 and were not used. |
| 3 | CC BY 3.0 IGO legal text (supports row 2; URL not printed in PAPER.md, but is the licence named there and is printed in the Methodology PDF and in the shipped `wpp2019`/`wpp2022` LICENSE files) | https://creativecommons.org/licenses/by/3.0/igo/ and https://creativecommons.org/licenses/by/3.0/igo/legalcode | 200, 200 | **opened** | Both HTTP/2 200, `text/html`, 8:14 PM ET. |
| 4 | UN DESA, WPP 2024 annual demographic indicators, medium variant CSV | https://population.un.org/wpp/assets/Excel%20Files/1_Indicator%20(Standard)/CSV_FILES/WPP2024_Demographic_Indicators_Medium.csv.gz | 200 | **opened** | `curl -sIL`, HTTP/2 200, `application/x-gzip`, 16,557,272 bytes, 8:14 PM ET. The paper also points at the local copy `…/i10_fertility_rebound/data/raw/WPP2024_Demographic_Indicators_Medium.csv.gz` (shipped in this bundle under `lab/`). |
| 5 | CRAN *wpp2010* 1.2-0 source tarball | https://cran.r-project.org/src/contrib/wpp2010_1.2-0.tar.gz | 200 | **opened** | HTTP/2 200, `application/x-gzip`, 2,454,518 bytes. Shipped package `DESCRIPTION` (opened on disk): License `GPL (>= 2)`; no separate LICENSE file. |
| 6 | CRAN *wpp2012* 2.2-1 source tarball | https://cran.r-project.org/src/contrib/wpp2012_2.2-1.tar.gz | 200 | **opened** | HTTP/2 200, `application/x-gzip`, 4,902,348 bytes. Shipped `DESCRIPTION`: License `GPL (>= 2)`; no LICENSE file. |
| 7 | CRAN *wpp2015* 1.1-3 source tarball | https://cran.r-project.org/src/contrib/wpp2015_1.1-3.tar.gz | 200 | **opened** | HTTP/2 200, `application/x-gzip`, 4,585,875 bytes. Shipped `DESCRIPTION`: License `GPL (>= 2)`; no LICENSE file. |
| 8 | CRAN *wpp2017* 1.2-3 source tarball | https://cran.r-project.org/src/contrib/wpp2017_1.2-3.tar.gz | 200 | **opened** | HTTP/2 200, `application/x-gzip`, 4,743,882 bytes. Shipped `DESCRIPTION`: License `GPL (>= 2)`; no LICENSE file. |
| 9 | CRAN *wpp2019* 1.1-1 source tarball (`UNlocations.txt` used for area names) | https://cran.r-project.org/src/contrib/wpp2019_1.1-1.tar.gz | 200 | **opened** | HTTP/2 200, `application/x-gzip`, 4,684,504 bytes. Shipped `DESCRIPTION`: License `file LICENSE`. Shipped `LICENSE` (opened on disk): “Creative Commons Attribution 3.0 IGO” and https://creativecommons.org/licenses/by/3.0/igo/legalcode. |
| 10 | UN Statistics Division, “Census dates for all countries” (gate-zero recency) | https://unstats.un.org/unsd/demographic-social/census/censusdates/ | 200 | **opened** | `curl -sIL` HTTP/1.1 200, `text/html`. Live page and the saved copy `depth_gate0/data/sources/unsd_censusdates.html` both contain “Last update: 03 February 2026”, matching the paper. |
| 11 | The DHS Program, “Available Datasets” (gate-zero recency) | https://dhsprogram.com/data/available-datasets.cfm | 200 | **opened** | HEAD was HTTP/1.1 200 with `Content-Length: 0`. A GET (`curl -sL`) returned HTTP 200 and a 477,472-byte HTML page whose title is “The DHS Program - Available Datasets”. Saved copy also in `depth_gate0/data/sources/dhs_available_datasets.html`. |
| 12 | DHS REST API robots.txt (paper: the API was not used because robots.txt disallows `/rest/dhs/`) | https://api.dhsprogram.com/robots.txt | 200 | **opened** | HTTP/2 200, `text/plain`, 137 bytes. Body includes `Disallow: /rest/dhs/`, matching the paper. |
| 13 | TopDown Econ, “WPP Projection Accuracy” (prior art, not a source of this paper’s errors; “pooled MAPE across 16 revisions, 1992–2024”) | https://topdownecon.com/wpp-accuracy | 200 | **opened** | HTTP/2 200, `text/html`. Page title: “WPP Projection Accuracy \| TopDown Econ”. The strings “16 revisions” and “1992” appear on the page, matching the paper’s parenthetical. |

**Tally:** 13 locators opened this pass (12 HTTP(S) URLs printed in `PAPER.md`, plus the CC BY 3.0 IGO landing/legalcode pages used to check the paper’s licence sentence). **13/13 opened, 0 blocked, 0 unopened.**

**Not a paper URL, checked only for NOTICE:** the shipped `wpp2022` 1.1-4 `DESCRIPTION` and `LICENSE` (CC BY 3.0 IGO). `PAPER.md` does not cite a download URL for wpp2022. The `DESCRIPTION` URL field is `http://population.un.org/wpp` (the same home page as row 1). A GitHub path was not found in the shipped DESCRIPTION, so it is not recorded as verified (see `NOTICE` item 3).

No paper numbers were changed in this pass.


## Re-check, 26 November 2026, 10:59 AM–11:00 AM ET (America/New_York)

Method: `curl -sIL` (and `curl -sL` where a User-Agent or GET was required). Every HTTP(S) URL printed in the living `PAPER.md` was re-opened, plus the Alkema et al. (2011) article, which the paper cites from a local extract and which had no URL in `PAPER.md` (not covered by the 23 November pass).

| # | Citation | Locator | HTTP | Opened? | Notes |
|---:|---|---|---|---|---|
| 1 | WPP 2024 home | https://population.un.org/wpp/ | 200 | **opened** | `text/html`. |
| 2 | WPP 2024 Methodology (licence statement) | https://population.un.org/wpp/assets/Files/WPP2024_Methodology.pdf | 200 | **opened** | `application/pdf`, 2,903,334 bytes. Copyright block: “Copyright © 2024 by United Nations, made available under a Creative Commons license (CC BY 3.0 IGO)” and http://creativecommons.org/licenses/by/3.0/igo/. |
| 3 | CC BY 3.0 IGO deed and legal code | https://creativecommons.org/licenses/by/3.0/igo/ and …/legalcode | 200, 200 | **opened** | |
| 4 | WPP 2024 Demographic Indicators Medium CSV | https://population.un.org/wpp/assets/Excel%20Files/1_Indicator%20(Standard)/CSV_FILES/WPP2024_Demographic_Indicators_Medium.csv.gz | 200 | **opened** | `application/x-gzip`. |
| 5–9 | CRAN wpp2010 1.2-0, wpp2012 2.2-1, wpp2015 1.1-3, wpp2017 1.2-3, wpp2019 1.1-1 tarballs | https://cran.r-project.org/src/contrib/wppYYYY_….tar.gz | 200 each | **opened** | |
| 10 | UNSD census dates | https://unstats.un.org/unsd/demographic-social/census/censusdates/ | 200 | **opened** | Live page still contains “Last update: 03 February 2026”. |
| 11 | DHS Available Datasets | https://dhsprogram.com/data/available-datasets.cfm | 200 | **opened** | HEAD 200; a bare GET was 403, a GET with a standard browser User-Agent was 200, 477,472 bytes, title “The DHS Program - Available Datasets”. |
| 12 | DHS API robots.txt | https://api.dhsprogram.com/robots.txt | 200 | **opened** | Body still includes `Disallow: /rest/dhs/`. |
| 13 | TopDown Econ, WPP Projection Accuracy | https://topdownecon.com/wpp-accuracy | 200 | **opened** | Page still lists 16 revisions, 1992–2024 (`allRevisions`). |
| 14 | Alkema, L., et al. (2011), *Demography* 48:815–839 (paper cites this; no URL in PAPER.md) | DOI https://doi.org/10.1007/s13524-011-0040-5 ; open full text https://pmc.ncbi.nlm.nih.gov/articles/PMC3367999/ ; Crossref API https://api.crossref.org/works/10.1007/s13524-011-0040-5 | DOI resolves (302 to Duke UP, publisher page 403 from this client); PMC 200; Crossref 200 | **opened** (PMC + Crossref) | Title: “Probabilistic Projections of the Total Fertility Rate for All Countries”. *Demography* 48:815–839. Authors include Leontine Alkema et al. DOI 10.1007/s13524-011-0040-5. Matches the paper’s bibliographic claim. The publisher HTML at the DOI target returned 403 (access wall), so the confirmation used the PMC author manuscript and Crossref metadata, not the paywalled PDF. |

**Tally, this pass:** 13/13 PAPER.md HTTP(S) locators opened (same set as 23 November), plus the previously uncovered Alkema (2011) article confirmed via PMC and Crossref. 0 unopened. One publisher 403 on the Alkema DOI landing page was bypassed with an open full-text copy and the registration metadata.

No paper numbers were changed in this pass.
