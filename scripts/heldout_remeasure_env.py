"""Re-measure the held-out cells with each frozen version's own application tree.

Written with results/planner_benchmark/MEASUREMENT_ENVIRONMENT_CORRECTION.md.
Six cells had been run against a module registry older than the frozen
commits (56 modules against 66). This driver builds one container per version
from the same image with the whole ``backend/app`` tree of the version's
commit, verifies ``planner.py`` and ``module_registry.py`` against the commit,
runs every cell once in rule mode and once in production mode (endpoint
disabled), and compares the rows with the frozen files.

  python3 scripts/heldout_remeasure_env.py            # build, run, report; changes nothing
  python3 scripts/heldout_remeasure_env.py --apply    # also replace the six wrong cells

With --apply the six stale files are moved unchanged to
results/planner_benchmark/superseded_stale_registry/ and the corrected rows
take their names. The 19 other cells are never replaced: a cell that does not
reproduce its frozen rows is reported and left alone.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOFTWARE = ROOT.parent
PB = ROOT / "results" / "planner_benchmark"
IMAGE = "meta2banalyst-backend:local"
VERSIONS = {"base": ("5d5039b", "30454f79"), "it1": ("e94dc99", "dabd9295"), "it2": ("313875b", "879badb7"),
            "it3": ("4cc130d", "dc776d57"), "it4": ("d9a2199", "60646d33")}
SETS = {"A": {"base": "prefix", "it1": "postfix", "it2": "post2", "it3": "post3", "it4": "post4"},
        "B": {"base": "prefix", "it1": "postfix", "it2": "post2", "it3": "post3", "it4": "post4"},
        "C": {"base": "base", "it1": "prefix", "it2": "postfix", "it3": "post3", "it4": "post4"},
        "D": {"base": "base", "it1": "it1", "it2": "it2", "it3": "it3", "it4": "post4"},
        "E": {"base": "base", "it1": "it1", "it2": "it2", "it3": "it3", "it4": "it4"}}
STALE = {("C", "base"), ("D", "base"), ("E", "base"), ("D", "it2"), ("E", "it2"), ("E", "it3")}


def sh(*args: str, check: bool = True, stdin: bytes | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(args, check=check, capture_output=True, input=stdin)


def container(v: str) -> str:
    commit, planner_sha = VERSIONS[v]
    name = f"m2b-c{list(VERSIONS).index(v)}"
    sh("docker", "rm", "-f", name, check=False)
    sh("docker", "run", "-d", "--name", name, "--network", "none", "--entrypoint", "sleep", IMAGE, "infinity")
    sh("docker", "exec", name, "rm", "-rf", "/app/app")
    tar = sh("git", "-C", str(SOFTWARE), "archive", "--prefix=app/", f"{commit}:backend/app").stdout
    sh("docker", "cp", "-", f"{name}:/app/", stdin=tar)
    got = sh("docker", "exec", name, "sh", "-c",
             "sha256sum /app/app/agent/planner.py /app/app/agent/module_registry.py").stdout.decode().split()
    assert got[0].startswith(planner_sha), (v, got)
    reg = hashlib.sha256(sh("git", "-C", str(SOFTWARE), "show", f"{commit}:backend/app/agent/module_registry.py").stdout).hexdigest()
    assert got[2] == reg, (v, got[2], reg)
    for path in (ROOT / "scripts" / "heldout_benchmark.py",):
        sh("docker", "cp", str(path), f"{name}:/app/")
    return name


def rows(path: Path) -> dict:
    return {r["item_id"]: r for r in json.loads(path.read_text())}


def same(a: dict, b: dict) -> list:
    keys = ("planned", "got_refusal", "ok", "recall", "precision", "missing", "extra", "kind", "tier", "mode")
    return [i for i in sorted(set(a) | set(b)) if i not in a or i not in b
            or any(a[i].get(k) != b[i].get(k) for k in keys)]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()
    report = []
    for v in VERSIONS:
        name = container(v)
        for s, tags in SETS.items():
            tag = tags[v]
            sh("docker", "cp", str(PB / f"heldout_{s.lower()}_items.json"), f"{name}:/tmp/heldout_{s.lower()}_items.json")
            for mode in ("rule", "production"):
                env = ["-e", "LLM_API_KEY=", "-e", "KIMI_API_KEY="] if mode == "production" else []
                r = sh("docker", "exec", *env, name, "python", "/app/heldout_benchmark.py", "--mode", mode,
                       "--tag", f"{s}_{tag}", "--items", f"/tmp/heldout_{s.lower()}_items.json", "--outdir", "/tmp/ho")
                assert r.returncode == 0, (v, s, mode, r.stderr.decode()[-400:])
                local = Path("/tmp") / f"envcheck_{s}_{tag}_{mode}.json"
                sh("docker", "cp", f"{name}:/tmp/ho/heldout_{s}_{tag}_{mode}.json", str(local))
                frozen = PB / f"heldout_{s}_{tag}_{mode}.json"
                diff = same(rows(frozen), rows(local))
                new, old = rows(local), rows(frozen)
                summ = lambda d: (sum(1 for r in d.values() if r["kind"] == "modules" and r["ok"]),
                                  sum(1 for r in d.values() if r["kind"] == "refusal" and r["ok"]))
                report.append((s, v, mode, (s, v) in STALE, diff, summ(old), summ(new), local))
    print("set version mode        wrong-env?  items differing   exact/refusals: frozen -> own tree")
    for s, v, mode, stale, diff, so, sn, _ in report:
        print(f"  {s}  {v:5} {mode:10} {'STALE' if stale else 'ok':10}  {len(diff):3} {str(diff)[:60]:60}  {so[0]}/{so[1]} -> {sn[0]}/{sn[1]}")
    bad = [r for r in report if not r[3] and r[4]]
    if bad:
        print("\nUNEXPECTED: cells that were not stale and do not reproduce:", [(r[0], r[1], r[2]) for r in bad])
    if not a.apply:
        return 0
    if bad:
        sys.exit("nothing replaced: a non-stale cell did not reproduce")
    dest = PB / "superseded_stale_registry"
    dest.mkdir(exist_ok=True)
    for s, v, mode, stale, diff, so, sn, local in report:
        if not stale:
            continue
        frozen = PB / f"heldout_{s}_{tag_of(s, v)}_{mode}.json"
        if frozen.exists():
            shutil.move(str(frozen), str(dest / frozen.name))
        shutil.copy(str(local), str(frozen))
    print("\nstale files moved to", dest, "; corrected rows written under the original names")
    return 0


def tag_of(s: str, v: str) -> str:
    return SETS[s][v]


if __name__ == "__main__":
    sys.exit(main())
