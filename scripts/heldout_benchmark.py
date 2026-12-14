"""Held-out planning-accuracy runner.

Runs a held-out item set through the SAME planner entry points and scoring
conventions as the development benchmark (scripts/planner_benchmark.py):
planned module set minus the benign auto-injected preprocessing add-ons
against the reference set the question actually names; refusal items are
correct iff the planner's clarification flag matches the expectation.

Protocol rules this runner enforces by construction:
- it never changes planner behaviour. A held-out defect is recorded, not
  patched inside the runner;
- every run is tagged (``--tag``), so a measurement taken BEFORE a planner
  fix (e.g. ``A_prefix``) and the same set measured AFTER the fix
  (``A_postfix``) are stored side by side and can never overwrite each
  other;
- each row records what was actually planned (``planned``) and whether the
  planner asked for clarification (``got_refusal``), so an honest refusal of
  an unrecognised request can be told apart from a silently wrong plan.

Run inside the backend container:
    docker cp scripts/heldout_benchmark.py backend:/app/
    docker exec backend python /app/heldout_benchmark.py --mode rule \
        --tag A_prefix --items /tmp/heldout_items.json --outdir /tmp/heldout

``--mode llm-only`` calls the configured LLM provider once per item;
``--pace SECONDS`` sleeps between calls for rate-limited endpoints.
Aggregation is done by scripts/planner_aggregate.py (one implementation for
every benchmark set).
"""
from __future__ import annotations

import argparse
import asyncio
import json
import sys
import time
from pathlib import Path
from typing import Dict, List

sys.path.insert(0, "/app")

from app.agent.planner import AnalysisPlanner  # noqa: E402

BENIGN = {"data_validator", "normalization", "imputation", "report_generator"}


def _context(item: Dict) -> Dict:
    ctx = {"session_files": item["ctx"]["files"]}
    if item["ctx"].get("available_data"):
        ctx["available_data"] = item["ctx"]["available_data"]
    return ctx


def _score(plan, item: Dict) -> Dict:
    # Scaffolding modules are excluded from scoring UNLESS the reference set
    # names one explicitly ("TMM normalization" is user intent, not an
    # auto-injected add-on). Rule fixed on 2026-12-14, before held-out set B
    # was first run; no development-set or set-A item names a scaffolding
    # module, so neither set's scores are affected.
    benign = BENIGN - set(item.get("ref") or [])
    refusal = bool(getattr(plan, "clarification_needed", False)) if plan else True
    if item.get("expect_refusal"):
        # what a non-refusing planner planned instead is the evidence
        planned = sorted({s.module for s in plan.steps} - benign) if plan else []
        return {"kind": "refusal", "ok": refusal == item["expect_refusal"],
                "got_refusal": refusal, "planned": planned}
    planned = sorted({s.module for s in plan.steps} - benign) if plan else []
    ref = set(item["ref"])
    inter = set(planned) & ref
    recall = len(inter) / len(ref) if ref else 1.0
    precision = len(inter) / len(planned) if planned else 0.0
    f1 = (2 * precision * recall / (precision + recall)
          if precision + recall > 0 else 0.0)
    return {"kind": "modules", "ok": inter == ref and set(planned) == ref,
            "recall": round(recall, 3), "precision": round(precision, 3),
            "f1": round(f1, 3),
            "missing": sorted(ref - set(planned)), "extra": sorted(set(planned) - ref),
            "planned": planned, "got_refusal": refusal}


async def run_mode(mode: str, items: List[Dict], pace: float = 0.0) -> List[Dict]:
    planner = AnalysisPlanner(use_llm=(mode != "rule"))
    rows: List[Dict] = []
    for item in items:
        ctx = _context(item)
        t0 = time.time()
        try:
            if mode == "llm-only":
                plan = await planner._llm_plan(item["query"], ctx)
            else:
                plan = await planner.plan(item["query"], ctx)
        except Exception as e:  # a crashed planner is a miss, not a stop
            rows.append(dict(item_id=item["id"], mode=mode, tier=item["tier"],
                             error=repr(e)[:160],
                             **{"kind": "modules", "ok": False, "recall": 0,
                                "precision": 0, "f1": 0, "missing": ["<crash>"],
                                "extra": [], "planned": [], "got_refusal": None}))
            continue
        scored = _score(plan, item)
        rows.append(dict(item_id=item["id"], mode=mode, tier=item["tier"],
                         elapsed=round(time.time() - t0, 2), **scored))
        if pace and mode == "llm-only":
            await asyncio.sleep(pace)
    return rows


def _report(rows: List[Dict]) -> None:
    for r in rows:
        if r.get("kind") == "refusal":
            print(f"  {r['item_id']:7} refusal expected | got_refusal={r.get('got_refusal')}"
                  f" | ok={r['ok']}"
                  + (f" | planned instead={r['planned']}" if r.get("planned") else ""))
        elif not r.get("ok"):
            print(f"  {r['item_id']:7} clarify={r.get('got_refusal')} "
                  f"planned={r.get('planned')} missing={r.get('missing')} "
                  f"extra={r.get('extra')}"
                  f"{(' <' + r['error'] + '>') if r.get('error') else ''}")


async def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", default="rule",
                    choices=["rule", "production", "llm-only", "all"])
    ap.add_argument("--tag", required=True,
                    help="measurement label, e.g. A_prefix or B_postfix")
    ap.add_argument("--items", required=True)
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--pace", type=float, default=0.0,
                    help="seconds to sleep between llm-only calls")
    args = ap.parse_args()

    data = json.loads(Path(args.items).read_text())
    items = data["items"]
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    modes = ["rule", "production", "llm-only"] if args.mode == "all" else [args.mode]
    for mode in modes:
        rows = await run_mode(mode, items, pace=args.pace)
        fname = f"heldout_{args.tag}_{mode.replace('-', '_')}.json"
        (outdir / fname).write_text(json.dumps(rows, ensure_ascii=False, indent=1))
        mods = [r for r in rows if r.get("kind") == "modules"]
        refs = [r for r in rows if r.get("kind") == "refusal"]
        print(f"=== {args.tag} / {mode}: module items {sum(1 for r in mods if r['ok'])}/{len(mods)} exact"
              f" | refusals {sum(1 for r in refs if r['ok'])}/{len(refs)} correct"
              f" | macro-F1 {sum(r['f1'] for r in mods) / len(mods):.3f}")
        _report(rows)
        print(f"rows -> {outdir / fname}")


if __name__ == "__main__":
    asyncio.run(main())
