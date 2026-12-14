"""Classify the failures of one planner run on a held-out set by a fixed rule.

The rule reads only the recorded planner output of each item (the planned
module set and the clarification flag stored by scripts/heldout_benchmark.py),
never the meaning of the request, so the class of an item does not depend on
who runs the script:

  refusal item, not refused
      planned set contains the default microbiome pipeline
          -> "missed_refusal: default pipeline returned"
      anything else planned -> "missed_refusal: unrelated plan returned"
      nothing but scaffolding -> "missed_refusal: scaffolding-only plan"
  module item, not exact
      refused              -> "false refusal"
      modules missing and added -> "wrong module set (missing and extra)"
      modules added only   -> "over-planning (extra modules)"
      modules missing only -> "under-planning (modules missing)"

The rule was written on 2026-12-14 for held-out set B. It was re-applied to the
frozen pre-fix runs of sets A and B when set C was measured; the only change is
that four set-B items planned with the two-omics default pipeline
(HB19, HB62, HB64, HB69) are now classed with the three planned with the
microbiome default, which the first version had labelled "unrelated plan".

Usage:
    python3 scripts/heldout_taxonomy.py --items results/planner_benchmark/heldout_c_items.json \
        --rows results/planner_benchmark/heldout_C_postfix_rule.json \
        --out results/planner_benchmark/heldout_C_postfix_taxonomy.json \
        --set "C" --run "post-fix (iteration 2)" --planner 879badb7
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Dict, List

BENIGN = {"data_validator", "normalization", "imputation", "report_generator"}
#: the pipeline the planner recommends for an open request on microbiome data
DEFAULT_PIPELINE = {"microbiome_pcoa", "permanova", "microbiome_alpha",
                    "microbiome_marker", "network_sparcc"}


def classify(item: Dict, row: Dict) -> Dict:
    ref = set(item.get("ref") or [])
    planned = set(row.get("planned") or [])
    out = {"id": item["id"], "lang": item.get("lang", item.get("language")),
           "query": item["query"], "reference": sorted(ref), "planned": sorted(planned),
           "missing": sorted(ref - planned), "extra": sorted(planned - ref),
           "got_refusal": row.get("got_refusal")}
    if item.get("expect_refusal"):
        if row.get("got_refusal"):
            out["class_by_rule"] = "correct refusal"
        elif planned >= DEFAULT_PIPELINE:
            out["class_by_rule"] = "missed_refusal: default pipeline returned"
        elif planned:
            out["class_by_rule"] = "missed_refusal: unrelated plan returned"
        else:
            out["class_by_rule"] = "missed_refusal: scaffolding-only plan"
    elif row.get("ok"):
        out["class_by_rule"] = "exact"
    elif row.get("got_refusal"):
        out["class_by_rule"] = "false refusal"
    elif out["missing"] and out["extra"]:
        out["class_by_rule"] = "wrong module set (missing and extra)"
    elif out["extra"]:
        out["class_by_rule"] = "over-planning (extra modules)"
    else:
        out["class_by_rule"] = "under-planning (modules missing)"
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--items", required=True)
    ap.add_argument("--rows", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--set", required=True)
    ap.add_argument("--run", required=True)
    ap.add_argument("--planner", required=True, help="planner sha256 prefix")
    a = ap.parse_args()

    items = json.loads(Path(a.items).read_text())["items"]
    rows = {r["item_id"]: r for r in json.loads(Path(a.rows).read_text())}
    classified = [classify(it, rows[it["id"]]) for it in items]
    failures = [c for c in classified if c["class_by_rule"] not in ("exact", "correct refusal")]
    counts: Dict[str, int] = {}
    for c in failures:
        counts[c["class_by_rule"]] = counts.get(c["class_by_rule"], 0) + 1
    order = ["missed_refusal: default pipeline returned", "missed_refusal: unrelated plan returned",
             "missed_refusal: scaffolding-only plan", "false refusal",
             "over-planning (extra modules)", "under-planning (modules missing)",
             "wrong module set (missing and extra)"]
    out = {
        "_meta": (f"Held-out set {a.set}, {a.run} (planner.py sha256 prefix {a.planner}). Classes are "
                  "assigned by the fixed rule in scripts/heldout_taxonomy.py from the recorded planner "
                  "output (planned module set and clarification flag). Reference sets were authored blind "
                  "to all planner behaviour and were not revised after the run, so some failures may "
                  "reflect reference-set judgement rather than planner error; they are reported as scored."),
        "planner_sha256_prefix": a.planner,
        "n_items": len(items),
        "n_failures": len(failures),
        "class_counts": {k: counts[k] for k in order if k in counts},
        "items": failures,
    }
    Path(a.out).write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print(f"{a.set} / {a.run}: {len(failures)} failures of {len(items)}")
    for k, v in out["class_counts"].items():
        print(f"  {v:3d}  {k}")


if __name__ == "__main__":
    main()
