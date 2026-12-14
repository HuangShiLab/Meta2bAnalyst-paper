"""The blinding timeline, derived from the two repositories' commit histories.

Nothing here is typed by hand except the identity of the five frozen planner
versions (software commit and planner.py sha256, as in
scripts/heldout_remeasure_env.py) and the file tag each cell was stored under.
For every request set the script finds, from the paper repository's history,
when its authoring brief, its items and its pre-registration were first
committed, and when a run on it was first committed. For every planner
version it finds when that exact planner.py content is first evidenced: the
earliest commit of the software repository at which the file has the
version's blob, and the earliest commit of the paper repository whose message
records the version's hash. For every set x version cell it finds when that
version's run on that set was first committed.

It then checks the status of every cell in
results/planner_benchmark/transfer_analysis.json against these times:

- *blind*: the version's content is evidenced no later than the commit of the
  set's items and no later than the first commit of a run of that version on
  the set;
- *blind, partly exposed* or *blind, freeze recorded with the run*: evidenced
  no later than the first commit of a run of that version on the set;
- every version carries the same module registry as the shipped one.

Usage:  python3 scripts/heldout_timeline.py
Writes results/planner_benchmark/blinding_timeline.json and BLINDING_TIMELINE.md.
Exit status is 1 when a check fails.
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOFTWARE = ROOT.parent
PB = ROOT / "results" / "planner_benchmark"
VERSIONS = {"base": ("5d5039b", "30454f79"), "it1": ("e94dc99", "dabd9295"), "it2": ("313875b", "879badb7"),
            "it3": ("4cc130d", "dc776d57"), "it4": ("d9a2199", "60646d33")}
TAGS = {"A": {"base": "prefix", "it1": "postfix", "it2": "post2", "it3": "post3", "it4": "post4"},
        "B": {"base": "prefix", "it1": "postfix", "it2": "post2", "it3": "post3", "it4": "post4"},
        "C": {"base": "base", "it1": "prefix", "it2": "postfix", "it3": "post3", "it4": "post4"},
        "D": {"base": "base", "it1": "it1", "it2": "it2", "it3": "it3", "it4": "post4"},
        "E": {"base": "base", "it1": "it1", "it2": "it2", "it3": "it3", "it4": "it4"},
        "F": {"base": "base", "it1": "it1", "it2": "it2", "it3": "it3", "it4": "it4"}}
SINCE = "2026-12-13 12:00"
ITEMS = re.compile(r"^heldout(_([a-f]))?_items\.json$")
PREREG = re.compile(r"^heldout_([a-f])_preregistration\.md$")
BRIEF = re.compile(r"^heldout_([a-f])_authoring_brief\.md$")
CELL = re.compile(r"^heldout_([A-F])_([a-z0-9]+)_(rule|production|taxonomy)\.json$")
PLAIN_A = {"heldout_rule.json", "heldout_production.json", "heldout_aggregate.json"}
STRICT = ("blind", "blind, partly exposed", "blind, freeze recorded with the run")


def git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True).stdout


def log(repo: Path, *args: str, since: str = SINCE) -> list[tuple[str, str, str]]:
    """(hash, local time, subject) newest first."""
    out = git(repo, "log", f"--since={since}", "--format=%h\t%ad\t%s",
              "--date=format-local:%Y-%m-%d %H:%M:%S", *args)
    return [tuple(line.split("\t", 2)) for line in out.splitlines() if line.strip()]  # type: ignore[misc]


def paper_events() -> dict:
    """Earliest commit of every held-out file, by what it evidences."""
    first: dict[tuple[str, str], dict] = {}
    out = git(ROOT, "log", f"--since={SINCE}", "--diff-filter=A", "--name-only",
              "--format=@@%h\t%ad", "--date=format-local:%Y-%m-%d %H:%M:%S")
    commit = None
    for line in out.splitlines():
        if line.startswith("@@"):
            commit = tuple(line[2:].split("\t"))  # type: ignore[assignment]
            continue
        name = line.rsplit("/", 1)[-1]
        key = None
        if (m := ITEMS.match(name)):
            key = ((m.group(2) or "a").upper(), "items")
        elif (m := PREREG.match(name)):
            key = (m.group(1).upper(), "preregistration")
        elif (m := BRIEF.match(name)):
            key = (m.group(1).upper(), "authoring brief")
        elif name in PLAIN_A:
            key = ("A", "run:prefix")
        elif (m := CELL.match(name)):
            key = (m.group(1), f"run:{m.group(2)}")
        if key and "/planner_benchmark/" in line:
            first[key] = {"commit": commit[0], "time": commit[1]}  # type: ignore[index]  (newest first, so the last seen is the earliest)
    return first


def version_evidence() -> dict:
    """When each version's planner.py content is first evidenced in each repository."""
    ev = {}
    shipped_blob = git(SOFTWARE, "rev-parse", "HEAD:backend/app/agent/module_registry.py").strip()
    messages = {c[0]: git(ROOT, "show", "-s", "--format=%B", c[0]) for c in log(ROOT)}
    for v, (commit, sha) in VERSIONS.items():
        blob = git(SOFTWARE, "rev-parse", f"{commit}:backend/app/agent/planner.py").strip()
        content = subprocess.run(["git", "-C", str(SOFTWARE), "show", f"{commit}:backend/app/agent/planner.py"],
                                 check=True, capture_output=True).stdout
        assert hashlib.sha256(content).hexdigest().startswith(sha), (v, "planner hash")
        earliest = None
        for h, t, _ in log(SOFTWARE, commit, "--", "backend/app/agent/planner.py", since="2026-10-01"):
            got = subprocess.run(["git", "-C", str(SOFTWARE), "rev-parse", f"{h}:backend/app/agent/planner.py"],
                                 capture_output=True, text=True)
            if got.returncode or got.stdout.strip() != blob:
                break
            earliest = {"commit": h, "time": t}
        assert earliest, v
        rec = [c for c in log(ROOT) if sha in messages[c[0]]]
        reg = git(SOFTWARE, "rev-parse", f"{commit}:backend/app/agent/module_registry.py").strip()
        ev[v] = {"planner_sha256_prefix": sha, "software_commit": commit,
                 "software_commit_time": git(SOFTWARE, "show", "-s", "--format=%ad", "--date=format-local:%Y-%m-%d %H:%M:%S", commit).strip(),
                 "content_first_in_software": earliest,
                 "hash_first_recorded_in_paper": ({"commit": rec[-1][0], "time": rec[-1][1]} if rec else None),
                 "registry_same_as_shipped": reg == shipped_blob}
    return ev


def main() -> int:
    events = paper_events()
    ev = version_evidence()
    t = json.loads((PB / "transfer_analysis.json").read_text())
    sets = sorted({k.split("|")[0] for k in t["cells"]["first"]})
    versions = list(VERSIONS)
    frozen = {v: min(x for x in (ev[v]["content_first_in_software"]["time"], ev[v]["hash_first_recorded_in_paper"]["time"]) if x)
              for v in versions}
    checks = []
    for s in sets:
        for v in versions:
            st = t["status"].get(f"{s}|{v}")
            if st is None:
                continue
            items, run = events.get((s, "items")), events.get((s, f"run:{TAGS[s][v]}"))
            ok = None
            if st in STRICT:
                ok = bool(run and frozen[v] <= run["time"] and (st != "blind" or (items and frozen[v] <= items["time"])))
            checks.append({"set": s, "version": v, "tag": TAGS[s][v], "status": st, "version_frozen": frozen[v],
                           "items_committed": items["time"] if items else None,
                           "this_version_first_run_committed": run["time"] if run else None, "check_passes": ok})
    registry_ok = all(x["registry_same_as_shipped"] for x in ev.values())
    any_run = {s: min((events[k] for k in events if k[0] == s and k[1].startswith("run:")), key=lambda e: e["time"]) for s in sets}
    record = {"derived": "git histories of both repositories (paper repository HEAD, software repository HEAD); local time UTC+8",
              "sets": {s: {kind: events[(s, kind)] for kind in ("authoring brief", "items", "preregistration") if (s, kind) in events} for s in sets},
              "first_run_of_any_version": any_run,
              "versions": ev, "frozen_at": frozen, "cells": checks,
              "registry_identical_in_all_versions": registry_ok}
    (PB / "blinding_timeline.json").write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n")
    md = ["# Blinding timeline, derived from the commit histories", "",
          "Written by `scripts/heldout_timeline.py` from the git logs of the paper repository and the software repository (local time, UTC+8). "
          "A version is *frozen* at the earliest time its exact `planner.py` content is evidenced: the first software commit holding that file content, "
          "or the first paper-repository commit whose message records its hash, whichever is earlier.", "",
          "## Planner versions", "",
          "| version | planner.py sha256 (prefix) | content first in the software repository | hash first recorded in the paper repository | frozen at | software commit | registry = shipped |",
          "|---|---|---|---|---|---|---|"]
    for v in versions:
        e = ev[v]
        a, b = e["content_first_in_software"], e["hash_first_recorded_in_paper"]
        md.append(f"| {v} | {e['planner_sha256_prefix']} | {a['time']} ({a['commit']}) | {b['time']} ({b['commit']}) | **{frozen[v]}** | "
                  f"{e['software_commit']} {e['software_commit_time']} | {'yes' if e['registry_same_as_shipped'] else 'no'} |")
    md += ["", "## Request sets", "",
           "| set | authoring brief committed | items committed | pre-registration committed | a run of any version first committed |", "|---|---|---|---|---|"]
    for s in sets:
        r = record["sets"][s]
        md.append(f"| {s} | " + " | ".join(f"{r[k]['time']} ({r[k]['commit']})" if k in r else "–" for k in ("authoring brief", "items", "preregistration"))
                  + f" | {any_run[s]['time']} ({any_run[s]['commit']}) |")
    md += ["", "## Check of every cell's status against these times", "",
           "A *blind* cell requires the version to be frozen no later than the commit of the set's items and no later than the first commit of a run "
           "of that version on the set. The two qualified statuses require the second condition only.", "",
           "| set | version | file tag | status | version frozen | items committed | this version's run first committed | check |",
           "|---|---|---|---|---|---|---|---|"]
    for c in checks:
        v = "not applicable" if c["check_passes"] is None else ("passes" if c["check_passes"] else "FAILS")
        md.append(f"| {c['set']} | {c['version']} | {c['tag']} | {c['status']} | {c['version_frozen']} | {c['items_committed']} | {c['this_version_first_run_committed']} | {v} |")
    n = len([c for c in checks if c["check_passes"] is not None])
    n_ok = sum(1 for c in checks if c["check_passes"])
    md += ["", f"{n_ok} of {n} cells with a blinding status pass; the module registry is identical in all five versions: {'yes' if registry_ok else 'no'}."]
    (PB / "BLINDING_TIMELINE.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))
    return 0 if (n_ok == n and registry_ok) else 1


if __name__ == "__main__":
    sys.exit(main())
