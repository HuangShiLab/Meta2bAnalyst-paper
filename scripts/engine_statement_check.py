"""Which modules state in their result what computed it.

The manuscript said that every result states its engine (round-5 review, R2-m6 asked what the field holds for a
module without a fidelity record). The matrix record keeps only a summary of each result, so this script runs
every module once more, on one dataset on which the matrix recorded it complete, through the same driver and
the same parameters, and searches the whole result for an engine statement: a key named ``engine``,
``r_engine_used``, ``is_approximation`` or ``fidelity`` at any depth, a ``provenance`` record carrying one of
them, or a string value in the form of an engine identifier (``R::``, ``python::``, ``python-approx::``).

Run inside the backend image with the release commit mounted read-only, after the machine is otherwise idle:

    docker run --rm --network none -w /app -e AUTH_REQUIRED=false -e DATABASE_URL=sqlite:////work/matrix.db \
        -e UPLOAD_DIR=/work/uploads -e LOG_DIR=/work/logs -e PYTHONDONTWRITEBYTECODE=1 -e REPO_SCRIPTS=/repo-scripts \
        -v <work>:/work -v <out>:/out -v <paper>/scripts/engine_statement_check.py:/paper/engine_statement_check.py:ro \
        -v <snapshot>/backend/app:/app/app:ro -v <snapshot>/backend/examples:/examples:ro \
        -v <snapshot>/sample_data:/data:ro -v <snapshot>/scripts:/repo-scripts:ro meta2banalyst-backend:local \
        python -u /paper/engine_statement_check.py --sample-data /data --work /work --examples-dir /examples \
        --matrix <software repo>/docs/validation/sample_data_modules/matrix.json --out /out/engine_statement.json

Writes one JSON file: per module, the dataset it ran on, the outcome, whether an engine statement was found and
where, and the value.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from pathlib import Path
from typing import Any

sys.path.insert(0, os.environ.get("REPO_SCRIPTS", "/repo-scripts"))
import sample_data_module_matrix as mx  # noqa: E402  (the driver: its sessions, parameters and plan construction)

STATEMENT_KEYS = ("engine", "r_engine_used", "is_approximation", "fidelity")
ENGINE_ID = re.compile(r"^(R::|python::|python-approx::|external-mcp::)")


def find(obj: Any, path: str = "") -> list[dict]:
    """Every engine statement in a result, with its path."""
    out = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            p = f"{path}.{k}" if path else str(k)
            if k in STATEMENT_KEYS and not isinstance(v, (dict, list)) and v not in (None, "", {}):
                out.append({"path": p, "value": str(v)[:120]})
            elif k == "provenance" and isinstance(v, dict):
                for kk in ("engine", "fidelity", "reference"):
                    if v.get(kk):
                        out.append({"path": f"{p}.{kk}", "value": str(v[kk])[:120]})
            out.extend(find(v, p))
    elif isinstance(obj, list):
        for i, v in enumerate(obj[:50]):
            out.extend(find(v, f"{path}[{i}]"))
    elif isinstance(obj, str) and ENGINE_ID.match(obj):
        out.append({"path": path, "value": obj[:120]})
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sample-data", required=True)
    ap.add_argument("--work", required=True)
    ap.add_argument("--examples-dir", required=True)
    ap.add_argument("--matrix", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--modules", help="comma-separated subset (default: every module)")
    a = ap.parse_args()
    os.environ.setdefault("AUTH_REQUIRED", "false")
    from app.agent.executor import WorkflowExecutor
    from app.agent.module_registry import MODULE_REGISTRY
    from app.agent.planner import ExecutionPlan, PlanStep
    from app.api.routes.agent import _load_session_data
    from app.database import SessionLocal

    matrix = json.loads(Path(a.matrix).read_text())
    complete = {}
    for cell in matrix:
        if cell.get("status") == "complete":
            complete.setdefault(cell["module"], []).append(cell["dataset"])
    mx.cmd_setup(Path(a.sample_data), Path(a.work), Path(a.examples_dir))
    sessions = json.loads((Path(a.work) / "sessions.json").read_text())
    # one dataset per module: the multi-omics demo where it completed there, else the first dataset on which it did
    order = ["multi-omics", "microbiome", "metabolome", "multi-site-multi-omics", "hmp2-ibd-multi-omics", "metacardis-cardiometabolic",
             "crc-shotgun", "2brad-m-example", "humann3-page-example"]
    want = (a.modules.split(",") if a.modules else sorted(MODULE_REGISTRY))
    rows = {}
    out_path = Path(a.out)
    for i, module in enumerate(want, 1):
        ds = [d for d in order if d in complete.get(module, [])]
        row = {"module": module, "datasets_complete_in_matrix": complete.get(module, [])}
        if not ds:
            row.update({"ran": False, "note": "no completed cell in the matrix"})
            rows[module] = row
            continue
        dataset = ds[0]
        db = SessionLocal()
        try:
            microbiome_df, metabolome_df, metadata_df = _load_session_data(sessions[dataset], db)
        finally:
            db.close()
        executor = WorkflowExecutor(session_id=sessions[dataset])
        executor.set_session_data(microbiome_df, metabolome_df, metadata_df)
        params = mx.build_params(module, dataset, metadata_df)
        steps = [PlanStep(id="step1_validate", module="data_validator", params={}, depends_on=[]),
                 PlanStep(id="s_target", module=module, params=params, depends_on=["step1_validate"])]
        plan = ExecutionPlan(query=f"engine statement: {module} on {dataset}", steps=steps, estimated_time="")
        t0 = time.time()
        status, error = "unknown", ""
        try:
            for ev in mx._drive(executor, plan):
                if ev.step_id == "s_target":
                    payload = ev.payload if isinstance(ev.payload, dict) else {}
                    if ev.event_type == "step_complete":
                        status = "complete"
                    elif ev.event_type in ("step_error", "step_skipped"):
                        status, error = ev.event_type[5:], str(payload.get("error", payload.get("reason", "")))[:300]
        except Exception as e:  # noqa: BLE001
            status, error = "exception", f"{type(e).__name__}: {str(e)[:300]}"
        row.update({"ran": True, "dataset": dataset, "status": status, "error": error, "elapsed_s": round(time.time() - t0, 1)})
        if status == "complete" and "s_target" in executor.state:
            found = find(executor.state["s_target"])
            # drop the plot data from the search: a figure's key named "engine" would not be a statement of the module's
            found = [f for f in found if ".plot" not in f["path"] and not f["path"].startswith("plot")]
            row.update({"states_engine": bool(found), "statements": found[:8]})
        rows[module] = row
        print(f"[{i}/{len(want)}] {module:30s} {dataset:26s} {status:10s} engine statement: {row.get('states_engine')}", flush=True)
        out_path.write_text(json.dumps({"_meta": {"rule": "a key named engine, r_engine_used, is_approximation or fidelity at any depth of the result, a provenance record carrying engine or fidelity, or a string value in the form of an engine identifier; plot data excluded",
                                                  "how": "every module run once more through the matrix driver's own session loading, parameters and plan, on one dataset on which the matrix recorded it complete"},
                                         "modules": rows}, ensure_ascii=False, indent=1, default=str))
    n_ran = sum(1 for r in rows.values() if r.get("status") == "complete")
    n_state = sum(1 for r in rows.values() if r.get("states_engine"))
    print(f"{n_state} of {n_ran} modules that completed state an engine; {len(rows)} modules in all")
    return 0


if __name__ == "__main__":
    sys.exit(main())
