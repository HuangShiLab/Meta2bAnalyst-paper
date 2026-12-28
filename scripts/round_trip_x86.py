"""The Workflow Builder round trip once on a hosted x86 runner, beside the arm64 record.

The record of the development host (results/v9/workflow_builder_equivalence.json) is arm64 and claims identity
within one image on one host. The hosted end-to-end workflow of the software repository has a second job,
``round-trip-x86``, that builds the same commit's images on an x86 runner, starts the stack and runs the same
script; its record is uploaded as the artifact ``workflow-builder-round-trip-x86``. This script copies that
record beside the arm64 one, with its provenance, and compares the two: the verdicts of the round trip on
each host, and, per step, the summary statistics across hosts, exactly (NaN equal to itself) and by largest
relative difference.

    gh run download <run id> -R HuangShiLab/Meta2bAnalyst -n workflow-builder-round-trip-x86 -D /tmp/x86
    python3 scripts/round_trip_x86.py --x86 /tmp/x86/round_trip_x86.json --run <run id> --job <job id>

Writes results/v9/workflow_builder_equivalence_x86.json (the record with ``_meta`` and ``across_hosts``).
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
V9 = ROOT / "results" / "v9"


def same(a, b) -> bool:
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    if isinstance(a, float) and isinstance(b, float):
        return (math.isnan(a) and math.isnan(b)) or a == b
    return a == b


def worst(a, b) -> float:
    """The largest relative difference over the numeric leaves two values share in position."""
    if isinstance(a, dict) and isinstance(b, dict):
        return max([worst(a[k], b[k]) for k in a if k in b] or [0.0])
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)) and len(a) == len(b):
        return max([worst(x, y) for x, y in zip(a, b)] or [0.0])
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool) and not isinstance(b, bool):
        if math.isnan(a) and math.isnan(b):
            return 0.0
        if a == b:
            return 0.0
        return abs(a - b) / max(abs(a), abs(b)) if max(abs(a), abs(b)) else 0.0
    return 0.0 if same(a, b) else math.inf


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--x86", required=True)
    ap.add_argument("--run", required=True)
    ap.add_argument("--job", required=True)
    a = ap.parse_args()
    x86 = json.loads(Path(a.x86).read_text())
    arm = json.loads((V9 / "workflow_builder_equivalence.json").read_text())
    x_by = {r["playbook"]: r for r in x86["round_trips"]}
    rows, n_cmp, n_same, mx = [], 0, 0, 0.0
    differing = []
    for r in arm["round_trips"]:
        x = x_by.get(r["playbook"])
        if not x:
            continue
        for sid, st in (r.get("direct_steps") or {}).items():
            xt = (x.get("direct_steps") or {}).get(sid)
            if not xt or st.get("outcome") != "step_complete" or xt.get("outcome") != "step_complete":
                continue
            # every step that completed on both hosts is compared, as the same-host comparison counts them: a step whose
            # summary statistics are empty on both hosts (a heatmap, a diversity table) counts as compared and identical
            sa, sb = st.get("statistics"), xt.get("statistics")
            n_cmp += 1
            eq = same(sa, sb)
            n_same += eq
            d = worst(sa, sb)
            mx = max(mx, d)
            if not eq:
                differing.append({"playbook": r["playbook"], "step": sid, "module": st.get("module"), "max_relative_difference": (None if math.isinf(d) else d)})
        rows.append({"playbook": r["playbook"], "n_steps": r["n_steps"],
                     "arm64": {"plan_identical": r["plan_identical_after_round_trip"], "layout_identical": r["layout_identical_after_round_trip"],
                               "outcome": r["outcome"], "statistics_identical": r.get("statistics_identical")},
                     "x86": {"plan_identical": x["plan_identical_after_round_trip"], "layout_identical": x["layout_identical_after_round_trip"],
                             "outcome": x["outcome"], "statistics_identical": x.get("statistics_identical")},
                     "modules": r["modules"] if r.get("modules") == x.get("modules") else None})
    out = {**x86, "_meta": {
        "what": "the Workflow Builder round trip of results/v9/workflow_builder_equivalence.json, run by the same script on a hosted x86 runner: the hosted end-to-end "
                "workflow's job round-trip-x86 builds the commit's images, starts the stack and runs scripts/workflow_builder_equivalence.py; this is its uploaded record",
        "software_commit": arm["_meta"]["software_commit"], "github_run": a.run, "job": a.job, "runner": "GitHub Actions ubuntu-22.04 (x86_64)",
        "arm64_record": "results/v9/workflow_builder_equivalence.json (the development host, arm64)",
        "across_hosts_rule": "every step that completed on both hosts is compared, the population of the same-host comparison; a step whose summary statistics are "
                             "empty on both hosts counts as compared and identical; statistics compared exactly (NaN equal to itself) and by largest relative difference"},
        "across_hosts": {"summary_identical": same({k: v for k, v in x86["summary"].items() if k != "max_relative_difference"},
                                                   {k: v for k, v in arm["summary"].items() if k != "max_relative_difference"}),
                         "playbooks": rows, "steps_with_statistics_compared": n_cmp, "statistics_identical_bit_for_bit": n_same,
                         "statistics_max_relative_difference": (None if math.isinf(mx) else mx), "statistics_differing": differing,
                         "note": "identity is claimed within one host; across hosts the statistics are compared and reported, not claimed"}}
    (V9 / "workflow_builder_equivalence_x86.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps({k: v for k, v in out["across_hosts"].items() if k != "playbooks"}, ensure_ascii=False, indent=1)[:1800])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
