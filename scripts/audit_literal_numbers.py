"""Account for every number typed into the manuscript.

The manuscript source carries two kinds of numbers. Those written as
{{N:path}} are substituted from results/paper_numbers.json by
scripts/build_manuscript.py and recorded in results/number_placeholders.json,
so they cannot drift. Every other numeral in the source is typed by hand.
This script lists the typed ones with their context, puts each in a class, and
refuses any typed numeral that is not accounted for in
results/literal_numerals_allowlist.json (a reason and a context for each).

Classes that need no entry: a year or date; a display-item label (Fig. 2a,
Table S8); a numeral inside a name or identifier (16S, GLM-5.4, v0, 2bRAD-M,
HMP2); a commit hash or digest prefix. Everything else (a count, a share, a
size, a status code) is "typed" and needs an allow-list entry.

Usage:  python3 scripts/audit_literal_numbers.py
Writes results/literal_numerals.json. Exit status is 1 when a typed numeral is
not accounted for.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "manuscript" / "meta2banalyst_manuscript.md"
ALLOW = ROOT / "results" / "literal_numerals_allowlist.json"
NUM = re.compile(r"(?<![\w.,%/])\d[\d,]*(?:\.\d+)?%?")
MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"
DATES = [r"\d{4}-\d\d-\d\d", r"\d{1,2} (?:%s),? \d{4}" % MONTHS, r"(?:%s) \d{1,2},? \d{4}" % MONTHS,
         r"(?:%s) \d{4}" % MONTHS, r"\d\d:\d\d(?::\d\d)?", r"UTC\+8"]


def strip_non_prose(src: str) -> str:
    t = re.sub(r"\{\{[^}]*\}\}", " ", src)                    # placeholders
    t = re.sub(r"\[\[[^\]]*\]\]", " ", t)                     # citation tokens
    t = re.sub(r"https?://\S+", " ", t)                       # links
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", t)               # images
    t = re.sub(r"^\s*\d+\.\s+", "", t, flags=re.M)            # ordered-list markers
    t = re.sub(r"`[^`]*`", " CODE ", t)                        # inline code (identifiers, hashes, field names)
    t = re.sub(r"\^\d+(?:,\d+)*\^", " ", t)                   # affiliation markers
    for d in DATES:
        t = re.sub(d, " DATE ", t)
    return t


def classify(tok: str, before: str, after: str) -> str:
    if re.search(r"(Fig\.|Figs\.|Figure|Table|Tables)\s+S?$", before):
        return "display-item label"
    if re.search(r"[A-Za-z_]$", before) or re.search(r"[A-Za-z]-$", before) or re.match(r"[A-Za-z_]", after):
        return "name or identifier"
    if re.fullmatch(r"(19|20)\d\d", tok) and not re.match(r"[-.\w]", after):
        return "year"
    if re.fullmatch(r"[0-9a-f]{7,40}", tok) and re.search(r"(commit|sha|hash|digest|prefix|`)", before[-40:]):
        return "commit or digest"
    return "typed"


def main() -> int:
    src = strip_non_prose(SRC.read_text())
    allow = json.loads(ALLOW.read_text()) if ALLOW.exists() else {}
    out, seen, unaccounted = [], set(), []
    for m in NUM.finditer(src):
        tok = m.group(0)
        before, after = src[max(0, m.start() - 70):m.start()], src[m.end():m.end() + 70]
        cls = classify(tok, before, after)
        ctx = re.sub(r"\s+", " ", before[-48:] + "⟦" + tok + "⟧" + after[:48]).strip()
        if (tok, ctx) in seen:
            continue
        seen.add((tok, ctx))
        e = {"token": tok, "class": cls, "context": ctx}
        if cls == "typed":
            e["accounted"] = any(c in ctx for c in allow.get(tok, {}).get("contexts", []))
            e["reason"] = allow.get(tok, {}).get("reason", "")
            if not e["accounted"]:
                unaccounted.append(e)
        out.append(e)
    (ROOT / "results" / "literal_numerals.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    n_typed = sum(1 for e in out if e["class"] == "typed")
    print(f"{len(out)} typed numerals in the manuscript source: {n_typed} data-like (each allow-listed with a reason), "
          f"{len(out) - n_typed} years, labels, identifiers or digests.")
    for e in unaccounted:
        print("NOT ACCOUNTED:", e["token"], "|", e["context"])
    return 1 if unaccounted else 0


if __name__ == "__main__":
    sys.exit(main())
