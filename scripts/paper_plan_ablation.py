"""What the reconciling layer changes in an analysis: the frozen paper plans run with their parameters as written.

Round-4 review (R1-M1): no measurement in the paper showed the reliability layer changing what happens
to an analysis. This script runs every analysis step of the five replays of the paper plans (the four
frozen plans on the bundled gingival cohort; the IBD plan on the HMP2/IBDMDB tables) twice, inside the
backend container, with the session's data loaded by the platform's own loader:

- reconciled: the step as the executor runs it (parameters normalised against the session by name,
  then by role; the corrections recorded);
- as written: the same step with the executor's parameter normalisation replaced by a no-op for that
  run, so every parameter value, including the data layer a step names, reaches the module exactly as
  the plan has it; the tables are wired by the module's declared inputs exactly as in the reconciled
  run, and the missing-table refusal applies in both. (The executor's ``kwargs_override`` path, tried
  first, is not a faithful literal mode: it leaves the generic feature table unwired.)

Steps that summarise other steps (the report, the validation plan) and steps that read other steps'
results (the KEGG pathway step) are left out: run alone they have nothing to summarise. Each step runs
alone, so a step the recorded replay did not reach is run here too, on the session's uploaded tables and
not on an upstream step's output.

The outcome of a run is read as the live execution path reads it (``WorkflowExecutor._execute_step_with_events``):
an exception, an error the module returned in its result, or a validation report that finds the data
unusable is a refusal, recorded as its text; anything else is complete. The retry after a failure is not
applied in either run (no replay step triggered it). The record of round 4 read the executor's outer
object for "error" instead of the module's result and counted such steps as complete (round-5 review,
R2-M6).

Two modes, one file. On the host:

    M2B_BASE_URL=http://localhost:8180 python3 scripts/paper_plan_ablation.py

creates a session per run on the no-key stack (uploads through the real endpoint, as the replay
driver does), copies itself and the plan into the backend container, runs the in-container mode there
and collects the result into results/paper_plan_ablation.json. In the container:

    python3 paper_plan_ablation.py --in-container /tmp/ablation_job.json /tmp/ablation_out.json

reads the job (session identifier and steps) and writes the per-step outcomes.
"""
from __future__ import annotations

import json
import os
import math
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOFTWARE = Path("/Users/macstudio/Downloads/meta2banalyst")
FIXTURES = SOFTWARE / "backend" / "tests" / "fixtures" / "paper_plans"
OUT = ROOT / "results" / "paper_plan_ablation.json"
CONTAINER = "meta2banalyst-nokey-backend-1"
RUNS = [("huang2021_mbio", "huang2021_261"), ("lloydprice2019_ibd", "huang2021_261"), ("zhou2019_prediabetes", "huang2021_261"),
        ("shibl2025_oral_obesity", "huang2021_261"), ("lloydprice2019_ibd", "hmp2_ibdmdb")]

# steps that summarise or read other steps' results: nothing to compare when run alone
SUMMARY_OR_UPSTREAM = ("report_generator", "validation_plan", "pathway_kegg")


def fingerprint(res) -> dict:
    """A digest per top-level key of a module's result: tables by shape and values, plots and scalars by their JSON.

    Many modules return no ``statistics`` at all (tables and plots only), so comparing statistics alone
    would call two different results identical; the whole result is compared instead.
    """
    import hashlib

    import numpy as np
    import pandas as pd

    def digest(obj) -> str:
        h = hashlib.md5()
        if isinstance(obj, pd.DataFrame):
            h.update(f"DataFrame{obj.shape}".encode())
            num = obj.to_numpy(dtype=float, na_value=np.nan) if obj.shape[0] and obj.shape[1] and obj.dtypes.map(lambda t: getattr(t, "is_numeric_dtype", False) or str(t).startswith(("float", "int"))).all() else None
            h.update(np.ascontiguousarray(num).tobytes() if num is not None else obj.to_csv().encode())
            h.update("|".join(map(str, obj.columns)).encode())
            h.update("|".join(map(str, obj.index)).encode())
        elif isinstance(obj, np.ndarray):
            h.update(f"ndarray{obj.shape}".encode())
            h.update(np.ascontiguousarray(obj).tobytes())
        else:
            h.update(json.dumps(obj, sort_keys=True, default=str).encode())
        return h.hexdigest()[:16]

    if not isinstance(res, dict):
        return {"_result": digest(res)}
    # timing keys are not part of a result's identity
    return {str(k): digest(v) for k, v in res.items() if k != "param_corrections" and "elapsed" not in str(k).lower() and str(k).lower() not in ("time", "runtime", "runtime_seconds", "duration")}


def same(a, b) -> bool:
    """Equality of two JSON-like results, NaN equal to NaN, floats to the last bit."""
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    if isinstance(a, float) and isinstance(b, float):
        return (math.isnan(a) and math.isnan(b)) or a == b
    return a == b


def in_container(job_path: str, out_path: str) -> None:
    import asyncio

    from app.agent.executor import WorkflowExecutor
    from app.agent.planner import PlanStep
    from app.api.routes.agent import _load_session_data
    from app.database import SessionLocal

    job = json.loads(Path(job_path).read_text())
    db = SessionLocal()
    try:
        microbiome_df, metabolome_df, metadata_df = _load_session_data(job["session_id"], db)
    finally:
        db.close()

    async def run(step: PlanStep, literal: bool):
        ex = WorkflowExecutor(session_id=job["session_id"])
        ex.set_session_data(microbiome_df, metabolome_df, metadata_df)
        if literal:
            # the parameter normalisation is the reconciling layer: a step run as written skips it and nothing else
            ex._normalize_step_params = lambda _step, _kwargs: []
        t0 = time.time()
        try:
            outer = await ex._execute_step(step)
        except Exception as e:  # the executor's own refusal (a missing column or table, raised before the module runs): recorded as the text
            return {"outcome": "error", "error": f"{type(e).__name__}: {e}"[:600], "elapsed_s": round(time.time() - t0, 2)}
        # ``_execute_step`` returns the module's result under "result" with the corrections beside it. The outcome is
        # read as the live execution path reads it (``_execute_step_with_events``; the retry, which no replay step
        # triggered, is not applied in either run): an error the module returned in its result, or a validation
        # report that finds the data unusable, is a failure. (The record of round 4 read the outer object for
        # "error" and counted such steps as complete: round-5 review, R2-M6.)
        res = outer.get("result")
        corrections = outer.get("param_corrections") or []
        elapsed = round(time.time() - t0, 2)
        if isinstance(res, dict) and res.get("error"):
            return {"outcome": "error", "error": f"{step.module} returned an error: {res['error']}"[:600], "elapsed_s": elapsed}
        blocking = ex._blocking_failure(step, res)
        if blocking:
            return {"outcome": "error", "error": str(blocking)[:600], "elapsed_s": elapsed}
        return {"outcome": "complete", "statistics": res.get("statistics") if isinstance(res, dict) else None,
                "result_keys": sorted(res.keys()) if isinstance(res, dict) else [], "elapsed_s": elapsed,
                "param_corrections": corrections, "fingerprint": fingerprint(res)}

    async def main_async():
        rows = []
        for st in job["steps"]:
            step = PlanStep(**st)
            row = {"id": step.id, "module": step.module, "params_as_written": {k: v for k, v in (step.params or {}).items()}}
            if step.module in SUMMARY_OR_UPSTREAM:
                row.update({"skipped": "summarises or reads other steps' results"})
                rows.append(row)
                continue
            rec = await run(step, literal=False)
            lit = await run(step, literal=True)
            row["reconciled"] = {k: v for k, v in rec.items() if k not in ("result_keys", "fingerprint")}
            row["result_keys"] = rec.get("result_keys")
            row["as_written"] = {k: v for k, v in lit.items() if k not in ("result_keys", "param_corrections", "fingerprint")}
            if rec["outcome"] == "complete" and lit["outcome"] == "complete":
                row["result_identical"] = rec.get("fingerprint") == lit.get("fingerprint")
                row["result_keys_differing"] = sorted(k for k in set(rec.get("fingerprint") or {}) | set(lit.get("fingerprint") or {})
                                                      if (rec.get("fingerprint") or {}).get(k) != (lit.get("fingerprint") or {}).get(k))
            rows.append(row)
        return rows

    out = {"session_id": job["session_id"], "plan": job["plan"], "dataset": job["dataset"], "date": time.strftime("%Y-%m-%d %H:%M:%S"),
           "metadata_columns": list(metadata_df.columns) if metadata_df is not None else None, "steps": asyncio.run(main_async())}
    Path(out_path).write_text(json.dumps(out, ensure_ascii=False, indent=1, default=str))
    print(f"{job['plan']}@{job['dataset']}: {len(out['steps'])} steps")


def container_code(commit: str) -> dict:
    """Which code the container ran: its backend/app against a snapshot of the release commit, file by file."""
    snap = Path(f"/tmp/m2b_dev/snap_{commit[:7]}/backend/app")
    if not snap.exists():
        return {"commit": commit, "files_compared": 0, "files_differing": None, "note": "snapshot of the release commit not available on this host"}
    listed = subprocess.run(["docker", "exec", CONTAINER, "sh", "-c", "cd /app/app && find . -name '*.py' -not -path '*/__pycache__/*' | sort | xargs md5sum"],
                            capture_output=True, text=True).stdout
    inside = {line.split()[1]: line.split()[0] for line in listed.splitlines() if line.strip()}
    outside = {"./" + str(f.relative_to(snap)): subprocess.run(["md5", "-q", str(f)], capture_output=True, text=True).stdout.strip()
               for f in sorted(snap.rglob("*.py")) if "__pycache__" not in str(f)}
    diffs = sorted(k for k in set(inside) | set(outside) if inside.get(k) != outside.get(k))
    return {"commit": commit, "files_compared": len(set(inside) | set(outside)), "files_differing": diffs}


def on_host() -> None:
    # the replay driver and the acceptance harness live in the software repository's scripts/
    sys.path.insert(0, str(SOFTWARE / "scripts"))
    import sample_data_acceptance as acc
    from paper_plan_provenance import DATASETS, SAMPLE

    runs = []
    commit = subprocess.run(["git", "-C", str(SOFTWARE), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    dirty = subprocess.run(["git", "-C", str(SOFTWARE), "status", "--porcelain", "--", "backend/app"], capture_output=True, text=True).stdout
    dirty_files = [line[3:].strip() for line in dirty.splitlines() if line.strip()]   # the first line's leading blank is the status column
    # A file another session is editing in the same working tree may be named here (ABLATION_ALLOW_UNCOMMITTED, comma-separated);
    # it is then recorded in the record's _meta. The container's code is compared with the commit's snapshot, not with the working tree.
    allowed = {x.strip() for x in os.environ.get("ABLATION_ALLOW_UNCOMMITTED", "").split(",") if x.strip()}
    if set(dirty_files) - allowed:
        sys.exit("the software repository's backend/app has uncommitted changes; the record names a commit, so commit first: "
                 + ", ".join(sorted(set(dirty_files) - allowed)))
    code = container_code(commit)       # before any upload: the comparison must not depend on the stack's quota
    # the acceptance harness's own login: the documented classroom account
    _s, _r = acc.call("POST", "/auth/login", {"username": "student01", "password": "Meta2b-2026"})
    acc.TOKEN = _r.get("token")
    assert acc.TOKEN, ("login failed on the no-key stack", _s)
    for plan_name, dataset in RUNS:
        fixture = json.loads((FIXTURES / f"{plan_name}.json").read_text())
        status, sess = acc.call("POST", "/sessions", {"name": f"ablation-{plan_name}@{dataset}"})
        sid = (sess or {}).get("id")
        assert sid, (status, sess)
        try:
            for rel, ftype in DATASETS[dataset]:
                path = SAMPLE / rel
                acc.upload(sid, path.name, path.read_bytes(), ftype)
            job = {"session_id": sid, "plan": plan_name, "dataset": dataset, "steps": fixture["steps"]}
            subprocess.run(["docker", "cp", str(Path(__file__).resolve()), f"{CONTAINER}:/tmp/paper_plan_ablation.py"], check=True)
            (Path("/tmp") / "m2b_ablation_job.json").write_text(json.dumps(job))
            subprocess.run(["docker", "cp", "/tmp/m2b_ablation_job.json", f"{CONTAINER}:/tmp/ablation_job.json"], check=True)
            subprocess.run(["docker", "exec", "-e", "PYTHONDONTWRITEBYTECODE=1", CONTAINER, "python", "/tmp/paper_plan_ablation.py",
                            "--in-container", "/tmp/ablation_job.json", "/tmp/ablation_out.json"], check=True)
            subprocess.run(["docker", "cp", f"{CONTAINER}:/tmp/ablation_out.json", "/tmp/m2b_ablation_out.json"], check=True)
            rec = json.loads(Path("/tmp/m2b_ablation_out.json").read_text())
            rec["fixture_note"] = fixture.get("note")
            runs.append(rec)
            Path("/tmp/m2b_ablation_out.json").unlink()
        finally:
            # the account's storage quota is finite: the session and its uploads are removed once the record is held
            acc.call("DELETE", f"/sessions/{sid}")
    OUT.write_text(json.dumps({"_meta": {
        "what": "every analysis step of the five replays run twice inside the backend container: reconciled (as the executor runs it) and as written "
                "(the executor's parameter normalisation replaced by a no-op for that run; tables wired by the module's declared inputs as in the reconciled run)",
        "container": CONTAINER, "software_commit": commit,
        "uncommitted_in_software_tree": dirty_files,
        "container_code": "the backend/app tree of the no-key backend container, compared file by file (md5) with the snapshot of the commit the "
                          "evidence of the paper was taken at; the comparison is recorded in container_code_identical_to",
        "outcome_rule": "read as the live execution path reads a step (_execute_step_with_events, without the retry): an exception, an error the module "
                        "returned in its result, or a validation report that finds the data unusable is a refusal; anything else is complete",
        "container_code_identical_to": code, "left_out": list(SUMMARY_OR_UPSTREAM), "date": time.strftime("%Y-%m-%d %H:%M:%S")}, "runs": runs}, ensure_ascii=False, indent=1, default=str))
    print("wrote", OUT)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--in-container":
        in_container(sys.argv[2], sys.argv[3])
    else:
        on_host()
