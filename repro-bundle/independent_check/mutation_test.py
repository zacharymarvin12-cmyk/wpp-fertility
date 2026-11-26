#!/usr/bin/env python3
"""Mutation test for indep_number_check.py.

Perturbs every MATCHed decimal token with >= 2 decimal places by +/-2 or +/-3
in its last printed digit (deterministically seeded, one mutation per run,
written to a temp copy — never touches PAPER.md or PAPER.tex). Verifies that
indep_number_check.py catches the perturbation as MISMATCH (or UNSOURCED).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import random
import tempfile

from indep_number_check import run_check


def mutate_decimal_token(tok: str, rng: random.Random) -> str:
    sign = ""
    body = tok
    if body.startswith(("−", "-")):
        sign = body[0]
        body = body[1:]
    whole, frac = body.split(".", 1)
    d = len(frac)
    step = rng.choice([-3, -2, 2, 3]) * (10.0 ** (-d))
    orig = float(body)
    # Keep same sign magnitude unless crossing 0
    cand = orig + step
    if cand < 0:
        cand = orig + abs(step)
    formatted = f"{cand:.{d}f}"
    if formatted == body:
        cand = orig + 4 * (10.0 ** (-d))
        formatted = f"{cand:.{d}f}"
    return sign + formatted


def run_mutation_suite(
    paper_path: pathlib.Path,
    out_dir: pathlib.Path,
    e1_posthoc_json: pathlib.Path,
    md_out: pathlib.Path,
    seed: int = 20261123,
) -> dict:
    orig_text = paper_path.read_text(encoding="utf-8")
    orig_lines = orig_text.splitlines()
    base_rows, _ = run_check(paper_path, out_dir, e1_posthoc_json, "wpp2019", None)
    base_mismatches = sum(1 for r in base_rows if r.status == "MISMATCH")
    base_unsourced = sum(1 for r in base_rows if r.status == "UNSOURCED")

    # Select all MATCHed decimal tokens with >= 2 decimal places
    targets = [r for r in base_rows if r.status == "MATCH" and (r.decimals or 0) >= 2]
    rng = random.Random(seed)

    # Track occurrence index of (line, token) in case a token repeats on the same line
    seen_occ: dict[tuple[int, str], int] = {}
    tested = 0
    caught = 0
    missed: list[dict] = []

    with tempfile.TemporaryDirectory(prefix="mut_wpp_") as tmp:
        tmp_path = pathlib.Path(tmp) / paper_path.name
        for r in targets:
            occ_key = (r.line, r.token)
            occ = seen_occ.get(occ_key, 0)
            seen_occ[occ_key] = occ + 1

            new_tok = mutate_decimal_token(r.token, rng)
            # For .tex, a paragraph may span several lines starting at r.line
            # Search from r.line - 1 forward up to 15 lines for the occ-th occurrence
            mut_lines = list(orig_lines)
            replaced = False
            found_count = 0
            start_idx = max(0, r.line - 1)
            end_idx = min(len(mut_lines), start_idx + (1 if paper_path.suffix == ".md" else 18))
            for li in range(start_idx, end_idx):
                line_s = mut_lines[li]
                pos = 0
                while True:
                    idx = line_s.find(r.token, pos)
                    if idx == -1:
                        break
                    if found_count == occ:
                        mut_lines[li] = line_s[:idx] + new_tok + line_s[idx + len(r.token):]
                        replaced = True
                        break
                    found_count += 1
                    pos = idx + len(r.token)
                if replaced:
                    break
            if not replaced:
                missed.append({"line": r.line, "token": r.token, "mutated": new_tok, "reason": "token_not_located"})
                continue

            tested += 1
            tmp_path.write_text("\n".join(mut_lines) + "\n", encoding="utf-8")
            m_rows, _ = run_check(tmp_path, out_dir, e1_posthoc_json, "wpp2019", None)
            m_mis = sum(1 for x in m_rows if x.status == "MISMATCH")
            m_uns = sum(1 for x in m_rows if x.status == "UNSOURCED")
            if (m_mis > base_mismatches) or (m_uns > base_unsourced):
                caught += 1
            else:
                missed.append({
                    "line": r.line,
                    "section": r.section,
                    "token": r.token,
                    "mutated": new_tok,
                    "rule": r.rule,
                    "source_key": r.source_key,
                    "reason": "not_flagged",
                })

    rate = (caught / tested * 100.0) if tested else 0.0
    md_lines = [
        f"# Mutation Test: `{paper_path.name}`",
        "",
        f"- **Seed:** `{seed}`",
        f"- **Target tokens:** all `MATCH`ed decimal tokens with `decimals >= 2` (`n = {len(targets)}`)",
        f"- **Mutated & tested:** {tested}",
        f"- **Caught (`MISMATCH` or `UNSOURCED` count increased):** **{caught}/{tested} ({rate:.2f}%)**",
        f"- **Missed:** {len(missed)}",
        f"- **Baseline counts:** `MISMATCH = {base_mismatches}`, `UNSOURCED = {base_unsourced}`",
        "",
    ]
    if missed:
        md_lines += [
            "## Missed mutations",
            "",
            "| Line | Token | Mutated | Rule | Source | Reason |",
            "|---:|---|---|---|---|---|",
        ]
        for m in missed:
            md_lines.append(
                f"| {m.get('line')} | `{m.get('token')}` | `{m.get('mutated')}` | `{m.get('rule','')}` | `{m.get('source_key','')}` | {m.get('reason')} |"
            )
    else:
        md_lines.append("Every single perturbation across the entire paper was caught (0 missed).")

    md_out.write_text("\n".join(md_lines) + "\n", encoding="utf-8")
    return {"paper": paper_path.name, "tested": tested, "caught": caught, "missed": len(missed), "rate_pct": round(rate, 2)}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--paper", required=True, type=pathlib.Path)
    ap.add_argument("--out-dir", required=True, type=pathlib.Path)
    ap.add_argument("--e1-posthoc-json", required=True, type=pathlib.Path)
    ap.add_argument("--md-out", required=True, type=pathlib.Path)
    ap.add_argument("--seed", type=int, default=20261123)
    args = ap.parse_args()
    res = run_mutation_suite(args.paper, args.out_dir, args.e1_posthoc_json, args.md_out, args.seed)
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
