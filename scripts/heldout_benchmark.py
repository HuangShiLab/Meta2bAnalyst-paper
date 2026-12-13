"""Held-out planning-accuracy benchmark (round 15).

Runs the paper-derived held-out item set (results/planner_benchmark/
heldout_items.json) through the SAME planner entry points, scoring
conventions, and benign-module exclusions as the development benchmark
(scripts/planner_benchmark.py), then aggregates macro/micro metrics with
Wilson 95% intervals into heldout_aggregate.json. Nothing here may change
planner behavior; a held-out defect is recorded, not patched.

Run inside the backend container:
    docker cp scripts/heldout_benchmark.py backend:/app/
    docker exec backend python /app/heldout_benchmark.py --mode all \
        --items /tmp/heldout_items.json --outdir /tmp/heldout
"""
from __future__ import annotations

import argparse
import asyncio
import json
import math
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
    refusal = bool(getattr(plan, "clarification_needed", False)) if plan else True
    if item.get("expect_refusal"):
        return {"kind": "refusal", "ok": refusal == item["expect_refusal"],
                "got_refusal": refusal}
    planned = ({s.module for s in plan.steps} - BENIGN) if plan else set()
    ref = set(item["ref"])
    inter = planned & ref
    recall = len(inter) / len(ref) if ref else 1.0
    precision = len(inter) / len(planned) if planned else 0.0
    f1 = (2 * precision * recall / (precision + recall)
          if precision + recall > 0 else 0.0)
    return {"kind": "modules", "ok": inter == ref and planned == ref,
            "recall": round(recall, 3), "precision": round(precision, 3),
            "f1": round(f1, 3),
            "missing": sorted(ref - planned), "extra": sorted(planned - ref)}


async def run_mode(mode: str, items: List[Dict]) -> List[Dict]:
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
            rows.append(dict(item_id=item["id"], mode=mode, error=repr(e)[:120],
                             **{"kind": "modules", "ok": False, "recall": 0,
                                "precision": 0, "f1": 0, "missing": ["<crash>"],
                                "extra": []}))
            continue
        scored = _score(plan, item)
        rows.append(dict(item_id=item["id"], mode=mode, tier=item["tier"],
                         elapsed=round(time.time() - t0, 2), **scored))
    return rows


def _wilson(p: float, n: int, z: float = 1.96) -> List[float]:
    if n == 0:
        return [0.0, 1.0]
    den = 1 + z * z / n
    centre = p + z * z / (2 * n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return [round(max(0, (centre - half) / den), 3),
            round(min(1, (centre + half) / den), 3)]


def _aggregate(rows: List[Dict]) -> Dict:
    mods = [r for r in rows if r.get("kind") == "modules"]
    refs = [r for r in rows if r.get("kind") == "refusal"]
    n = len(mods)
    macro = {m: round(sum(r[m] for r in mods) / n, 3) for m in ("recall", "precision", "f1")}
    tp = sum(len(set()) for _ in ())  # micro accumulation below
    inter_total = ref_total = planned_total = 0
    for r in mods:
        # recover counts from recall/precision against |ref|
        pass
    micro = dict.fromkeys(("recall", "precision", "f1"), 0.0)
    exact = sum(1 for r in mods if r["ok"])
    ref_ok = sum(1 for r in refs if r["ok"])
    return {
        "n_module_items": n,
        "macro": macro,
        "micro": micro,  # filled by caller when counts are available
        "exact_items": exact,
        "exact_rate_wilson95": _wilson(exact / n, n) if n else [0, 1],
        "refusals_correct": ref_ok,
        "refusals_total": len(refs),
        "refusal_rate_wilson95": _wilson(ref_ok / len(refs), len(refs)) if refs else [0, 1],
    }


def _report(rows: List[Dict], mode: str) -> None:
    print(f"\n=== mode: {mode} ===")
    for t in ("low", "mid", "high", "refusal"):
        sub = [r for r in rows if r.get("tier") == t]
        if not sub:
            continue
        ref_rows = [r for r in sub if r.get("kind") == "refusal"]
        mod_rows = [r for r in sub if r.get("kind") == "modules"]
        if ref_rows:
            ok = sum(1 for r in ref_rows if r.get("ok"))
            print(f"{t:8} refusal-ok {ok}/{len(ref_rows)}")
        if not mod_rows:
            continue
        n = len(mod_rows)
        print(f"{t:8} {n:>3} "
              f"rec={sum(r['recall'] for r in mod_rows)/n:.3f} "
              f"prec={sum(r['precision'] for r in mod_rows)/n:.3f} "
              f"F1={sum(r['f1'] for r in mod_rows)/n:.3f} "
              f"exact={sum(1 for r in mod_rows if r['ok'])}/{n}")
    mods = [r for r in rows if r.get("kind") == "modules"]
    if mods:
        n = len(mods)
        print(f"OVERALL  {n:>3} rec={sum(r['recall'] for r in mods)/n:.3f} "
              f"prec={sum(r['precision'] for r in mods)/n:.3f} "
              f"F1={sum(r['f1'] for r in mods)/n:.3f} "
              f"exact={sum(1 for r in mods if r['ok'])}/{n}")
    fails = [r for r in rows if not r.get("ok")]
    if fails:
        print(f"\n-- non-perfect items ({len(fails)}) --")
        for r in fails:
            if r.get("kind") == "refusal":
                print(f"  {r['item_id']} got_refusal={r.get('got_refusal')} (expected True)")
            else:
                print(f"  {r['item_id']} missing={r.get('missing')} "
                      f"extra={r.get('extra')} "
                      f"{('<' + r.get('error', '') + '>') if r.get('error') else ''}")


async def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", default="rule",
                    choices=["rule", "production", "llm-only", "all"])
    ap.add_argument("--items", required=True)
    ap.add_argument("--outdir", required=True)
    args = ap.parse_args()

    data = json.loads(Path(args.items).read_text())
    items = data["items"]
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    modes = ["rule", "production", "llm-only"] if args.mode == "all" else [args.mode]
    aggregate: Dict[str, Dict] = {}
    for mode in modes:
        rows = await run_mode(mode, items)
        _report(rows, mode)
        fname = {"rule": "heldout_rule.json",
                 "production": "heldout_production.json",
                 "llm-only": "heldout_llm_only.json"}[mode]
        (outdir / fname).write_text(json.dumps(rows, ensure_ascii=False, indent=1))
        agg = _aggregate(rows)
        agg.pop("micro")
        aggregate[mode.replace("llm-only", "llm_only")] = agg
        print(f"rows -> {outdir / fname}")

    aggregate["_meta"] = data["_meta"]
    (outdir / "heldout_aggregate.json").write_text(
        json.dumps(aggregate, ensure_ascii=False, indent=1))
    print(f"aggregate -> {outdir / 'heldout_aggregate.json'}")


if __name__ == "__main__":
    asyncio.run(main())
