"""Why a frozen planner failed an item: the planner's own account, read-only.

For every item a frozen run got wrong, this prints what the planner returned
that is not in the scored row: the refusal reason it gives the user
(``unavailable_methods``, ``data_blocker``), the candidate intents it offers,
the notes and every planned step including scaffolding. Nothing is changed or
re-run through a repaired planner: the script is for writing the failure
analysis of a frozen version, and it refuses to run unless the planner file in
the container has the hash the run was tagged with.

Run inside the backend container that holds the frozen planner:
    docker cp scripts/heldout_failure_reasons.py <container>:/app/
    docker cp results/planner_benchmark/heldout_e_items.json <container>:/tmp/
    docker exec <container> python /app/heldout_failure_reasons.py \
        --items /tmp/heldout_e_items.json \
        --rows /tmp/heldout_E_it4_rule.json --planner 60646d33 --out /tmp/E_it4_reasons.json
"""
from __future__ import annotations

import argparse
import asyncio
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, "/app")

from app.agent.planner import AnalysisPlanner  # noqa: E402

ANALYSIS = {"data_validator", "normalization", "imputation", "report_generator"}


def context(item: dict) -> dict:
    ctx = {"session_files": item["ctx"]["files"]}
    if item["ctx"].get("available_data"):
        ctx["available_data"] = item["ctx"]["available_data"]
    return ctx


async def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--items", required=True)
    ap.add_argument("--rows", required=True, help="the frozen rule run of this planner")
    ap.add_argument("--planner", required=True, help="expected sha256 prefix of planner.py")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    digest = hashlib.sha256(Path("/app/app/agent/planner.py").read_bytes()).hexdigest()
    if not digest.startswith(a.planner):
        sys.exit(f"planner.py is {digest[:8]}, expected {a.planner}: refusing to describe another version")

    items = {i["id"]: i for i in json.loads(Path(a.items).read_text())["items"]}
    rows = json.loads(Path(a.rows).read_text())
    planner = AnalysisPlanner(use_llm=False)
    out = []
    for row in rows:
        if row.get("ok"):
            continue
        item = items[row["item_id"]]
        plan = await planner.plan(item["query"], context(item))
        out.append({
            "item_id": item["id"], "paper": item.get("paper"), "lang": item["lang"],
            "tier": item.get("tier"), "query": item["query"],
            "expected": item.get("ref") or "refusal",
            "scored": {k: row.get(k) for k in ("kind", "planned", "got_refusal", "missing", "extra")},
            "clarification_needed": plan.clarification_needed,
            "unavailable_methods": plan.unavailable_methods,
            "data_blocker": plan.data_blocker,
            "suggestions": [s.get("label") for s in plan.suggestions],
            "notes": plan.notes,
            "steps": [{"module": s.module, "description": s.description} for s in plan.steps],
            "analysis_steps": sorted({s.module for s in plan.steps} - ANALYSIS),
        })
    Path(a.out).write_text(json.dumps({
        "planner_sha256": digest, "items_file": a.items, "rows_file": a.rows,
        "n_failures_described": len(out), "failures": out}, ensure_ascii=False, indent=1))
    print(f"described {len(out)} failures -> {a.out}")


if __name__ == "__main__":
    asyncio.run(main())
