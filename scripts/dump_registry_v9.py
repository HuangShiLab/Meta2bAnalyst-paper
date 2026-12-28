"""Dump the platform's module registry for the manuscript (v9 evidence).

Runs inside the backend image against a software tree, so that the dump is
the registry the executor reads, not a copy of it:

    docker run --rm -v <software>/backend/app:/app/app:ro -v <paper>:/paper \
        meta2banalyst-backend:local python -I /paper/scripts/dump_registry_v9.py \
        --software-commit <sha> --out /paper/results/v9/module_registry_dump.json

Every module carries its typed specification and its fidelity record: how
close the implementation is to the published method (published software /
reimplementation / in the style of / approximation / native), the reference
implementation, and what running it needs.
"""
from __future__ import annotations

import argparse
import dataclasses
import hashlib
import json
import subprocess
import sys
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--software-commit", required=True)
    ap.add_argument("--software-tree", default="/app", help="the mounted backend tree (read-only)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    sys.path.insert(0, a.software_tree)
    from app.agent.module_registry import MODULE_REGISTRY  # noqa: E402

    modules = {}
    for name, spec in sorted(MODULE_REGISTRY.items()):
        d = dataclasses.asdict(spec)
        d["fidelity"] = spec.fidelity or "not stated"
        modules[name] = d
    fidelity = {}
    for d in modules.values():
        fidelity[d["fidelity"]] = fidelity.get(d["fidelity"], 0) + 1
    categories = {}
    for d in modules.values():
        categories[d["category"]] = categories.get(d["category"], 0) + 1
    source = Path(a.software_tree) / "app" / "agent" / "module_registry.py"
    out = {
        "_meta": {
            "software_commit": a.software_commit,
            "module_registry_py_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
            "fidelity_values": fidelity,
            "how": "MODULE_REGISTRY of the mounted tree, dataclasses.asdict; fidelity filled as the executor fills it",
        },
        "n_modules": len(modules),
        "categories": dict(sorted(categories.items())),
        "fidelity": dict(sorted(fidelity.items())),
        "modules": modules,
    }
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(out, ensure_ascii=False, indent=1, default=str) + "\n")
    print(json.dumps({"n_modules": len(modules), "categories": categories, "fidelity": fidelity}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
