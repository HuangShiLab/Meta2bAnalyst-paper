"""Main-text Table 1: planner versions against held-out sets.

Reads results/planner_benchmark/heldout_comparison.json (written by
scripts/heldout_report.py from the frozen aggregates) and writes
results/table1_heldout.md. Every cell is "exact / refusals" as k/n; nothing is
typed by hand.

Usage:  python3 scripts/make_table_heldout.py
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "results"
LABEL = {"base": "Baseline", "it1": "Iter. 1", "it2": "Iter. 2", "it3": "Iter. 3", "it4": "Iter. 4"}
SHORT = {"base": "Base", "it1": "It1", "it2": "It2", "it3": "It3", "it4": "It4"}


def main() -> None:
    d = json.loads((RES / "planner_benchmark" / "heldout_comparison.json").read_text())
    rows = d["rows"]
    versions = [k for k in ("base", "it1", "it2", "it3", "it4") if any(k in r["cells"] for r in rows[1:])]
    md = ["| Set | Papers | Items to plan / to refuse | Baseline | Iteration 1 | Iteration 2 | Iteration 3 | Iteration 4 |",
          "|---|---|---|---|---|---|---|---|"]
    for r in rows[1:]:
        n_mod, n_ref = r["items"].split(" module / ")
        n_ref = n_ref.replace(" refusal", "")
        cells = []
        for k in versions:
            c = r["cells"].get(k)
            cells.append("–" if not c else f"{c['exact']}; {c['refusals']}" + ("" if c["relation"] == "blind" else "†"))
        md.append(f"| {r['set'].replace('Held-out ', '')} | {r.get('sources') or '6+1'} | {n_mod} / {n_ref} | " + " | ".join(cells) + " |")
    md += ["", "Pooled over the sets that were blind for the version, and over the sets it had been repaired on:", ""]
    md += ["| | Blind sets | Blind: exact | Blind: refusals | Repaired on | In-distribution: exact | In-distribution: refusals |",
           "|---|---|---|---|---|---|---|"]
    for k in versions:
        p = d["pooled"].get(k, {})
        b, i = p.get("blind"), p.get("in-distribution")
        sets = lambda x: ", ".join(x["sets"]) if x else "–"
        md.append(f"| {LABEL[k]} | {sets(b)} | {b['exact'] if b else '–'} | {b['refusals'] if b else '–'} | "
                  f"{sets(i)} | {i['exact'] if i else '–'} | {i['refusals'] if i else '–'} |")
    agree = d["rule_production_agreement"]
    md += ["", "Each cell gives requests planned exactly / requests correctly refused. †, in-distribution: the set had been "
           "used to repair the planner before the version was frozen (set A for every version after iteration 1, which "
           "inherit its repairs). Unmarked cells are blind: the version was frozen and hashed before the set's first run. "
           f"Rule mode and production mode with the LLM endpoint disabled agreed on {agree['agree']} of {agree['total']} "
           "set × version × request results; 95% intervals are in Supplementary Table S3."]
    (RES / "table1_heldout.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
