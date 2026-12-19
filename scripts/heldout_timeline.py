"""The blinding timeline and the status of every set x version cell, derived from
the two repositories' commit histories.

Nothing here is typed by hand except the identity of the five frozen planner
versions (software commit and planner.py sha256, as in
scripts/heldout_remeasure_env.py), the file tag each cell was stored under and
the two facts that the commit record cannot show (which set each version was
repaired from, and that one delivery summary was seen).

For every request set the script finds, from the paper repository's history,
when its authoring brief, its items and its pre-registration were first
committed, and when a run on it was first committed. For every rule-planner
version it finds when that exact planner.py content is first evidenced: the
earliest commit of the software repository at which the file has the version's
blob, and the earliest commit of the paper repository whose message records the
version's hash. For every language-model prompt version it finds the first
commit of the paper repository that holds the prompt file and checks that the
file has not changed since.

The status of every cell is then DERIVED by one rule and written to
results/planner_benchmark/blinding_timeline.json; scripts/heldout_transfer_analysis.py
reads it from there. Let `frozen` be the earliest time the version's content is
evidenced, `items` the commit of the set's items and `run` the first commit of a
run of that version on the set:

- *repair source*: the version was written from this set;
- *in-distribution*: `frozen` is later than `items`, so the version could have
  been written with the set in view (this includes a version first evidenced
  between a set's commitment and its first run, and the language-model prompt
  v0 on the sets that existed before it was written);
- *blind, freeze recorded with the items*: `frozen` is in the commit that holds
  the set's items (or the same second), earlier than `run`;
- *blind*: `frozen` is earlier than both.

Only *blind* cells enter the strictly blind pools of the paper. One further
fact is recorded as a flag, not as a status: a delivery summary of set C
reached the working session while iteration 2 was being finished (its
pre-registration), so the cell C x iteration 2 is marked *partly exposed*.

Usage:  python3 scripts/heldout_timeline.py
Writes results/planner_benchmark/blinding_timeline.json, BLINDING_TIMELINE.md
and github_push_record.json. Exit status is 1 when a check fails.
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
RULE_VERSIONS = {"base": ("5d5039b", "30454f79"), "it1": ("e94dc99", "dabd9295"), "it2": ("313875b", "879badb7"),
                "it3": ("4cc130d", "dc776d57"), "it4": ("d9a2199", "60646d33")}
LM_PROMPTS = {"llmv0": ("a15c1706", "llm_planner/prompt_v0.md"), "llmv1": ("2b29fe22", "llm_planner/prompt_v1.md")}
LM_PROMPTS = {k: v for k, v in LM_PROMPTS.items() if (PB / v[1]).exists()}
SOURCE = {"it1": "A", "it2": "B", "it3": "C", "it4": "D", "llmv1": "F"}
PARTLY_EXPOSED = {("C", "it2")}
TAGS = {"A": {"base": "prefix", "it1": "postfix", "it2": "post2", "it3": "post3", "it4": "post4"},
        "B": {"base": "prefix", "it1": "postfix", "it2": "post2", "it3": "post3", "it4": "post4"},
        "C": {"base": "base", "it1": "prefix", "it2": "postfix", "it3": "post3", "it4": "post4"},
        "D": {"base": "base", "it1": "it1", "it2": "it2", "it3": "it3", "it4": "post4"}}
SINCE = "2026-12-13 12:00"
ITEMS = re.compile(r"^heldout(_([a-h]))?_items\.json$")
PREREG = re.compile(r"^heldout_([a-h])_preregistration\.md$")
BRIEF = re.compile(r"^heldout_([a-h])_authoring_brief\.md$")
CELL = re.compile(r"^heldout_([A-H])_([a-z0-9]+)_(rule|production|taxonomy)\.json$")
PLAIN_A = {"heldout_rule.json", "heldout_production.json", "heldout_aggregate.json"}


def git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True).stdout


def log(repo: Path, *args: str, since: str = SINCE) -> list[tuple[str, str, str]]:
    """(hash, local time, subject) newest first."""
    out = git(repo, "log", f"--since={since}", "--format=%h\t%ad\t%s",
              "--date=format-local:%Y-%m-%d %H:%M:%S", *args)
    return [tuple(line.split("\t", 2)) for line in out.splitlines() if line.strip()]  # type: ignore[misc]


def tag(s: str, v: str) -> str:
    return TAGS.get(s, {}).get(v, v)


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
    """When each version's content is first evidenced, and where."""
    ev = {}
    # "shipped" means the commit holding the shipped planner (iteration 4), which the manuscript names --
    # not the software repository's current HEAD.  Pinned so that later development on that repository
    # (new modules after the evaluation) cannot change what this record says about the evaluated planner.
    shipped_blob = git(SOFTWARE, "rev-parse", f"{RULE_VERSIONS['it4'][0]}:backend/app/agent/module_registry.py").strip()
    messages = {c[0]: git(ROOT, "show", "-s", "--format=%B", c[0]) for c in log(ROOT)}
    for v, (commit, sha) in RULE_VERSIONS.items():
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
        hash_in_paper = {"commit": rec[-1][0], "time": rec[-1][1]} if rec else None
        software_time = git(SOFTWARE, "show", "-s", "--format=%ad", "--date=format-local:%Y-%m-%d %H:%M:%S", commit).strip()
        ev[v] = {"kind": "rule planner", "planner_sha256_prefix": sha, "software_commit": commit, "software_commit_time": software_time,
                 "content_first_in_software": earliest, "hash_first_recorded_in_paper": hash_in_paper,
                 "frozen_evidence": ({"repository": "software", **earliest} if earliest["time"] <= (hash_in_paper or {"time": "9999"})["time"]
                                     else {"repository": "paper (hash in a commit message)", **hash_in_paper}),
                 "hours_from_freeze_to_software_commit": round((_minutes(software_time) - _minutes(min(earliest["time"], hash_in_paper["time"]))) / 60, 1),
                 "registry_same_as_shipped": reg == shipped_blob}
    for v, (sha, path) in LM_PROMPTS.items():
        rec = [c for c in log(ROOT, "--diff-filter=A", "--", f"results/planner_benchmark/{path}")]
        assert rec, (v, "prompt not committed")
        content = subprocess.run(["git", "-C", str(ROOT), "show", f"{rec[-1][0]}:results/planner_benchmark/{path}"],
                                 check=True, capture_output=True).stdout
        digest = hashlib.sha256(content).hexdigest()
        assert digest.startswith(sha) if sha else True, (v, "prompt hash")
        assert content == (PB / path).read_bytes(), (v, "prompt changed since its first commit")
        ev[v] = {"kind": "language-model prompt", "planner_sha256_prefix": digest[:8], "prompt_file": path,
                 "frozen_evidence": {"repository": "paper", "commit": rec[-1][0], "time": rec[-1][1]}}
    return ev


def _minutes(t: str) -> int:
    from datetime import datetime
    return int(datetime.strptime(t, "%Y-%m-%d %H:%M:%S").timestamp() // 60)


def derive(s: str, v: str, fz: str | None, items: dict | None, run: dict | None) -> str | None:
    if SOURCE.get(v) == s:
        return "repair source"
    if fz is None or items is None:
        return None
    if fz > items["time"]:
        return "in-distribution"
    if run is not None and fz >= run["time"]:
        return "blind, freeze recorded with the run"
    if fz == items["time"]:
        return "blind, freeze recorded with the items"
    return "blind"


def push_record(commits: dict[str, str]) -> dict:
    """Earliest GitHub push (independent of the committer's clock) that contains each commit."""
    out = {"fetched": subprocess.run(["date", "-u", "+%Y-%m-%dT%H:%M:%SZ"], capture_output=True, text=True).stdout.strip(), "events": []}
    try:
        raw = subprocess.run(["gh", "api", f"repos/HuangShiLab/{ROOT.name}/events?per_page=100", "--paginate"],
                             capture_output=True, text=True, check=True).stdout
    except subprocess.CalledProcessError:
        out["note"] = "GitHub events could not be fetched"
        return out
    docs, dec, rest = [], json.JSONDecoder(), raw.strip()      # --paginate concatenates the JSON pages
    while rest:
        obj, used = dec.raw_decode(rest)
        docs.append(obj)
        rest = rest[used:].lstrip()
    events = [(e["created_at"], e["payload"]["head"]) for d in docs for e in d if e.get("type") == "PushEvent"]
    out["events"] = [{"created_at": a, "head": b[:7]} for a, b in events]
    last = max((a for a, _ in events), default=None)
    if last:
        out["note"] = (f"push events are retained by GitHub only up to {last}; a commit pushed after that date is "
                       "corroborated by presence on the remote branch at fetch time, not by a retained event")
    for name, c in commits.items():
        first = None
        for created, head in sorted(events):
            ok = subprocess.run(["git", "-C", str(ROOT), "merge-base", "--is-ancestor", c, head], capture_output=True)
            if ok.returncode == 0:
                first = created
                break
        if first is None:
            # the events feed keeps only recent pushes; the compare endpoint answers server-side
            # whether the commit is on the remote branch now, which bounds its push from above
            try:
                cmp = subprocess.run(["gh", "api", f"repos/HuangShiLab/{ROOT.name}/compare/{c}...main"],
                                     capture_output=True, text=True, check=True).stdout
                if json.loads(cmp).get("status") in ("ahead", "identical"):
                    first = "on the remote branch when fetched (no push event retained for it)"
            except subprocess.CalledProcessError:
                pass
        out[name] = {"commit": c[:7], "earliest_push_containing_it": first}
    return out


def main() -> int:
    events = paper_events()
    ev = version_evidence()
    versions = list(ev)
    frozen = {v: ev[v]["frozen_evidence"]["time"] for v in versions}
    sets = sorted({k[0] for k in events if k[1] == "items"})
    cells, status = [], {}
    for s in sets:
        for v in versions:
            items, run = events.get((s, "items")), events.get((s, f"run:{tag(s, v)}"))
            st = derive(s, v, frozen[v], items, run)
            if st is None:
                continue
            on_disk = [p.name for p in PB.glob(f"heldout_{s}_{tag(s, v)}_*.json")] if not (s == "A" and tag(s, v) == "prefix") else ["heldout_rule.json"]
            ok = {"repair source": True, "in-distribution": frozen[v] > items["time"],
                  "blind, freeze recorded with the run": bool(run) and frozen[v] <= run["time"] and frozen[v] <= items["time"],
                  "blind, freeze recorded with the items": frozen[v] == items["time"] and (run is None or frozen[v] < run["time"]),
                  "blind": frozen[v] < items["time"] and (run is None or frozen[v] < run["time"])}[st]
            if on_disk and run is None and st != "in-distribution":
                ok = False  # a run exists on disk but was never committed: the record is incomplete
            status[f"{s}|{v}"] = st
            cells.append({"set": s, "version": v, "tag": tag(s, v), "status": st, "partly_exposed": (s, v) in PARTLY_EXPOSED,
                          "version_frozen": frozen[v], "frozen_evidenced_in": ev[v]["frozen_evidence"]["repository"],
                          "frozen_evidence_commit": ev[v]["frozen_evidence"]["commit"],
                          "items_committed": items["time"] if items else None, "items_commit": items["commit"] if items else None,
                          "this_version_first_run_committed": run["time"] if run else None, "check_passes": ok})
    registry_ok = all(x.get("registry_same_as_shipped", True) for x in ev.values())
    any_run = {s: min((events[k] for k in events if k[0] == s and k[1].startswith("run:")), key=lambda e: e["time"]) for s in sets}
    record = {"derived": "git histories of both repositories (paper repository HEAD; software repository HEAD for planner content, "
                         "and the shipped planner's commit for the module registry); local time UTC+8",
              "registry_reference_commit": RULE_VERSIONS["it4"][0],
              "rule": "blind only when the version's content is evidenced in an earlier commit than the one holding the set's items and earlier than the first committed run; "
                      "a freeze recorded with the items or with the run is qualified and excluded from strictly blind pools",
              "sets": {s: {kind: events[(s, kind)] for kind in ("authoring brief", "items", "preregistration") if (s, kind) in events} for s in sets},
              "first_run_of_any_version": any_run,
              "versions": ev, "frozen_at": frozen, "cells": cells, "status": status,
              "registry_identical_in_all_versions": registry_ok}
    commits = {f"set {s} items": events[(s, "items")]["commit"] for s in sets if (s, "items") in events}
    commits.update({f"set {s} pre-registration": events[(s, "preregistration")]["commit"] for s in sets if (s, "preregistration") in events})
    commits.update({f"{v} frozen": ev[v]["frozen_evidence"]["commit"] for v in versions})
    record["github_push_record"] = push_record(commits)
    (PB / "blinding_timeline.json").write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n")

    md = ["# Blinding timeline, derived from the commit histories", "",
          "Written by `scripts/heldout_timeline.py` from the git logs of the paper repository and the software repository (local time, UTC+8). "
          "A rule-planner version is *frozen* at the earliest time its exact `planner.py` content is evidenced: the first software commit holding that file content, "
          "or the first paper-repository commit whose message records its hash, whichever is earlier. A language-model prompt version is frozen at the first commit that holds the prompt file.", "",
          "## Planner versions", "",
          f"| version | kind | sha256 (prefix) | frozen at | evidenced by | hash first recorded in the paper repository | content first in the software repository | software commit | hours from freeze to software commit | registry = registry at {RULE_VERSIONS['it4'][0]} |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for v in versions:
        e = ev[v]
        if e["kind"] == "rule planner":
            a, b = e["content_first_in_software"], e["hash_first_recorded_in_paper"]
            md.append(f"| {v} | rule planner | {e['planner_sha256_prefix']} | **{frozen[v]}** | {e['frozen_evidence']['repository']} ({e['frozen_evidence']['commit']}) | "
                      f"{b['time']} ({b['commit']}) | {a['time']} ({a['commit']}) | {e['software_commit']} {e['software_commit_time']} | "
                      f"{e['hours_from_freeze_to_software_commit']} | {'yes' if e['registry_same_as_shipped'] else 'no'} |")
        else:
            md.append(f"| {v} | language-model prompt | {e['planner_sha256_prefix']} | **{frozen[v]}** | paper repository ({e['frozen_evidence']['commit']}) | – | – | – | – | – |")
    md += ["", "## Request sets", "",
           "| set | authoring brief committed | items committed | pre-registration committed | a run of any version first committed |", "|---|---|---|---|---|"]
    for s in sets:
        r = record["sets"][s]
        md.append(f"| {s} | " + " | ".join(f"{r[k]['time']} ({r[k]['commit']})" if k in r else "–" for k in ("authoring brief", "items", "preregistration"))
                  + f" | {any_run[s]['time']} ({any_run[s]['commit']}) |")
    md += ["", "## Status of every set x version cell, derived by the rule in the script's docstring", "",
           "| set | version | file tag | status | partly exposed | version frozen | evidenced in | items committed | this version's run first committed | check |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for c in cells:
        v = "passes" if c["check_passes"] else "FAILS"
        md.append(f"| {c['set']} | {c['version']} | {c['tag']} | {c['status']} | {'yes' if c['partly_exposed'] else 'no'} | {c['version_frozen']} | {c['frozen_evidenced_in']} | "
                  f"{c['items_committed']} | {c['this_version_first_run_committed']} | {v} |")
    n = len(cells)
    n_ok = sum(1 for c in cells if c["check_passes"])
    pr = record["github_push_record"]
    md += ["", f"{n_ok} of {n} cells pass; the module registry is identical in all five rule-planner versions: {'yes' if registry_ok else 'no'}. "
           f"The reference registry is the one at commit {RULE_VERSIONS['it4'][0]}, the commit holding the shipped planner that the manuscript names; "
           "the software repository's later development is not part of this record.", "",
           "## GitHub push record (independent of the committer's clock)", "",
           f"Fetched {pr['fetched']}" + (f"; {len(pr['events'])} push events. For each commit below, the earliest push whose head contains it." if pr["events"] else "."), "",
           "| what | commit | earliest GitHub push containing it (UTC) |", "|---|---|---|"]
    if pr["events"]:
        md += [f"| {name} | {x['commit']} | {x['earliest_push_containing_it']} |" for name, x in pr.items() if isinstance(x, dict)]
    (PB / "BLINDING_TIMELINE.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))
    return 0 if (n_ok == n and registry_ok) else 1


if __name__ == "__main__":
    sys.exit(main())
