"""Aggregate raw planner-benchmark rows into macro/micro metrics with Wilson
95% intervals. One implementation for every benchmark set (development set
and the paper-derived held-out sets), so the numbers stay comparable.

Inputs are the raw per-item rows written by a runner (``--json`` of
scripts/planner_benchmark.py, or scripts/heldout_benchmark.py) plus the item
file that carries each item's language and reference set.

Conventions (identical to the development benchmark):
- item files may name the reference set "ref" or "reference" and the
  language field "lang" or "language";
- module items: per item recall = |P n R| / |R|, precision = |P n R| / |P|
  (P = planned modules minus the benign auto-injected preprocessing add-ons,
  R = reference set); exact = P == R;
- macro = unweighted mean of the per-item values; micro = pooled over all
  module-tag occurrences (sum of intersections over sum of planned / of
  reference tags); F1 is the harmonic mean of its own precision and recall;
- refusal items are scored separately (correct iff the planner's
  clarification flag matches the expectation).

Usage:
    python3 scripts/planner_aggregate.py --rows results/planner_benchmark/llm_only_glm47.json \
        --items results/planner_benchmark/items.json [--label llm_only_glm47] [--out FILE]
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Dict, List


def wilson(k: int, n: int, z: float = 1.96) -> List[float]:
    """Wilson score interval for k successes out of n, rounded to 3 dp."""
    if n == 0:
        return [0.0, 1.0]
    p = k / n
    den = 1 + z * z / n
    centre = p + z * z / (2 * n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return [round(max(0.0, (centre - half) / den), 3),
            round(min(1.0, (centre + half) / den), 3)]


def _f1(p: float, r: float) -> float:
    return 2 * p * r / (p + r) if p + r > 0 else 0.0


def _counts(row: Dict, n_ref: int):
    """Recover (|P n R|, |P|) from the row's rounded recall/precision."""
    inter = round(row["recall"] * n_ref)
    planned = round(inter / row["precision"]) if row["precision"] > 0 else inter
    return inter, planned


def aggregate(rows: List[Dict], items: List[Dict], label: str) -> Dict:
    # item files use "ref" (runner schema) or "reference" (exported dev set)
    by_id = {it["id"]: dict(it, ref=it.get("ref", it.get("reference")),
                            lang=it.get("lang", it.get("language")))
             for it in items}
    mods = [r for r in rows if r.get("kind") == "modules"]
    refs = [r for r in rows if r.get("kind") == "refusal"]

    def block(sub: List[Dict]) -> Dict:
        if not sub:
            return {}
        n = len(sub)
        inter = planned = ref = 0
        for r in sub:
            i, p = _counts(r, len(by_id[r["item_id"]]["ref"]))
            inter, planned, ref = inter + i, planned + p, ref + len(by_id[r["item_id"]]["ref"])
        micro_p = inter / planned if planned else 0.0
        micro_r = inter / ref if ref else 0.0
        exact = sum(1 for r in sub if r["ok"])
        return {
            "n_module_items": n,
            "macro": {"precision": round(sum(r["precision"] for r in sub) / n, 4),
                      "recall": round(sum(r["recall"] for r in sub) / n, 4),
                      "f1": round(sum(r["f1"] for r in sub) / n, 4)},
            "micro": {"precision": round(micro_p, 4), "recall": round(micro_r, 4),
                      "f1": round(_f1(micro_p, micro_r), 4)},
            "exact_items": exact,
            "exact_rate_wilson95": wilson(exact, n),
        }

    out: Dict = {"label": label, "n_items": len(rows)}
    out.update(block(mods))
    rok = sum(1 for r in refs if r["ok"])
    out["refusals_correct"] = rok
    out["refusals_total"] = len(refs)
    out["refusal_rate_wilson95"] = wilson(rok, len(refs))
    out["by_tier"] = {t: block([r for r in mods if r.get("tier") == t])
                      for t in ("low", "mid", "high")
                      if any(r.get("tier") == t for r in mods)}
    out["by_language"] = {}
    for lang in sorted({by_id[r["item_id"]]["lang"] for r in mods}):
        out["by_language"][lang] = block(
            [r for r in mods if by_id[r["item_id"]]["lang"] == lang])
    out["non_perfect"] = [
        {k: v for k, v in r.items()
         if k in ("item_id", "tier", "kind", "got_refusal", "missing", "extra",
                  "planned", "recall", "precision", "f1", "error")}
        for r in rows if not r.get("ok")]
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rows", required=True)
    ap.add_argument("--items", required=True)
    ap.add_argument("--label", default=None)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    rows = json.loads(Path(a.rows).read_text())
    data = json.loads(Path(a.items).read_text())
    items = data["items"] if isinstance(data, dict) else data
    label = a.label or Path(a.rows).stem
    agg = aggregate(rows, items, label)
    text = json.dumps(agg, ensure_ascii=False, indent=1)
    if a.out:
        Path(a.out).write_text(text + "\n")
        print(f"aggregate -> {a.out}")
    else:
        print(text)


if __name__ == "__main__":
    main()
