"""Coverage audit of every figure panel against its source table.

Before a figure is called done, the panel's cell matrix is built from its source table
(``results/source_data/*.csv``, written by ``scripts/build_submission_package.py`` from the record each
panel draws) and read against the record: every cell the record holds is a row of the source table and
is drawn by the generator, which iterates over the table's rows; every cell that is empty (NA) is listed
with its disposition, fixed here in advance: *annotated* (the legend or caption says so) or *escalated*
(the measurement is missing and the authors decide whether to make it). A cell that is NA with no
disposition fails the audit.

    python3 scripts/figure_coverage_audit.py

Writes results/figure_coverage_audit.json; ``scripts/check_claims.py`` (C15) fails the build when a
record cell is missing from its source table, when a source table holds a row the record does not, or
when an NA cell has no disposition.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "results"
SD = R / "source_data"


def rows(name: str) -> list[dict]:
    with (SD / name).open(newline="") as fh:
        return list(csv.DictReader(fh))


def record_cells(name: str) -> list[str]:
    """The cells the record holds for a panel, as ``column=value`` strings, or ['*'] when the record has no cell list."""
    load = lambda p: json.loads((R / p).read_text())  # noqa: E731
    if name == "Fig2b_matrix_by_dataset.csv":
        return [f"dataset={d}" for d in load("v9/sample_data_matrix.json")["by_dataset"]]
    if name == "Fig2c_refusal_conditions.csv":
        return [f"condition={c}" for c, _n in load("v9/sample_data_matrix.json")["all_reasons"]]
    if name == "Fig3b_round_trips.csv":
        return [f"playbook={r['playbook']}" for r in load("v9/workflow_builder_equivalence.json")["round_trips"]]
    if name == "Fig3c_canvas_roundtrip.csv":
        return [f"plan={p['plan']}|session={s}" for p in load("v9/workflow_builder_canvas_roundtrip.json")["plans"] for s in p["runs"]["per_session"]]
    if name == "Fig1b_Fig2a_registry_fidelity.csv":
        return sorted({f"category={m['category']}|fidelity={m['fidelity']}" for m in load("v9/module_registry_dump.json")["modules"].values()})
    if name == "Fig4a_coverage.csv":
        return [f"paper={p['paper']}" for p in load("paper_plan_provenance/coverage_summary.json")["papers"]]
    if name == "Fig4b_entities.csv":
        return sorted({f"run={r['run']}|tier={r['tier']}" for r in load("paper_plan_provenance/entities_table.json")["rows"]})
    if name == "Fig4c_own_data.csv":
        return [f"statement={k}" for k in load("paper_plan_provenance/own_data_comparison.json") if k.startswith("S")]
    if name == "Fig4d_probes.csv":
        # one row per probe; a probe carries no identifier, so its row is matched field by field as the writer maps them
        return sorted({f"verdict={x['verdict']}|source_schema={x['source']}|column={x['column']}|class={x['class'] or ''}|target_schema={x['target']}|tier={x['method'] or ''}"
                       for x in load("entity_cross_study_probes.json")["probes"]})
    if name == "Fig5a_repair_source.csv":
        return [f"iteration={v}|set={s}" for v, s in (("it1", "A"), ("it2", "B"), ("it3", "C"), ("it4", "D"), ("llmv1", "F"))]
    if name == "Fig5e_decomposition.csv":
        t = load("planner_benchmark/transfer_analysis.json")
        every = [s for s in sorted({k.split("|")[0] for k in t["cells"]["first"]})
                 if all(t["status"].get(f"{s}|{v}") == "blind" for v in ("base", "it1", "it2", "it3", "it4"))]
        return [f"set={s}|planner={v}" for s in every for v in ("base", "it4")]
    if name == "SuppFig3_cells.csv":
        return [f"set={s}|planner={v}" for s in "ABCDEFGH" for v in ("base", "it1", "it2", "it3", "it4", "llmv0", "llmv1")]
    return ["*"]


# the columns that identify a cell in each source table, and the columns the panel draws
CELLS = {
    "Fig2b_matrix_by_dataset.csv": (["dataset"], ["cells", "complete", "refused", "crash", "skipped"]),
    "Fig2c_refusal_conditions.csv": (["condition"], ["cells"]),
    "Fig3b_round_trips.csv": (["playbook"], ["steps", "statistics_compared", "plan_identical_after_round_trip", "layout_identical_after_round_trip",
                                              "outcomes_identical_engine_repeat", "outcomes_identical_round_trip", "statistics_identical_engine_repeat",
                                              "statistics_identical_round_trip", "statistics_max_relative_difference"]),
    "Fig3c_canvas_roundtrip.csv": (["plan", "session"], ["steps", "complete", "statistics_compared", "statistics_identical", "outcomes_equal",
                                                         "stream_equal_without_timing_and_key_order", "plan_equal_after_load", "layout_equal_after_load",
                                                         "server_keeps_posted", "edit_carried_exactly"]),
    "Fig4a_coverage.csv": (["paper"], ["analyses_in_methods", "planned_same", "planned_different_or_partial", "not_planned"]),
    "Fig4b_entities.csv": (["run", "tier"], ["values"]),
    "Fig4c_own_data.csv": (["statement"], ["in_the_paper", "reading", "platform_and_independent_values"]),
    "Fig4d_probes.csv": (["verdict", "source_schema", "column", "class", "target_schema", "tier"], ["returned"]),
    "Fig5a_repair_source.csv": (["iteration", "set"], ["refusals_before", "refusals_after", "exact_before", "exact_after", "open_refusal_failures_before", "fixed"]),
    "Fig5b_blind_sets.csv": (["iteration", "pool"], ["refusal_gained", "refusal_lost", "exact_gained", "exact_lost"]),
    "Fig5c_pools.csv": (["pool", "planner"], ["exact", "n_to_plan", "refusals_correct", "n_to_refuse"]),
    "Fig5d_paired.csv": (["pool", "before", "after", "endpoint"], ["difference_points", "ci_low", "ci_high"]),
    "Fig5e_decomposition.csv": (["set", "planner"], ["exact", "extra_only", "part_of_reference", "refused", "without_reference"]),
    "SuppFig3_cells.csv": (["set", "planner"], ["status", "exact", "n_to_plan", "refusals_correct", "n_to_refuse"]),
    "Fig1b_Fig2a_registry_fidelity.csv": (["category", "fidelity"], ["n_modules"]),
}

# columns that must be the sum of other columns of their row (a count the figure prints as parts and as a whole)
SUMS = {"Fig4a_coverage.csv": (["planned_same", "planned_different_or_partial", "not_planned"], "analyses_in_methods")}

# cells that are empty by construction, not by want of a measurement: the panel's rule says when (the text beside the panel says so too)
# (Fig. 4d: a probe ends in no hit or a miss when the resolver returns nothing at all, in a false or right hit when it returns a column)
STRUCTURAL_NA = {("Fig4d_probes.csv", "returned"): lambda r: r["verdict"] in ("no hit", "miss")}

# NA cells and what was decided about them: "annotated" (the text says so) or "escalated" (a measurement the authors may order).
# Key: source table, cell (as ``col=value`` joined by |), column.
NA_DISPOSITIONS: dict[tuple[str, str, str], tuple[str, str]] = {
}


def audit() -> dict:
    out = {"panels": {}, "n_na_without_disposition": 0, "n_record_cells_missing": 0, "n_rows_not_in_record": 0, "n_sum_mismatches": 0}
    for name, (key_cols, draw_cols) in CELLS.items():
        if not (SD / name).exists():
            out["panels"][name] = {"present": False}
            continue
        rs = rows(name)
        panel: dict = {"present": True, "n_rows": len(rs)}
        if key_cols:
            keys = ["|".join(f"{c}={r[c]}" for c in key_cols) for r in rs]
            rec = record_cells(name)
            if rec != ["*"]:
                panel["n_record_cells"] = len(rec)
                panel["record_cells_missing_from_table"] = sorted(set(rec) - set(keys))
                panel["rows_not_in_record"] = sorted(set(keys) - set(rec))
                out["n_record_cells_missing"] += len(panel["record_cells_missing_from_table"])
                out["n_rows_not_in_record"] += len(panel["rows_not_in_record"])
            na = []
            for k, r in zip(keys, rs):
                for c in draw_cols:
                    if r.get(c, "") in ("", "NA", "nan", "None"):
                        rule = STRUCTURAL_NA.get((name, c))
                        d = ("structural", "empty by the panel's rule: nothing is returned where the verdict is no hit or a miss") if rule and rule(r) else NA_DISPOSITIONS.get((name, k, c))
                        na.append({"cell": k, "column": c, "disposition": d[0] if d else None, "text": d[1] if d else None})
            if name in SUMS:
                parts, whole = SUMS[name]
                bad = [k for k, r in zip(keys, rs) if sum(int(r[c]) for c in parts) != int(r[whole])]
                panel["n_sum_mismatches"] = len(bad)
                panel["sum_mismatches"] = bad
                out["n_sum_mismatches"] += len(bad)
            panel["n_cells"] = len(keys) * len(draw_cols)
            panel["n_na"] = len(na)
            panel["na_cells"] = na
            out["n_na_without_disposition"] += sum(1 for x in na if x["disposition"] is None)
        out["panels"][name] = panel
    return out


def main() -> int:
    res = audit()
    (R / "figure_coverage_audit.json").write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n")
    for name, p in res["panels"].items():
        if not p.get("present"):
            print(f"{name}: MISSING")
            continue
        extra = f" | record cells {p.get('n_record_cells')}, missing {len(p.get('record_cells_missing_from_table', []))}, not in record {len(p.get('rows_not_in_record', []))}" if "n_record_cells" in p else ""
        print(f"{name}: {p['n_rows']} rows" + (f", {p['n_cells']} cells, {p['n_na']} NA" if "n_cells" in p else "") + extra)
        for x in p.get("na_cells", []):
            if x["disposition"] is None:
                print(f"    NA without disposition: {x['cell']} {x['column']}")
    print(f"NA cells without a disposition: {res['n_na_without_disposition']}; record cells missing from a source table: {res['n_record_cells_missing']}; rows not in the record: {res['n_rows_not_in_record']}; rows whose parts do not sum to their whole: {res['n_sum_mismatches']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
