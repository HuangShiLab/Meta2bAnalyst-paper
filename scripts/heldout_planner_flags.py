"""Clarification flags of a frozen planner on every request of a set, read-only.

The scored rows record whether a planner asked for clarification, but not what
kind. The production configuration asks the LLM fallback only for a *plain*
clarification, one with no named unavailable method and no data blocker, so
the production behaviour of a frozen rule planner can be reconstructed item by
item from these flags. Nothing is changed or re-measured: the planner file in
the container must have the hash the run was tagged with.

Run inside the backend container that holds the frozen planner:
    docker exec <container> python /app/heldout_planner_flags.py \
        --items /tmp/heldout_e_items.json --planner 60646d33 --out /tmp/E_it4_flags.json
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
    ap.add_argument("--planner", required=True, help="expected sha256 prefix of planner.py")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    digest = hashlib.sha256(Path("/app/app/agent/planner.py").read_bytes()).hexdigest()
    if not digest.startswith(a.planner):
        sys.exit(f"planner.py is {digest[:8]}, expected {a.planner}: refusing to describe another version")

    items = json.loads(Path(a.items).read_text())["items"]
    planner = AnalysisPlanner(use_llm=False)
    flags = {}
    for item in items:
        plan = await planner.plan(item["query"], context(item))
        plain = bool(plan.clarification_needed and not plan.unavailable_methods and not plan.data_blocker)
        # same scaffolding rule as the scorer: a scaffolding module the reference names counts
        scaffolding = ANALYSIS - set(item.get("ref") or [])
        flags[item["id"]] = {
            "clarification_needed": plan.clarification_needed,
            "unavailable_methods": plan.unavailable_methods,
            "data_blocker": plan.data_blocker,
            "plain_clarification": plain,          # the case the production mode hands to the LLM fallback
            "analysis_steps": sorted({s.module for s in plan.steps} - scaffolding),
            # every module the planner named, scaffolding included, so the run can be
            # re-scored against another reference set without running the planner again
            "all_modules": sorted({s.module for s in plan.steps}),
        }
    Path(a.out).write_text(json.dumps({
        "planner_sha256": digest, "items_file": a.items, "n_items": len(items),
        "n_clarifications": sum(1 for f in flags.values() if f["clarification_needed"]),
        "n_plain_clarifications": sum(1 for f in flags.values() if f["plain_clarification"]),
        "flags": flags}, ensure_ascii=False, indent=1))
    print(f"{len(items)} items -> {a.out}; clarifications "
          f"{sum(1 for f in flags.values() if f['clarification_needed'])}, plain "
          f"{sum(1 for f in flags.values() if f['plain_clarification'])}")


if __name__ == "__main__":
    asyncio.run(main())
