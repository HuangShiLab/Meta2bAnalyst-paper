"""Determinism of the engine before and after the fixes of 28 December 2026.

Two probes, each run inside the backend image twice: once with the
application tree of the commit before the fixes and once with the shipped
tree.

1. Procrustes. The same fit, five times, on the bundled multi-omics cohort.
   Before, the ordination inside the fit drew unseeded starting vectors and
   the statistic moved between runs; after, the five runs are identical to
   the last bit.
2. Event stream. A plan whose step returns an ANOVA table with empty cells,
   executed through the real route with a stand-in executor, every frame
   parsed the way a browser parses it. Before, the frame that carries the
   empty cells holds a bare NaN token the browser rejects; after, none does.

    python3 scripts/v9_determinism_before_after.py --software /path/to/Meta2bAnalyst \
        --before <commit before the fixes> --after <shipped commit>

Writes results/v9/determinism_before_after.json.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
V9 = ROOT / "results" / "v9"
IMAGE = "meta2banalyst-backend:local"
PATHS = ["backend/app", "sample_data/multi-omics"]

PROCRUSTES = r'''
import json, struct, sys
sys.path.insert(0, "/app")
import pandas as pd
from app.services.cross_omics import run_procrustes

sd = "/sd/sample_data/multi-omics/"
mb = pd.read_csv(sd + "Matched_microbes_abd_261.tsv", sep="\t", index_col=0)
mt = pd.read_csv(sd + "Matched_metabolites_abd_261.txt", sep="\t", index_col=0)
vals = [float(run_procrustes(mb, mt, n_permutations=0)["m2"]) for _ in range(5)]
print(json.dumps({"m2": vals, "identical": len({struct.pack(">d", v) for v in vals}) == 1}))
'''

# the stand-in executor and the request are those of backend/tests/test_sse_json.py
STREAM = r'''
import json, math, os, re, sys, tempfile
os.environ.setdefault("AUTH_REQUIRED", "false")
sys.path.insert(0, "/app")
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database import Base, get_db
from app.main import app
import app.api.routes.agent as agent_routes
from app.agent.executor import ExecutionEvent
from app.services import llm_client as lc

lc.get_llm_client().api_key = None
lc.get_llm_client()._available = False

with tempfile.NamedTemporaryFile(suffix=".db", delete=False) as f:
    db_path = f.name
engine = create_engine(f"sqlite:///{db_path}", connect_args={"check_same_thread": False})
Base.metadata.create_all(bind=engine)
session = sessionmaker(bind=engine)()


def override_get_db():
    try:
        yield session
    finally:
        pass


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


class NaNStatisticsExecutor:
    def __init__(self, session_id):
        pass

    def set_session_data(self, *args):
        pass

    async def execute(self, plan):
        yield ExecutionEvent(event_type="plan_accepted", payload={"plan": {"n_steps": len(plan.steps)}})
        yield ExecutionEvent(event_type="step_complete", step_id="s1", payload={
            "module": "permanova_strata",
            "summary": {"statistics": {"aov_table": [{"term": "Group", "F": 3.9, "Pr(>F)": 1.0},
                                                      {"term": "Residual", "F": math.nan, "Pr(>F)": math.nan}]}}})
        yield ExecutionEvent(event_type="complete", payload={"results": {"s1": "completed"}})


agent_routes.WorkflowExecutor = NaNStatisticsExecutor
agent_routes._load_session_data = lambda session_id, db: (None, None, None)

resp = client.post("/api/v1/agent/execute", json={
    "session_id": "any", "query": "strict frames",
    "plan": {"steps": [{"id": "s1", "module": "data_validator", "params": {}, "depends_on": []}]},
})
frames = [line for line in resp.text.split("\n\n") if line.startswith("data: ")]


def strict(frame):
    return json.loads(frame[len("data: "):], parse_constant=lambda c: (_ for _ in ()).throw(ValueError(c)))


rejected = 0
for frame in frames:
    try:
        strict(frame)
    except ValueError:
        rejected += 1
print(json.dumps({"status": resp.status_code, "frames": len(frames),
                  "frames_the_browser_rejects": rejected,
                  "non_json_tokens": sorted(set(re.findall(r"(?<![\w\"])(?:-?Infinity|NaN)(?![\w\"])", resp.text)))}))
'''


def checkout(software: Path, commit: str, where: Path) -> Path:
    """The application tree of a commit, extracted from git (no working-tree copy)."""
    where.mkdir(parents=True)
    with (where / "tree.tar").open("wb") as fh:
        subprocess.run(["git", "-C", str(software), "archive", commit, *PATHS], check=True, stdout=fh)
    with tarfile.open(where / "tree.tar") as tf:
        tf.extractall(where / "tree", filter="data")
    return where / "tree"


def probe(tree: Path, text: str, work: Path) -> dict:
    """Run one probe inside the image with this tree's application code only."""
    work.mkdir(parents=True, exist_ok=True)
    script = work / "probe.py"
    script.write_text(text)
    res = subprocess.run(["docker", "run", "--rm", "--network", "none", "-w", "/app",
                          "-e", "PYTHONDONTWRITEBYTECODE=1", "-e", "AUTH_REQUIRED=false",
                          "-v", f"{tree}/backend/app:/app/app:ro", "-v", f"{tree}/sample_data:/sd/sample_data:ro",
                          "-v", f"{script}:/probe.py:ro", "--entrypoint", "python", IMAGE, "-I", "/probe.py"],
                         check=False, capture_output=True, text=True)
    lines = [l for l in res.stdout.splitlines() if l.startswith("{")]
    if res.returncode != 0 or not lines:
        return {"error": (res.stderr or res.stdout)[-600:]}
    return json.loads(lines[-1])


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--software", required=True)
    ap.add_argument("--before", required=True, help="commit before the fixes")
    ap.add_argument("--after", required=True, help="the shipped commit")
    a = ap.parse_args()
    software = Path(a.software).resolve()
    out = {"_meta": {"software_before": a.before, "software_after": a.after,
                     "procrustes": "app.services.cross_omics.run_procrustes(genus table, metabolite table, n_permutations=0) on the bundled multi-omics cohort; five fits per tree; m2 compared bit for bit",
                     "event_stream": "POST /api/v1/agent/execute through the real route with a stand-in executor whose step returns an ANOVA table with empty cells (the test of backend/tests/test_sse_json.py); every frame parsed as a browser parses it"},
           "procrustes": {}, "event_stream": {}}
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        for label, commit in (("before", a.before), ("after", a.after)):
            tree = checkout(software, commit, tmp / label)
            if not list((tree / "sample_data" / "multi-omics").glob("Matched_*")):
                sys.exit(f"{commit}: sample_data/multi-omics is not in the archive")
            out["procrustes"][label] = probe(tree, PROCRUSTES, tmp / f"probe_procrustes_{label}")
            out["event_stream"][label] = probe(tree, STREAM, tmp / f"probe_stream_{label}")
    out["verdict"] = {
        "procrustes_identical_before": out["procrustes"]["before"].get("identical"),
        "procrustes_identical_after": out["procrustes"]["after"].get("identical"),
        "frames_rejected_before": out["event_stream"]["before"].get("frames_the_browser_rejects"),
        "frames_rejected_after": out["event_stream"]["after"].get("frames_the_browser_rejects"),
    }
    V9.mkdir(parents=True, exist_ok=True)
    (V9 / "determinism_before_after.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: out[k] for k in ("procrustes", "event_stream", "verdict")}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
