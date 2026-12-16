"""Main-text Table 1: every planner against every request set.

Reads results/planner_benchmark/transfer_analysis.json (written by
scripts/heldout_transfer_analysis.py from the frozen rows and from the
blinding status derived by scripts/heldout_timeline.py) and writes
results/table1_heldout.md. Every cell is "exact of plan items; refusals
correct" as k/n; nothing is typed by hand. Supplementary tables are referred
to by key ({{T:...}}) and numbered by scripts/build_manuscript.py.

Usage:  python3 scripts/make_table_heldout.py
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "results"
LABEL = {"base": "Baseline rule planner", "it1": "Rule planner, iteration 1", "it2": "Rule planner, iteration 2",
         "it3": "Rule planner, iteration 3", "it4": "Rule planner, iteration 4 (rule mode)", "llmv0": "Language-model planner, prompt v0",
         "llmv1": "Language-model planner, prompt v1 (repaired from set F)"}
MARK = {"in-distribution": "†", "repair source": "‡", "blind, freeze recorded with the items": "¶"}
PARTLY = "§"
OTHER = "‖"   # the run's session used the other model version of the study


def main() -> None:
    t = json.loads((RES / "planner_benchmark" / "transfer_analysis.json").read_text())
    tl = json.loads((RES / "planner_benchmark" / "blinding_timeline.json").read_text())
    cells, status = t["cells"]["first"], t["status"]
    partly = {(c["set"], c["version"]) for c in tl["cells"] if c["partly_exposed"]}
    rm = json.loads((RES / "planner_benchmark" / "llm_planner" / "RUN_MODELS.json").read_text())["runs"] if (RES / "planner_benchmark" / "llm_planner" / "RUN_MODELS.json").exists() else {}
    models = {k.removeprefix("llm"): v["model"] for k, v in rm.items() if not k.endswith(("rep2", "rep3"))}
    sets = sorted({k.split("|")[0] for k in cells})
    planners = [p for p in LABEL if any(f"{s}|{p}" in cells for s in sets)]
    pp = t["per_paper"]["first"]
    sources = {s: len(pp[f"{s}|base"]) for s in sets}
    sources["A"] = f"{sources['A']} (6 papers + 1 review)" if "A" in sources else sources.get("A")
    head = ["| Planner | " + " | ".join(f"Set {s}" for s in sets) + " |", "|---|" + "---|" * len(sets)]
    comp = ["| Requests to plan / to refuse | " + " | ".join(f"{cells[f'{s}|base']['n_plan']} / {cells[f'{s}|base']['n_refusal']}" for s in sets) + " |",
            "| Sources | " + " | ".join(str(sources[s]) for s in sets) + " |"]
    body = []
    for p in planners:
        row = []
        for s in sets:
            c = cells.get(f"{s}|{p}")
            mark = MARK.get(status.get(f"{s}|{p}"), "") + (PARTLY if (s, p) in partly else "")
            if p == "llmv1" and models.get(f"{s}|llmv0") and models.get(f"{s}|llmv1") and models[f"{s}|llmv0"] != models[f"{s}|llmv1"]:
                mark += OTHER   # the v0 and v1 cells of this set were run on different model versions
            row.append("–" if not c else f"{c['exact']}/{c['n_plan']}; {c['refusals']}/{c['n_refusal']}" + mark)
        body.append(f"| {LABEL[p]} | " + " | ".join(row) + " |")
    md = head + comp + body
    md += ["", "Each cell gives requests planned exactly and requests correctly refused. Unmarked cells are blind: the planner (its source, or its prompt "
           "file) is evidenced in a commit earlier than the one that holds the set's items. †, not blind: the planner is first evidenced after the set's "
           "items were committed (the set, or a set whose repairs the version inherits, had been used to repair it; or, for the language-model planner, "
           "the prompt was committed after the set existed). ‡, the set the version was repaired from. ¶, qualified: the planner's hash is recorded in the "
           "same commit as the set's items, before its run. §, qualified and a delivery summary of the set was seen while the version was being written. "
           "‖, the prompt v0 and v1 runs of this set used different model versions (GLM-5.4 on 2026-12-14, GLM-5.3 on 2026-12-16, after the account's use "
           "cap stopped the earlier one), so that cell pair is not a same-model comparison; the model of every run is recorded with it in the evidence. "
           "Only unmarked cells enter the strictly blind readings. Wilson intervals, macro precision and recall and the decomposition of each plan item are in "
           "Supplementary Table {{T:cells}}; the same cells under the second labels are in Supplementary Table {{T:cells_labels}}; the status of every cell "
           "with its times is derived in Supplementary Table {{T:timeline}}."]
    (RES / "table1_heldout.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
