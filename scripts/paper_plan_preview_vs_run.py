"""What the preview foresees against what the run records, step by step, for the frozen paper plans.

For every replay record ``results/paper_plan_provenance/<plan>@<dataset>.json`` (``scripts/paper_plan_provenance.py``),
the same plan, with the parameters exactly as the record holds them, is sent to ``POST /agent/preview`` on a fresh
session holding the same files. Per step the corrections the preview foresees are compared with the corrections the
run recorded (parameter, from, to, kind), and the refusal the preview foresees with the step's outcome in the run.
A step the run never reached (a dependency having failed) is listed and not compared. The preview cannot foresee a
failure inside a module, and the record says whether the run's one retry was attempted on such a step.

The stack is the no-key one of the replays (``REPLAY_PROVENANCE.json`` names its code); the login is the acceptance
harness's own classroom account.

Usage:  PYTHONPATH=<software snapshot>/scripts M2B_BASE_URL=http://localhost:8180 python3 scripts/paper_plan_preview_vs_run.py
Writes results/paper_plan_provenance/PREVIEW_VS_RUN.json.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import paper_plan_provenance as rep  # noqa: E402  (its login, upload and dataset tables)

acc = rep.acc
HERE = Path(__file__).resolve().parents[1] / "results" / "paper_plan_provenance"
rep.SAMPLE = Path(__file__).resolve().parents[1].parent / "sample_data"      # the software repository's demo data, unchanged since the release commit
OUT = HERE / "PREVIEW_VS_RUN.json"


def preview(sid: str, plan: dict) -> dict:
    status, res = acc.call("POST", "/agent/preview", {"session_id": sid, "plan": plan})
    assert status == 200, (status, res)
    return res


def compare(record: dict) -> dict:
    steps = [{"id": s["id"], "module": s["module"], "params": s["params_as_generated"], "depends_on": s["depends_on"]} for s in record["steps"]]
    plan = {"query": record["plan"], "n_steps": len(steps), "steps": steps}
    name = f"previewcheck-{record['plan']}@{record['dataset']}"
    status, sess = acc.call("POST", "/sessions", {"name": name})
    sid = (sess or {}).get("id")
    assert sid, (status, sess)
    for rel, ftype in rep.DATASETS[record["dataset"]]:
        path = rep.SAMPLE / rel
        acc.upload(sid, path.name, path.read_bytes(), ftype)
    try:
        res = preview(sid, plan)
    finally:
        try:
            acc.call("DELETE", f"/sessions/{sid}")
        except Exception:
            pass
    by_step = {x["step"]: x for x in res["steps"]}
    rows = []
    for s in record["steps"]:
        p = by_step.get(s["id"], {})
        p_corr = p.get("corrections") or []
        r_corr = s.get("param_corrections") or []
        foreseen = p.get("refusal")
        outcome = s["outcome"]
        same_corr = p_corr == r_corr
        if outcome == "not reached":
            cls = "not reached in the run"
        elif not same_corr:
            cls = "corrections differ"
        elif outcome == "step_complete" and not foreseen:
            cls = "agree: ran, no refusal foreseen"
        elif outcome == "step_error" and foreseen:
            cls = "agree: refused, refusal foreseen"
        elif outcome == "step_error" and not foreseen:
            cls = "refused in the run, not foreseen (a failure inside the module)"
        else:
            cls = "refusal foreseen, but the step ran"
        rows.append({"id": s["id"], "module": s["module"], "outcome": outcome, "class": cls,
                     "corrections_equal": same_corr, "n_corrections": len(r_corr), "refusal_foreseen": foreseen,
                     "error_in_run": s.get("error"), "repair_attempted": s.get("repair_attempted"),
                     "foreseen_text_in_run_text": (str(foreseen).strip().lower() in str(s.get("error") or "").lower()) if foreseen and outcome == "step_error" else None,
                     "preview_corrections": p_corr, "run_corrections": r_corr})
    from collections import Counter
    cls = Counter(r["class"] for r in rows)
    compared = [r for r in rows if r["class"] != "not reached in the run"]
    return {"plan": record["plan"], "dataset": record["dataset"], "n_steps": len(rows), "n_compared": len(compared),
            "n_corrections_equal": sum(1 for r in compared if r["corrections_equal"]),
            "n_agree": sum(1 for r in compared if r["class"].startswith("agree")),
            "classes": dict(cls), "n_foreseen_refusals": sum(1 for r in rows if r["refusal_foreseen"]),
            "n_run_refusals": sum(1 for r in rows if r["outcome"] == "step_error"),
            "n_repair_attempted": sum(1 for r in rows if r.get("repair_attempted")),
            "foreseen_texts_found_in_run_texts": sum(1 for r in rows if r["foreseen_text_in_run_text"]),
            "preview_summary": {k: res.get(k) for k in ("n_steps", "n_with_corrections", "n_refused", "not_previewed")},
            "steps": rows}


def main() -> int:
    print("login:", acc.login(), flush=True)
    pairs = sys.argv[1:] or ["huang2021_mbio@huang2021_261", "lloydprice2019_ibd@huang2021_261", "zhou2019_prediabetes@huang2021_261",
                             "shibl2025_oral_obesity@huang2021_261", "lloydprice2019_ibd@hmp2_ibdmdb", "lloydprice2019_ibd@hmp2_ibdmdb_permanova_corrected"]
    out = {"_meta": {"what": "the corrections and refusals the preview foresees for the frozen paper plans, compared step by step with the corrections and outcomes the live replays recorded",
                     "how": "POST /agent/preview on a fresh session with the same files and the plan's parameters as the replay record holds them; the run side is the replay record of the release commit (results/paper_plan_provenance/*.json; REPLAY_PROVENANCE.json)",
                     "stack": acc.BASE, "date": time.strftime("%Y-%m-%d %H:%M:%S")}, "pairs": []}
    tot = {"n_steps": 0, "n_compared": 0, "n_corrections_equal": 0, "n_agree": 0, "n_foreseen_refusals": 0, "n_run_refusals": 0, "n_repair_attempted": 0, "foreseen_texts_found_in_run_texts": 0}
    for pair in pairs:
        p = HERE / f"{pair}.json"
        if not p.exists():
            print(f"{pair}: no replay record", flush=True)
            continue
        record = json.loads(p.read_text())
        if any("params_as_generated" not in s for s in record["steps"]):
            print(f"{pair}: a record without the parameters as generated (a corrected run); not compared", flush=True)
            continue
        r = compare(record)
        out["pairs"].append(r)
        for k in tot:
            tot[k] += r[k]
        print(f"{pair}: {r['n_agree']} of {r['n_compared']} compared steps agree; corrections equal on {r['n_corrections_equal']}; classes {r['classes']}", flush=True)
    out["totals"] = tot
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1, default=str) + "\n")
    print("totals:", tot, flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
