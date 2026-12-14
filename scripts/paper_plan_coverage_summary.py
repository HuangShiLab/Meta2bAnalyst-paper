"""Plan coverage of the four frozen paper plans: the four audit lists summed.

Reads results/paper_plan_provenance/coverage/<paper>.jsonl (one isolated
session per paper; rule in COVERAGE_AUDIT_RULE.md, fixed before the audits) and
writes results/paper_plan_provenance/coverage_summary.json and a table.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PP = ROOT / "results" / "paper_plan_provenance"
PAPERS = ["huang2021_mbio", "lloydprice2019_ibd", "zhou2019_prediabetes", "shibl2025_oral_obesity"]
SCAFFOLD = {"data_validator", "report_generator"}


def main() -> None:
    rows, md = [], ["# Plan coverage: the Methods of each paper against its frozen plan", "",
                    "One isolated audit session per paper (rule fixed before the audits).", "",
                    "| paper | plan steps (analysis) | analyses in the Methods | planned with the paper's parameters | planned with a difference or in part | not planned | plan steps without an analysis | coverage |",
                    "|---|---|---|---|---|---|---|---|"]
    tot = {"analyses": 0, "same": 0, "diff": 0, "not": 0, "unmatched": 0, "steps": 0}
    for p in PAPERS:
        f = PP / "coverage" / f"{p}.jsonl"
        if not f.exists():
            continue
        plan = json.loads((PP / "paper_text" / f"{p}.plan.json").read_text())
        n_steps = sum(1 for s in plan["steps"] if s["module"] not in SCAFFOLD)
        items, unmatched = [], []
        for line in f.read_text().splitlines():
            line = line.strip()
            if not line:
                continue
            o = json.loads(line)
            if "unmatched_steps" in o:
                unmatched = o["unmatched_steps"]
            else:
                items.append(o)
        same = [x for x in items if x["verdict"] == "planned, same"]
        diff = [x for x in items if x["verdict"] in ("planned, different", "planned, partial")]
        notp = [x for x in items if x["verdict"] == "not planned"]
        other = len(items) - len(same) - len(diff) - len(notp)
        row = {"paper": p, "plan_steps_analysis": n_steps, "analyses_in_methods": len(items), "planned_same": len(same),
               "planned_different_or_partial": len(diff), "not_planned": len(notp), "other_verdict": other,
               "unmatched_steps": unmatched, "items": items}
        rows.append(row)
        for k, v in (("analyses", len(items)), ("same", len(same)), ("diff", len(diff)), ("not", len(notp)), ("unmatched", len(unmatched)), ("steps", n_steps)):
            tot[k] += v
        md.append(f"| {p} | {n_steps} | {len(items)} | {len(same)} | {len(diff)} | {len(notp)} | {len(unmatched)} | {len(same)}/{len(items)} |")
    md.append(f"| **all four** | {tot['steps']} | {tot['analyses']} | {tot['same']} | {tot['diff']} | {tot['not']} | {tot['unmatched']} | {tot['same']}/{tot['analyses']} |")
    (PP / "coverage_summary.json").write_text(json.dumps({"papers": rows, "totals": tot}, ensure_ascii=False, indent=1))
    (PP / "COVERAGE_TABLE.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
