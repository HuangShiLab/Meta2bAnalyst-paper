"""Build the acceptance-matrix record of the manuscript from the software
repository's matrix.json (scripts/sample_data_module_matrix.py report).

    python3 scripts/v9_matrix_record.py --software /path/to/Meta2bAnalyst --commit <sha>

Reads <software>/docs/validation/sample_data_modules/matrix.json (one record
per dataset-module cell: status complete | error | skipped | crash | timeout |
crash_after_record | exception, the error text, the elapsed seconds), counts the
cells by dataset and outcome, groups the refusal texts into the conditions a
user can act on, and writes results/v9/sample_data_matrix.json. Nothing is
typed; the classification rules are below and the full per-cell log stays in
the software repository.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
V9 = ROOT / "results" / "v9"

# refusal texts, in the order they are tested; the first match names the condition
CONDITIONS = [
    ("needs a second omics layer", r"needs? (both omics|a microbiome|a metabolome|a target omics|a second feature layer|two omics)|session has only (a )?(microbiome|metabolome)|this session has 1 \(metabo"),
    ("needs a metadata column the dataset lacks", r"metadata column|site column|column .{0,60}(not found|holds a single level)|nothing in this session's metadata|no metadata|needs? (>= ?)?\d+ body sites|found \['S'\]"),
    ("needs a table type not uploaded", r"strain table|KO-indexed|functional table|needs a tree|no phylogeny|phylogeny is attached|not enough features look like KOs"),
    ("needs user-supplied knowledge", r"no prior-knowledge links|ships no biochemical database|no biochemical database"),
    ("not available: reference input not shipped", r"is not available as a|not available as a prediction|hand-written table"),
    ("needs sources and sinks", r"sources and (which )?sinks|which samples are sources"),
    ("needs non-negative abundances", r"non-negative|negative value"),
    ("needs counts, not relative abundances", r"count model|raw counts|relative abundance|proportions"),
    ("needs more samples or features", r"too few|at least \d+|insufficient|fewer than|minimum"),
    ("needs a time series", r"timepoint|time column|longitudinal|repeated"),
    ("the data lack the structure the method needs", r"needs both sets|no within-subject|takes different values within|subject level"),
    ("needs a reference server (offline in this run)", r"rest\.kegg\.jp|name resolution|urlopen error"),
    ("another condition the module named", r".*"),
]
CRASH = {"crash", "timeout", "crash_after_record", "exception"}


def classify(text: str) -> str:
    low = (text or "").lower()
    for name, pattern in CONDITIONS:
        if re.search(pattern, low, flags=re.I):
            return name
    return "input outside the module's contract"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--software", required=True)
    ap.add_argument("--commit", required=True, help="the shipped commit the record describes")
    ap.add_argument("--title-note", default="", help="how the cells were produced when they come from more than one commit")
    a = ap.parse_args()
    src = Path(a.software) / "docs" / "validation" / "sample_data_modules" / "matrix.json"
    cells = json.loads(src.read_text())
    by_dataset: dict = {}
    reasons: dict = defaultdict(Counter)
    for c in cells:
        d = by_dataset.setdefault(c["dataset"], {"cells": 0, "complete": 0, "refused": 0, "crash": 0, "skipped": 0, "in_scope": 0})
        d["cells"] += 1
        d["in_scope"] += int(bool(c.get("in_scope")))
        st = c["status"]
        if st == "complete":
            d["complete"] += 1
        elif st in CRASH:
            d["crash"] += 1
        elif st == "skipped":
            d["skipped"] += 1
        else:
            d["refused"] += 1
            reasons[c["dataset"]][classify(c.get("error", ""))] += 1
    for dname, d in by_dataset.items():
        d["top_reasons"] = reasons[dname].most_common(6)
    modules = sorted({c["module"] for c in cells})
    # the dataset-level parameters a plan would carry for each dataset: the distinct values the cells' own
    # records hold for the columns a user of that dataset would name (Table S{matrix_params})
    DATASET_KEYS = ("group_column", "reference_group", "case_group", "subject_column", "time_column", "site_column", "outcome_column", "covariates")
    params_by_dataset: dict = {}
    for c in cells:
        seen = params_by_dataset.setdefault(c["dataset"], {k: [] for k in DATASET_KEYS})
        for k in DATASET_KEYS:
            v = (c.get("params") or {}).get(k)
            if v not in seen[k]:
                seen[k].append(v)
    # the enterotype ordination's explained variance per dataset: the blind second reading of the sample found the shares
    # taken over the retained axes alone (always 100%); the module now reports each axis's share of the whole inertia
    enterotype_pct = {c["dataset"]: (((c.get("result") or {}).get("statistics") or {}).get("variance_explained_pct"))
                      for c in cells if c["module"] == "enterotype" and c["status"] == "complete"}
    out = {
        "_meta": {"software_commit": a.commit, "title_note": a.title_note,
                  "source": "docs/validation/sample_data_modules/matrix.json of the software repository",
                  "rule": "complete: module returned a result; refused: the driver caught an error, whatever its text (whether the text names the missing input or the condition is a separate reading, described in the Methods); crash: process exited abnormally, exception escaped or wall-clock limit exceeded; skipped counted apart",
                  "condition_rules": [name for name, _ in CONDITIONS]},
        "n_datasets": len(by_dataset), "n_modules": len(modules), "cells": len(cells),
        "complete": sum(d["complete"] for d in by_dataset.values()), "refused": sum(d["refused"] for d in by_dataset.values()),
        "crash": sum(d["crash"] for d in by_dataset.values()), "skipped": sum(d["skipped"] for d in by_dataset.values()),
        "datasets": list(by_dataset), "modules": modules, "by_dataset": by_dataset, "params_by_dataset": params_by_dataset,
        "enterotype_variance_explained_pct": enterotype_pct,
        "all_reasons": Counter({k: sum(cnt[k] for cnt in reasons.values()) for k in set().union(*[set(c) for c in reasons.values()])}).most_common() if reasons else [],
    }
    V9.mkdir(parents=True, exist_ok=True)
    (V9 / "sample_data_matrix.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print(f"{out['cells']} cells: {out['complete']} complete, {out['refused']} refused, {out['crash']} crash, {out['skipped']} skipped")
    for dname, d in by_dataset.items():
        print(f"  {dname:28s} complete {d['complete']:3d} refused {d['refused']:3d} crash {d['crash']}  top: {d['top_reasons'][:3]}")
    print("all reasons:", out["all_reasons"][:8])
    return 0


if __name__ == "__main__":
    sys.exit(main())
