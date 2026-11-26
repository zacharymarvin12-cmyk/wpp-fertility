#!/usr/bin/env python3
"""Independent number checker for the wpp-tfr-error-table bundle.

Design principles (independent of NUMBER_CHECK.md and repro/paper_check.py):
- Never reads NUMBER_CHECK.md, repro/paper_check.py, or compare_outputs.py.
- Zero hard-coded MATCH statuses: every checkable token is compared quantitatively
  against values loaded from the regenerated cold-start outputs (--out-dir).
- Parses every numeric token from PAPER.md (line by line) or PAPER.tex (body
  paragraphs and table rows after light de-TeX, skipping LaTeX table layout specs).
- Excludes structural/non-statistic tokens (years, dates, labels, pre-registered
  design constants, URL/version numbers, Critic's /tmp post-hoc descriptive
  paragraph) as UNMAPPABLE with an explicit reason category.
- Binds checkable tokens via clause-specific rules (R2 Table 1, R3 Table 2,
  R4 triplet/interval/estimand rules using immediate delimiter positions, R5
  section-scoped scalar & bound rules) rather than a global float lookup, so
  mutations are caught reliably.
- Strict printed-precision tolerance: half-ULP (0.5 * 10**(-d) + 1e-12) for
  decimals with d places; exact equality for integers. Two-stage rounding
  (e.g., 0.638456 -> 0.6385 -> 0.639) is NOT silently accepted: it is reported
  as MISMATCH with diagnostic note "two_stage_rounding".
- E1 post-hoc CI/SE (--e1-posthoc-mode):
  * wpp2019: compares against independent WPP-2019-order recomputation using
    frozen depth_e1 code (e1_posthoc_wpp2019.json).
  * parent_recompute: compares strictly against unmodified run_all.sh's
    parent/recompute.json (WPP-2017 row order), reproducing the 5 mismatches.
- Separately checks SHA-256 digests printed in Section 5's table against the
  actual regenerated/frozen files on disk.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import pathlib
import re
from collections import Counter
from dataclasses import dataclass, asdict
from typing import Any


@dataclass
class TokenRow:
    line: int
    section: str
    token: str
    parsed: float | None
    decimals: int | None
    status: str  # MATCH, MISMATCH, UNMAPPABLE, UNSOURCED
    rule: str
    source_key: str
    true_value: float | None
    diff: float | None
    tol: float | None
    note: str
    context: str


def load_sources(out_dir: pathlib.Path, e1_posthoc_json: pathlib.Path | None, mode: str) -> dict[str, Any]:
    g0 = json.loads((out_dir / "depth_gate0/official.json").read_text())
    e1 = json.loads((out_dir / "depth_e1/official.json").read_text())
    e1_se = json.loads((out_dir / "depth_e1/se_boot.json").read_text())
    e2 = json.loads((out_dir / "depth_e2_vintages/official.json").read_text())
    e2_se = json.loads((out_dir / "depth_e2_vintages/se_boot.json").read_text())
    e3 = json.loads((out_dir / "depth_e3_regions/official.json").read_text())
    e3_se = json.loads((out_dir / "depth_e3_regions/se_boot.json").read_text())
    e4 = json.loads((out_dir / "depth_e4_trust_table/trust_table_meta.json").read_text())

    pr_raw = json.loads((out_dir / "parent/recompute.json").read_text())
    parent: dict[str, Any] = {}
    for row in pr_raw:
        key = f"{row['file']}::{row['leaf']}"
        parent[key] = row["recomputed"]

    if mode == "wpp2019":
        if e1_posthoc_json is None or not e1_posthoc_json.exists():
            raise FileNotFoundError(f"Missing e1_posthoc_wpp2019.json: {e1_posthoc_json}")
        ph_data = json.loads(e1_posthoc_json.read_text())["runs"]["wpp2019_fut_merge_w80"]
        e1_ph = {
            "n": ph_data["n"],
            "rho": ph_data["rho"],
            "lo": ph_data["lo"],
            "hi": ph_data["hi"],
            "se": ph_data["se"],
            "tag": "e1_posthoc_wpp2019",
        }
    elif mode == "parent_recompute":
        e1_ph = {
            "n": parent["depth_e1/outputs/posthoc_width_vs_abs_e_F2.json::/n"],
            "rho": parent["depth_e1/outputs/posthoc_width_vs_abs_e_F2.json::/rho"],
            "lo": parent["depth_e1/outputs/posthoc_width_vs_abs_e_F2.json::/lo"],
            "hi": parent["depth_e1/outputs/posthoc_width_vs_abs_e_F2.json::/hi"],
            "se": parent["depth_e1/outputs/posthoc_width_vs_abs_e_F2.json::/se"],
            "tag": "parent_recompute(wpp2017)",
        }
    else:
        raise ValueError(f"Unknown mode: {mode}")

    return {
        "gate0": g0,
        "e1": e1,
        "e1_se": e1_se,
        "e2": e2,
        "e2_se": e2_se,
        "e3": e3,
        "e3_se": e3_se,
        "e4": e4,
        "parent": parent,
        "e1_ph": e1_ph,
    }


def detex_fragment(s: str) -> str:
    """Light de-TeX for PAPER.tex body text while keeping numeric tokens intact."""
    s = re.sub(r"\\label\{[^}]*\}", "", s)
    s = re.sub(r"\\href\{[^}]*\}\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\url\{[^}]*\}", " URL ", s)
    s = s.replace("\\textbar{}", "|").replace("\\textbar", "|")
    s = s.replace("\\textless{}", "<").replace("\\textgreater{}", ">")
    s = s.replace("{[}", "[").replace("{]}", "]")
    s = s.replace("\\%", "%").replace("\\$", "$").replace("\\_", "_")
    s = re.sub(r"\|\s+(e(?:_F[12])?)\|", r"|\1|", s)
    s = s.replace("---", " — ").replace("--", "–")
    s = s.replace("``", "“").replace("''", "”")
    for _ in range(4):
        s = re.sub(r"\\(?:textbf|emph|texttt|text|textrm|mathrm|protect|texorpdfstring)\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\(?:toprule|midrule|bottomrule|endhead|endfirsthead|endfoot|endlastfoot|hline|centering|tightlist|maketitle|def\\labelenumi\{[^}]*\})\b", "", s)
    s = re.sub(r"\\(?:begin|end)\{(?:quote|itemize|enumerate|minipage|longtable|tabular)\}(?:\[[^\]]*\])?(?:\{[^}]*\})*", "", s)
    s = re.sub(r"\\(?:item|par|noindent|newline)\b", " ", s)
    s = s.replace("\\\\", " ")
    s = re.sub(r"\s+", " ", s).strip()
    return s


def parse_paper(path: pathlib.Path) -> list[tuple[int, str, str]]:
    """Return list of (start_line_1based, section_id, text_unit)."""
    raw_lines = path.read_text(encoding="utf-8").splitlines()
    units: list[tuple[int, str, str]] = []
    sec = "header"

    if path.suffix.lower() == ".md":
        for idx, line in enumerate(raw_lines, 1):
            s = line.strip()
            if s.startswith("## "):
                sec = s[3:].strip()
                continue
            if s.startswith("### "):
                sec = s[4:].strip()
                continue
            if not s or re.fullmatch(r"\|[-:|\s]+\|", s):
                continue
            units.append((idx, sec, line))
        return units

    # .tex parser
    in_doc = False
    in_table = False
    skip_table_header = False
    buf: list[str] = []
    buf_start = 0
    sec_buf: list[str] = []

    def flush():
        nonlocal buf, buf_start
        if buf:
            cleaned = detex_fragment(" ".join(buf))
            if cleaned and not cleaned.startswith("\\def\\labelenumi"):
                units.append((buf_start, sec, cleaned))
            buf = []
            buf_start = 0

    for idx, line in enumerate(raw_lines, 1):
        s = line.strip()
        if not in_doc:
            if "\\begin{document}" in s:
                in_doc = True
            continue
        if "\\end{document}" in s:
            flush()
            break
        if s.startswith("%") or s.startswith("\\def\\labelenumi"):
            continue
        # Handle single- or multi-line \section / \subsection headers
        if sec_buf:
            sec_buf.append(s)
            joined_sec = " ".join(sec_buf)
            m_full = re.match(r"\\(?:sub)?section\*?\{(.*?)\}(?:\\label\{[^}]*\})?$", joined_sec)
            if m_full:
                sec = detex_fragment(m_full.group(1))
                sec_buf = []
            continue
        if re.match(r"\\(?:sub)?section\*?\{", s):
            flush()
            m_sec = re.match(r"\\(?:sub)?section\*?\{(.*?)\}(?:\\label\{[^}]*\})?$", s)
            if m_sec:
                sec = detex_fragment(m_sec.group(1))
            else:
                sec_buf = [s]
            continue
        if "\\begin{longtable}" in s or "\\begin{tabular}" in s:
            flush()
            in_table = True
            skip_table_header = True
            continue
        if "\\end{longtable}" in s or "\\end{tabular}" in s:
            flush()
            in_table = False
            skip_table_header = False
            continue
        if in_table:
            if skip_table_header:
                # Pandoc longtable column spec + repeating header block ends at \endhead
                if "\\endhead" in s:
                    skip_table_header = False
                continue
            if any(k in s for k in ("\\bottomrule", "\\endlastfoot", "\\endfoot", "\\midrule", "\\toprule", "\\begin{minipage}", "\\end{minipage}")):
                continue
            if not buf:
                buf_start = idx
            buf.append(s)
            if s.endswith("\\\\") or "\\tabularnewline" in s:
                row_txt = detex_fragment(" ".join(buf).replace("\\tabularnewline", ""))
                row_txt = " | ".join(c.strip() for c in row_txt.split("&"))
                if row_txt:
                    units.append((buf_start, sec, "| " + row_txt + " |"))
                buf = []
                buf_start = 0
            continue
        if not s or s.startswith("\\begin{quote}") or s.startswith("\\end{quote}") or s.startswith("\\begin{itemize}") or s.startswith("\\end{itemize}") or s.startswith("\\begin{enumerate}") or s.startswith("\\end{enumerate}") or s.startswith("\\tightlist") or s.startswith("\\item"):
            flush()
            if s.startswith("\\item"):
                buf_start = idx
                buf.append(s)
            continue
        if not buf:
            buf_start = idx
        buf.append(s)
    flush()
    return units


TOKEN_RE = re.compile(
    r"(?<![A-Za-z0-9_/.])"
    r"([−\-]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)"
    r"(?![A-Za-z0-9_])"
)


def mask_non_numeric_spans(text: str) -> str:
    """Blank out URLs, 64-char hex hashes, and file paths so their digits aren't tokenized."""
    chars = list(text)

    def blank(m: re.Match):
        for i in range(m.start(), m.end()):
            chars[i] = " "

    for m in re.finditer(r"https?://\S+", text):
        blank(m)
    for m in re.finditer(r"\b[0-9a-f]{64}\b", text):
        blank(m)
    for m in re.finditer(r"`[^`]*(?:/|\.(?:json|csv|md|txt|py|html|gz|pdf|sha256))[^`]*`", text):
        blank(m)
    for m in re.finditer(r"(?:/[A-Za-z0-9_.-]+){2,}/?", text):
        blank(m)
    # Also blank bare filenames with paths like depth_e1/outputs/... or data/raw/lit/alkema2011.txt
    for m in re.finditer(r"\b[A-Za-z0-9_.-]+/[A-Za-z0-9_./-]+\.(?:json|csv|md|txt|py|html|gz|pdf|sha256)\b", text):
        blank(m)
    return "".join(chars)


def parse_number(tok: str) -> tuple[float, int]:
    clean = tok.replace("−", "-").replace(",", "")
    dec = len(clean.split(".", 1)[1]) if "." in clean else 0
    return float(clean), dec


def eval_tolerance(printed: float, decimals: int, true_val: float, bound_mode: str | None = None) -> tuple[str, float, float, str]:
    if bound_mode == "floor":
        diff = true_val - printed
        tol = 0.015
        ok = (0.0 <= diff <= tol)
        return ("MATCH" if ok else "MISMATCH", abs(diff), tol, "conservative_floor_bound")
    if decimals == 0:
        diff = abs(printed - true_val)
        return ("MATCH" if diff <= 1e-9 else "MISMATCH", diff, 0.0, "")
    tol = 0.5 * (10.0 ** (-decimals)) + 1e-12
    diff = abs(printed - true_val)
    if diff <= tol:
        return ("MATCH", diff, tol, "")
    note = ""
    if decimals >= 1:
        step1 = round(true_val, decimals + 1)
        scale = 10 ** decimals
        step2 = (
            math.floor(step1 * scale + 0.5 + 1e-12) / scale
            if step1 >= 0
            else -math.floor(-step1 * scale + 0.5 + 1e-12) / scale
        )
        if abs(printed - step2) <= 1e-12:
            note = (
                f"two_stage_rounding ({true_val:.6f} -> {step1:.{decimals+1}f} -> "
                f"{step2:.{decimals}f}; direct={round(true_val, decimals):.{decimals}f})"
            )
    return ("MISMATCH", diff, tol, note)


def classify_structural(tok: str, start: int, end: int, full_text: str, section: str) -> str | None:
    val, dec = parse_number(tok)
    pre = full_text[max(0, start - 35):start]
    post = full_text[end:min(len(full_text), end + 35)]
    pre_l = pre.lower()
    post_l = post.lower()
    sec_l = section.lower()

    if tok.startswith("-") and dec == 0 and re.search(r"(?:19|20)\d{2}$", pre):
        return "year_or_vintage"
    if dec == 0 and 1990 <= val <= 2030:
        return "year_or_vintage"
    if dec == 0 and 1 <= val <= 31 and re.search(r"^\s*(?:january|february|march|april|may|june|july|august|september|october|november|december)\b", post_l):
        return "date_or_calendar"
    if dec == 0 and val in (20, 23, 25) and re.search(r"(?:2015|2020|2021)[–\-]\s*$", pre):
        return "year_or_vintage"
    if tok in ("-07", "-01", "07", "01") and re.search(r"2019[-/]", pre):
        return "date_or_calendar"
    if pre.endswith("$") and val == 0:
        return "cost_zero"
    if post.startswith("%") and val in (80, 95):
        return "confidence_or_pi_level"
    if dec == 0 and val in (729, 736, 900) and ("country_code" in pre_l or "sudan" in pre_l or "remapped" in pre_l or "less than" in pre_l):
        return "country_code_or_rule"
    if re.search(r"seed\s*$", pre_l):
        return "prereg_param_or_threshold"
    if re.search(r"(?:section|table|tier)\s*$", pre_l):
        return "identifier_or_label"
    if re.search(r"^\s*\.\s", post) and start <= 4 and dec == 0 and 1 <= val <= 10:
        return "list_item_number"
    if dec == 0 and val in (1, 2, 3) and "tiers 1, 2, and 3" in full_text.lower() and re.search(r"tiers?\s+(?:1,\s*)?(?:2,\s*and\s*)?$", pre_l):
        return "identifier_or_label"
    if re.search(r"\bb\s*=\s*$", pre_l) and val in (2000, 5000):
        return "prereg_param_or_threshold"
    if re.search(r"minimum\s+n\s*=\s*$", pre_l) and val == 100:
        return "prereg_param_or_threshold"
    if val in (0.1, 0.2, 0.3) and re.search(r"(?:less than|ci-lo\s*[<≥>=]|line\s+(?:was|is)|kill\s+line|pass\s+line)\s*$", pre_l):
        return "prereg_param_or_threshold"
    if "data sources" in sec_l or "reproducibility" in sec_l:
        if re.search(r"http\s*$", pre_l) and val == 200:
            return "external_citation_or_meta"
        if re.search(r"cc\s+by\s*$", pre_l) and val == 3.0:
            return "external_citation_or_meta"
        if "alkema" in full_text.lower() and val in (48, 815, 839):
            return "external_citation_or_meta"
        if "topdown" in full_text.lower() and val == 16:
            return "external_citation_or_meta"
        if "wpp20" in pre_l or re.search(r"_\d+\.\d+-\d+", full_text[max(0, start-10):end+10]):
            return "external_citation_or_meta"
    if "computed in a /tmp copy; not in" in full_text.lower():
        return "critic_tmp_posthoc_not_in_json"
    return None


def sentence_containing(text: str, pos: int) -> str:
    """Return the sentence/clause containing character offset pos (splitting on '. ' followed by uppercase or end)."""
    # Find sentence boundaries: '. ' followed by capital letter or '(' or '`' or '"' or '“'
    bounds = [0]
    for m in re.finditer(r"\.\s+(?=[A-Z(`\"“\*])", text):
        bounds.append(m.end())
    bounds.append(len(text))
    for i in range(len(bounds) - 1):
        if bounds[i] <= pos < bounds[i + 1]:
            return text[bounds[i]:bounds[i + 1]]
    return text


def bracket_role(text: str, s: int, e: int) -> str | None:
    """Determine if token at [s:e] is immediately CI-lo, CI-hi, range-lo, range-hi, n, or SE."""
    pre = text[max(0, s - 25):s]
    post = text[e:min(len(text), e + 25)]
    pre_l = pre.lower()
    post_l = post.lower()

    if re.search(r"\[\s*$", pre) and re.match(r"^\s*,", post):
        return "ci_lo"
    if re.search(r",\s*$", pre) and re.match(r"^\s*\]", post):
        return "ci_hi"
    if re.search(r"95%\s*ci\s+$", pre_l) and re.match(r"^(?:\s*to\s+|[–\-])", post_l):
        return "ci_lo"
    if re.search(r"95%\s*ci\s+[−\-]?\d+(?:\.\d+)?(?:\s+to\s+|[–\-])$", pre_l):
        return "ci_hi"
    if re.search(r"ci-lo\s+$", pre_l):
        return "ci_lo"
    if re.search(r"\bse(?:_boot)?\s*=\s*$", pre_l):
        return "se"
    if re.search(r"\bn(?:_primary)?\s*=\s*$", pre_l):
        if re.match(r"^[–\-]\d", post):
            return "n_lo"
        return "n"
    if re.search(r"\bn\s*=\s*\d+[–\-]$", pre_l):
        return "n_hi"
    if re.search(r"(?:across|among|universe of)\s+$", pre_l) and re.match(r"^\s*(?:countries|had)", post_l):
        return "n"
    if re.search(r"(?:spearman|mdes?)\s+$", pre_l) and re.match(r"^[–\-]\d", post):
        return "range_lo"
    if re.search(r"(?:spearman|mdes?)\s+\d+(?:\.\d+)?[–\-]$", pre_l):
        return "range_hi"
    return None


def map_and_check_unit(
    line_no: int,
    section: str,
    text: str,
    src: dict[str, Any],
) -> list[TokenRow]:
    masked = mask_non_numeric_spans(text)
    matches = list(TOKEN_RE.finditer(masked))
    if not matches:
        return []

    g0 = src["gate0"]
    e1 = src["e1"]
    e1_se = src["e1_se"]
    e2 = src["e2"]
    e3 = src["e3"]
    e3_se = src["e3_se"]
    e4 = src["e4"]
    par = src["parent"]
    e1_ph = src["e1_ph"]

    sec_l = section.lower()
    rows: list[TokenRow] = []

    # ---- R2: Table 1 (E2 pairs P1..P4) ----
    m_t1 = re.match(r"^\|\s*(P[1-4])\s*\|", text.strip())
    if m_t1:
        p_idx = int(m_t1.group(1)[1]) - 1
        p_obj = e2["pairs"][p_idx]
        non_year = []
        for m in matches:
            tok = m.group(1)
            reason = classify_structural(tok, m.start(), m.end(), text, section)
            if reason:
                val, dec = parse_number(tok)
                rows.append(TokenRow(line_no, section, tok, val, dec, "UNMAPPABLE", f"R1:{reason}", "", None, None, None, reason, text[:140]))
            else:
                non_year.append(m)
        targets = [
            (f"depth_e2_vintages/official.json::pairs[{p_idx}].rho", p_obj["rho"]),
            (f"depth_e2_vintages/official.json::pairs[{p_idx}].lo", p_obj["lo"]),
            (f"depth_e2_vintages/official.json::pairs[{p_idx}].hi", p_obj["hi"]),
        ]
        for idx_t, m in enumerate(non_year):
            tok = m.group(1)
            val, dec = parse_number(tok)
            if idx_t < len(targets):
                skey, tval = targets[idx_t]
                st, diff, tol, note = eval_tolerance(val, dec, tval)
                rows.append(TokenRow(line_no, section, tok, val, dec, st, "R2:table1_e2", skey, tval, diff, tol, note, text[:140]))
            else:
                rows.append(TokenRow(line_no, section, tok, val, dec, "UNSOURCED", "R2:extra", "", None, None, None, "unexpected extra token", text[:140]))
        return rows

    # ---- R3: Table 2 (E3 large areas) ----
    m_t2 = re.match(r"^\|\s*(Africa|Asia|Latin America and the Caribbean|Europe)\s*\|", text.strip())
    if m_t2:
        area = m_t2.group(1)
        a_obj = e3["areas"][area]
        non_struct = []
        for m in matches:
            tok = m.group(1)
            reason = classify_structural(tok, m.start(), m.end(), text, section)
            if reason:
                val, dec = parse_number(tok)
                rows.append(TokenRow(line_no, section, tok, val, dec, "UNMAPPABLE", f"R1:{reason}", "", None, None, None, reason, text[:140]))
            else:
                non_struct.append(m)
        targets = [
            (f"depth_e3_regions/official.json::areas.{area}.n", a_obj["n"]),
            (f"depth_e3_regions/official.json::areas.{area}.rho", a_obj["rho"]),
            (f"depth_e3_regions/official.json::areas.{area}.lo", a_obj["lo"]),
            (f"depth_e3_regions/official.json::areas.{area}.hi", a_obj["hi"]),
        ]
        if area == "Europe":
            targets.append((f"depth_e3_regions/official.json::areas.{area}.se", a_obj["se"]))
        targets.extend([
            (f"depth_e3_regions/official.json::areas.{area}.revision_partial_rho", a_obj["revision_partial_rho"]),
            (f"depth_e3_regions/official.json::areas.{area}.revision_partial_lo", a_obj["revision_partial_lo"]),
            (f"depth_e3_regions/official.json::areas.{area}.revision_partial_hi", a_obj["revision_partial_hi"]),
        ])
        for idx_t, m in enumerate(non_struct):
            tok = m.group(1)
            val, dec = parse_number(tok)
            if idx_t < len(targets):
                skey, tval = targets[idx_t]
                st, diff, tol, note = eval_tolerance(val, dec, tval)
                rows.append(TokenRow(line_no, section, tok, val, dec, st, "R3:table2_e3", skey, tval, diff, tol, note, text[:140]))
            else:
                rows.append(TokenRow(line_no, section, tok, val, dec, "UNSOURCED", "R3:extra", "", None, None, None, "unexpected extra token", text[:140]))
        return rows

    # Precompute aggregates for range / floor / summary checks
    e2_rhos = [p["rho"] for p in e2["pairs"]]
    e2_los = [p["lo"] for p in e2["pairs"]]
    e3_non_eu_rhos = [e3["areas"][a]["rho"] for a in ("Africa", "Asia", "Latin America and the Caribbean")]
    e3_large_ns = [e3["areas"][a]["n"] for a in ("Africa", "Asia", "Latin America and the Caribbean", "Europe")]
    e3_mdes = [e3_se["planning"][a]["MDE_2_8_x_SE"] for a in ("Africa", "Asia", "Latin America and the Caribbean", "Europe")]

    def pick_estimand(role: str | None, d: dict[str, tuple[str, float]], default_key: str = "rho") -> tuple[str, float]:
        k = role if (role and role in d) else default_key
        return d[k]

    def resolve_prose_token(m: re.Match) -> tuple[str, str, float | None, str | None, str] | None:
        tok = m.group(1)
        val, dec = parse_number(tok)
        s, e = m.start(), m.end()
        sent = sentence_containing(text, s)
        sent_l = sent.lower()
        pre35 = text[max(0, s - 35):s].lower()
        pre65 = text[max(0, s - 65):s].lower()
        post35 = text[e:min(len(text), e + 35)].lower()
        role = bracket_role(text, s, e)

        # ---- 1. E4 product cuts, tier sizes, and seen S1->S2 analogue ----
        if re.search(r"\bq1\s*=\s*$", pre35):
            return ("R4:e4_cut", "depth_e4_trust_table/trust_table_meta.json::q1", e4["q1"], None, "")
        if re.search(r"\bq2\s*=\s*$", pre35):
            return ("R4:e4_cut", "depth_e4_trust_table/trust_table_meta.json::q2", e4["q2"], None, "")
        if "countries in tiers 1, 2, and 3" in sent_l and dec == 0 and role is None:
            if re.search(r"\(\s*$", pre35):
                return ("R4:e4_tier_n", "depth_e4_trust_table/trust_table_meta.json::n_tier1", e4["n_tier1"], None, "")
            if re.search(r"/\s*$", pre35) and re.match(r"^\s*/", post35):
                return ("R4:e4_tier_n", "depth_e4_trust_table/trust_table_meta.json::n_tier2", e4["n_tier2"], None, "")
            if re.search(r"/\s*$", pre35) and "countries" in post35:
                return ("R4:e4_tier_n", "depth_e4_trust_table/trust_table_meta.json::n_tier3", e4["n_tier3"], None, "")
        if "(means " in sent_l and ("means " in pre35 or "<" in pre35 or "<" in post35):
            if re.search(r"means\s+$", pre35):
                return ("R4:e4_s1s2_means", "depth_e4_trust_table/trust_table_meta.json::s1s2_mean_abs_t1", e4["s1s2_mean_abs_t1"], None, "")
            if re.search(r"<\s*$", pre35) and re.match(r"^\s*<", post35):
                return ("R4:e4_s1s2_means", "depth_e4_trust_table/trust_table_meta.json::s1s2_mean_abs_t2", e4["s1s2_mean_abs_t2"], None, "")
            if re.search(r"<\s*$", pre35) and "on that analogue" in post35:
                return ("R4:e4_s1s2_means", "depth_e4_trust_table/trust_table_meta.json::s1s2_mean_abs_t3", e4["s1s2_mean_abs_t3"], None, "")
        if ("tier-versus" in pre65 or "e4's" in pre35 or "e4’s" in pre35 or ("tier-versus" in sent_l and s > sent_l.find("tier-versus") + text.find(sent))):
            est = {
                "rho": ("depth_e4_trust_table/trust_table_meta.json::s1s2_tier_spearman", e4["s1s2_tier_spearman"]),
                "ci_lo": ("depth_e4_trust_table/trust_table_meta.json::s1s2_tier_lo", e4["s1s2_tier_lo"]),
                "ci_hi": ("depth_e4_trust_table/trust_table_meta.json::s1s2_tier_hi", e4["s1s2_tier_hi"]),
                "n": ("depth_e4_trust_table/trust_table_meta.json::s1s2_n", e4["s1s2_n"]),
            }
            skey, tval = pick_estimand(role, est)
            return ("R4:e4_s1s2", skey, tval, None, "")

        # ---- 2. E1 post-hoc width vs |e_F2| ----
        if ("spearman of |e_f2| with log" in sent_l) or ("post-hoc" in sent_l and "country-bootstrap" in sent_l) or ("spearman of pi width with future |e|" in sent_l):
            est = {
                "rho": ("depth_e1/official.json::spearman_abs_e_F2_logwidth80", e1["spearman_abs_e_F2_logwidth80"]),
                "ci_lo": (f"{e1_ph['tag']}::lo", e1_ph["lo"]),
                "ci_hi": (f"{e1_ph['tag']}::hi", e1_ph["hi"]),
                "se": (f"{e1_ph['tag']}::se", e1_ph["se"]),
                "n": ("depth_e1/official.json::n_countries_primary", e1["n_countries_primary"]),
            }
            skey, tval = pick_estimand(role, est)
            return ("R4:e1_posthoc" if role in ("ci_lo", "ci_hi", "se") else "R4:e1_width", skey, tval, None, "")

        # ---- 3. E1 already-seen S1->S2 analogue ----
        if "already-seen analogue" in sent_l:
            est = {
                "rho": ("depth_e1/se_boot.json::seen_pair.seen_rho", e1_se["seen_pair"]["seen_rho"]),
                "ci_lo": ("depth_e1/se_boot.json::seen_pair.seen_lo", e1_se["seen_pair"]["seen_lo"]),
                "ci_hi": ("depth_e1/se_boot.json::seen_pair.seen_hi", e1_se["seen_pair"]["seen_hi"]),
                "se": ("depth_e1/se_boot.json::seen_pair.seen_se", e1_se["seen_pair"]["seen_se"]),
                "n": ("depth_e1/se_boot.json::seen_pair.seen_n", e1_se["seen_pair"]["seen_n"]),
            }
            skey, tval = pick_estimand(role, est)
            return ("R4:e1_seen", skey, tval, None, "")

        # ---- 4. E1 signed partial given revision (co-headline) ----
        if "signed partial of e_f1 and e_f2 given the revision" in sent_l:
            est = {
                "rho": ("depth_e1/official.json::partial_signed_given_revision_rho", e1["partial_signed_given_revision_rho"]),
                "ci_lo": ("depth_e1/official.json::partial_signed_given_revision_lo", e1["partial_signed_given_revision_lo"]),
                "ci_hi": ("depth_e1/official.json::partial_signed_given_revision_hi", e1["partial_signed_given_revision_hi"]),
                "n": ("depth_e1/official.json::partial_signed_given_revision_n", e1["partial_signed_given_revision_n"]),
            }
            skey, tval = pick_estimand(role, est)
            return ("R4:e1_signed_rev", skey, tval, None, "")

        # ---- 5. E1 |e| partial given log(width) and revision ----
        if "|e| partial given log(width) and the revision" in sent_l or ("revision-controlled partials stay positive" in sent_l and "e1 " in pre65):
            est = {
                "rho": ("depth_e1/official.json::partial_abs_given_logwidth80_and_revision_rho", e1["partial_abs_given_logwidth80_and_revision_rho"]),
                "ci_lo": ("depth_e1/official.json::partial_abs_given_logwidth80_and_revision_lo", e1["partial_abs_given_logwidth80_and_revision_lo"]),
                "ci_hi": ("depth_e1/official.json::partial_abs_given_logwidth80_and_revision_hi", e1["partial_abs_given_logwidth80_and_revision_hi"]),
                "n": ("depth_e1/official.json::partial_abs_given_logwidth80_and_revision_n", e1["partial_abs_given_logwidth80_and_revision_n"]),
            }
            skey, tval = pick_estimand(role, est)
            return ("R4:e1_rev", skey, tval, None, "")

        # ---- 6. E1 raw |e| Spearman ----
        if "raw |e| spearman" in sent_l or re.search(r"(?:e1 raw spearman|\(raw)\s+$", pre35):
            est = {
                "rho": ("depth_e1/official.json::raw_abs_rho", e1["raw_abs_rho"]),
                "ci_lo": ("depth_e1/official.json::raw_abs_lo", e1["raw_abs_lo"]),
                "ci_hi": ("depth_e1/official.json::raw_abs_hi", e1["raw_abs_hi"]),
            }
            skey, tval = pick_estimand(role, est)
            return ("R4:e1_raw", skey, tval, None, "")

        # ---- 7. E1 primary partial |e_F2| on |e_F1| given log(width80) ----
        if (
            ("80% uncertainty interval, which on its own" in sent_l)
            or ("primary partial spearman of |e_f2|" in sent_l)
            or ("for the e1 |e| partial " in pre35)
            or ("width-controlled partial " in pre65)
            or ("; partial " in pre65 and "e1 already scored" in sent_l)
        ):
            est = {
                "rho": ("depth_e1/official.json::partial_abs_given_logwidth80_rho", e1["partial_abs_given_logwidth80_rho"]),
                "ci_lo": ("depth_e1/official.json::partial_abs_given_logwidth80_lo", e1["partial_abs_given_logwidth80_lo"]),
                "ci_hi": ("depth_e1/official.json::partial_abs_given_logwidth80_hi", e1["partial_abs_given_logwidth80_hi"]),
                "se": ("depth_e1/official.json::partial_abs_given_logwidth80_se", e1["partial_abs_given_logwidth80_se"]),
                "n": ("depth_e1/official.json::partial_abs_given_logwidth80_n", e1["partial_abs_given_logwidth80_n"]),
            }
            skey, tval = pick_estimand(role, est)
            return ("R4:e1_primary", skey, tval, None, "")

        # ---- 8. E2 summary, 4/4, 2017 vs 2019 vintage corr, lowest CI-lo P3 ----
        if "all four alternative vintage pairs" in sent_l:
            if "at or above " in pre35:
                return ("R4:e2_floor", "depth_e2_vintages/official.json::min(pairs[*].lo)", min(e2_los), "floor", "")
            if role == "range_lo":
                return ("R4:e2_range", "depth_e2_vintages/official.json::min(pairs[*].rho)", min(e2_rhos), None, "")
            if role == "range_hi":
                return ("R4:e2_range", "depth_e2_vintages/official.json::max(pairs[*].rho)", max(e2_rhos), None, "")
        if "lowest ci-lo is p3" in sent_l:
            return ("R4:e2_p3_lo", "depth_e2_vintages/official.json::pairs[2].lo", e2["pairs"][2]["lo"], None, "")
        if dec == 0 and (post35.startswith("/4") or pre35.endswith("4/")):
            if post35.startswith("/4"):
                return ("R4:e2_n_go", "depth_e2_vintages/official.json::n_pairs_go", e2["n_pairs_go"], None, "")
            return ("R4:e2_n_eval", "depth_e2_vintages/official.json::len(pairs)", len(e2["pairs"]), None, "")
        if ("2017 and 2019 vintages" in sent_l) or ("that 0.69 shows" in sent_l) or ("the 0.69 is reported" in sent_l):
            est = {
                "rho": ("depth_e2_vintages/official.json::abs_spearman_e_2017_vs_2019.rho", e2["abs_spearman_e_2017_vs_2019"]["rho"]),
                "ci_lo": ("depth_e2_vintages/official.json::abs_spearman_e_2017_vs_2019.lo", e2["abs_spearman_e_2017_vs_2019"]["lo"]),
                "ci_hi": ("depth_e2_vintages/official.json::abs_spearman_e_2017_vs_2019.hi", e2["abs_spearman_e_2017_vs_2019"]["hi"]),
                "n": ("depth_e2_vintages/official.json::abs_spearman_e_2017_vs_2019.n", e2["abs_spearman_e_2017_vs_2019"]["n"]),
            }
            skey, tval = pick_estimand(role, est)
            return ("R4:e2_2017_2019", skey, tval, None, "")

        # ---- 9. E3 summary, Europe, heterogeneity, MDEs, area n-range ----
        if re.search(r"permutation(?:\s+test\s+gives)?\s+p\s*=\s*$", pre35):
            return ("R4:e3_het_p", "depth_e3_regions/official.json::heterogeneity.p", e3["heterogeneity"]["p"], None, "")
        if "observed range is " in sent_l:
            if re.search(r"observed range is\s+$", pre35):
                return ("R4:e3_het_range", "depth_e3_regions/official.json::heterogeneity.observed_range", e3["heterogeneity"]["observed_range"], None, "")
            if re.search(r"\(\s*$", pre35) and post35.startswith(" to "):
                return ("R4:e3_het_min", "depth_e3_regions/official.json::heterogeneity.observed_min", e3["heterogeneity"]["observed_min"], None, "")
            if re.search(r"\bto\s+$", pre35) and post35.startswith(")"):
                return ("R4:e3_het_max", "depth_e3_regions/official.json::heterogeneity.observed_max", e3["heterogeneity"]["observed_max"], None, "")
        if re.search(r"n_primary\s*=\s*$", pre35):
            return ("R4:e3_n_primary", "depth_e3_regions/official.json::n_primary", e3["n_primary"], None, "")
        if "africa, asia and latin america" in sent_l:
            if role == "range_lo":
                return ("R4:e3_3area_range", "depth_e3_regions/official.json::min(Africa,Asia,LAC rho)", min(e3_non_eu_rhos), None, "")
            if role == "range_hi":
                return ("R4:e3_3area_range", "depth_e3_regions/official.json::max(Africa,Asia,LAC rho)", max(e3_non_eu_rhos), None, "")
            est = {
                "rho": ("depth_e3_regions/official.json::areas.Europe.rho", e3["areas"]["Europe"]["rho"]),
                "ci_lo": ("depth_e3_regions/official.json::areas.Europe.lo", e3["areas"]["Europe"]["lo"]),
                "ci_hi": ("depth_e3_regions/official.json::areas.Europe.hi", e3["areas"]["Europe"]["hi"]),
                "n": ("depth_e3_regions/official.json::areas.Europe.n", e3["areas"]["Europe"]["n"]),
            }
            skey, tval = pick_estimand(role, est)
            return ("R4:e3_eu", skey, tval, None, "")
        if "europe revision-controlled partial" in sent_l:
            est = {
                "rho": ("depth_e3_regions/official.json::areas.Europe.revision_partial_rho", e3["areas"]["Europe"]["revision_partial_rho"]),
                "ci_lo": ("depth_e3_regions/official.json::areas.Europe.revision_partial_lo", e3["areas"]["Europe"]["revision_partial_lo"]),
                "ci_hi": ("depth_e3_regions/official.json::areas.Europe.revision_partial_hi", e3["areas"]["Europe"]["revision_partial_hi"]),
                "n": ("depth_e3_regions/official.json::areas.Europe.revision_partial_n", e3["areas"]["Europe"]["revision_partial_n"]),
            }
            skey, tval = pick_estimand(role, est)
            return ("R4:e3_eu_rev", skey, tval, None, "")
        if "europe |e| ci includes " in pre35:
            lo_e, hi_e = e3["areas"]["Europe"]["lo"], e3["areas"]["Europe"]["hi"]
            in_ci = lo_e <= val <= hi_e
            return ("R4:e3_eu_ci_contains", "depth_e3_regions/official.json::areas.Europe.[lo,hi]", hi_e if in_ci else lo_e, "contains_ok" if in_ci else "contains_fail", f"[{lo_e:.4f}, {hi_e:.4f}]")
        if "minimum detectable effect (mde) at this n is " in sent_l and dec > 0 and "includes" not in pre35:
            return ("R4:e3_mde_eu", "depth_e3_regions/se_boot.json::planning.Europe.MDE_2_8_x_SE", e3_se["planning"]["Europe"]["MDE_2_8_x_SE"], None, "")
        if ("mde" in sent_l) and role == "range_lo":
            return ("R4:e3_mde_range", "depth_e3_regions/se_boot.json::min(planning[*].MDE_2_8_x_SE)", min(e3_mdes), None, "")
        if ("mde" in sent_l) and role == "range_hi":
            return ("R4:e3_mde_range", "depth_e3_regions/se_boot.json::max(planning[*].MDE_2_8_x_SE)", max(e3_mdes), None, "")
        if role == "n_lo" and "large areas" in sent_l:
            return ("R4:e3_n_range", "depth_e3_regions/official.json::min(large_areas.n)", min(e3_large_ns), None, "")
        if role == "n_hi" and "large areas" in sent_l:
            return ("R4:e3_n_range", "depth_e3_regions/official.json::max(large_areas.n)", max(e3_large_ns), None, "")
        if "in europe," in sent_l and role == "n":
            return ("R4:e3_eu_n", "depth_e3_regions/official.json::areas.Europe.n", e3["areas"]["Europe"]["n"], None, "")

        # ---- 10. Gate zero ----
        if "f1 is not independently held out from screen s2" in sent_l:
            if "gate zero" in sec_l or "introduction" in sec_l:
                return ("R4:g0_f1_s2", "depth_gate0/official.json::spearman_e_F1_e_S2", g0["spearman_e_F1_e_S2"], None, "")
            return ("R4:parent_f1_s2", "parent/outputs/heldout.json::/descriptive_corr_eF1_eS2/rho", par["outputs/heldout.json::/descriptive_corr_eF1_eS2/rho"], None, "")
        if "shared-revision co-headline" in sent_l or ("revision-controlled partials stay positive" in sent_l and "gate zero" in pre65):
            est = {
                "rho": ("depth_gate0/official.json::partial_revision_rho", g0["partial_revision_rho"]),
                "ci_lo": ("depth_gate0/official.json::partial_revision_lo", g0["partial_revision_lo"]),
                "ci_hi": ("depth_gate0/official.json::partial_revision_hi", g0["partial_revision_hi"]),
                "n": ("depth_gate0/official.json::partial_revision_n", g0["partial_revision_n"]),
            }
            skey, tval = pick_estimand(role, est)
            return ("R4:g0_rev", skey, tval, None, "")
        if "the raw spearman is" in sent_l and "gate zero" in sec_l:
            est = {
                "rho": ("depth_gate0/official.json::raw_rho", g0["raw_rho"]),
                "ci_lo": ("depth_gate0/official.json::raw_lo", g0["raw_lo"]),
                "ci_hi": ("depth_gate0/official.json::raw_hi", g0["raw_hi"]),
                "n": ("depth_gate0/official.json::raw_n", g0["raw_n"]),
            }
            skey, tval = pick_estimand(role, est)
            return ("R4:g0_raw", skey, tval, None, "")
        if ("registered quality and tfr-level controls" in sent_l) or ("gate zero" in sec_l and ("official partial spearman" in sent_l or "critic independently reproduced" in sent_l)):
            est = {
                "rho": ("depth_gate0/official.json::partial_quality_tfr_rho", g0["partial_quality_tfr_rho"]),
                "ci_lo": ("depth_gate0/official.json::partial_quality_tfr_lo", g0["partial_quality_tfr_lo"]),
                "ci_hi": ("depth_gate0/official.json::partial_quality_tfr_hi", g0["partial_quality_tfr_hi"]),
                "n": ("depth_gate0/official.json::partial_quality_tfr_n", g0["partial_quality_tfr_n"]),
            }
            skey, tval = pick_estimand(role, est)
            return ("R4:g0_primary", skey, tval, None, "")

        # ---- 11. Parent signed-error results ----
        if "these three rounded figures are the " in sent_l:
            if re.search(r"are the\s+$", pre35):
                return ("R4:parent_recap", "parent/outputs/heldout.json::/primary/rho_signed", par["outputs/heldout.json::/primary/rho_signed"], None, "")
            if re.search(r",\s+and\s+$", pre35):
                return ("R4:parent_recap", "parent/outputs/heldout.json::/own_vintage_rescore_descriptive/rho_signed", par["outputs/heldout.json::/own_vintage_rescore_descriptive/rho_signed"], None, "")
            return ("R4:parent_recap", "parent/outputs/posthoc.json::/partial_spearman_eF1_eF2_given_revision", par["outputs/posthoc.json::/partial_spearman_eF1_eF2_given_revision"], None, "")
        if "own-vintage re-score" in sent_l or "weakly alike (" in pre35:
            est = {
                "rho": ("parent/outputs/heldout.json::/own_vintage_rescore_descriptive/rho_signed", par["outputs/heldout.json::/own_vintage_rescore_descriptive/rho_signed"]),
                "ci_lo": ("parent/outputs/heldout.json::/own_vintage_rescore_descriptive/ci95[0]", par["outputs/heldout.json::/own_vintage_rescore_descriptive/ci95[0]"]),
                "ci_hi": ("parent/outputs/heldout.json::/own_vintage_rescore_descriptive/ci95[1]", par["outputs/heldout.json::/own_vintage_rescore_descriptive/ci95[1]"]),
                "n": ("parent/outputs/heldout.json::/own_vintage_rescore_descriptive/n", par["outputs/heldout.json::/own_vintage_rescore_descriptive/n"]),
            }
            skey, tval = pick_estimand(role, est)
            return ("R4:parent_ownv", skey, tval, None, "")
        if ("post-hoc partial spearman given the" in sent_l) or ("shared later revision (" in pre35):
            est = {
                "rho": ("parent/outputs/posthoc.json::/partial_spearman_eF1_eF2_given_revision", par["outputs/posthoc.json::/partial_spearman_eF1_eF2_given_revision"]),
                "ci_lo": ("parent/outputs/posthoc.json::/partial_ci95[0]", par["outputs/posthoc.json::/partial_ci95[0]"]),
                "ci_hi": ("parent/outputs/posthoc.json::/partial_ci95[1]", par["outputs/posthoc.json::/partial_ci95[1]"]),
                "n": ("parent/outputs/posthoc.json::/n", par["outputs/posthoc.json::/n"]),
            }
            skey, tval = pick_estimand(role, est)
            return ("R4:parent_posthoc", skey, tval, None, "")
        if ("primary signed spearman of e_f1 and e_f2" in sent_l) or ("ranked alike (spearman" in sent_l) or ("do not substitute this " in pre35):
            est = {
                "rho": ("parent/outputs/heldout.json::/primary/rho_signed", par["outputs/heldout.json::/primary/rho_signed"]),
                "ci_lo": ("parent/outputs/heldout.json::/primary/ci95[0]", par["outputs/heldout.json::/primary/ci95[0]"]),
                "ci_hi": ("parent/outputs/heldout.json::/primary/ci95[1]", par["outputs/heldout.json::/primary/ci95[1]"]),
                "n": ("parent/outputs/heldout.json::/primary/n", par["outputs/heldout.json::/primary/n"]),
            }
            skey, tval = pick_estimand(role, est)
            return ("R4:parent_primary", skey, tval, None, "")

        # ---- 12. General sample sizes (n = 200, n = 196, universe of 200) ----
        if role == "n":
            if "primary sample" in pre35 or ("gate-zero" in pre65 and "all other analyses" not in pre35):
                return ("R5:n_gate0", "depth_gate0/official.json::n_countries_primary", g0["n_countries_primary"], None, "")
            if "universe of" in pre35:
                return ("R5:n_universe", "depth_gate0/official.json::n_universe_both_errors", g0["n_universe_both_errors"], None, "")
            if "e4" in sec_l:
                return ("R5:n_e4", "depth_e4_trust_table/trust_table_meta.json::n", e4["n"], None, "")
            if "e2" in sec_l:
                return ("R5:n_e2", "depth_e2_vintages/official.json::pairs[0].n", e2["pairs"][0]["n"], None, "")
            return ("R5:n_primary", "depth_e1/official.json::n_countries_primary", e1["n_countries_primary"], None, "")

        return None

    for m in matches:
        tok = m.group(1)
        val, dec = parse_number(tok)
        reason = classify_structural(tok, m.start(), m.end(), text, section)
        if reason:
            rows.append(TokenRow(line_no, section, tok, val, dec, "UNMAPPABLE", f"R1:{reason}", "", None, None, None, reason, text[max(0, m.start()-40):m.end()+40]))
            continue
        res = resolve_prose_token(m)
        if res is None:
            rows.append(TokenRow(line_no, section, tok, val, dec, "UNSOURCED", "R9:unmatched", "", None, None, None, "no context rule matched", text[max(0, m.start()-40):m.end()+40]))
            continue
        rule, skey, tval, bmode, extra_note = res
        if bmode == "contains_ok":
            rows.append(TokenRow(line_no, section, tok, val, dec, "MATCH", rule, skey, tval, 0.0, 0.0, f"CI contains {tok}: {extra_note}", text[max(0, m.start()-40):m.end()+40]))
        elif bmode == "contains_fail":
            rows.append(TokenRow(line_no, section, tok, val, dec, "MISMATCH", rule, skey, tval, abs(val - (tval or 0.0)), 0.0, f"CI does NOT contain {tok}: {extra_note}", text[max(0, m.start()-40):m.end()+40]))
        else:
            assert tval is not None
            st, diff, tol, note = eval_tolerance(val, dec, float(tval), bound_mode=bmode)
            if extra_note:
                note = f"{note}; {extra_note}" if note else extra_note
            rows.append(TokenRow(line_no, section, tok, val, dec, st, rule, skey, float(tval), diff, tol, note, text[max(0, m.start()-40):m.end()+40]))

    return rows


def check_section5_hashes(paper_path: pathlib.Path, out_dir: pathlib.Path, bundle_lab_root: pathlib.Path) -> list[dict[str, Any]]:
    txt = paper_path.read_text(encoding="utf-8")
    hashes = re.findall(r"\b[0-9a-f]{64}\b", txt)
    proj = bundle_lab_root / "products/wpp-tfr-error-table"
    known_targets = {
        "parent_PREREG.sha256": (proj / "PREREG.sha256").read_text().strip().split()[0] if (proj / "PREREG.sha256").exists() else None,
        "depth_gate0/outputs/official.json (frozen sha256)": hashlib.sha256((proj / "depth_gate0/outputs/official.json").read_bytes()).hexdigest(),
        "depth_gate0/official.json::manifest_hash (regen)": json.loads((out_dir / "depth_gate0/official.json").read_text())["manifest_hash"],
        "depth_e1/outputs/official.json (frozen sha256)": hashlib.sha256((proj / "depth_e1/outputs/official.json").read_bytes()).hexdigest(),
        "depth_e1/official.json::manifest_hash (regen)": json.loads((out_dir / "depth_e1/official.json").read_text())["manifest_hash"],
        "depth_e2_vintages/outputs/official.json (frozen sha256)": hashlib.sha256((proj / "depth_e2_vintages/outputs/official.json").read_bytes()).hexdigest(),
        "depth_e2_vintages/official.json::manifest_hash (regen)": json.loads((out_dir / "depth_e2_vintages/official.json").read_text())["manifest_hash"],
        "depth_e3_regions/outputs/official.json (frozen sha256)": hashlib.sha256((proj / "depth_e3_regions/outputs/official.json").read_bytes()).hexdigest(),
        "depth_e3_regions/official.json::manifest_hash (regen)": json.loads((out_dir / "depth_e3_regions/official.json").read_text())["manifest_hash"],
    }
    inv = {v: k for k, v in known_targets.items() if v}
    return [{"hash": h, "status": "MATCH" if h in inv else "MISMATCH", "matched_source": inv.get(h, "")} for h in hashes]


def run_check(
    paper_path: pathlib.Path,
    out_dir: pathlib.Path,
    e1_posthoc_json: pathlib.Path | None,
    mode: str,
    bundle_lab_root: pathlib.Path | None = None,
) -> tuple[list[TokenRow], list[dict[str, Any]]]:
    src = load_sources(out_dir, e1_posthoc_json, mode)
    units = parse_paper(paper_path)
    all_rows: list[TokenRow] = []
    for line_no, sec, text in units:
        all_rows.extend(map_and_check_unit(line_no, sec, text, src))
    hash_rows = check_section5_hashes(paper_path, out_dir, bundle_lab_root) if bundle_lab_root else []
    return all_rows, hash_rows


def write_outputs(
    rows: list[TokenRow],
    hash_rows: list[dict[str, Any]],
    csv_path: pathlib.Path,
    md_path: pathlib.Path,
    paper_label: str,
    mode: str,
) -> dict[str, Any]:
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(asdict(rows[0]).keys()) if rows else [])
        w.writeheader()
        for r in rows:
            w.writerow(asdict(r))

    cnt = Counter(r.status for r in rows)
    unmap_cnt = Counter(r.note for r in rows if r.status == "UNMAPPABLE")
    checkable = cnt["MATCH"] + cnt["MISMATCH"] + cnt["UNSOURCED"]
    mismatches = [r for r in rows if r.status == "MISMATCH"]
    unsourced = [r for r in rows if r.status == "UNSOURCED"]
    h_match = sum(1 for h in hash_rows if h["status"] == "MATCH")

    lines = [
        f"# Independent Number Check: `{paper_label}` (e1_posthoc_mode={mode})",
        "",
        f"- **Total numeric tokens parsed:** {len(rows)}",
        f"- **Checkable tokens:** {checkable} (`MATCH` = {cnt['MATCH']}, `MISMATCH` = {cnt['MISMATCH']}, `UNSOURCED` = {cnt['UNSOURCED']})",
        f"- **UNMAPPABLE tokens (excluded by design):** {cnt['UNMAPPABLE']}",
        f"- **Section 5 SHA-256 hashes verified against disk/regenerated JSONs:** {h_match}/{len(hash_rows)}",
        "",
        "## UNMAPPABLE breakdown",
        "",
        "| Reason | Count |",
        "|---|---:|",
    ]
    for reason, c in unmap_cnt.most_common():
        lines.append(f"| {reason} | {c} |")

    if mismatches:
        lines += [
            "",
            "## MISMATCH rows",
            "",
            "| Line | Section | Token | True value | Diff | Tol | Source | Note |",
            "|---:|---|---|---:|---:|---:|---|---|",
        ]
        for r in mismatches:
            lines.append(
                f"| {r.line} | {r.section} | `{r.token}` | {r.true_value:.6f} | {r.diff:.6f} | {r.tol:.6f} | `{r.source_key}` | {r.note} |"
            )

    if unsourced:
        lines += [
            "",
            "## UNSOURCED rows",
            "",
            "| Line | Section | Token | Context |",
            "|---:|---|---|---|",
        ]
        for r in unsourced:
            ctx = r.context.replace("|", "\\|")
            lines.append(f"| {r.line} | {r.section} | `{r.token}` | {ctx} |")

    if hash_rows:
        lines += [
            "",
            "## Section 5 SHA-256 verification",
            "",
            "| Hash (prefix) | Status | Matched source |",
            "|---|---|---|",
        ]
        for h in hash_rows:
            lines.append(f"| `{h['hash'][:16]}…` | {h['status']} | `{h['matched_source']}` |")

    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {
        "total": len(rows),
        "checkable": checkable,
        "counts": dict(cnt),
        "unmappable_breakdown": dict(unmap_cnt),
        "hash_verified": f"{h_match}/{len(hash_rows)}",
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--paper", required=True, type=pathlib.Path)
    ap.add_argument("--out-dir", required=True, type=pathlib.Path)
    ap.add_argument("--bundle-lab", type=pathlib.Path, default=None)
    ap.add_argument("--e1-posthoc-json", type=pathlib.Path, default=None)
    ap.add_argument("--e1-posthoc-mode", choices=["wpp2019", "parent_recompute"], default="wpp2019")
    ap.add_argument("--csv-out", required=True, type=pathlib.Path)
    ap.add_argument("--md-out", required=True, type=pathlib.Path)
    args = ap.parse_args()

    rows, hrows = run_check(args.paper, args.out_dir, args.e1_posthoc_json, args.e1_posthoc_mode, args.bundle_lab)
    summary = write_outputs(rows, hrows, args.csv_out, args.md_out, args.paper.name, args.e1_posthoc_mode)
    print(json.dumps({"paper": args.paper.name, "mode": args.e1_posthoc_mode, **summary}, indent=2))


if __name__ == "__main__":
    main()
