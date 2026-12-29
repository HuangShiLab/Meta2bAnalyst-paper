"""The model behind each language-model planner run.

The language-model planner is a prompt plus the model of the session that
answers it. The runtime records no model per session, so this script derives
it: it reads the record of agent sessions (scripts/agent_sessions.py, which dates every
session and assigns the host's configured model by era), finds the session
that produced each run file, and writes the mapping to
results/planner_benchmark/llm_planner/RUN_MODELS.json.

A run's session is identified by its description: "LM planner run set X",
"LM planner repeat run N set X", "LM v1 run set X", "LM v1 run set X (repeat
N)" or "LM v1 regression run set X". When more than one session matches a run
(a launch that died on the account's use cap and its relaunch), the session
that ended last is the one that wrote the files.

Usage:  python3 scripts/llm_run_models.py   (after scripts/agent_sessions.py)
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "results"
PB = R / "planner_benchmark"
V = PB / "llm_planner"

PAT = re.compile(r"LM (?:planner|v0|v1) (?:regression )?run (?:dev set|on )?set (?P<set>[A-H])(?: \(repeat (?P<rep>\d)\))?"
                 r"|LM planner repeat run (?P<rep2>\d) set (?P<set2>[A-H])")


def key_of(desc: str):
    m = PAT.search(desc)
    if not m:
        return None
    s = m.group("set") or m.group("set2")
    rep = m.group("rep") or m.group("rep2")
    if not s and "dev" in desc.lower():
        return "DEV", 0, ""
    ver = 1 if "v1" in desc else 0
    return s, ver, (f"rep{rep}" if rep else "")


def main() -> None:
    led = json.loads((R / "agent_sessions.json").read_text())
    runs = {}
    for s in led["sessions"]:
        k = key_of(s["description"])
        if not k:
            continue
        cur = runs.get(k)
        if cur is None or (s["ended"] or "") > (cur["ended"] or ""):
            runs[k] = s
    out = {"derived": "scripts/llm_run_models.py from results/agent_sessions.json (the model of the session that wrote the run files)",
           "runs": {}}
    for (s, ver, tag), sess in sorted(runs.items()):
        if ver == 0 and not tag:
            plans = V / "v0" / f"set_{s}.plans.jsonl"
            if not plans.exists():
                plans = V / "v0" / f"set_{s}.plans.part1.jsonl"
        else:
            plans = V / f"v{ver}" / f"set_{s}.plans{tag and ('.' + tag)}.part1.jsonl"
        out["runs"][f"{s}|llmv{ver}{('' if not tag else tag)}"] = {
            "set": s, "version": f"llmv{ver}", "run": tag or "first",
            "model": sess["model"], "session": sess["agent"], "session_status": sess.get("status"),
            "session_started": sess["started"], "session_description": sess["description"],
            "plan_files_on_disk": plans.exists()}
    (V / "RUN_MODELS.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    for k, v in out["runs"].items():
        print(f"{k:16} {v['model']:8} {v['session_started']}  files {'present' if v['plan_files_on_disk'] else 'not yet'}")


if __name__ == "__main__":
    main()
