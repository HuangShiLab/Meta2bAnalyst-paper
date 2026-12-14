"""Score the plans a language-model planning session wrote for one set.

The scoring function is the one of scripts/heldout_benchmark.py, taken from
that file's source text and executed unchanged, so the language-model arm and
the rule planner are scored by the same code. A written line is one of

  {"id": ..., "modules": [...]}           a plan
  {"id": ..., "clarification": true}      a clarification

A module name that is not in the catalogue stays in the planned set (it makes
the plan inexact) and is reported in ``unregistered``. A request with no line,
two lines or an unparsable line is a failure of the run and is reported as
such (``run_error``), never silently dropped.

Usage
  python3 scripts/llm_planner_score.py --set E --version 0 \
      --plans results/planner_benchmark/llm_planner/v0/set_E.plans.jsonl
Writes results/planner_benchmark/heldout_E_llmv0_rule.json (rows in the format
of every other run) and heldout_E_llmv0_run.json (what was wrong with the run).
"""
from __future__ import annotations

import argparse
import ast
import json
import re
import sys
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
PB = ROOT / "results" / "planner_benchmark"
LP = PB / "llm_planner"
CATALOGUE = PB / "heldout_b_module_catalogue.txt"


def load_score():
    """exec the _score function of the benchmark runner, unchanged."""
    src = (ROOT / "scripts" / "heldout_benchmark.py").read_text()
    tree = ast.parse(src)
    keep = [n for n in tree.body
            if (isinstance(n, ast.FunctionDef) and n.name == "_score")
            or (isinstance(n, ast.Assign) and any(getattr(t, "id", None) == "BENIGN" for t in n.targets))]
    ns = {"Dict": dict}
    exec(compile(ast.Module(body=keep, type_ignores=[]), "heldout_benchmark.py (_score)", "exec"), ns)
    return ns["_score"]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--set", choices=list("ABCDEFGH"), help="a held-out set")
    ap.add_argument("--items", help="items file; default the held-out file of --set "
                                    "(the 50 development requests: results/planner_benchmark/items.json)")
    ap.add_argument("--name", help="stem of the output files; default the set letter (use DEV for the development set)")
    ap.add_argument("--version", type=int, required=True)
    ap.add_argument("--plans", required=True, nargs="+", help="the plans file, or the parts of it in order")
    ap.add_argument("--run-tag", default="", help="suffix of the output names for a repeat run (rep2, rep3)")
    a = ap.parse_args()
    assert a.set or (a.items and a.name), "give --set, or --items with --name"
    tag = f"llmv{a.version}" + a.run_tag
    stem = a.set or a.name
    items_path = Path(a.items) if a.items else PB / f"heldout_{a.set.lower()}_items.json"
    items = json.loads(items_path.read_text())["items"]
    for it in items:                      # the development file names the fields differently
        if "reference" in it:
            it["ref"] = it["reference"]
        if not it.get("expect_refusal"):
            it.pop("expect_refusal", None)
    catalogue = {line.split(" [", 1)[0].strip() for line in CATALOGUE.read_text().splitlines() if line.strip()}
    score = load_score()

    written: dict = {}
    run_problems = []
    n_lines = 0
    for plans in a.plans:
        for n, line in enumerate(Path(plans).read_text().splitlines(), 1):
            n_lines += 1
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError:
                run_problems.append({"file": Path(plans).name, "line": n, "problem": "not JSON", "text": line[:120]})
                continue
            if not isinstance(obj, dict) or "id" not in obj:
                run_problems.append({"file": Path(plans).name, "line": n, "problem": "no id", "text": line[:120]})
                continue
            if obj["id"] in written:
                run_problems.append({"file": Path(plans).name, "line": n, "problem": "duplicate id", "id": obj["id"]})
                continue
            written[obj["id"]] = obj

    rows, unregistered = [], {}
    for it in items:
        obj = written.get(it["id"])
        if obj is None:
            run_problems.append({"id": it["id"], "problem": "no line written"})
            rows.append(dict(item_id=it["id"], mode="rule", tier=it["tier"], kind="refusal" if it.get("expect_refusal") else "modules",
                             ok=False, got_refusal=None, planned=[], recall=0.0, precision=0.0, f1=0.0,
                             missing=["<no output>"], extra=[], error="run: no line written", run_error=True))
            continue
        if obj.get("clarification") is True and not obj.get("modules"):
            plan = SimpleNamespace(clarification_needed=True, steps=[])
        elif isinstance(obj.get("modules"), list) and obj["modules"]:
            bad = [m for m in obj["modules"] if m not in catalogue]
            if bad:
                unregistered[it["id"]] = bad
            plan = SimpleNamespace(clarification_needed=bool(obj.get("clarification")), unavailable_methods=[],
                                   steps=[SimpleNamespace(module=m) for m in obj["modules"]])
        else:
            run_problems.append({"id": it["id"], "problem": "neither modules nor clarification", "text": json.dumps(obj, ensure_ascii=False)[:120]})
            rows.append(dict(item_id=it["id"], mode="rule", tier=it["tier"], kind="refusal" if it.get("expect_refusal") else "modules",
                             ok=False, got_refusal=None, planned=[], recall=0.0, precision=0.0, f1=0.0,
                             missing=["<unusable output>"], extra=[], error="run: neither modules nor clarification", run_error=True))
            continue
        row = dict(item_id=it["id"], mode="rule", tier=it["tier"], **score(plan, it))
        if unregistered.get(it["id"]):
            row["unregistered_modules"] = unregistered[it["id"]]
        rows.append(row)

    (PB / f"heldout_{stem}_{tag}_rule.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1))
    # the held-out manifest is keyed by set; another item file carries its own manifest
    manifest_path = (LP / f"v{a.version}" / "INPUT_MANIFEST.json") if a.set else (LP / f"v{a.version}" / f"{a.name}_INPUT_MANIFEST.json")
    manifest = json.loads(manifest_path.read_text())
    run = {
        "planner": f"language-model planner, prompt v{a.version}",
        "prompt_sha256": manifest["prompt_sha256"], "set": stem,
        "items_file": str(items_path.relative_to(ROOT)) if items_path.is_relative_to(ROOT) else str(items_path),
        "input_sha256": (manifest["sets"][a.set] if a.set else manifest)["sha256"], "plans_files": [Path(x).name for x in a.plans],
        "run_tag": a.run_tag,
        "n_items": len(items), "n_lines": n_lines, "n_distinct_ids": len(written),
        "n_run_problems": len(run_problems), "run_problems": run_problems[:50],
        "n_items_with_unregistered_modules": len(unregistered), "unregistered_modules": unregistered,
    }
    (PB / f"heldout_{stem}_{tag}_run.json").write_text(json.dumps(run, ensure_ascii=False, indent=1))
    mod = [r for r in rows if r["kind"] == "modules"]; ref = [r for r in rows if r["kind"] == "refusal"]
    print(f"{stem}, prompt v{a.version}: lines {len(written)}/{len(items)}; run problems {len(run_problems)}; "
          f"unregistered module names in {len(unregistered)} items")
    print(f"  exact {sum(1 for r in mod if r['ok'])}/{len(mod)}; refusals correct {sum(1 for r in ref if r['ok'])}/{len(ref)}")
    return 0 if not run_problems else 1


if __name__ == "__main__":
    sys.exit(main())
