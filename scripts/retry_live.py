"""The executor's retry on the live stack: planted naming failures, the retry's records, and the result it gives.

No replay record shows the retry firing (no step of the paper plans failed on a name it controls), so the
eighth blind review asked for a measurement (R1-M2). This script plants the failures the retry's rule names, on a
session holding the bundled Multi-omics demo, and runs each planted step twice through the live endpoints: once
through ``POST /agent/preview`` (what the interface foresees) and once through ``POST /agent/execute`` (what
happens). For every step it records the retry's own records (``repair_attempted``, ``param_repairs``), and, where
the retry completed the step, runs the module a third time with the repaired parameters as the plan's own: the
retried run and the run of the repaired plan must give the same statistics.

The planted cases, fixed here before the runs (nine on the bundled Multi-omics demo):

  A   a reference level the data lacks            (metabolome_marker)      -> a correction, not a retry: the level is snapped
  A2  a reference level on a numeric grouping column (metabolome_marker)  -> the snapped level must be one the module finds
  B   one covariate the data lacks, one it holds  (adjusted_association)  -> the rule removes the first and keeps the second
  C   every covariate the data lacks              (adjusted_association)  -> the list falls to the module's default
  B2  as B, partial_mantel;  B3 as B, layer_association                        -> refused, then filtered with a record
  D   a grouping column that matches a role       (metabolome_marker)     -> a correction (role synonym), not a refusal
  D2  a grouping column the session lacks         (metabolome_marker)     -> refused; the rule never touches a grouping
  E   a failure that names nothing                (mantel_test)            -> refused; no retry

The first run of these cases (at software commit b042eae, 2026-12-29) found three defects, fixed in the next commit: the retry
removed a present covariate because the module's error listed it among the available columns (B); four modules dropped a
covariate the session lacked without a word (B2, B3); and the metabolome marker refused the reference level the executor
had chosen for a numeric grouping column (A2), the retry fired and failed. The record of the runs at af2b053 is the one kept
(`results/v9/retry_live.json`); the first run's record is described in the defect table of the Supplementary Information.

Usage:  PYTHONPATH=<software snapshot>/scripts M2B_BASE_URL=http://localhost:8180 python3 scripts/retry_live.py --software-commit <commit>
Writes results/v9/retry_live.json.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import round_trip_x86 as rt  # noqa: E402  (same)
import sample_data_acceptance as acc  # noqa: E402
import paper_plan_provenance as rep  # noqa: E402  (its reader of the execution stream)

ROOT = Path(__file__).resolve().parents[1]
V9 = ROOT / "results" / "v9"
SOFTWARE = Path(__file__).resolve().parents[2]
OUT = V9 / "retry_live.json"

FILES = [("sample_data/multi-omics/Matched_microbes_abd_261.tsv", "microbiome"),
         ("sample_data/multi-omics/Matched_metabolites_abd_261.txt", "metabolome"),
         ("sample_data/multi-omics/Matched_metadata_261.tsv", "metadata")]

# (case, module, parameters as written, the plan with the retry's repair applied, or None where the step must be refused)
# Fixed on 2026-12-29 before the runs at commit af2b053; cases A2, B, B2 and B3 are the ones whose first run (at b042eae)
# showed the defects the commit fixes (see the docstring).
CASES = [
    ("A", "metabolome_marker", {"group_column": "Group", "reference_group": "Nonexistent_level"},
     {"group_column": "Group", "reference_group": "High_bleeder"}),            # a correction, not a retry: the level is snapped
    ("A2", "metabolome_marker", {"group_column": "Day", "reference_group": "Low_bleeder"},
     {"group_column": "Day", "reference_group": "-21"}),                        # numeric grouping column: the snapped level is a string
    ("B", "adjusted_association", {"covariates": ["Age", "no_such_column"]}, {"covariates": ["Age"]}),
    ("C", "adjusted_association", {"covariates": ["no_such_a", "no_such_b"]}, {}),
    ("B2", "partial_mantel", {"covariates": ["Age", "no_such_column"], "n_permutations": 99}, {"covariates": ["Age"], "n_permutations": 99}),
    ("B3", "layer_association", {"group_column": "Group", "covariates": ["Age", "no_such_column"], "n_permutations": 99},
     {"group_column": "Group", "covariates": ["Age"], "n_permutations": 99}),
    ("D", "metabolome_marker", {"group_column": "No_such_group", "reference_group": "Low_bleeder"}, None),      # a role match, not a refusal
    ("D2", "metabolome_marker", {"group_column": "insulin_resistance", "reference_group": "Low_bleeder"}, None),
    ("E", "mantel_test", {"permutations": -5}, None),
]


def plan(module: str, params: dict) -> dict:
    return {"query": f"retry probe {module}", "n_steps": 1, "steps": [{"id": "s1", "module": module, "params": params, "depends_on": []}]}


def preview(sid: str, p: dict) -> dict:
    status, res = acc.call("POST", "/agent/preview", {"session_id": sid, "plan": p})
    assert status == 200, (status, res)
    return res["steps"][0]


def execute(sid: str, p: dict) -> list:
    """The SSE frames of one run, read as the replay script reads them."""
    return rep.stream(sid, p)


def step_events(events: list) -> dict:
    out = {"outcome": None, "error": None, "repair_attempted": None, "param_repairs": None, "param_corrections": None, "summary": None}
    for e in events:
        et, p = e.get("event_type"), e.get("payload") or {}
        if et == "step_complete":
            out.update(outcome="step_complete", summary=p.get("summary"), param_corrections=p.get("param_corrections"),
                       repair_attempted=p.get("repair_attempted"), param_repairs=p.get("param_repairs"))
        elif et == "step_error":
            out.update(outcome="step_error", error=p.get("error"), repair_attempted=p.get("repair_attempted"),
                       param_repairs=p.get("param_repairs"), repair_note=p.get("repair_note"))
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--software-commit", required=True)
    a = ap.parse_args()
    print("login:", acc.login(), flush=True)
    name = f"retry-live-{int(time.time())}"
    status, sess = acc.call("POST", "/sessions", {"name": name})
    sid = (sess or {}).get("id") if isinstance(sess, dict) else None
    assert sid, (status, sess)
    for rel, ftype in FILES:
        p_ = SOFTWARE / rel
        acc.upload(sid, p_.name, p_.read_bytes(), ftype)
    rows = []
    try:
        for case, module, params, repaired in CASES:
            p = plan(module, params)
            pre = preview(sid, p)
            run = step_events(execute(sid, p))
            row = {"case": case, "module": module, "params": params,
                   "preview": {"refusal": pre.get("refusal"), "corrections": pre.get("corrections")},
                   "run": run}
            if repaired is not None and run["outcome"] == "step_complete":
                direct = step_events(execute(sid, plan(module, repaired)))
                row["repaired_plan"] = {"params": repaired, "run": direct,
                                        "statistics_identical": rt.same(run["summary"], direct["summary"]),
                                        "worst_relative_difference": rt.worst(run["summary"], direct["summary"])}
            rows.append(row)
            print(f"{case:3s} {module:22s} preview refusal={bool(pre.get('refusal'))} run={run['outcome']} "
                  f"repair={run['repair_attempted']} repairs={run['param_repairs']} "
                  f"{'identical=' + str(row.get('repaired_plan', {}).get('statistics_identical')) if 'repaired_plan' in row else ''}", flush=True)
    finally:
        try:
            acc.call("DELETE", f"/sessions/{sid}")
        except Exception:
            pass
    fired = [r for r in rows if r["run"]["param_repairs"] or r["run"]["repair_attempted"]]
    refused_without_retry = [r for r in rows if r["run"]["outcome"] == "step_error" and not (r["run"]["param_repairs"] or r["run"]["repair_attempted"])]
    corrected = [r for r in rows if r["run"]["param_corrections"]]
    preview_agrees = [r for r in rows if (r["preview"]["refusal"] is not None) == (r["run"]["outcome"] == "step_error" and not (r["run"]["param_repairs"] or r["run"]["repair_attempted"]))]
    out = {"_meta": {"what": "planted naming failures run through the live preview and execution endpoints, with the retry's records "
                             "and the retried result compared with the run of the repaired plan",
                     "how": "POST /agent/preview then POST /agent/execute per case on one session holding the bundled Multi-omics demo; "
                            "cases A-E fixed in the script before the runs",
                     "software_commit": a.software_commit, "stack": acc.BASE, "date": time.strftime("%Y-%m-%d %H:%M:%S")},
           "n_cases": len(rows), "n_retry_fired": len(fired), "n_refused_without_retry": len(refused_without_retry),
           "n_retried_identical_to_repaired_plan": sum(1 for r in fired if r.get("repaired_plan", {}).get("statistics_identical")),
           "n_with_a_correction": len(corrected), "n_preview_refusal_matches_run": len(preview_agrees),
           "cases": rows}
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1, default=str) + "\n")
    print(json.dumps({k: out[k] for k in ("n_cases", "n_retry_fired", "n_refused_without_retry", "n_retried_identical_to_repaired_plan")}), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
