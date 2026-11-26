#!/bin/bash
# OPTIONAL PDF rebuild for the wpp-tfr paper bundle. Never fails the reproduction: every problem prints a message and exits 0.
#   tools/build_pdf.sh OUTDIR
# 1. PDF: compiles the canonical root PAPER.tex with tectonic ($TECTONIC or PATH; shipped PDF used tectonic 0.17.0) into
#    OUTDIR/pdf/ with SOURCE_DATE_EPOCH pinned to the shipped build time (20 Nov 2026 00:16:06 UTC = 19 Nov 2026 7:16:06 PM ET);
#    on 23 Nov 2026 this gave a PDF byte-identical to the shipped PAPER.pdf. (pandoc is NOT needed for the PDF.)
# 2. Optional, informational only: if pandoc is available ($PANDOC or PATH), converts PAPER.md -> OUTDIR/pdf/PAPER.pandoc.tex and
#    reports how far it is from PAPER.tex. The 19 Nov build hand-edited pandoc's output (\url, \path, sloppypar, link colours)
#    with no saved script, so this is a diff report, never a pass/fail.
# The shipped PAPER.pdf is the reference copy; its sha256 is in MANIFEST.sha256.
B=$(cd "$(dirname "$0")/.." && pwd); OUT=${1:?usage: build_pdf.sh OUTDIR}; D="$OUT/pdf"
SHIP=$(sha256sum "$B/PAPER.pdf" | cut -d' ' -f1)
note() { echo "   The paper is shipped pre-built: $B/PAPER.pdf  sha256 $SHIP (10 pages; listed in MANIFEST.sha256)."; }
mkdir -p "$D" && cp "$B/PAPER.tex" "$B/PAPER.md" "$B/header-includes.tex" "$D/" || { echo "   PDF rebuild SKIPPED: could not stage sources in $D"; note; exit 0; }
cd "$D"
PANDOC=${PANDOC:-$(command -v pandoc || true)}
if [ -n "$PANDOC" ] && [ -x "$PANDOC" ]; then
  nice -n 19 "$PANDOC" PAPER.md --standalone --from markdown --to latex --shift-heading-level-by=-1 -V geometry:margin=1in -V fontsize=11pt \
    -V colorlinks=true --include-in-header=header-includes.tex -o PAPER.pandoc.tex > pandoc.log 2>&1 \
    && echo "   pandoc ($("$PANDOC" --version | head -1)): PAPER.md -> PAPER.pandoc.tex; $(diff PAPER.pandoc.tex PAPER.tex | grep -c '^[<>]') diff lines vs the shipped PAPER.tex (expected: the 19 Nov hand post-edits; informational only)" \
    || echo "   pandoc step failed (see $D/pandoc.log); informational only"
else echo "   pandoc: not found (not on PATH and \$PANDOC not set) -- optional informational md->tex step skipped; the PDF needs only tectonic."; fi
TECTONIC=${TECTONIC:-$(command -v tectonic || true)}
if [ -z "$TECTONIC" ] || [ ! -x "$TECTONIC" ]; then echo "   PDF rebuild SKIPPED: tectonic not found (not on PATH and \$TECTONIC not set)"; note
  echo "   To rebuild: install tectonic (0.17.0 used), put it on PATH or set TECTONIC=/path/to/tectonic."; exit 0; fi
echo "   tectonic: $("$TECTONIC" --version 2>&1 | head -1) ($TECTONIC); may download TeX support files on first use"
SOURCE_DATE_EPOCH=${SOURCE_DATE_EPOCH:-1795133766} nice -n 19 "$TECTONIC" -X compile PAPER.tex > build.log 2>&1 || { echo "   PDF rebuild SKIPPED: tectonic failed (see $D/build.log)"; note; exit 0; }
R=$(sha256sum PAPER.pdf | cut -d' ' -f1)
[ "$R" = "$SHIP" ] && echo "   rebuilt $D/PAPER.pdf sha256 $R: BYTE-IDENTICAL to the shipped PAPER.pdf" || echo "   rebuilt $D/PAPER.pdf sha256 $R: differs in bytes from the shipped PDF (other tectonic version or SOURCE_DATE_EPOCH); text check below"
if command -v pdftotext >/dev/null; then pdftotext -layout PAPER.pdf rebuilt.txt && pdftotext -layout "$B/PAPER.pdf" shipped.txt
  cmp -s rebuilt.txt shipped.txt && echo "   PDF text: identical to the shipped PAPER.pdf (pdftotext -layout)" || echo "   PDF text: DIFFERS from the shipped PAPER.pdf (diff $D/rebuilt.txt $D/shipped.txt)"
  echo "   pages: rebuilt $(pdfinfo PAPER.pdf | awk '/^Pages/{print $2}'), shipped $(pdfinfo "$B/PAPER.pdf" | awk '/^Pages/{print $2}')"; fi
echo "   shipped reference: $B/PAPER.pdf sha256 $SHIP"
exit 0
