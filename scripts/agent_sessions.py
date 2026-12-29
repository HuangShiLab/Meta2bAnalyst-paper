"""The record of agent sessions: every agent session of this study, from the session records.

The study's request sets, planner repairs, language-model runs, labels, audits,
classification and reviews were made in agent sessions. This script reads the
session records the agent runtime keeps for every subagent session (first
message, start and end time, duration, token counts, number of tool uses) and
writes them, with every session's first message verbatim, to the evidence
repository, so that three questions have a record instead of an assertion: who
was told what (the briefs), when each session ran, and what it cost.

What the record cannot show: the tool calls a session made. The runtime does
not keep them for subagent sessions. That a session read only its allowed
files therefore rests on its brief and on its report, not on a log.

Usage:  python3 scripts/agent_sessions.py
Writes results/agent_sessions.json, results/agent_sessions/briefs/*.md and
        results/AGENT_SESSIONS.md.
"""
from __future__ import annotations

import datetime as dt
import glob
import hashlib
import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "results"
OUT = R / "agent_sessions" / "briefs"
#: the host's configured model, by when a session started. The account reached its
#: five-hour use cap on GLM-5.4 at 2026-12-14 17:24 UTC+8 (every session launched after
#: 17:40 that day died on that error, none completed) and the host was switched to
#: GLM-5.3 before the first session of 2026-12-16 (10:45 UTC+8). No session started in
#: between.
#: On 2026-12-28 the runtime named the directing session's model as GLM-5.4 (the system
#: prompt of that session); the subagent sessions of that day are attributed to it on that
#: statement, the runtime recording no model per subagent session.
MODEL_ERAS = [("2026-12-14T17:40:00+08:00", "GLM-5.4"), ("2026-12-16T02:00:00+08:00", "GLM-5.3"),
              ("2026-12-28T00:00:00+08:00", "GLM-5.4")]


def model_of(started_hkt: str) -> str:
    """The model a session ran on, from its start time and the era table above."""
    ts = dt.datetime.fromisoformat(started_hkt.replace(" ", "T") + "+08:00")
    m = MODEL_ERAS[0][1]
    for boundary, name in MODEL_ERAS:
        if ts >= dt.datetime.fromisoformat(boundary):
            m = name
    return m
PARENT = "sess_a8589c54-e872-4ade-af49-6e5fa56e4d13"   # the working session that directs the study
SINCE = "2026-12-13T00:00:00+08:00"
KINDS = [("planner repair (language-model prompt)", r"repair"),
         ("request-set authoring", r"author"),
         ("search queries (blind)", r"search queries"),
         ("language-model planning", r"LM planner|LLM planner|planning component"),
         ("reference labelling", r"labelling"),
         ("coverage audit", r"coverage audit|[Aa]uditing how completely a frozen plan covers"),
         ("coverage classification", r"[Cc]lassif"),
         ("refusal-text reading", r"refusal text"),
         ("review", r"reviewer|review round")]
SECRET = re.compile(r"(sk-[A-Za-z0-9]{12,}|(API_KEY|TOKEN|SECRET)\s*[=:]\s*\S{8,})")


def hkt(s: str) -> str:
    return (dt.datetime.fromisoformat(s.replace("Z", "+00:00")) + dt.timedelta(hours=8)).strftime("%Y-%m-%d %H:%M:%S")


def kind(desc: str) -> str:
    for name, pat in KINDS:
        if re.search(pat, desc):
            return name
    return "other"


def main() -> None:
    rows = []
    for m in glob.glob(os.path.expanduser("~/.zcode/cli/agents/*/agent_*/metadata.json")):
        try:
            j = json.load(open(m))
        except Exception:
            continue
        if j.get("parentSessionId") != PARENT or j.get("createdAt", "") < SINCE[:10]:
            continue
        brief = j.get("prompt") or ""
        redacted = bool(SECRET.search(brief))
        brief = SECRET.sub("[redacted]", brief)
        OUT.mkdir(parents=True, exist_ok=True)
        name = f"{hkt(j['createdAt']).replace(':', '').replace(' ', '_').replace('-', '')}_{j['agentId'][6:14]}.md"
        (OUT / name).write_text(brief + "\n")
        u = j.get("usage", {})
        started = hkt(j["createdAt"])
        rows.append({"agent": j["agentId"], "kind": kind(j.get("description", "")), "description": j.get("description", ""),
                     "model": model_of(started), "started": started, "ended": hkt(j["completedAt"]) if j.get("completedAt") else None,
                     "status": j.get("status"), "duration_min": round(j.get("totalDurationMs", 0) / 60000, 1),
                     "tokens_total": j.get("totalTokens"), "tokens_input": u.get("inputTokens"), "tokens_output": u.get("outputTokens"),
                     "tokens_cache_read": u.get("cacheReadTokens"), "tool_uses": j.get("totalToolUseCount"),
                     "brief_file": f"results/agent_sessions/briefs/{name}", "brief_sha256": hashlib.sha256((brief + "\n").encode()).hexdigest(),
                     "brief_words": len(brief.split()), "brief_redacted": redacted,
                     "record": m.replace(os.path.expanduser("~"), "~")})
    rows.sort(key=lambda r: r["started"])
    led = {"derived": "the agent runtime's session records (~/.zcode/cli/agents/*/agent_*/metadata.json); local time UTC+8",
           "model_eras": [{"from": "2026-12-13", "to": "2026-12-14 17:40", "model": "GLM-5.4"},
                          {"from": "2026-12-16 10:45", "to": "2026-12-19", "model": "GLM-5.3"},
                          {"from": "2026-12-28", "to": None, "model": "GLM-5.4"}],
           "model_note": ("the runtime records no model per session; the model is derived from the start time: sessions until 2026-12-14 17:40 "
                          "ran on GLM-5.4, sessions from 2026-12-16 10:45 to 2026-12-19 on GLM-5.3 (the account's five-hour use cap stopped GLM-5.4 on "
                          "2026-12-14 at 17:24 and the host was switched; no session started in between), and sessions from 2026-12-28 on GLM-5.4, "
                          "the model the runtime named to the directing session on that day; no session started between 2026-12-19 and 2026-12-28. "
                          "The working session itself ran on GLM-5.4 until 2026-12-14, on GLM-5.3 from 2026-12-16 and on GLM-5.4 from 2026-12-28"),
           "limit": "the records hold each session's first message, times, duration, token counts and number of tool uses; they do not hold the tool calls",
           "n_sessions": len(rows), "sessions": rows}
    (R / "agent_sessions.json").write_text(json.dumps(led, ensure_ascii=False, indent=1) + "\n")
    md = ["# Record of agent sessions", "", f"Written by `scripts/agent_sessions.py`. {led['derived']}. {led['limit']}.", "",
          f"Model, derived from the start time ({led['model_note']}):", "",
          "| model | sessions | tokens |", "|---|---|---|"]
    for mname in ("GLM-5.4", "GLM-5.3"):
        sel = [r for r in rows if r["model"] == mname]
        if sel:
            md.append(f"| {mname} | {len(sel)} | {sum(r['tokens_total'] or 0 for r in sel) / 1e6:.1f} M |")
    md += ["", "| started | ended | min | model | tokens (input, of which cache read / output) | tool uses | kind | brief (words) |",
           "|---|---|---|---|---|---|---|---|"]
    for r in rows:
        md.append(f"| {r['started'][5:]} | {(r['ended'] or '')[11:] or 'running'} | {r['duration_min']} | {r['model']} | "
                  f"{(r['tokens_input'] or 0):,} ({(r['tokens_cache_read'] or 0):,}) / {(r['tokens_output'] or 0):,} | {r['tool_uses']} | {r['kind']} | {r['brief_words']} |")
    tot = sum(r["tokens_total"] or 0 for r in rows)
    md += ["", f"{len(rows)} sessions since {SINCE[:10]}; {tot / 1e6:.1f} million tokens in total, of which "
           f"{sum(r['tokens_cache_read'] or 0 for r in rows) / 1e6:.1f} million were cache reads and "
           f"{sum(r['tokens_output'] or 0 for r in rows) / 1e3:.0f} thousand were output. Every session's first message is kept verbatim under "
           "`results/agent_sessions/briefs/` (file name = start time and session).", ""]
    (R / "AGENT_SESSIONS.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
