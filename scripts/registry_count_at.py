"""The size of the module registry at the commits the text names.

The paper plans were captured on 2026-11-06 and 2026-11-12 and the planner's last revision was frozen on
2026-12-14; the registry changed in between (round-5 review, R3-m10: the manuscript gave one count, 66, for
both). For each named commit this script imports the registry of that commit inside the deployment image,
so that the count is what the executor would have read, and writes the counts down.

    python3 scripts/registry_count_at.py

Needs the software repository beside the paper repository and the image meta2banalyst-backend:local.
Writes results/v9/registry_counts.json.
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOFTWARE = ROOT.parent
IMAGE = "meta2banalyst-backend:local"
REG = "backend/app/agent/module_registry.py"


def count(commit: str) -> int:
    with tempfile.TemporaryDirectory(prefix="regcount_") as tmp:
        subprocess.run(["git", "-C", str(SOFTWARE), "archive", commit, "backend/app"], capture_output=True, check=True)
        tar = subprocess.run(["git", "-C", str(SOFTWARE), "archive", commit, "backend/app"], capture_output=True, check=True).stdout
        import tarfile, io
        with tarfile.open(fileobj=io.BytesIO(tar)) as tf:
            tf.extractall(tmp, filter="data")
        out = subprocess.run(["docker", "run", "--rm", "--network", "none", "-e", "PYTHONDONTWRITEBYTECODE=1", "-v", f"{tmp}/backend/app:/app/app:ro", "-w", "/app", IMAGE,
                              "python", "-c", "from app.agent.module_registry import MODULE_REGISTRY; print(len(MODULE_REGISTRY))"],
                             capture_output=True, text=True)
        line = [x for x in out.stdout.splitlines() if x.strip().isdigit()]
        if out.returncode or not line:
            sys.exit(f"cannot import the registry at {commit}: {out.stderr[-400:]}")
        return int(line[-1])


def main() -> int:
    def git(*args):
        return subprocess.run(["git", "-C", str(SOFTWARE), *args], capture_output=True, text=True, check=True).stdout.strip()
    # the registry file's last change before each date: the registry a session on that date would have read
    before = {"paper_plans_captured": "2026-11-13", "planner_frozen": "2026-12-15", "release": None}
    out = {"_meta": {"how": "for each date, the last commit of backend/app/agent/module_registry.py at or before it; its backend/app tree is imported in the deployment image and MODULE_REGISTRY counted"}}
    for key, date in before.items():
        if date is None:
            commit = git("rev-parse", "HEAD")
            date_of = git("log", "-1", "--format=%ad", "--date=short", commit, "--", REG)
        else:
            commit = git("log", "-1", "--format=%H", f"--before={date}", "--", REG)
            date_of = git("log", "-1", "--format=%ad", "--date=short", commit)
        out[key] = count(commit)
        out.setdefault("commits", {})[key] = {"commit": commit[:7], "registry_file_last_changed": date_of}
        print(key, commit[:7], date_of, out[key])
    (ROOT / "results" / "v9" / "registry_counts.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
