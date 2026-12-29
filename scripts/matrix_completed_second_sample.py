"""The second, blind reading of completed matrix cells: a stratified random sample over all nine datasets.

The first second reading (results/v9/matrix_completed_second_reading/) covered the 74 completed cells of the
Multi-omics dataset alone. The eighth blind review asked for the reading to reach all nine datasets or a
pre-registered random sample (R2-M1). This script draws that sample under a rule written before the reading:

  * the population is every cell that completed in the record given (``--record``: the 720-row record of
    the acceptance matrix, first derivation);
  * ten cells per dataset, drawn without replacement with ``numpy.random.default_rng(20261229)`` from that
    dataset's completed cells sorted by module name, the datasets in the record's own order;
  * every sampled cell is read; a cell whose summary carries no number is expected and is the reader's
    to list as unjudgeable, not to be replaced.

Usage:  python3 scripts/matrix_completed_second_sample.py --record <results.jsonl> --out <directory>
Writes <directory>/cells.json (the reader's input: module, data description, parameters as run, the module's
recorded result summary) and <directory>/sample.json (the cells drawn, in order, with the seed).
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

SEED = 20261229
PER_DATASET = 10


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--record", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    rows = [json.loads(l) for l in Path(a.record).read_text().splitlines() if l.strip()]
    datasets = list(dict.fromkeys(r["dataset"] for r in rows))
    rng = np.random.default_rng(SEED)
    sample = []
    for ds in datasets:
        done = sorted([r for r in rows if r["dataset"] == ds and r["status"] == "complete"], key=lambda r: r["module"])
        idx = sorted(rng.choice(len(done), size=min(PER_DATASET, len(done)), replace=False).tolist())
        for i in idx:
            r = done[i]
            sample.append({"dataset": ds, "module": r["module"], "elapsed_s": r.get("elapsed_s")})
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    by = {(r["dataset"], r["module"]): r for r in rows}
    cells = [{"dataset": s["dataset"], "module": s["module"], "data": by[(s["dataset"], s["module"])].get("data"),
              "params": by[(s["dataset"], s["module"])].get("params"), "result": by[(s["dataset"], s["module"])].get("result")}
             for s in sample]
    if any(not isinstance(c["result"], dict) for c in cells):   # a summary without numbers is the reader's to list as unjudgeable
        sys.exit("a drawn cell's result summary is missing from the record; the population is the completed cells")
    (out / "cells.json").write_text(json.dumps(cells, ensure_ascii=False, indent=1, default=str) + "\n")
    (out / "sample.json").write_text(json.dumps({"seed": SEED, "per_dataset": PER_DATASET, "record": a.record,
                                                 "population": {ds: sum(1 for r in rows if r["dataset"] == ds and r["status"] == "complete") for ds in datasets},
                                                 "cells": sample}, ensure_ascii=False, indent=1) + "\n")
    print(len(cells), "cells drawn;", {ds: sum(1 for s in sample if s["dataset"] == ds) for ds in datasets})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
