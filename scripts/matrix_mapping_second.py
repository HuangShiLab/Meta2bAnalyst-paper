"""The acceptance matrix's parameter mappings derived a second time, blind to the first derivation, and the matrix re-run under it.

The per-dataset mappings of ``scripts/sample_data_module_matrix.py`` (``FAMILY``) were written by the agent session that wrote
the driver, and the matrix's 460/260 split depends on them (round-6 review, R2-M3). One isolated language-model session was given
only the metadata summaries of the nine datasets (``metadata_summaries.json``: columns, distinct counts, example values, numeric
share; written by a script, no mapping in it) and the definitions of the eight roles (``BRIEF.md``), and named the columns for each
dataset (``mappings_blind.json``). This script compares the two derivations role by role and reads the whole matrix run under the
second derivation (``sensitivity/results.jsonl``, 720 cells), counting the cells that changed status, all of them and those of the
datasets whose two derivations agree on every role (there the re-run measures run-to-run variation only). A re-run of the whole
matrix in which the driver's mappings were left in place (``sensitivity/replicate/results.jsonl``) is read the same way and is
the run-to-run control.

Run from the paper repository:  python3 scripts/matrix_mapping_second.py
Writes results/v9/matrix_mapping_second/agreement.json.
"""
from __future__ import annotations

import importlib.util
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "results" / "v9" / "matrix_mapping_second"
SOFTWARE = ROOT.parent
ROLES = ["group_column", "reference_group", "case_group", "subject_column", "time_column", "site_column", "outcome_column", "covariates"]
GROUPING = ("group_column", "reference_group", "case_group", "subject_column", "time_column", "site_column")


def main() -> int:
    spec = importlib.util.spec_from_file_location("mx", SOFTWARE / "scripts" / "sample_data_module_matrix.py")
    mx = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mx)
    blind = json.loads((D / "mappings_blind.json").read_text())
    per, agree, total = {}, 0, 0
    role_disagree = Counter()
    grouping_differs = []
    for ds, drv in mx.FAMILY.items():
        b = {k: v for k, v in blind[ds].items() if k != "note"}
        row = {}
        for r in ROLES:
            same = (drv.get(r) == b.get(r)) if r != "covariates" else (sorted(drv.get(r) or []) == sorted(b.get(r) or []))
            row[r] = {"driver": drv.get(r), "blind": b.get(r), "same": same}
            total += 1
            agree += same
            if not same:
                role_disagree[r] += 1
        per[ds] = {"agree": sum(1 for r in ROLES if row[r]["same"]), "roles": row, "note": blind[ds].get("note")}
        if not all(row[r]["same"] for r in GROUPING):
            grouping_differs.append(ds)
    sens = None
    rows_p = D / "sensitivity" / "results.jsonl"
    if rows_p.exists():
        rows = [json.loads(l) for l in rows_p.read_text().splitlines() if l.strip()]
        first = json.loads((SOFTWARE / "docs" / "validation" / "sample_data_modules" / "matrix.json").read_text())
        key = lambda c: (c["dataset"], c["module"])  # noqa: E731
        base = {key(c): c for c in first}
        # the re-run must carry the second derivation wherever the two differ: a run with the driver's own mappings in place
        # is a replicate, not a sensitivity run (a first attempt was exactly that; see _meta.how)
        carried = Counter(r["dataset"] for r in rows if key(r) in base and base[key(r)]["params"] != r["params"])
        uncarried = [ds for ds, v in per.items() if not all(x["same"] for x in v["roles"].values()) and not carried.get(ds)]
        if uncarried:
            raise SystemExit(f"the re-run does not carry the second derivation for: {', '.join(uncarried)}")
        changes = [{"dataset": r["dataset"], "module": r["module"], "first": base[k]["status"] if k in base else None, "second": r["status"]}
                   for r in rows for k in [key(r)] if k in base and base[k]["status"] != r["status"]]
        ident = [ds for ds, v in per.items() if all(x["same"] for x in v["roles"].values())]
        ident_rows = [r for r in rows if r["dataset"] in ident]
        # the run-to-run control: the whole matrix run once more with the driver's own mappings in place
        rep_p = D / "sensitivity" / "replicate" / "results.jsonl"
        replicate = None
        if rep_p.exists():
            rrows = [json.loads(l) for l in rep_p.read_text().splitlines() if l.strip()]
            def _without_time(x):
                # a per-cell result with its run times removed (statistics.runtime_seconds and any key naming a duration)
                if isinstance(x, dict):
                    return {k: _without_time(v) for k, v in x.items() if k not in ("runtime_seconds", "elapsed", "elapsed_s", "seconds", "duration") and not str(k).endswith("_seconds")}
                if isinstance(x, list):
                    return [_without_time(v) for v in x]
                return x
            _res_diff = [{"dataset": r["dataset"], "module": r["module"]} for r in rrows if key(r) in base
                         and _without_time(base[key(r)].get("result")) != _without_time(r.get("result"))]
            replicate = {"cells": len(rrows), "status_counts": dict(Counter(r["status"] for r in rrows)),
                         "status_changes": sum(1 for r in rrows if key(r) in base and base[key(r)]["status"] != r["status"]),
                         "error_texts_differing_from_first": sum(1 for r in rrows if key(r) in base and base[key(r)].get("error") != r.get("error")),
                         "params_differing_from_first": sum(1 for r in rrows if key(r) in base and base[key(r)]["params"] != r["params"]),
                         "results_differing_from_first_ignoring_run_times": len(_res_diff), "cells_whose_results_differ": _res_diff}
        sens = {"cells": len(rows), "datasets": sorted({r["dataset"] for r in rows}), "status_counts_second": dict(Counter(r["status"] for r in rows)),
               "params_differing_from_first": sum(1 for r in rows if key(r) in base and base[key(r)]["params"] != r["params"]), "replicate": replicate,
               "status_changes": len(changes), "changes": changes,
               "status_counts_first_same_cells": dict(Counter(base[key(r)]["status"] for r in rows if key(r) in base)),
               "changes_by_dataset": dict(Counter(c["dataset"] for c in changes)),
               "datasets_with_identical_mappings": ident, "identical_mapping_cells": len(ident_rows),
               "identical_mapping_changes": sum(1 for r in ident_rows if key(r) in base and base[key(r)]["status"] != r["status"])}
    out = {"_meta": {"what": "the eight column roles of each acceptance-matrix dataset derived a second time by one isolated language-model session blind to the driver's mappings, compared role by role; "
                             "and the whole matrix re-run under the second derivation",
                     "how": "the session was given results/v9/matrix_mapping_second/metadata_summaries.json (columns, distinct counts, example values, numeric share; no mapping) and BRIEF.md; "
                            "the driver's mappings are FAMILY of scripts/sample_data_module_matrix.py at the release commit; the sensitivity run used a copy of the driver with the eight roles of FAMILY replaced "
                            "for all nine datasets by the second derivation's (for a dataset whose two derivations agree on every role the replacement equals the driver's); the driver's "
                            "module-specific parameters are not roles and were left as written; backend image of the release commit, the same driver otherwise, six containers in parallel. "
                            "The replacement sits above the entry point of the copy (the guard below refuses a run in which any dataset with a differing role carries the driver's parameters: "
                            "two attempts, on 2026-12-29 at 1bb3a27 and at d275bdf, had the replacement below it, so that it ran only after the whole matrix had finished with the driver's own mappings). "
                            "The replicate is the d275bdf attempt, kept as the run-to-run control: the whole matrix with the driver's own mappings, every cell's parameters equal to the first run's",
                     "software": {"sensitivity_and_replicate": "d275bdf (backend/app and scripts of the git archive of that commit, mounted read-only; the matrix's own record was taken at af2b053 with the enterotype cells at d275bdf)"},
                     "limitation": "both derivations are model sessions'; agreement between them shows that the metadata make a role plain, not that a person would choose alike",
                     "date": "2026-12-29"},
           "roles_agreeing": agree, "roles_total": total, "per_role_disagreements": dict(role_disagree), "datasets_whose_grouping_differs": grouping_differs,
           "per_dataset": {k: {"agree": v["agree"], "note": v["note"], "differences": {r: {"driver": x["driver"], "blind": x["blind"]} for r, x in v["roles"].items() if not x["same"]}} for k, v in per.items()},
           "sensitivity": sens}
    (D / "agreement.json").write_text(json.dumps(out, ensure_ascii=False, indent=1, default=str) + "\n")
    print(json.dumps({k: out[k] for k in ("roles_agreeing", "roles_total", "per_role_disagreements", "datasets_whose_grouping_differs")}, ensure_ascii=False))
    print("sensitivity:", None if sens is None else {k: v for k, v in sens.items() if k != "changes"})


if __name__ == "__main__":
    raise SystemExit(main())
