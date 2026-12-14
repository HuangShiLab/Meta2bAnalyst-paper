"""Main-text Table 1: every planner against every request set.

Reads results/planner_benchmark/transfer_analysis.json (written by
scripts/heldout_transfer_analysis.py from the frozen rows) and writes
results/table1_heldout.md. Every cell is "exact of plan items; refusals
correct" as k/n; nothing is typed by hand.

Usage:  python3 scripts/make_table_heldout.py
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "results"
LABEL = {"base": "Baseline rule planner", "it1": "Rule planner, iteration 1", "it2": "Rule planner, iteration 2",
         "it3": "Rule planner, iteration 3", "it4": "Rule planner, iteration 4 (shipped)", "llmv0": "Language-model planner"}
MARK = {"in-distribution": "†", "repair source": "‡", "blind, partly exposed": "§", "blind, freeze recorded with the run": "¶"}


def main() -> None:
    t = json.loads((RES / "planner_benchmark" / "transfer_analysis.json").read_text())
    cells, status = t["cells"]["first"], t["status"]
    sets = sorted({k.split("|")[0] for k in cells})
    planners = [p for p in LABEL if any(f"{s}|{p}" in cells for s in sets)]
    pp = t["per_paper"]["first"]
    papers = {s: len(pp[f"{s}|base"]) for s in sets}
    head = ["| Planner | " + " | ".join(f"Set {s}" for s in sets) + " |", "|---|" + "---|" * len(sets)]
    comp = ["| Requests to plan / to refuse | " + " | ".join(f"{cells[f'{s}|base']['n_plan']} / {cells[f'{s}|base']['n_refusal']}" for s in sets) + " |",
            "| Source papers | " + " | ".join(str(papers[s]) for s in sets) + " |"]
    body = []
    for p in planners:
        row = []
        for s in sets:
            c = cells.get(f"{s}|{p}")
            row.append("–" if not c else f"{c['exact']}/{c['n_plan']}; {c['refusals']}/{c['n_refusal']}" + MARK.get(status[f"{s}|{p}"], ""))
        body.append(f"| {LABEL[p]} | " + " | ".join(row) + " |")
    md = head + comp + body
    md += ["", "Each cell gives requests planned exactly and requests correctly refused. †, in-distribution: the set, or a set whose "
           "repairs the version inherits, had been used to repair the planner. ‡, the set the version was derived from. §, derived without the "
           "set, but the planner's author saw the set's delivery summary while the version was being written. ¶, derived without the set, "
           "but its hash is first recorded together with its run on the set, after the set had been measured on the baseline. Unmarked cells "
           "are blind: the version's hash is recorded no later than the set's commitment and before its run on the set. The language-model "
           "planner is blind on every set. Wilson intervals, macro "
           "precision and recall and the decomposition of each plan item are in Supplementary Table S5; the same cells under the second "
           "labels are in Supplementary Table S6."]
    (RES / "table1_heldout.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
