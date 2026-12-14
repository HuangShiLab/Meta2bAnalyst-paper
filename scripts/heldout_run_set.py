"""Run one held-out set once on every frozen planner version.

Used for held-out set F after its pre-registration was committed. The five
containers ``m2b-c0`` … ``m2b-c4`` hold the whole ``backend/app`` tree of each
version's commit (built by scripts/heldout_remeasure_env.py). Before each run
the planner and registry hashes inside the container are asserted against the
frozen values. Each version is run once in rule mode and once in production
mode with the language-model endpoint disabled; the two outputs must agree on
every item.

  python3 scripts/heldout_run_set.py --set F
Writes results/planner_benchmark/heldout_<set>_<tag>_{rule,production}.json
and refuses to overwrite a file that already exists.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PB = ROOT / "results" / "planner_benchmark"
VERSIONS = {"base": ("5d5039b", "30454f79"), "it1": ("e94dc99", "dabd9295"), "it2": ("313875b", "879badb7"),
            "it3": ("4cc130d", "dc776d57"), "it4": ("d9a2199", "60646d33")}
TAGS = {"C": {"base": "base", "it1": "prefix", "it2": "postfix", "it3": "post3", "it4": "post4"},
        "D": {"base": "base", "it1": "it1", "it2": "it2", "it3": "it3", "it4": "post4"}}
REGISTRY = "fa35ad63"


def sh(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(args, check=True, capture_output=True)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--set", required=True)
    s = ap.parse_args().set.upper()
    tags = TAGS.get(s, {v: v for v in VERSIONS})
    prereg = subprocess.run(["git", "-C", str(ROOT), "log", "--format=%h %ad", "--date=iso-local", "-1", "--",
                             str(PB / f"heldout_{s.lower()}_preregistration.md")], check=True, capture_output=True, text=True).stdout.strip()
    assert prereg, "the pre-registration must be committed first"
    items = PB / f"heldout_{s.lower()}_items.json"
    for v, (commit, sha) in VERSIONS.items():
        name = f"m2b-c{list(VERSIONS).index(v)}"
        for out in ("rule", "production"):
            assert not (PB / f"heldout_{s}_{tags[v]}_{out}.json").exists(), f"heldout_{s}_{tags[v]}_{out}.json exists: one run only"
        got = sh("docker", "exec", name, "sh", "-c", "sha256sum /app/app/agent/planner.py /app/app/agent/module_registry.py").stdout.decode().split()
        assert got[0].startswith(sha) and got[2].startswith(REGISTRY), (v, got)
        sh("docker", "cp", str(ROOT / "scripts" / "heldout_benchmark.py"), f"{name}:/app/")
        sh("docker", "cp", str(items), f"{name}:/tmp/{items.name}")
        for mode in ("rule", "production"):
            env = ["-e", "LLM_API_KEY=", "-e", "KIMI_API_KEY="] if mode == "production" else []
            tag = f"{s}_{tags[v]}"
            r = sh("docker", "exec", *env, name, "python", "/app/heldout_benchmark.py", "--mode", mode, "--tag", tag,
                   "--items", f"/tmp/{items.name}", "--outdir", "/tmp/ho")
            sh("docker", "cp", f"{name}:/tmp/ho/heldout_{tag}_{mode}.json", str(PB / f"heldout_{tag}_{mode}.json"))
            rows = json.loads((PB / f"heldout_{tag}_{mode}.json").read_text())
            ex = sum(1 for x in rows if x["kind"] == "modules" and x["ok"])
            rf = [x for x in rows if x["kind"] == "refusal"]
            print(f"{tag:9} {mode:10} exact {ex}/{sum(1 for x in rows if x['kind'] == 'modules')}  refusals {sum(1 for x in rf if x['ok'])}/{len(rf)}", flush=True)
    print("\nrule against production, item by item:")
    bad = 0
    for v in VERSIONS:
        tag = f"{s}_{tags[v]}"
        a = {x["item_id"]: x for x in json.loads((PB / f"heldout_{tag}_rule.json").read_text())}
        b = {x["item_id"]: x for x in json.loads((PB / f"heldout_{tag}_production.json").read_text())}
        d = [i for i in a if any(a[i].get(k) != b[i].get(k) for k in ("planned", "got_refusal", "ok", "kind"))]
        bad += len(d)
        print(f"  {v:5} {len(a)} items, differing: {len(d)} {d[:5]}")
    print(f"\npre-registration: {prereg}; set sha256 recorded there; run finished {subprocess.run(['date', '+%Y-%m-%d %H:%M:%S'], capture_output=True, text=True).stdout.strip()}")
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
