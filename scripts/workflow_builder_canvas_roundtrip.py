"""The Workflow Builder round trip on plans drawn on the canvas, through the page's own Save and Load.

The record of the template round trip (results/v9/workflow_builder_equivalence.json) was made on playbook plans
instantiated by a script and saved through the API. This script measures the builder's own path: a browser
draws plans (bricks dragged from the palette, parameters typed in the panel, nodes moved), saves them with the
page's Save control, loads them with the page's Load control and saves them again; what the page posted the
second time is compared with what it posted the first time. One edit (a parameter, a moved node, a brick added)
is made after the first save and the third payload is compared with the first plus the edit. The loaded plan is
then run twice from the page's Run button on each of two sessions (the bundled Multi-omics demo and a second
dataset), and the two streams are compared step by step (outcome and headline statistics).

The browser part is the software repository's own test ``frontend/e2e/workflow_builder_canvas_roundtrip.spec.ts``
(run here with its record switched on); this script creates the sessions, runs that test, reads its records,
compares the runs and deletes the sessions. The stack is the no-key one; the login is the acceptance harness's
own classroom account.

Usage:  PYTHONPATH=<software snapshot>/scripts M2B_BASE_URL=http://localhost:8180 python3 scripts/workflow_builder_canvas_roundtrip.py \
            --frontend <software snapshot>/frontend --software-commit <commit>
Writes results/v9/workflow_builder_canvas_roundtrip.json.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import round_trip_x86 as rt  # noqa: E402  (same, worst)
import sample_data_acceptance as acc  # noqa: E402  (the harness's login, call and upload)

ROOT = Path(__file__).resolve().parents[1]
V9 = ROOT / "results" / "v9"
SOFTWARE = Path(__file__).resolve().parents[2]  # the software repository that holds the demo data
OUT = V9 / "workflow_builder_canvas_roundtrip.json"

SESSIONS = {
    # label: (name prefix, [(path under the software repository, file type)])
    "multi-omics": [("sample_data/multi-omics/Matched_microbes_abd_261.tsv", "microbiome"),
                    ("sample_data/multi-omics/Matched_metabolites_abd_261.txt", "metabolome"),
                    ("sample_data/multi-omics/Matched_metadata_261.tsv", "metadata")],
    "hmp2-ibd-multi-omics": [("sample_data/hmp2-ibd-multi-omics/HMP2_species.tsv", "microbiome"),
                             ("sample_data/hmp2-ibd-multi-omics/HMP2_metabolites.tsv", "metabolome"),
                             ("sample_data/hmp2-ibd-multi-omics/HMP2_metadata.tsv", "metadata")],
}


def make_session(label: str, files) -> str:
    name = f"rt-canvas-{label}-{int(time.time())}"
    status, sess = acc.call("POST", "/sessions", {"name": name})
    sid = (sess or {}).get("id") if isinstance(sess, dict) else None
    assert sid, (status, sess)
    for rel, ftype in files:
        p = SOFTWARE / rel
        acc.upload(sid, p.name, p.read_bytes(), ftype)
    return sid


def delete_session(sid: str) -> None:
    try:
        acc.call("DELETE", f"/sessions/{sid}")
    except Exception:
        pass


def without_elapsed(v, key_order: bool = False):
    """The stream with its timing fields (elapsed_time, timestamp) removed: what a run records apart from when it ran.
    The completion event's ``final_state_keys`` is an unordered list of the state keys a run wrote; its order follows the order in
    which parallel steps finished, so it is sorted before comparison unless ``key_order`` asks for the order to be kept."""
    if isinstance(v, dict):
        return {k: (sorted(x) if k == "final_state_keys" and isinstance(x, list) and not key_order else without_elapsed(x, key_order))
                for k, x in v.items() if k not in ("elapsed_time", "timestamp")}
    if isinstance(v, list):
        return [without_elapsed(x, key_order) for x in v]
    return v


def step_view(events: list) -> dict:
    """Per step: the outcome and, for a completed step, the headline statistics the stream carried."""
    out = {}
    for e in events:
        if e.get("event_type") in ("step_complete", "step_error") and e.get("step_id"):
            p = e.get("payload") or {}
            out[e["step_id"]] = {"module": p.get("module"), "outcome": e["event_type"],
                                 "summary": p.get("summary") if e["event_type"] == "step_complete" else None,
                                 "error": p.get("error"), "repair_attempted": p.get("repair_attempted"),
                                 "param_repairs": p.get("param_repairs")}
    return out


def compare_runs(record: dict) -> dict:
    res = {"per_session": {}}
    n_steps = n_complete = n_identical = n_compared = 0
    for label in [k for k in record["runs"] if k.endswith(":1") for k in [k[:-2]]]:
        r1, r2 = step_view(record["runs"].get(f"{label}:1", [])), step_view(record["runs"].get(f"{label}:2", []))
        same_outcome = r1.keys() == r2.keys() and all(r1[k]["outcome"] == r2[k]["outcome"] for k in r1)
        rows = []
        for k in sorted(set(r1) | set(r2)):
            a, b = r1.get(k), r2.get(k)
            row = {"id": k, "module": (a or b or {}).get("module"), "outcome_1": a and a["outcome"], "outcome_2": b and b["outcome"]}
            if a and b and a["outcome"] == b["outcome"] == "step_complete":
                row["summary_identical"] = rt.same(a["summary"], b["summary"])
                row["worst_relative_difference"] = rt.worst(a["summary"], b["summary"])
                n_identical += bool(row["summary_identical"])
                n_compared += 1
            rows.append(row)
        n_steps += len(r1)
        n_complete += sum(1 for v in r1.values() if v["outcome"] == "step_complete")
        e1, e2 = record["runs"].get(f"{label}:1", []), record["runs"].get(f"{label}:2", [])
        res["per_session"][label] = {"n_steps": len(r1), "n_complete": sum(1 for v in r1.values() if v["outcome"] == "step_complete"),
                                     "outcomes_equal": same_outcome, "stream_identical": record["runs"].get(f"{label}:same_stream"),
                                     "stream_identical_without_timing": json.dumps(without_elapsed(e1), sort_keys=True, default=str) == json.dumps(without_elapsed(e2), sort_keys=True, default=str),
                                     "differs_only_in_key_order": (json.dumps(without_elapsed(e1), sort_keys=True, default=str) == json.dumps(without_elapsed(e2), sort_keys=True, default=str))
                                                                   and json.dumps(without_elapsed(e1, True), sort_keys=True, default=str) != json.dumps(without_elapsed(e2, True), sort_keys=True, default=str),
                                     "steps": rows,
                                     "corrections": {k: (e.get("payload") or {}).get("param_corrections") for e in record["runs"].get(f"{label}:1", [])
                                                     if e.get("event_type") == "step_complete" and (e.get("payload") or {}).get("param_corrections")}}
    res.update({"n_steps": n_steps, "n_complete": n_complete, "n_statistics_compared": n_compared, "n_statistics_identical": n_identical,
                "n_streams_identical_without_timing": sum(1 for s in res["per_session"].values() if s["stream_identical_without_timing"]),
                "n_differ_only_in_key_order": sum(1 for s in res["per_session"].values() if s["differs_only_in_key_order"])})
    return res


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--frontend", required=True, help="the software snapshot's frontend directory (its Playwright install runs the test)")
    ap.add_argument("--software-commit", required=True)
    ap.add_argument("--playwright-only", action="store_true", help="reuse the sessions named in FRONTEND's environment instead of creating them")
    ap.add_argument("--records", default=None, help="a directory of the browser test's per-plan records: compare them again without running the browser")
    a = ap.parse_args()
    if a.records:
        records = {p.stem: json.loads(p.read_text()) for p in sorted(Path(a.records).glob("*.json"))}
        old = json.loads(OUT.read_text()) if OUT.exists() else {}
        plans = []
        for name, r in records.items():
            plans.append({"plan": name, "n_steps": len(r["A"]["payload"]["plan"]["steps"]),
                          "n_params_typed": sum(len(s["params"]) for s in r["A"]["payload"]["plan"]["steps"]),
                          "dependencies": sum(len(s["depends_on"]) for s in r["A"]["payload"]["plan"]["steps"]),
                          "identity": r["identity"], "stored_equals_posted": r["stored_equals_posted"], "edit": r["edit"],
                          "runs": compare_runs(r) if r.get("runs") else None,
                          "payloads": {"A": r["A"]["payload"], "B": r["B"]["payload"], "C": r["C"]["payload"]}})
        runs = {k: sum(p["runs"][k] for p in plans if p.get("runs")) for k in ("n_steps", "n_complete", "n_statistics_compared", "n_statistics_identical", "n_streams_identical_without_timing", "n_differ_only_in_key_order")}
        old.update({"plans": plans, "n_plans": len(plans), "n_identity": sum(1 for p in plans if p["identity"]["plan_equal"] and p["identity"]["layout_equal"]),
                    "n_edit_exact": sum(1 for p in plans if p["edit"]["expected_plan_equals"] and p["edit"]["expected_layout_equals"]), "runs": runs})
        old["_meta"]["recompared"] = time.strftime("%Y-%m-%d %H:%M:%S") + " from the browser test's per-plan records, without a new run: the completion event's key list is compared as a set"
        OUT.write_text(json.dumps(old, ensure_ascii=False, indent=1, default=str) + "\n")
        print(json.dumps({k: old[k] for k in ("n_plans", "n_identity", "n_edit_exact", "runs")}))
        return 0
    print("login:", acc.login(), flush=True)
    sids = {}
    if not a.playwright_only:
        for label, files in SESSIONS.items():
            sids[label] = make_session(label, files)
            print(f"session {label}: {sids[label]}", flush=True)
    tmp = Path(tempfile.mkdtemp(prefix="rt_canvas_"))
    origin = acc.BASE[: -len("/api/v1")]  # the page's origin; the test adds the API prefix itself
    env = dict(os.environ, E2E_BASE_URL=origin, WF_RT_SESSIONS=json.dumps(sids), WF_RT_OUT=str(tmp))
    t0 = time.time()
    try:
        proc = subprocess.run(["npx", "playwright", "test", "e2e/workflow_builder_canvas_roundtrip.spec.ts", "--workers=1"],
                              cwd=a.frontend, env=env, capture_output=True, text=True)
    finally:
        for sid in sids.values():
            delete_session(sid)
    tail = (proc.stdout + proc.stderr)[-6000:]
    print(tail, flush=True)
    records = {p.stem: json.loads(p.read_text()) for p in sorted(tmp.glob("*.json"))}
    plans = []
    for name, r in records.items():
        plans.append({"plan": name, "n_steps": len(r["A"]["payload"]["plan"]["steps"]),
                      "n_params_typed": sum(len(s["params"]) for s in r["A"]["payload"]["plan"]["steps"]),
                      "dependencies": sum(len(s["depends_on"]) for s in r["A"]["payload"]["plan"]["steps"]),
                      "identity": r["identity"], "stored_equals_posted": r["stored_equals_posted"], "edit": r["edit"],
                      "runs": compare_runs(r) if r.get("runs") else None,
                      "payloads": {"A": r["A"]["payload"], "B": r["B"]["payload"], "C": r["C"]["payload"]}})
    out = {"_meta": {"what": "plans drawn on the canvas, saved and loaded through the page's own controls: identity of what the page serializes, "
                             "one edit after the first save, and two runs of the loaded plan per session from the Run button",
                     "how": "frontend/e2e/workflow_builder_canvas_roundtrip.spec.ts of the software snapshot, run by this script with its record on; "
                            "the canvas draws no edge, so a drawn plan's steps have no dependencies",
                     "software_commit": a.software_commit, "stack": acc.BASE, "date": time.strftime("%Y-%m-%d %H:%M:%S"),
                     "playwright_exit": proc.returncode, "elapsed_s": round(time.time() - t0, 1), "sessions": list(SESSIONS)},
           "n_plans": len(plans), "n_identity": sum(1 for p in plans if p["identity"]["plan_equal"] and p["identity"]["layout_equal"]),
           "n_edit_exact": sum(1 for p in plans if p["edit"]["expected_plan_equals"] and p["edit"]["expected_layout_equals"]),
           "runs": {k: sum(p["runs"][k] for p in plans if p["runs"]) for k in ("n_steps", "n_complete", "n_statistics_compared", "n_statistics_identical", "n_streams_identical_without_timing", "n_differ_only_in_key_order")} if any(p["runs"] for p in plans) else None,
           "plans": plans}
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1, default=str) + "\n")
    print(json.dumps({k: out[k] for k in ("n_plans", "n_identity", "n_edit_exact", "runs")}), flush=True)
    for p in plans:
        if p["runs"]:
            for label, s in p["runs"]["per_session"].items():
                print(f"  {p['plan']:12s} {label:24s} steps {s['n_steps']} complete {s['n_complete']} outcomes_equal {s['outcomes_equal']} stream_identical {s['stream_identical']}", flush=True)
    return proc.returncode


if __name__ == "__main__":
    raise SystemExit(main())
