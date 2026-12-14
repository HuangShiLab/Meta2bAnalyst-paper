"""Production-like configuration, simulated: what the shipped configuration
would return if its language-model fallback were the language-model planner.

In production the rule planner hands a request to the language-model fallback
only when the rule planner returns a *plain* clarification: a clarification that
names no unavailable method and no missing data. For every frozen rule-planner
version and every held-out item this script takes the recorded clarification
flags (results/planner_benchmark/flags/) and substitutes the language-model
planner's recorded output for exactly those items; every other item keeps the
rule planner's recorded output. Nothing is run: the rule outputs, the flags and
the language-model outputs are the recorded runs.

This is a simulation of the shipped configuration, not a measurement of it.
The platform's fallback has its own prompt and was not run on these sets. The
simulation differs from production in three ways that are stated wherever its
numbers are used: the fallback prompt is the generic prompt v0; the output is
taken from a planning session, not from the backend's API client; and only
plain clarifications reach the model.

Usage:  python3 scripts/llm_planner_production_sim.py
Writes results/planner_benchmark/heldout_<set>_<tag>_prodsim.json for the five
rule-planner versions and results/llm_planner/production_simulation_summary.json.
"""
from __future__ import annotations

import json
from pathlib import Path
from types import SimpleNamespace

from llm_planner_score import load_score

ROOT = Path(__file__).resolve().parents[1]
PB = ROOT / "results" / "planner_benchmark"
SETS = {"A": {"base": "prefix", "it1": "postfix", "it2": "post2", "it3": "post3", "it4": "post4"},
        "B": {"base": "prefix", "it1": "postfix", "it2": "post2", "it3": "post3", "it4": "post4"},
        "C": {"base": "base", "it1": "prefix", "it2": "postfix", "it3": "post3", "it4": "post4"},
        "D": {"base": "base", "it1": "it1", "it2": "it2", "it3": "it3", "it4": "post4"},
        "E": {"base": "base", "it1": "it1", "it2": "it2", "it3": "it3", "it4": "post4"},
        "F": {"base": "base", "it1": "it1", "it2": "it2", "it3": "it3", "it4": "it4"}}


def main() -> None:
    score = load_score()
    summary = {}
    for s, tags in SETS.items():
        items_path = PB / f"heldout_{s.lower()}_items.json"
        llm_path = PB / "llm_planner" / "v0" / f"set_{s}.plans.jsonl"
        if not items_path.exists() or not llm_path.exists():
            continue
        items = json.loads(items_path.read_text())["items"]
        llm = {}
        for line in llm_path.read_text().splitlines():
            if line.strip():
                o = json.loads(line)
                llm[o["id"]] = o

        def llm_plan(i):
            o = llm.get(i)
            if o is None:
                return None
            if o.get("clarification") is True and not o.get("modules"):
                return SimpleNamespace(clarification_needed=True, unavailable_methods=[], steps=[])
            return SimpleNamespace(clarification_needed=bool(o.get("clarification")), unavailable_methods=[],
                                   steps=[SimpleNamespace(module=m) for m in o["modules"]])
        for v, tag in tags.items():
            flags_path = PB / "flags" / f"heldout_{s}_{tag}_flags.json"
            if not flags_path.exists():
                continue
            flags = json.loads(flags_path.read_text())["flags"]
            rows, n_handed = [], 0
            for it in items:
                f = flags[it["id"]]
                rule = SimpleNamespace(clarification_needed=bool(f["clarification_needed"]), unavailable_methods=[],
                                       steps=[SimpleNamespace(module=m) for m in f["all_modules"]])
                plan, source = rule, "rule"
                if f["plain_clarification"]:
                    lp = llm_plan(it["id"])
                    if lp is not None:
                        plan, source = lp, "language model"
                        n_handed += 1
                row = dict(item_id=it["id"], mode="production-like (simulated)", tier=it["tier"], source=source, **score(plan, it))
                rows.append(row)
            (PB / f"heldout_{s}_{tag}_prodsim.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1))
            mod = [r for r in rows if r["kind"] == "modules"]
            ref = [r for r in rows if r["kind"] == "refusal"]
            summary[f"{s}_{v}"] = {"handed_to_model": n_handed,
                                   "exact": sum(1 for r in mod if r["ok"]), "n_plan": len(mod),
                                   "refusals": sum(1 for r in ref if r["ok"]), "n_refusal": len(ref),
                                   "plan_items_changed_by_model": sum(1 for r in mod if r["source"] == "language model"),
                                   "refusal_items_changed_by_model": sum(1 for r in ref if r["source"] == "language model")}
    (PB / "llm_planner" / "production_simulation_summary.json").write_text(json.dumps(summary, indent=1))
    for k, x in summary.items():
        print(f"{k:7} handed to the model {x['handed_to_model']:3}  ->  exact {x['exact']}/{x['n_plan']}, refusals {x['refusals']}/{x['n_refusal']}")


if __name__ == "__main__":
    main()
