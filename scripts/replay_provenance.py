"""Provenance of the live replays of the frozen paper plans: which code ran them, when, and on which stack.

The replay records (``<plan>@<dataset>.json``, written by ``scripts/paper_plan_provenance.py`` of the software
repository through the execution endpoint of a running stack) carry their date but not the commit of the stack. This
script writes a sidecar record: for the backend container of the stack that ran them, its ``backend/app`` tree compared
file by file (md5) with a ``git archive`` snapshot of the release commit, and the dates of the records.

    python3 scripts/replay_provenance.py --container meta2banalyst-nokey-backend-1 --commit <sha> \
        --snapshot /tmp/m2b_dev/snap_<prefix> --stack "<description of the stack>"

Run after the replays and before the stack is changed. Writes results/paper_plan_provenance/REPLAY_PROVENANCE.json.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PP = ROOT / "results" / "paper_plan_provenance"
RECORDS = ["huang2021_mbio@huang2021_261", "lloydprice2019_ibd@huang2021_261", "zhou2019_prediabetes@huang2021_261",
           "shibl2025_oral_obesity@huang2021_261", "lloydprice2019_ibd@hmp2_ibdmdb"]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--container", required=True)
    ap.add_argument("--commit", required=True)
    ap.add_argument("--snapshot", required=True, help="directory holding backend/app of a git-archive snapshot of the commit")
    ap.add_argument("--stack", required=True)
    a = ap.parse_args()
    snap = Path(a.snapshot) / "backend" / "app"
    listed = subprocess.run(["docker", "exec", a.container, "sh", "-c", "cd /app/app && find . -name '*.py' -not -path '*/__pycache__/*' | sort | xargs md5sum"],
                            capture_output=True, text=True).stdout
    inside = {line.split()[1].lstrip("./"): line.split()[0] for line in listed.splitlines() if line.strip()}
    outside = {str(f.relative_to(snap)): subprocess.run(["md5", "-q", str(f)], capture_output=True, text=True).stdout.strip()
               for f in sorted(snap.rglob("*.py")) if "__pycache__" not in str(f)}
    diffs = sorted(k for k in set(inside) | set(outside) if inside.get(k) != outside.get(k))
    records = {}
    for name in RECORDS + ["lloydprice2019_ibd@hmp2_ibdmdb_permanova_corrected"]:
        p = PP / f"{name}.json"
        if p.exists():
            d = json.loads(p.read_text())
            records[name] = {"date": d.get("date"), "outcomes": {o: sum(1 for s in d["steps"] if s.get("outcome") == o) for o in sorted({str(s.get("outcome")) for s in d["steps"]})}}
    out = {"_meta": {
        "what": "the code of the backend container that executed the live replays of the frozen paper plans, compared file by file with a snapshot of the release commit",
        "software_commit": a.commit, "container": a.container, "stack": a.stack,
        "container_code_identical_to": {"commit": a.commit, "files_compared": len(set(inside) | set(outside)), "files_differing": diffs},
        "compared_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "how": "the replays were run by scripts/paper_plan_provenance.py (software repository) through POST /agent/execute of the stack's backend; the comparison was made before the first upload of the replays (a storage quota can refuse an upload, never a comparison) and again when this record was written",
        "limitation": "the records carry the stack's code, not a commit of their own; this sidecar is what ties them to one"},
        "records": records}
    (PP / "REPLAY_PROVENANCE.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(out["_meta"]["container_code_identical_to"]), json.dumps(records, indent=1)[:600])
    return 0 if not diffs else 1


if __name__ == "__main__":
    raise SystemExit(main())
