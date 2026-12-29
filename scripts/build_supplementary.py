"""Assemble the Supplementary Information from the study's records.

Every cell of every table is read from a file under results/. The only text
typed here is the Supplementary Methods, the table titles and the platform
comparison, which is architectural.

Tables are numbered in the order they are added, by key. The manuscript refers
to a Supplementary table as {{T:key}} and scripts/build_manuscript.py substitutes
the number from results/si_table_numbers.json, so a table can be inserted
without renumbering the text by hand.

Usage:  python3 scripts/build_supplementary.py
Writes results/supplementary_tables.md, results/si_table_numbers.json and
        manuscript/SUPPLEMENTARY_INFORMATION.md
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "results"
PB = R / "planner_benchmark"
RA = PB / "reference_adjudication"
RULE = ["base", "it1", "it2", "it3", "it4"]
LM = ["llmv0", "llmv1"]
NAME = {"base": "Baseline", "it1": "Revision 1", "it2": "Revision 2", "it3": "Revision 3", "it4": "Revision 4 (rule mode; the last revision)",
        "llmv0": "Language model, prompt v0", "llmv1": "Language model, prompt v1"}
LEGACY = {1: "dev_items", 2: "dev_outcomes", 3: "dev_aggregates", 4: "null_calibration", 5: "adversarial_entity", 6: "registry_classes",
          7: "llm_usage", 8: "mediation", 9: "fourpaper"}


_ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve",
         "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen", "twenty"]
WORDS = {i: w for i, w in enumerate(_ONES)}


def load(p: Path):
    return json.loads(p.read_text())


def widths(headers, rows, lo=3, hi=60):
    out = []
    for j in range(len(headers)):
        lens = sorted(len(str(r[j])) for r in rows) or [0]
        out.append(max(lo, min(hi, max(6, lens[int(0.8 * (len(lens) - 1))] // 3))))
    return out


def pipe(headers, rows) -> list[str]:
    cell = lambda x: str(x).replace("|", "/").replace("\n", " ")
    return ["| " + " | ".join(cell(h) for h in headers) + " |",
            "|" + "|".join("-" * n for n in widths(headers, rows)) + "|"] + \
           ["| " + " | ".join(cell(x) for x in r) + " |" for r in rows] + [""]


class Book:
    """Tables in the order they are added; the number of each is known by its key."""

    def __init__(self):
        self.tables: list[tuple[str, str, list[str], str]] = []
        self.lines: list[str] = []

    def add(self, key: str, title: str, body, listing: str) -> None:
        n = len(self.tables) + 1
        flat = [x for item in body for x in (item if isinstance(item, list) else [item])]   # tolerate nested lists
        assert all(isinstance(x, str) for x in flat), key
        self.tables.append((key, title, flat, listing))
        self.lines += [f"## Table S{n}. {title}", ""] + flat

    def numbers(self) -> dict:
        return {k: i + 1 for i, (k, _, _, _) in enumerate(self.tables)}


def main() -> int:
    subprocess.run([sys.executable, str(ROOT / "scripts" / "export_supplementary.py")], check=True, capture_output=True, text=True)
    legacy_md = (R / "supplementary_tables.md").read_text()          # the exporter's output (it is overwritten below)
    blocks = {}
    for m in re.finditer(r"^## Table S(\d+)\..*?(?=^## Table S|\Z)", legacy_md, flags=re.M | re.S):
        block = re.sub(r"Table S(\d+)", lambda q: f"Table S§L{LEGACY[int(q.group(1))]}§", m.group(0).strip())
        block = re.sub(r"^## Table S§L[a-z_]+§[^\n]*\n+", "", block)   # Book.add supplies its own heading
        blocks[int(m.group(1))] = block
    assert len(blocks) >= 9, sorted(blocks)
    t = load(PB / "transfer_analysis.json")
    tl = load(PB / "blinding_timeline.json")
    # the record speaks of commits; the printed preamble speaks of changes (no commit is named in the manuscript text)
    tl["derived"] = tl["derived"].replace("git histories", "the histories").replace("the shipped planner's commit", "the released planner's tree")
    tl["rule"] = tl["rule"].replace("an earlier commit than", "an earlier change than").replace("the first committed run", "the first recorded run")
    push_record = tl.get("github_push_record") or {}
    if push_record.get("note"):
        push_record["note"] = push_record["note"].replace("a commit pushed after that date", "a change pushed after that date")
    # where a version's hash is written: the record says "hash in a commit message"; the printed table says the hash is written in a change note
    for _c in tl.get("cells", []):
        if isinstance(_c.get("frozen_evidenced_in"), str):
            _c["frozen_evidenced_in"] = _c["frozen_evidenced_in"].replace("hash in a commit message", "the hash is written in a change note")
    for _v in (tl.get("versions") or {}).values():
        _fe = _v.get("frozen_evidence") if isinstance(_v, dict) else None
        if isinstance(_fe, dict) and isinstance(_fe.get("repository"), str):
            _fe["repository"] = _fe["repository"].replace("hash in a commit message", "the hash is written in a change note")
    ra = load(RA / "summary.json")
    N = load(R / "paper_numbers.json")            # every number the main text quotes (scripts/paper_numbers.py)
    attrs = load(RA / "item_attributes.json")
    sets = sorted({k.split("|")[0] for k in t["cells"]["first"]})
    planners = [v for v in RULE + LM if any(f"{s}|{v}" in t["cells"]["first"] for s in sets)]
    items = {s: load(PB / f"heldout_{s.lower()}_items.json") for s in sets}
    tag = {(c["set"], c["version"]): c["tag"] for c in tl["cells"]}
    rule_rows = {(s, v): {x["item_id"]: x for x in load(PB / f"heldout_{s}_{tag[(s, v)]}_rule.json")} for s in sets for v in RULE}
    lm_rows = {(s, v): {x["item_id"]: x for x in load(PB / f"heldout_{s}_{v}_rule.json")} for s in sets for v in LM if (PB / f"heldout_{s}_{v}_rule.json").exists()}
    every_rule = [s for s in sets if all(t["status"].get(f"{s}|{v}") == "blind" for v in RULE)]
    B = Book()
    out: list[str] = ["# Supplementary Tables (generated from the study's records; do not edit)", ""]

    # ── module library ───────────────────────────────────────────────────
    B.add("modules", "The module library as the planner evaluation read it (66 modules): description, required inputs and implementation provenance; the registry of the software under test is the later table of the same name with 80 modules",
          [re.sub(r"^\*\*Table 1\.", "**Table S1.", (R / "table1_modules.md").read_text().strip(), count=1, flags=re.M), ""],
          "The module library as the planner evaluation read it (66 modules): description, required inputs and implementation provenance; the registry of the software under test is the later table of the same name with 80 modules.")

    # ── development benchmark ────────────────────────────────────────────
    dev_items = load(PB / "items.json")["items"]
    plan_ids = [i["id"] for i in dev_items if not i.get("expect_refusal")]
    ref_ids = [i["id"] for i in dev_items if i.get("expect_refusal")]
    count = lambda rows: (sum(1 for x in rows if x["item_id"] in plan_ids and x["ok"]), sum(1 for x in rows if x["item_id"] in ref_ids and x["ok"]))
    rule_c, model_c = count(load(PB / "rule_final.json")), count(load(PB / "heldout_DEV_llmv0_rule.json"))
    B.add("dev_items", "Development benchmark: the 50 requests with reference sets and session contexts", [blocks[1], ""], "Development benchmark: the 50 requests with reference sets and session contexts.")
    B.add("dev_outcomes", "Development benchmark: per-item outcome of the planner configurations", [blocks[2], ""], "Development benchmark: per-item outcome of the planner configurations.")
    B.add("dev_aggregates", "Development benchmark: aggregates of every configuration, with Wilson 95% intervals",
          [*blocks[3].splitlines(), "",
           "The language-model planner with the session context is added below the table as first measured (prompt v0, one run).", "",
           "| Configuration | Requests planned exactly (of 46) | Requests correctly refused (of 4) |", "|---|---|---|",
           f"| Rule planner, tuned on these requests | {rule_c[0]} | {rule_c[1]} |",
           f"| Language-model planner, prompt v0, with the session context | {model_c[0]} | {model_c[1]} |", ""],
          "Development benchmark: aggregates of every configuration with intervals.")

    # ── request sets ─────────────────────────────────────────────────────
    rows = []
    for s in sets:
        c = Counter()
        for it in items[s]["items"]:
            ctx = it["ctx"]
            files = "+".join(sorted(f.split("_")[0] for f in ctx["files"] if "metadata" not in f))
            c[ctx.get("available_data") or ("two-omics" if files == "metabolome+microbiome" else files or "empty")] += 1
        v2 = ra["sets"].get(s, {}).get("v2_labels")
        rows.append([s, len(items[s]["items"]), len(set((it.get("paper") or (it.get("provenance") or {}).get("source")) for it in items[s]["items"])),
                     sum(1 for i in items[s]["items"] if i.get("ref")), sum(1 for i in items[s]["items"] if i.get("expect_refusal")),
                     f"{v2['plan']} / {v2['refusal']}" if v2 else "–",
                     sum(1 for i in items[s]["items"] if i.get("lang") == "en"), sum(1 for i in items[s]["items"] if i.get("lang") == "zh"),
                     c.get("microbiome_only", 0) + c.get("microbiome", 0), c.get("metabolome_only", 0) + c.get("metabolome", 0), c.get("two-omics", 0), c.get("empty", 0),
                     ", ".join(sorted({m for i in items[s]["items"] for m in (i.get("ref") or [])}))])
    B.add("sets", "The request sets: composition",
          ["A session file is a file-name preset of the platform session (the uploaded files) a request assumes; elsewhere a platform session is a user's uploaded data and an agent session an isolated language-model session under a written brief. Second labels are the labels agreed by two independent sessions ({{T:relabel}}).", ""] +
          pipe(["Set", "Requests", "Sources", "To plan (first labels)", "To refuse (first labels)", "To plan / to refuse (second labels)", "English", "Chinese",
                "Microbiome-only", "Metabolome-only", "Two-omics", "No data", "Modules referenced"], rows),
          "The request sets: composition.")
    rows = []
    for s in sets:
        meta = items[s].get("_meta") or ""
        rows.append([s, "working session" if s == "A" else "isolated session",
                     "development working session; source texts not kept" if s == "A" else ("prescribed searches, fixed in a dated brief" if s in ("F", "G", "H") else "prescribed searches given in the session's brief ({{T:sessions}})"),
                     (meta if isinstance(meta, str) else json.dumps(meta, ensure_ascii=False))[:900]])
    B.add("set_provenance", "How each request set was authored, in the words of its item file",
          [pipe(["Set", "Author", "Papers chosen by", "Record of the item file"], rows),
           "The authoring briefs of sets F, G and H are `heldout_{f,g,h}_authoring_brief.md`; the briefs of sets B to E were given in the first message of their sessions and are kept verbatim under `results/agent_sessions/briefs/` ({{T:sessions}}).", ""],
          "How each request set was authored.")
    rows = []
    for s in sets:
        ps = items[s].get("papers") or []
        if ps:
            for p in ps:
                rows.append([s, p.get("id"), p.get("citation", "")[:170], p.get("url", ""), p.get("year", ""), sum(1 for i in items[s]["items"] if i.get("paper") == p.get("id"))])
        else:
            for name, n in sorted(Counter((i.get("provenance") or {}).get("source") or "unnamed" for i in items[s]["items"]).items()):
                rows.append([s, "", name[:170], "not recorded" if "review" not in name.lower() else "https://pmc.ncbi.nlm.nih.gov/articles/PMC12010094/", "", n])
    B.add("sources", "Every source of every request set",
          [pipe(["Set", "Paper", "Citation or source name", "Link", "Year", "Requests"], rows),
           "Set A names its sources without links; one of them is a field review, which is why the sets hold 28 research papers and 29 sources.", ""],
          "Every source of every request set.")

    # ── language-model prompts ───────────────────────────────────────────
    body = []
    for v in LM:
        f = PB / "llm_planner" / f"prompt_{v.replace('llm', '')}.md"
        if f.exists():
            body += [f"**{v}** (`{f.name}`, dated {tl['versions'][v]['frozen_evidence']['time']}, {len(f.read_text().split())} words)", "", "```", f.read_text().strip(), "```", ""]
    if (PB / "llm_planner" / "CHANGELOG_v1.md").exists():
        body += ["Change log of prompt v1, written by the session that wrote it:", "", (PB / "llm_planner" / "CHANGELOG_v1.md").read_text().strip(), ""]
    if body:
        B.add("prompts", "The language-model planner's prompts, and the change log of version 1", body, "The language-model planner's prompts, and the change log of version 1.")

    # ── cells ────────────────────────────────────────────────────────────
    rows = []
    for s in sets:
        for v in planners:
            c = t["cells"]["first"].get(f"{s}|{v}")
            if c:
                d = c["decomposition"]
                rows.append([s, NAME[v], c["status"], f"{c['exact']}/{c['n_plan']}", c["exact_wilson"], f"{c['refusals']}/{c['n_refusal']}", c["refusal_wilson"],
                             d["exact"], d["extra only"], d["part of reference"], d["refused"], d["without reference"], c["macro_precision"], c["macro_recall"]])
    B.add("cells", "Held-out comparison under the first labels: every set × planner cell",
          ["Status is derived from the histories of both repositories ({{T:timeline}}). Decomposition of the plan items: exact; reference planned with extra modules only; part of the reference; refused; planned without the reference.", ""] +
          pipe(["Set", "Planner", "Status", "Exact", "Wilson 95%", "Refusals", "Wilson 95%", "Exact", "Extra only", "Part", "Refused", "Without", "Macro P", "Macro R"], rows),
          "Held-out comparison under the first labels: every set × planner cell with intervals, status and decomposition.")
    rows = []
    for s in sets:
        for v in planners:
            r = {k: ra["runs"].get(f"{s}_{v}|{k}") for k in ("first", "v2", "first_minus_disputed", "v2_minus_disputed")}
            if all(r.values()):
                f = lambda x: f"{x['exact']}/{x['n_exact']}; {x['refusals']}/{x['n_refusals']}"
                deb = attrs.get(s, {})
                if deb:
                    keep = [i for i in deb if not deb[i].get("debatable")]
                    def unflag(kind):
                        k_ex = n_ex = k_ref = n_ref = 0
                        for i in keep:
                            lab = (deb[i]["first"]["decision"], deb[i]["first"]["modules"]) if kind == "first" else (deb[i]["v2"]["decision"], deb[i]["v2"]["modules"]) if deb[i]["v2"] else None
                            if lab is None:
                                continue
                            row = lm_rows.get((s, v)) or rule_rows.get((s, v))
                            x = row.get(i)
                            if x is None:
                                continue
                            if lab[0] == "plan":
                                n_ex += 1; k_ex += bool(x["ok"])
                            else:
                                n_ref += 1; k_ref += bool(x["ok"])
                        return f"{k_ex}/{n_ex}; {k_ref}/{n_ref}"
                    extra = [unflag("first"), unflag("v2")]
                else:
                    extra = ["–", "–"]
                rows.append([s, NAME[v], f(r["first"]), f(r["v2"]), f(r["first_minus_disputed"]), f(r["v2_minus_disputed"]), *extra])
    B.add("cells_labels", "Every frozen run under both label sets, without the disputed requests, and without the debatable requests",
          ["Each cell: requests planned exactly; requests correctly refused. Every score is computed from the run's recorded output; no run was repeated. "
           "A request is disputed when the two labelling sessions differ or the agreed label is not the first label; debatable when at least one session flagged the rule as leaving room for another decision. "
           "Without the disputed requests the two label sets give the same score by construction, since an undisputed request keeps its first label.", ""] +
          pipe(["Set", "Planner", "First labels", "Labels agreed by both sessions", "First labels, without disputed", "Agreed labels, without disputed", "First labels, without debatable", "Agreed labels, without debatable"], rows),
          "Every frozen run under both label sets, without the disputed requests and without the debatable requests.")

    # ── blinding timeline ────────────────────────────────────────────────
    body = ["Local time (UTC+8). " + tl["derived"] + ". A rule-planner version is frozen at the earliest time its exact planner source is evidenced; a language-model prompt at the earliest change that holds the prompt file. " + tl["rule"], "",
            "| Version | Kind | Frozen at | Evidenced in | Content first dated in the software repository | Registry = registry of the software under test |", "|---|---|---|---|---|---|"]
    for v, e in tl["versions"].items():
        if e["kind"] == "rule planner":
            a = e["content_first_in_software"]
            body.append(f"| {NAME[v]} | rule planner | {tl['frozen_at'][v]} | {e['frozen_evidence']['repository']} | {a['time']} | {'yes' if e['registry_same_as_shipped'] else 'no'} |")
        else:
            body.append(f"| {NAME[v]} | language-model prompt | {tl['frozen_at'][v]} | paper repository | – | – |")
    body += ["", "| Set | Authoring brief dated | Items dated | Pre-registration dated | A run of any version first dated |", "|---|---|---|---|---|"]
    for s in sets:
        r = tl["sets"][s]
        body.append(f"| {s} | " + " | ".join(f"{r[k]['time']}" if k in r else "–" for k in ("authoring brief", "items", "preregistration"))
                    + f" | {tl['first_run_of_any_version'][s]['time']} |")
    body += ["", "| Set | Version | File tag | Status | Partly exposed | Version frozen | Evidenced in | Items dated | This version's run first dated | Check |", "|---|---|---|---|---|---|---|---|---|---|"]
    for c in tl["cells"]:
        v = "passes" if c["check_passes"] else "FAILS"
        body.append(f"| {c['set']} | {NAME.get(c['version'], c['version'])} | {c['tag']} | {c['status']} | {'yes' if c['partly_exposed'] else 'no'} | {c['version_frozen']} | {c['frozen_evidenced_in']} | "
                    f"{c['items_committed']} | {c['this_version_first_run_committed']} | {v} |")
    pr = tl.get("github_push_record", {})
    body += ["", f"GitHub's public activity feed, fetched {pr.get('fetched')}, lists {len(pr.get('events', []))} push events; " +
             (f"{pr.get('note')}. " if pr.get("note") else "") +
             "The earliest public event for each is in `results/planner_benchmark/BLINDING_TIMELINE.md`.", ""]
    B.add("timeline", "Blinding timeline, derived from the histories of both repositories, with the status of every cell", body,
          "Blinding timeline derived from the histories of both repositories, with the status of every cell.")

    # ── transfer ─────────────────────────────────────────────────────────
    for labels, suffix in (("first", "a"), ("v2", "b")):
        rows = []
        for k, e in t["transfer"].get(labels, {}).items():
            for s, d in e["sets"].items():
                rows.append([NAME.get(k, k), s, d["status"], f"{d['refusals_before']} → {d['refusals_after']} of {d['n_refusal']}", len(d["refusal_gained"]), len(d["refusal_lost"]),
                             d["open_refusal_failures_before"], f"{d['exact_before']} → {d['exact_after']} of {d['n_plan']}", len(d["exact_gained"]), len(d["exact_lost"]), d.get("preregistered", "")])
            for name in ("strict_blind_pool", "blind_pool"):
                p = e[name]
                if p["sets"]:
                    rows.append([NAME.get(k, k), f"{name.replace('_', ' ')}: {', '.join(p['sets'])}", "blind" if name == "strict_blind_pool" else "blind or qualified", f"net {p['refusal_delta']:+d} of {p['n_refusal']}", p["refusal_gained"], p["refusal_lost"],
                                 p["open_refusal_failures_before"], f"net exact {p['exact_delta']:+d} of {p['n_plan']}", "", "", ""])
        B.add(f"transfer_{labels}", f"Transfer matrix under the {'first' if labels == 'first' else 'second'} labels: each iteration against the version before it, in requests",
              ["Open refusal failures: requests to refuse that the earlier version did not refuse. A reading fixed in advance exists only for the cells that carry one ({{T:prereg}}). The strictly blind pool leaves out the qualified cells (Table 1).", ""] +
              pipe(["Iteration", "Set or pool", "Status of the later version", "Refusals correct", "Gained", "Lost", "Open failures before", "Exact", "Gained", "Lost", "Reading fixed in advance"], rows),
              f"Transfer matrix under the {'first' if labels == 'first' else 'second'} labels.")
    lookup = {s: {it["id"]: it for it in items[s]["items"]} for s in sets}
    rows = []
    for group, ss in [(" + ".join(every_rule), every_rule)] + [(s, [s]) for s in every_rule]:
        plan = [i for s in ss for i in lookup[s] if lookup[s][i].get("ref")]
        ref = [i for s in ss for i in lookup[s] if lookup[s][i].get("expect_refusal")]
        own = {i: s for s in ss for i in lookup[s]}
        okv = lambda v, i: rule_rows[(own[i], v)][i]["ok"]
        for v in RULE:
            tail = ["", "", "", ""] if v == "base" else [sum(1 for i in plan if okv(v, i) and not okv("base", i)), sum(1 for i in plan if okv("base", i) and not okv(v, i)),
                                                         sum(1 for i in ref if okv(v, i) and not okv("base", i)), sum(1 for i in ref if okv("base", i) and not okv(v, i))]
            rows.append([group, NAME[v], f"{sum(1 for i in plan if okv(v, i))}/{len(plan)}", f"{sum(1 for i in ref if okv(v, i))}/{len(ref)}", *tail])
    B.add("cumulative", "Every rule-planner version against the baseline on the sets blind to every rule-planner version, first labels",
          [pipe(["Sets", "Version", "Exact", "Refusals", "Exact gained", "Exact lost", "Refusals gained", "Refusals lost"], rows)],
          "Every rule-planner version against the baseline on the sets blind to every rule-planner version.")
    # the planner file of the release commit, run after the evaluations (Table S{ship})
    ship = N.get("ship")
    if ship:
        sh = N["ship"]
        rows = []
        for label, key in [(f"Set {s}", ("per_set", s)) for s in "ABCDEFGH" if s in sh["per_set"]] + [("Sets G and H", ("GH", None)), ("Sets E to H", ("EFGH", None)),
                                                                                                         ("Sets B to H, without set A", ("without_set_A", None)), ("All eight sets", ("all", None))]:
            p = sh[key[0]][key[1]] if key[1] else sh[key[0]]
            vs = p["ship_vs_it4"]
            rows.append([label, p["n_plan"] + p["n_refusal"], f"{p['base']['exact']}/{p['n_plan']}", f"{p['it4']['exact']}/{p['n_plan']}", f"{p['ship']['exact']}/{p['n_plan']}",
                         f"{p['base']['refusals']}/{p['n_refusal']}", f"{p['it4']['refusals']}/{p['n_refusal']}", f"{p['ship']['refusals']}/{p['n_refusal']}",
                         f"{vs['exact_gained']} / {vs['exact_lost']}", f"{vs['refusal_gained']} / {vs['refusal_lost']}"])
        B.add("ship", "The planner as released, run once on every set after the evaluations, beside the baseline and the last revision",
              [f"The planner as released (`backend/app/agent/planner.py`), run on {sh['run_date']} in a container without network or language-model key, in rule mode and in production mode; the two modes gave the same verdict on every request (requests that differ: {len(sh['production_differs'])}). "
               "The file postdates every set, so these cells are not blind and enter no blinded comparison of this Supplementary Information; the table is read under the first labels and the sentence below under both. Gained and lost count requests the shipped file gets right and the last iteration does not, and the reverse. "
               "Set A was authored in the working session without a fixed rule and its source texts were not kept, so its row is given without it as well. "
               f"Under the second labels, on the {N['relabel']['v2_resolved']} requests both labelling sessions agreed on, the last revision planned {N['relabel']['v2_all']['it4']['exact']} of {N['relabel']['v2_all']['it4']['n_plan']} supported requests exactly and refused {N['relabel']['v2_all']['it4']['refusals']} of {N['relabel']['v2_all']['it4']['n_refusal']}, and the release planner {N['relabel']['v2_all']['ship']['exact']} of {N['relabel']['v2_all']['ship']['n_plan']} and {N['relabel']['v2_all']['ship']['refusals']} of {N['relabel']['v2_all']['ship']['n_refusal']} (first labels, all requests: {N['relabel']['first_all']['it4']['exact']} of {N['relabel']['first_all']['it4']['n_plan']} and {N['relabel']['first_all']['it4']['refusals']} of {N['relabel']['first_all']['it4']['n_refusal']} for the last revision; {N['relabel']['first_all']['ship']['exact']} of {N['relabel']['first_all']['ship']['n_plan']} and {N['relabel']['first_all']['ship']['refusals']} of {N['relabel']['first_all']['ship']['n_refusal']} for the release planner). Without set A under the second labels: {N['ship']['without_set_A_v2']['exact']} of {N['ship']['without_set_A_v2']['n_plan']} and {N['ship']['without_set_A_v2']['refusals']} of {N['ship']['without_set_A_v2']['n_refusal']} for the release planner, {N['ship']['without_set_A_v2_it4']['exact']} of {N['ship']['without_set_A_v2_it4']['n_plan']} and {N['ship']['without_set_A_v2_it4']['refusals']} of {N['ship']['without_set_A_v2_it4']['n_refusal']} for the last revision. The release planner is scored under both label sets by `scripts/reference_adjudication_score.py` from its flag files.",
                  ""] + pipe(["Sets", "Requests", "Baseline: exact", "Last iteration: exact", "Shipped: exact", "Baseline: refusals", "Last iteration: refusals", "Shipped: refusals",
                           "Shipped against last: exact gained / lost", "Shipped against last: refusals gained / lost"], rows) +
                  ["", "The requests on which the released planner and the last revision do not give the same answer, on the sets where the last revision has a run:", ""] +
                  pipe(["Set", "Request", "The request", "Reference answer (first labels)", "Last revision", "Planner as released", "Verdict differs"],
                       [[r_["set"], r_["id"], r_["query"], r_["reference"] if isinstance(r_["reference"], str) else ", ".join(r_["reference"]),
                         "refuses" if r_["it4"]["refused"] else "plans " + ", ".join(r_["it4"]["planned"]),
                         "refuses" if r_["ship"]["refused"] else "plans " + ", ".join(r_["ship"]["planned"]),
                         "yes" if r_["verdict_differs"] else "no; both plans are wrong"] for r_ in sh["requests_differing_from_it4"]]),
              "The planner as released, run once on every set after the evaluations.")
    rows = []
    for labels in ("first", "v2"):
        for key, d in t.get("preregistered", {}).get(labels, {}).items():
            sel, ab = key.split("|")
            rows.append([labels, sel, ab.replace(">", " against "), f"{d['refusals_before']} → {d['refusals_after']} of {d['n_refusal']}", f"{d['exact_before']} → {d['exact_after']} of {d['n_plan']}",
                         len(d["exact_lost"]), d["reading"], d["fixed_in"]])
    if rows:
        B.add("prereg", "Pooled readings fixed before the run, applied verbatim",
              ["Rule: a repair transferred without loss when it loses at most one routed request (two when pooled over two sets, and at most one in each set) and the number of correct refusals rises.", ""] +
              pipe(["Labels", "Sets", "Comparison", "Refusals correct", "Exact", "Exact lost", "Reading", "Fixed in"], rows),
              "Pooled readings fixed before the run, applied verbatim.")

    # ── pools and paired analysis ────────────────────────────────────────
    rows = [[name, NAME.get(v, v), ", ".join(p["sets"]), r["n_papers"], f"{r['plan']['k']}/{r['plan']['n']}", r["plan"]["cluster_bootstrap95"], r["plan"]["wilson"],
             f"{r['refusal']['k']}/{r['refusal']['n']}", r["refusal"]["cluster_bootstrap95"], r["refusal"]["wilson"]]
            for name, p in t["pools"].items() for v, r in p["versions"].items()]
    B.add("pools", "Like-for-like pools under both label sets, with a percentile interval from 4,000 bootstrap resamples of papers and Wilson intervals",
          ["Pool names: sets blind to a version, or blind to both versions compared (\"strictly blind\" leaves out the qualified cells). \"Without the debatable requests\" leaves out every request a labelling session flagged. \"Without requests whose reference rests on an approximation module\" leaves out every plan item whose reference includes a module described as \"-style\" in the registry. The Papers column counts papers with at least one request of the row's kind; a paper with no routed requests (G:P4) therefore appears in the refusal rows' count but not the plan rows'.", ""] +
          pipe(["Pool", "Planner", "Sets", "Papers", "Exact", "Bootstrap 95%", "Wilson 95%", "Refusals", "Bootstrap 95%", "Wilson 95%"], rows),
          "Like-for-like pools with intervals over papers.")
    rows = []
    for key, r in t["paired"].items():
        if not key.startswith("first|"):
            continue
        for kind in ("plan", "refusal"):
            x = r[kind]
            rows.append([key.split("|")[1], f"{r['before_version']} → {r['after_version']}", ", ".join(r["sets"]), r["papers"], kind, f"{x['before'][0]}/{x['before'][1]}", f"{x['after'][0]}/{x['after'][1]}",
                         f"{x['difference_points']:+.1f}", x["paired_cluster_bootstrap95_points"], x["share_of_resamples_below_zero"], f"{x['papers_up']} / {x['papers_down']} / {x['papers_unchanged']}", f"{x['items_gained']} / {x['items_lost']}"])
    B.add("paired", "Paired paper-level analysis of the pooled comparisons, first labels",
          ["Each resample draws papers with replacement and recomputes both proportions on the same papers; the interval is the 2.5th to 97.5th percentile of the difference. \"Share ≤ 0\" is the share of resamples in which the difference is zero or negative. Papers up / down / unchanged: by correct count. Items gained / lost: summed over papers.", ""] +
          pipe(["Pool", "Comparison", "Sets", "Papers", "Endpoint", "Before", "After", "Difference (points)", "Paired bootstrap 95% (points)", "Share of resamples ≤ 0", "Papers up / down / unchanged", "Items gained / lost"], rows),
          "Paired paper-level analysis of the pooled comparisons.")
    rows = []
    for key, r in t["paired"].items():
        if not key.startswith("v2|"):
            continue
        for kind in ("plan", "refusal"):
            x = r[kind]
            rows.append([key.split("|")[1], f"{r['before_version']} → {r['after_version']}", ", ".join(r["sets"]), r["papers"], kind, f"{x['before'][0]}/{x['before'][1]}", f"{x['after'][0]}/{x['after'][1]}",
                         f"{x['difference_points']:+.1f}", x["paired_cluster_bootstrap95_points"], x["share_of_resamples_below_zero"], f"{x['papers_up']} / {x['papers_down']} / {x['papers_unchanged']}", f"{x['items_gained']} / {x['items_lost']}"])
    B.add("paired_v2", "Paired paper-level analysis of the pooled comparisons, second labels",
          ["The same comparisons as the preceding table, scored under the second labels (the reference answers of two labelling sessions blind to every planner); the intervals are paired cluster bootstraps over papers as there.", ""] +
           pipe(["Pool", "Comparison", "Sets", "Papers", "Endpoint", "Before", "After", "Difference (points)", "Paired bootstrap 95% (points)", "Share of resamples ≤ 0", "Papers up / down / unchanged", "Items gained / lost"], rows),
           "Paired paper-level analysis of the pooled comparisons under the second labels.")
    rows = [[key.split("|")[0], NAME.get(key.split("|")[1], key.split("|")[1]), paper, f"{x['plan'][0]}/{x['plan'][1]}", f"{x['refusal'][0]}/{x['refusal'][1]}"]
            for key, d in sorted(t["per_paper"]["first"].items()) for paper, x in sorted(d.items())]
    B.add("per_paper", "Per-paper view under the first labels", pipe(["Set", "Planner", "Paper", "Exact", "Refusals"], rows), "Per-paper view.")

    # ── strata ───────────────────────────────────────────────────────────
    strata = ["upstream", "analysis-level", "en", "zh", "debatable (flagged by a labelling session)", "not flagged debatable",
              "reference on an approximation module", "reference on no approximation module (plan items)"]
    rows = [[key.split("|")[0], NAME.get(key.split("|")[1], key.split("|")[1]), key.split("|")[2], f"{d['plan'][0]}/{d['plan'][1]}", f"{d['refusal'][0]}/{d['refusal'][1]}"]
            for key, d in t["strata"]["first"].items() if key.split("|")[2] in strata]
    B.add("strata", "Every cell by stratum, first labels: request level, language, debatable flag, reference on an approximation module",
          ["Upstream: both labelling sessions placed the request before an abundance table. Approximation modules (registry description contains \"-style\"): " + ", ".join(t.get("approximation_modules", [])) + ". Debatable: at least one labelling session flagged the request.", ""] +
          pipe(["Set", "Planner", "Stratum", "Exact", "Refusals"], rows),
          "Every cell by request level, language, debatable flag and approximation module.")

    # ── run-to-run spread ────────────────────────────────────────────────
    if t.get("repeats"):
        rows = []
        for key, r in t["repeats"].items():
            s, v = key.split("|")
            rows.append([s, NAME.get(v, v), r["n_runs"], ", ".join(str(x["exact"]) for x in r["runs"]), r["n_plan"], f"{r['exact_range'][0]}–{r['exact_range'][1]}",
                         ", ".join(str(x["refusals"]) for x in r["runs"]), r["n_refusal"], f"{r['refusals_range'][0]}–{r['refusals_range'][1]}",
                         f"{r['requests_where_runs_differ']} of {r['n_requests']}", r["requests_where_the_decision_differs"], ", ".join(r["items_differ"])])
        B.add("repeats", "Run-to-run spread of the language-model planner: independent sessions with the same frozen prompt, first labels",
              ["The first run of each set is the scored run in every other table; the repeats exist only to measure spread. \"Runs differ\": the plan or refusal, or the module set, is not the same in every run.", ""] +
              pipe(["Set", "Prompt", "Runs", "Exact per run", "Plan items", "Exact range", "Refusals correct per run", "Refusal items", "Refusals range", "Requests where the runs differ", "Of which the decision differs", "Items"], rows),
              "Run-to-run spread of the language-model planner.")

    # ── production-like simulation ───────────────────────────────────────
    ps = load(PB / "llm_planner" / "production_simulation_summary.json")
    rows = [[k.split("_")[0], NAME.get(k.split("_")[1], k.split("_")[1]), x["handed_to_model"], f"{x['exact']}/{x['n_plan']}", f"{x['refusals']}/{x['n_refusal']}",
             x["plan_items_changed_by_model"], x["refusal_items_changed_by_model"]] for k, x in sorted(ps.items())]
    B.add("prodsim", "Production-like configuration, simulated: rule output except on plain clarifications, where the recorded language-model output is substituted",
          ["A simulation, not a measurement: the platform's fallback has its own prompt, which was not run on these sets.", ""] +
          pipe(["Set", "Version", "Requests handed to the model", "Exact", "Refusals", "Plan items whose score the model changed", "Refusal items whose score the model changed"], rows),
          "Production-like configuration, simulated.")

    # ── failure classes ───────────────────────────────────────────────────
    def taxonomy_table(key, title, which, listing):
        rows, per_set = [], []
        for s in sets:
            f = PB / f"heldout_{s}_{which}_taxonomy.json"
            if not f.exists():
                continue
            x = load(f)
            per_set.append([s, x["n_items"], x["n_failures"], "; ".join(f"{k} ({v})" for k, v in x["class_counts"].items())])
            for it in x["items"]:
                got = "clarification" if it["got_refusal"] else "plan: " + (", ".join(it["planned"]) or "preprocessing only")
                rows.append([s, it["id"], it["class_by_rule"], ", ".join(it["reference"]) or "refusal", got, it["query"][:120]])
        B.add(key, title, pipe(["Set", "Requests", "Failures", "Classes (count)"], per_set) + pipe(["Set", "Item", "Class", "Reference", "Planner output", "Request"], rows), listing)

    taxonomy_table("taxonomy_it4", "Failure classes of rule-planner iteration 4 on every set, assigned by a fixed rule from the recorded output", tag and "it4", "Failure classes of rule-planner iteration 4 on every set.")
    for v in LM:
        if any((PB / f"heldout_{s}_{v}_taxonomy.json").exists() for s in sets):
            taxonomy_table(f"taxonomy_{v}", f"Failure classes of {NAME[v]}, on every set, assigned by the same fixed rule", v, f"Failure classes of the language-model planner, {NAME[v]}.")

    # ── re-labelling ─────────────────────────────────────────────────────
    rows = []
    for s, x in ra["sets"].items():
        a = x["agreement"]
        d = t.get("debatable", {}).get(s, {})
        # the changed labels by direction: plan to refusal, refusal to plan, or the decision kept and the modules changed
        _dir = Counter("to_refusal" if (r["original"]["decision"], r["v2"]["decision"]) == ("plan", "refusal") else
                       "to_plan" if (r["original"]["decision"], r["v2"]["decision"]) == ("refusal", "plan") else "modules_only"
                       for r in x["items"] if r["changed_from_first"])
        assert sum(_dir.values()) == x["n_changed_from_first"]
        rows.append([s, x["n_items"], f"{x['first_labels']['plan']} / {x['first_labels']['refusal']}", f"{x['v2_labels']['plan']} / {x['v2_labels']['refusal']}",
                     a["decision_r1_r2"], a["full_r1_r2"], a["decision_r1_first"], a["decision_r2_first"], a["full_r1_first"], a["full_r2_first"],
                     a["kappa_decision_r1_r2"], a["kappa_decision_r1_first"], x["n_changed_from_first"], x["n_unresolved"], x["n_debatable"],
                     f"{d.get('plan_flagged', '–')} of {d.get('plan_total', '–')}", f"{d.get('refusal_flagged', '–')} of {d.get('refusal_total', '–')}", x["n_disputed"],
                     f"{_dir['to_refusal']} / {_dir['to_plan']} / {_dir['modules_only']}"])
    B.add("relabel", "Second labelling under one written rule: agreement by set, with the debatable flags by label type",
          [f"Sessions r1 and r2 are blind to the first labels and to every planner output. Debatable: the session judged that the rule left room for another decision. "
           "The last column splits the labels changed from the first by direction: plan to refusal / refusal to plan / the decision kept and the modules changed.", ""] +
          pipe(["Set", "Requests", "First labels: plan / refusal", "Agreed labels: plan / refusal", "Decisions agree r1–r2", "Decision and modules agree r1–r2",
                "Decisions agree r1–first", "Decisions agree r2–first", "Full agree r1–first", "Full agree r2–first", "κ r1–r2", "κ r1–first",
                "Changed from first", "Unresolved", "Debatable", "Debatable plan items", "Debatable refusal items", "Disputed", "Changed, by direction"], rows),
          "Second labelling: agreement and changes by set, with the debatable flags.")

    # ── per-item listings ────────────────────────────────────────────────
    lm_plans = {}
    for s in sets:
        for v in LM:
            p = PB / "llm_planner" / ("v" + v[3:]) / f"set_{s}.plans.jsonl"
            if p.exists():
                for line in p.read_text().splitlines():
                    if line.strip():
                        o = json.loads(line)
                        lm_plans[(s, v, o["id"])] = o
    flags = {(s, v): load(PB / "flags" / f"heldout_{s}_{tag[(s, v)]}_flags.json")["flags"] for s in sets for v in RULE}
    for s in sets:
        rows = []
        for it in items[s]["items"]:
            i = it["id"]
            cells = []
            for v in RULE:
                if rule_rows[(s, v)][i]["ok"]:
                    cells.append("✓")
                else:
                    f = flags[(s, v)][i]
                    cells.append("✗ refused" if f["clarification_needed"] else "✗ " + (", ".join(f["analysis_steps"]) or "preprocessing only"))
            for v in LM:
                if (s, v) in lm_rows:
                    o = lm_plans.get((s, v, i), {})
                    cells.append("✓" if lm_rows[(s, v)][i]["ok"] else ("✗ refused" if o.get("clarification") and not o.get("modules") else "✗ " + ", ".join(o.get("modules") or [])))
                else:
                    cells.append("–")
            v2 = attrs.get(s, {}).get(i, {}).get("v2")
            first = ("plan " + ", ".join(it["ref"])) if it.get("ref") else "refusal"
            rows.append([i, it.get("paper"), it.get("lang"), it.get("tier"), ("yes" if attrs.get(s, {}).get(i, {}).get("debatable") else "no"),
                         first, (v2["decision"] + (" " + ", ".join(v2["modules"]) if v2["modules"] else "")) if v2 else "unresolved", *cells, it["query"][:140]])
        B.add(f"items_{s}", f"Held-out set {s}: every request with both labels, its debatable flag and every planner's outcome ({len(items[s]['items'])} requests)",
              ["✓, correct under the first labels; ✗, not correct, with what the planner returned.", ""] +
              pipe(["Item", "Paper", "Lang", "Tier", "Debatable", "First label", "Second label", "Baseline", "Iter. 1", "Iter. 2", "Iter. 3", "Iter. 4", "LM v0", "LM v1", "Request"], rows),
              f"Held-out set {s}: every request with both labels and every planner's outcome.")

    # ── paper plans ──────────────────────────────────────────────────────
    PP = R / "paper_plan_provenance"
    rows = []
    for f in sorted(PP.glob("*@*.json")):
        if "permanova_corrected" in f.name:
            continue
        d = load(f)
        for st in d["steps"]:
            corrs = "; ".join(f"{c.get('parameter')}: {json.dumps(c.get('from'), ensure_ascii=False)} → {json.dumps(c.get('to'), ensure_ascii=False)} ({c.get('kind')})"
                              for c in (st.get("param_corrections") or []))
            rows.append([f"{d['plan']}@{d['dataset']}", st["id"], st["module"], st["outcome"], st.get("repair_attempted"), corrs[:300] or "none", (st.get("error") or "")[:160]])
    B.add("replay", "Paper plans: per-step provenance of the recorded replay", pipe(["Run", "Step", "Module", "Outcome", "Repair attempted", "Corrections by the executor", "Error"], rows),
          "Paper plans: per-step provenance.")
    ent = load(PP / "entities_table.json")
    B.add("entities", "Every metadata entity the paper plans name, and the tier it received",
          pipe(["Run", "Step", "Module", "Parameter", "As generated", "After the executor", "Tier", "Step outcome"],
               [[r["run"], r["step"], r["module"], r["parameter"], json.dumps(r["value_as_generated"], ensure_ascii=False), json.dumps(r["value_after"], ensure_ascii=False), r["tier"], r["step_outcome"]] for r in ent["rows"]]),
          "Every metadata entity the paper plans name, and its tier.")
    cov = load(PP / "coverage_summary.json")
    cls = {}
    if (PP / "coverage_level_classification.json").exists():
        for x in load(PP / "coverage_level_classification.json"):
            cls[(x["paper"], x["n"])] = x
    rows = []
    for p in cov["papers"]:
        for it in p["items"]:
            c = cls.get((p["paper"], it["n"]), {})
            rows.append([p["paper"], it["n"], it.get("level") or c.get("level", ""), it.get("data") or c.get("data", ""), it["verdict"], it["plan"] or "", it["analysis"][:150], (it.get("note") or "")[:160]])
    extra = []
    if (PP / "coverage" / "unaudited_steps_audit.jsonl").exists():
        for line in (PP / "coverage" / "unaudited_steps_audit.jsonl").read_text().splitlines():
            if line.strip():
                x = json.loads(line)
                extra.append(x)
    if extra:
        rows += [[x["paper"], "", "", "", x["verdict"], x["step"], x.get("analysis", "")[:150], (x.get("note") or "")[:160]] for x in extra]
    B.add("coverage", "Coverage audit: every analysis in the four Methods sections against its frozen plan, with the level and data type of the analysis",
          ["Level and data type were classed by an isolated session under a rule dated before the classification (`COVERAGE_LEVEL_RULE.md`). The rows at the end are plan steps the first audit neither linked to an analysis nor listed; they were audited later by another isolated session under the same audit rule.", ""] +
          pipe(["Paper", "n", "Level", "Data", "Verdict", "Plan step", "Analysis", "Note"], rows),
          "Coverage audit: every analysis in the four Methods sections against its plan, with its level and data type.")
    agr = load(PP / "coverage_second" / "agreement.json") if (PP / "coverage_second" / "agreement.json").exists() else None
    if agr:
        PAPER_NAME = {"lloydprice2019_ibd": "Lloyd-Price 2019", "shibl2025_oral_obesity": "Shibl 2025", "huang2021_mbio": "Huang 2021", "zhou2019_prediabetes": "Zhou 2019"}
        summary = [["all four papers", "", agr["total"]["first"], agr["total"]["second"], agr["total"]["matched"], agr["total"]["v4"], agr["total"]["v3"], agr["total"]["wp"],
                    agr["total"]["first_wp"], agr["total"]["second_wp"], agr["total"]["both_wp"]]]
        for k, r in agr["papers"].items():
            summary.insert(0, [PAPER_NAME.get(k, k), r.get("second_date", ""), r["first_n"], r["second_n"], r["matched"], r["verdict4_agree"], r["verdict3_agree"], r["with_parameters_agree"],
                               r["first_with_parameters_among_matched"], r["second_with_parameters_among_matched"], r["both_with_parameters"]])
        disc = [[PAPER_NAME.get(k, k), x["first_n"], x["second_n"], x["first_verdict"], x["second_verdict"], x["first_analysis"][:80], x["second_analysis"][:80], f"{x['quote_similarity']:.2f}"]
                for k, r in agr["papers"].items() for x in r["discordant"]]
        only = [[PAPER_NAME.get(k, k), "first audit only", x["n"], x["verdict"], x["analysis"][:100]] for k, r in agr["papers"].items() for x in r["only_first"]] + \
               [[PAPER_NAME.get(k, k), "second audit only", x["n"], x["verdict"], x["analysis"][:100]] for k, r in agr["papers"].items() for x in r["only_second"]]
        en, bd = agr.get("enumerations") or {}, (agr.get("enumerations") or {}).get("bounds") or {}
        enumerations = [["first (the four sessions of 2026-12-14)", en["first"]["n"], en["first"]["counts"].get("planned, same"), en["first"]["counts"].get("planned, different", 0) + en["first"]["counts"].get("planned, partial", 0),
                         en["first"]["counts"].get("not planned")],
                        ["second (the four blind sessions)", en["second"]["n"], en["second"]["counts"].get("planned, same"), en["second"]["counts"].get("planned, different", 0) + en["second"]["counts"].get("planned, partial", 0),
                         en["second"]["counts"].get("not planned")]] if en else []
        bounds = [[bd.get("both_matched_and_marked"), bd.get("marked_by_either_session"), bd.get("union_n")]] if bd else []
        B.add("coverage_second", "Second, blind coverage audits of every paper against the first: analyses matched one to one by quote, and verdict agreement",
              ["Two isolated sessions per paper, blind to the first audit, listed the analyses of the four Methods sections again (two papers on 2026-12-28, two on 2026-12-29) under the same rule and inputs "
               "(`coverage_second/BRIEF_*.md`). Matches: " + agr["_meta"]["matching"] + ". Agreement is counted on matched analyses only; analyses listed by one audit alone are at the end.", ""] +
              pipe(["Paper", "Second audit", "Analyses, first audit", "Analyses, second audit", "Matched one to one", "Same verdict (of matched)", "Same group (same / different or partial / not planned)",
                    "Same call on the paper's parameters", "With the paper's parameters, first (of matched)", "With the paper's parameters, second (of matched)", "Both"], summary) +
              ["Matched analyses whose group differs", ""] +
              pipe(["Paper", "n, first", "n, second", "First verdict", "Second verdict", "Analysis, first audit", "Analysis, second audit", "Quote similarity"], disc) +
              ["Analyses listed by one audit only", ""] +
              pipe(["Paper", "Listed by", "n", "Verdict", "Analysis"], only) +
              (["The two enumerations as wholes", ""] + pipe(["Enumeration", "Analyses", "With the paper's parameters", "Differently or in part", "Not planned"], enumerations) +
               ["Bounds between the enumerations: analyses carried with the paper's parameters", ""] +
               pipe(["Matched and marked by both sessions", "Marked by either session", "Analyses in the union of the two enumerations"], bounds) if en else []),
              "Second, blind coverage audits of every paper against the first.")
        grid = (agr.get("grid") or {}).get("rows") or []
        if grid:
            B.add("coverage_grid", "The agreement of the two coverage audits on a grid of the two matching constants",
                  ["Each cell: matched pairs over the four papers; the same verdict; the same group; the same call on the paper's parameters; matched and marked with the paper's parameters by both sessions. "
                   "The constants of the record are a quote similarity of " + str(agr["grid"]["constants_of_record"]["threshold"]) + " and a contained fragment of " + str(agr["grid"]["constants_of_record"]["min_fragment"]) + " characters.", ""] +
                  pipe(["Quote similarity at least", "Contained fragment (characters)", "Matched", "Same verdict", "Same group", "Same call on the paper's parameters", "Both marked"],
                       [[r["threshold"], r["min_fragment"], r["total"]["matched"], r["total"]["v4"], r["total"]["v3"], r["total"]["wp"], r["total"]["both_wp"]] for r in grid]),
                  "The agreement of the two coverage audits on a grid of matching constants.")
    rows = []
    for p in cov["papers"]:
        its = [x for x in p["items"] if cls.get((p["paper"], x["n"]))] or p["items"]
        for level in ("before a table", "on a table", ""):
            sel = [x for x in its if (cls.get((p["paper"], x["n"]), {}).get("level", "") == level)]
            if not sel and level:
                continue
            for data_sel, data_name in ((sel, "all data"), ([x for x in sel if cls.get((p["paper"], x["n"]), {}).get("data") in ("microbiome", "metabolome", "both")], "microbiome or metabolome data")):
                if not data_sel and data_name != "all data":
                    continue
                vc = Counter(x["verdict"] for x in data_sel)
                rows.append([p["paper"], level or "not classified", data_name, len(data_sel), vc.get("planned, same", 0), vc.get("planned, different", 0), vc.get("planned, partial", 0), vc.get("not planned", 0),
                             round(100 * vc.get("planned, same", 0) / len(data_sel), 1) if data_sel else ""])
    B.add("coverage_level", "Coverage by level and data type: analyses of the four Methods sections, and the share planned with the paper's parameters",
          [pipe(["Paper", "Level", "Data", "Analyses", "Planned, same", "Planned, different", "Planned, partial", "Not planned", "Planned, same (%)"], rows),
           "Steps of each plan that the audit neither linked to an analysis nor listed as unmatched are audited in {{T:coverage}}; they are not counted in this table unless the completion audit linked them.", ""],
          "Coverage by level and data type.")
    own = load(PP / "own_data_comparison.json")
    B.add("own_data", "The IBD plan on its own cohort's data: four statements fixed in advance, the platform's result and an independent computation",
          pipe(["Statement", "In the paper", "Platform and independent computation", "Reading"],
               [[k, v["paper"], json.dumps({q: v[q] for q in v if q not in ("paper", "reading")}, ensure_ascii=False)[:900], v["reading"]] for k, v in own.items() if k.startswith("S")]),
          "The IBD plan on its own cohort's data.")

    # ── probes ───────────────────────────────────────────────────────────
    pro = load(R / "entity_cross_study_probes.json")
    probes = pro["probes"]
    emp = [x for x in probes if x["source"] == "emp_release1"]
    rest = [x for x in probes if x["source"] != "emp_release1"]
    def rates(ps):
        fh = [x for x in ps if x["verdict"] == "false hit"]
        wc = [x for x in ps if x["verdict"] in ("right hit", "miss")]
        name = [x for x in fh if x["method"] == "exact"]
        syn = [x for x in fh if x["method"] == "synonym"]
        return [len(ps), len(fh), f"{100 * len(fh) / max(1, len(ps)):.1f}%", len(name), len(syn), len(fh) - len(name) - len(syn), len(wc), sum(1 for x in wc if x["verdict"] == "right hit"), sum(1 for x in wc if x["verdict"] == "miss")]
    rows = [["all probes", *rates(probes)], [f"without the {len(emp)} probes from emp_release1", *rates(rest)]] + [[f"probes from {s}", *rates([x for x in probes if x["source"] == s])] for s in sorted({x["source"] for x in probes})]
    fh = [x for x in probes if x["verdict"] in ("false hit", "miss")]
    B.add("probes", "Cross-study entity-resolution probes: rates by probe set, and every false hit and every miss",
          [f"Rule fixed before the run (`ENTITY_CROSS_STUDY_PROBES_PREREGISTRATION.md`). Right hits: {sum(1 for x in probes if x['verdict'] == 'right hit')}.", ""] +
          pipe(["Probe set", "Probes", "False hits", "False-hit rate", "False hits by identical name", "False hits by role synonym", "False hits by normalized name", "Probes with a counterpart", "Right hits", "Misses"], rows) +
          pipe(["Verdict", "Source schema", "Column probed", "Class", "Target schema", "Returned", "Tier"],
               [[x["verdict"], x["source"], x["column"], x["class"] or "", x["target"], x["hit"], x["method"] or ""] for x in fh]),
          "Cross-study entity-resolution probes: rates by probe set, and every false hit and every miss.")

    # ── post hoc user-error probes ───────────────────────────────────────
    ue = {k: v for k, v in load(R / "planner_benchmark" / "user_error_probes_scores.json").items() if k.startswith("UE")}
    B.add("user_probes", "Post hoc user-error probes: kind, expected answer and each planner's verdict (30 requests built from set F after every pre-registered run; SM6)",
          [f"Built and run after every pre-registered measurement (SM6); none enters a headline number. Rule planner: {sum(1 for v in ue.values() if v['rule'] == 'exact')} as expected, {sum(1 for v in ue.values() if v['rule'] == 'wrong-plan')} planned when it should not have, {sum(1 for v in ue.values() if v['rule'] in ('wrong-clarified', 'clarified'))} asked instead of planning. Language model (prompt v1): {sum(1 for v in ue.values() if v['lm'] == 'exact')} as expected, {sum(1 for v in ue.values() if v['lm'] == 'wrong-plan')} planned when it should not have, {sum(1 for v in ue.values() if v['lm'] == 'clarified')} asked. Verdicts: exact, the expected answer; wrong-plan, a plan where a clarification or refusal was expected or a different plan than the base item's; wrong-clarified, a clarification where the base item's plan was expected; clarified, the expected clarification.", ""] +
          pipe(["Probe", "Kind", "Expected", "Rule planner", "Language model"],
               [[k, v["kind"], v["exp"], v["rule"], v["lm"]] for k, v in sorted(ue.items())]),
          "Post hoc user-error probes: kind, expected answer and each planner's verdict.")

    # ── legacy blocks ────────────────────────────────────────────────────
    for n in range(4, 10):
        body = [blocks[n], ""]
        if n == 4 and N.get("null"):
            nu = N["null"]
            body = [f"Four modules were simulated against their real service functions (SM13), read from `results/null_calibration.json`: differential prevalence, {nu['differential_prevalence']['typeI_at005_pct']}% of features below 0.05 under the null (nominal 5%), with a distribution of probabilities that departs from uniform (KS D = {nu['differential_prevalence']['ks_uniformity']['D']}, n = {nu['differential_prevalence']['n_pvalues']}); metabolite class enrichment, {nu['metabolite_class_enrichment']['typeI_at005_pct']}% of class P values below 0.05, conservative, KS D = {nu['metabolite_class_enrichment']['ks_uniformity']['D']} (n = {nu['metabolite_class_enrichment']['n_pvalues']}); environmental-vector fitting, {round(100 * nu['envfit']['typeI_alpha0.05'], 1)}% below 0.05 and uniform (KS D = {nu['envfit']['ks_uniformity']['D']}, p = {nu['envfit']['ks_uniformity']['p']}); causal-effect estimation, 95% intervals covering the planted effect of {nu['causal_effect']['planted_ate']} in {nu['causal_effect']['coverage_cs']}% of 400 cross-sectional replicates (mean bias {nu['causal_effect']['cross_sectional_WLS_HC1']['bias']}) and {nu['causal_effect']['coverage_cl']}% of 400 longitudinal-clustered replicates (mean bias {nu['causal_effect']['longitudinal_clustered']['bias']}). The two departing modules carry a calibration note in their statistics, a registry constraint and a method-database caution.", ""] + body
        if n == 9:
            body = ["The first report of the four replays, made before the recorded replay of the same plans ({{T:replay}}); where the two differ the recorded replay is the evidence the text uses.", ""] + body
        B.add(LEGACY[n], {4: "Null-calibration simulations", 5: "Adversarial entity-resolution evaluation within a study", 6: "Module registry: category by implementation class",
                          7: "Measured language-model usage by scenario (platform log)", 8: "Planted-chain mediation: ground truth versus recovery",
                          9: "Four-paper and playbook outcomes as first recorded, the four paper plans read from the recorded replay"}[n], body,
              {4: "Null-calibration simulations.", 5: "Adversarial entity-resolution evaluation within a study.", 6: "Module registry by category and implementation class.",
               7: "Measured language-model usage by scenario (platform log).", 8: "Planted-chain mediation: ground truth versus recovery.",
               9: "Four-paper and playbook outcomes: the first report."}[n])

    # ── tests, correction, ledger, platform comparison ───────────────────
    ts, ac, e2 = load(R / "test_suite_summary.json"), load(R / "sample_data_acceptance.json"), load(R / "e2e_summary.json")
    B.add("tests", "Tests, sample-data acceptance and browser-level runs",
          [f"Backend test suite on the software under test: {ts['passed']} passed, {ts['failed']} failed, {ts['skipped']} skipped of {ts['total']}; {ts['planner_tests']['tests_in_files_test_planner_py']} in planner test files.",
           f"Sample-data acceptance: {ac['n_passed']} of {ac['n_datasets']} datasets pass. A dataset passes when no step fails or when the plan returns a clarification; a clarification counts as a pass whether or not it is right.",
           f"Browser-level suite: {e2['passed']} of {e2['total']} pass; failing: {', '.join(e2.get('failing') or []) or 'none'}; recorded cause: {e2.get('cause') or 'none'}.", ""] +
          pipe(["Dataset", "Passed", "Detail"], [[d.get("dataset"), d.get("passed"), str(d.get("detail") or "")[:200]] for d in ac["datasets"]]),
          "Tests, sample-data acceptance and browser-level runs.")
    B.add("correction", "Correction of the measurement environment: the rule fixed in advance (dated 2026-12-14)",
          [(PB / "MEASUREMENT_ENVIRONMENT_CORRECTION.md").read_text().strip().replace("\n# ", "\n#### "), ""],
          "Correction of the measurement environment: the rule fixed in advance.")
    led = load(R / "agent_sessions.json")
    B.add("sessions", "Record of agent sessions: every agent session of this study since 13 December 2026",
          ["From the agent runtime's session records. " + led["limit"] + ". Each session's first message is kept verbatim under `results/agent_sessions/briefs/`.", ""] +
          pipe(["Started", "Ended", "Minutes", "Tokens in (cache read) / out", "Tool uses", "Kind", "Brief (words)"],
               [[r["started"][5:], (r["ended"] or "running")[11:] if r["ended"] else "running", r["duration_min"], (f"{(r['tokens_input'] or 0):,} ({(r['tokens_cache_read'] or 0):,}) / {(r['tokens_output'] or 0):,}" if r["tokens_input"] is not None else "– (–) / –"), (r["tool_uses"] if r["tool_uses"] is not None else "–"), r["kind"], r["brief_words"]] for r in led["sessions"]]),
          "Record of agent sessions: every agent session of this study.")
    s34 = [
        ["Capability", "MicrobiomeAnalyst [[dhariwal2017,lu2023]]", "QIIME 2 [[bolyen2019]]", "Galaxy (with nf-core) [[afgan2018,ewels2020]]", "MetaboT [[bekbergenova2026]]", "Meta2bAnalyst"],
        ["Microbiome and metabolome in one session", "Separate modules", "Microbiome-centred (plugins)", "Any (per pipeline)", "Metabolomics knowledge graph", "Native"],
        ["Routes can be recomposed", "No (fixed routes)", "Plugin composition, command line", "Workflow editor", "Not applicable", "Registry-constrained recomposition"],
        ["Published paper as input", "No", "No", "No", "No", "Paper to plan (Methods to a confirmed plan)"],
        ["Study-type templates", "No", "No", "Shared workflows and nf-core pipelines (file-level parameters)", "No", "Playbooks (design roles resolved against user metadata, with disclosure and refusal)"],
        ["Language-model planning", "No", "No", "No", "Specialised agents (5–8 model calls per question)", "Rules first, model fallback behind guards"],
        ["Deterministic reliability layer", "No", "No", "No", "Agent-side resolvers (model calls)", "Entity resolution, one retry of a failing step, refusal finality, on every plan"],
        ["Planning-accuracy evaluation", "None reported", "None reported", "None reported", "49-question expert-authored benchmark", "50-request development benchmark; request sets blind to frozen planner versions ({{T:cells}} to {{T:pools}})"],
        ["Regression testing of plans", "Not applicable", "Software tests", "Workflow tests", "None reported", "Frozen plan fixtures replayed through the real executor"],
        ["Measured model cost per scenario", "Not applicable", "Not applicable", "Not applicable", "About 22,240 tokens per question, as reported by that system", "Metered per call ({{T:llm_usage}})"],
        ["Deployment", "Public web server", "Local", "Local or public server", "Public demonstrator", "Docker Compose"]]
    B.add("platform", "Platform comparison (architectural)",
          pipe(s34[0], s34[1:]) + ["The comparison is architectural. The figures quoted for other systems are theirs and are not comparable to module-set accuracy.", ""],
          "Platform comparison (architectural).")

    # ── v9: the platform as shipped ──────────────────────────────────────
    def maybe(name):
        f = R / "v9" / name
        return load(f) if f.exists() else None

    reg9 = maybe("module_registry_dump.json")
    if reg9:
        B.add("modules_v9", f"The module library of the software under test ({reg9['n_modules']} modules): category, required inputs and fidelity record",
              pipe(["Module", "Category", "Required inputs", "Fidelity record", "Reference implementation", "What running it needs"],
                   [[n, m["category"], ", ".join(k for k, v in m["input_requirements"].items() if v == "required") or "—",
                     m["fidelity"], (m.get("reference") or "—").replace("|", "/")[:90], (m.get("resources") or "—").replace("|", "/")[:70]]
                    for n, m in sorted(reg9["modules"].items())]) +
              ["Fidelity records are the registry's own words, read as the executor reads them: published software (the original R package through the embedded bridge, or a published Python implementation); reimplementation of a published method; in the style of a published approach; disclosed approximation; or no record (standard procedures, utilities, and Python implementations of named methods not compared with reference software).", ""],
              f"The shipped module library ({reg9['n_modules']} modules): category, required inputs and fidelity record.")
    mx9 = maybe("sample_data_matrix.json")
    if mx9:
        B.add("matrix_v9", f"Acceptance matrix: every module on each of the {WORDS[mx9['n_datasets']] if mx9.get('n_datasets') in WORDS else mx9['n_datasets']} datasets the platform offers from its pages ({mx9['cells']} cells{'; ' + mx9['_meta']['title_note'] if mx9['_meta'].get('title_note') else ''})",
              pipe(["Dataset", "Cells", "Complete", "Refused (error caught)", "Crashed or timed out", "Condition named in the text (most frequent)"],
                   [[d, v["cells"], v["complete"], v["refused"], v["crash"], "; ".join(f"{k} ({n})" for k, n in v.get("top_reasons", [])[:4]) or "—"]
                    for d, v in mx9["by_dataset"].items()]) +
              ["A cell is complete when the module returns a result, refused when the driver catches an error the module raised, whatever its text (whether the text names the missing input or the condition is a separate reading by one session, Methods), and a crash when its process exits abnormally or exceeds the wall-clock limit. Each cell ran in its own process after a validation step, with the parameters a plan would carry for that dataset (Table S§Lmatrix_params§).", ""],
              f"Acceptance matrix of every module on every bundled dataset ({mx9['cells']} cells).")
        if mx9.get("params_by_dataset"):
            KEYS = [("group_column", "Grouping"), ("reference_group", "Reference level"), ("case_group", "Case group"), ("subject_column", "Subject"),
                    ("time_column", "Time"), ("site_column", "Site"), ("outcome_column", "Outcome"), ("covariates", "Covariates")]
            def cell(d, k):
                vs = mx9["params_by_dataset"].get(d, {}).get(k, [])
                return "; ".join("—" if v in (None, [], "") else (", ".join(map(str, v)) if isinstance(v, list) else str(v)) for v in vs) or "—"
            B.add("matrix_params", "The dataset-level parameters a plan would carry for each dataset of the acceptance matrix",
                  ["Read from the per-cell records of the matrix (`params` of every record in `docs/validation/sample_data_modules/matrix.json` of the software repository): for each dataset, the distinct values its cells hold for the columns a user of that dataset would name. One parameterization per cell was run; a module's own parameters vary by module and stay in the per-cell record.", ""] +
                  pipe(["Dataset", *[label for _, label in KEYS]], [[d, *[cell(d, k) for k, _ in KEYS]] for d in mx9["datasets"]]),
                  "Dataset-level parameters of the acceptance matrix.")
    # the same parameters derived a second time, blind to the first derivation, and the matrix re-run under them (round-6 review, R2-M3)
    ms = N.get("v9", {}).get("mapping_second")
    if ms:
        agr = load(R / "v9" / "matrix_mapping_second" / "agreement.json")
        sens = agr.get("sensitivity") or {}
        _rep = sens.get("replicate") or {}
        _same_txt = (f"all {_rep['cells']}" if not _rep.get("status_changes") else f"{_rep['cells'] - _rep['status_changes']} of {_rep['cells']}") if _rep else ""
        _shown = lambda st: "refused" if st == "error" else st  # noqa: E731
        B.add("matrix_mapping_second", "The acceptance matrix's parameters derived a second time, blind to the first derivation, and the whole matrix run under the second derivation",
              ["The eight roles of each dataset (group, reference level, case level, subject, time, site, outcome and covariates) were named again by one isolated language-model session given only the metadata summaries of the nine datasets "
               "and the role definitions (`matrix_mapping_second/BRIEF.md`, `metadata_summaries.json`; its answers in `mappings_blind.json`). The driver's mappings are `FAMILY` of `scripts/sample_data_module_matrix.py`. "
               f"{ms['agree']} of the {ms['total']} roles agree. Both derivations are model sessions'; agreement shows that the metadata make a role plain, not that a person would choose alike. "
               + (f"The whole matrix was also run, with the same driver, under the second derivation for all nine datasets "
                  f"(the eight roles of the driver's per-dataset mapping replaced for every dataset; the driver's module-specific parameters are not roles and were left as written): "
                  f"{sens.get('cells')} cells, {sens.get('params_differing_from_first')} with other parameters than under the first derivation and {sens.get('status_changes')} with another status; the rows that changed status are listed. "
                  f"Under the first derivation the same {sens.get('cells')} cells had {json.dumps(sens.get('status_counts_first_same_cells'))}; under the second, {json.dumps(sens.get('status_counts_second'))} "
                  f"(the driver's class name for a refused cell is `error`). "
                  + (f"A control run of the whole matrix in which the driver's own mappings were left in place gave the same status in {_same_txt} cells "
                     f"({json.dumps(_rep['status_counts'])}) and, run times set aside, another recorded result in {_rep.get('results_differing_from_first_ignoring_run_times', 0)}, the run-to-run control (`matrix_mapping_second/sensitivity/replicate/`). " if _rep else "")
                  + f"In the {'dataset' if len(sens.get('datasets_with_identical_mappings', [])) == 1 else 'datasets'} whose two derivations agree on every role ({', '.join(sens.get('datasets_with_identical_mappings', []))}), "
                  f"{sens.get('identical_mapping_changes')} of {sens.get('identical_mapping_cells')} cells changed status (`matrix_mapping_second/sensitivity/`)." if sens else "")
               + " Computed by `scripts/matrix_mapping_second.py` (`results/v9/matrix_mapping_second/agreement.json`).", ""] +
              pipe(["Dataset", "Roles agreeing", "Role", "First derivation", "Second derivation"],
                   [[d, f"{v['agree']} of {ms['roles_per_dataset']}", r, json.dumps(x["driver"], ensure_ascii=False), json.dumps(x["blind"], ensure_ascii=False)]
                    for d, v in agr["per_dataset"].items() for r, x in v["differences"].items()] +
                   [[d, f"{v['agree']} of {ms['roles_per_dataset']}", "—", "—", "—"] for d, v in agr["per_dataset"].items() if not v["differences"]]) +
              (["Cells whose status changed under the second derivation", ""] +
               pipe(["Dataset", "Module", "Status, first derivation", "Status, second derivation"],
                    [[c["dataset"], f"`{c['module']}`", _shown(c["first"]), _shown(c["second"])] for c in sens.get("changes", [])]) if sens else []) +
              (["Cells under the second derivation, by dataset and status", ""] +
               pipe(["Dataset", "complete", "error"],
                    [[d, sum(1 for c in sens_rows if c["dataset"] == d and c["status"] == "complete"), sum(1 for c in sens_rows if c["dataset"] == d and c["status"] != "complete")]
                     for d in sorted({c["dataset"] for c in sens_rows})]) if (sens_rows := [json.loads(l) for l in (R / "v9" / "matrix_mapping_second" / "sensitivity" / "results.jsonl").read_text().splitlines() if l.strip()] if (R / "v9" / "matrix_mapping_second" / "sensitivity" / "results.jsonl").exists() else []) else []),
              "The acceptance matrix's parameters derived a second time, blind to the first derivation.")
    # the refusal texts read twice more, blind, under one rule, and the fault-signature screen (round-7 review, R2-m6: a table behind the counts of the Results)
    _rr_p = R / "v9" / "matrix_refusal_reading.json"
    if _rr_p.exists():
        _rr = load(_rr_p)
        _cl = _rr["_meta"].get("classes", {})
        _codes = sorted({c for rd in _rr["class_counts"].values() for c in rd})
        # the texts the two readings class differently, with each session's class
        _diff = _rr["agreement"].get("different_class", [])
        _cells = {t["id"]: t for t in load(R / "v9" / "matrix_refusal_reading" / "refusal_texts.json")}
        _cls = {rd: {r["id"]: r["class"] for r in rows} for rd, rows in _rr["readings"].items()}
        B.add("refusal_reading", "The refusal texts of the acceptance matrix read twice more, blind, under one written rule, and screened for the signatures of a software fault",
              ["Two isolated sessions, each given the rule (`matrix_refusal_reading/REFUSAL_TEXT_READING_RULE.md`) and the texts only, blind to each other and to the reading of the session that ran the matrix, "
               "classed every text; a screen searched the same texts for a Python error class, a traceback, `NoneType`, a shape, index or type error (`scripts/matrix_refusal_reading.py`; `results/v9/matrix_refusal_reading.json`).", ""] +
              pipe(["Reader"] + [f"{c}: {_cl.get(c, '')}" for c in _codes],
                   [[f"reader {i + 1}"] + [_rr["class_counts"][rd].get(c, 0) for c in _codes] for i, rd in enumerate(_rr["class_counts"])]) +
              ["", ""] +
              pipe(["Measure", "Value"],
                   [["Texts read by each session", _rr["n_texts"]], ["Texts classed alike by both", _rr["agreement"]["same_class"]],
                    ["Cohen's κ between the two readings", _rr["agreement"]["cohen_kappa"]],
                    ["Texts either session classed as a fault or unclear", _rr["agreement"].get("any_D_or_E_by_either_reader", 0)],
                    ["Texts with a fault signature (screen)", _rr["fault_signature_screen"]["texts_with_a_signature"]]]) +
              (["", "The texts the two readings class differently, each between a missing input and a condition the data do not meet:", ""] +
               pipe(["Text", "Dataset", "Module", "Reader 1", "Reader 2"],
                    [[i, _cells.get(i, {}).get("dataset"), _cells.get(i, {}).get("module"), _cls["reader1"].get(i), _cls["reader2"].get(i)] for i in _diff]) if _diff else []),
              "The refusal texts read twice more and screened.")
    # the properties the protocols checked in the platform under test and the regression test that holds each (the table states the
    # properties as they now hold; the software repository's change log records when and how each was corrected)
    held_rows = [
        ["executor (the engine against itself)", "Workflow Builder round trip: the engine against itself",
         "an ordination gives the same statistic bit for bit on repeated fits; no unseeded draw is made from the global generator; a permutation test runs on one thread and the thread count is restored afterwards",
         "`test_the_pca_ordination_repeats_bit_for_bit`, `test_every_pca_in_the_services_is_seeded`, `test_no_unseeded_draw_from_the_global_generator`, `test_the_thread_count_is_restored_afterwards` (`test_deterministic.py`)"],
        ["executor (the execution stream)", "Workflow Builder round trip: the execution stream",
         "a frame of the execution stream carries a non-finite number as null, so a browser's parser accepts every frame",
         "`test_non_finite_numbers_go_out_as_null`, `test_the_execution_stream_carries_strict_json` (`test_sse_json.py`)"],
        ["`cross_site_permanova`", "acceptance matrix (reading of completed cells)",
         "each site's explained variance is that site's own share of the total; a saturated model keeps its residual degrees of freedom; every term is tested against the shared permutation set, as vegan's adonis2 does",
         "`test_the_model_r2_is_the_model_sum_of_squares_over_the_total`, `test_the_cumulative_model_keeps_residual_degrees_of_freedom`, `test_db_permanova_matches_vegan_adonis2`"],
        ["`diablo`, `spls` (R engine)", "acceptance matrix (reading of refusal texts)",
         "features of near-zero variance are removed before the mixOmics fit and named in the report", "`test_diablo_removes_near_zero_variance_features_before_the_fit`"],
        ["`rarefaction`", "acceptance matrix (reading of refusal texts)",
         "a percent table is refused with the reason; proportions keep the pseudo-count path and say so", "`test_rarefaction_refuses_a_percent_table_and_says_why`, `test_rarefaction_keeps_the_pseudo_count_path_for_proportions_and_names_it`"],
        ["`sparse_cca`, `rda`", "acceptance matrix (wall-clock limit)",
         "the linear-algebra library opens at most four threads per process; the redundancy analysis forms its hat matrix once", "`test_rda_permutation_test_is_unchanged_by_the_gather_form_and_survives_zero_permutations`"],
        ["data validator", "acceptance matrix (reading of completed cells)",
         "a table that is neither counts nor proportions is named, with the distances that suit it", "`test_the_validator_names_a_table_that_is_neither_counts_nor_proportions`, `test_counts_proportions_and_percent_tables_carry_no_scale_warning`"],
        ["`spiec_easi`", "acceptance matrix (reading of completed cells)",
         "the stability selection takes the lambda at which the selection path becomes unstable, not the densest end; a planted support is recovered and the network is far from complete", "`test_planted_edges_are_recovered_and_the_network_is_far_from_complete`, `test_stars_index_is_the_densest_lambda_before_the_instability_crosses`, `test_neighborhood_path_agrees_with_one_cold_fit_per_lambda`"],
        ["executor (the run against the preview)", "preview against the run, on the paper plans",
         "the run refuses, in the preview's sentence, a column-naming parameter that names no column of the session, before the module is called; a step whose columns the session holds runs",
         "`test_the_run_refuses_what_the_preview_foresees_and_runs_no_module`, `test_a_step_whose_columns_the_session_holds_still_runs_after_the_check` (`test_preview_corrections.py`)"],
        ["`sparse_cca`", "reference test",
         "canonical correlations lie within their range and the module equals PMA's `CCA` where that package is installed and the singular value decomposition at its unpenalised limit; the L1 bounds hold and the solution is a fixed point of the alternating update",
         "`test_sparse_cca_reference.py` (9), `test_sparse_cca_pma.py` (5, where PMA is installed)"],
        ["executor (the retry)", "retry on planted failures",
         "a member of a covariate list is removed only when it is named in the error and the session lacks it; a reference level only when it is not a level of the grouping column",
         "`test_a_covariate_the_session_holds_is_kept_when_the_error_lists_it`, `test_a_reference_level_the_column_holds_is_not_dropped` (`test_repair_loop.py`)"],
        ["`partial_mantel`, `layer_association`, `integration_strategy`, `knowledge_linked_association`", "retry on planted failures",
         "a covariate the metadata lacks is refused, named; the retry then filters the list with a record", "`test_resolve_covariates_matches_case_insensitively_and_refuses_what_is_absent` (`test_covariate_resolution.py`)"],
        ["`metabolome_marker`", "retry on planted failures",
         "a reference level the executor names for a numeric grouping column, as a string, is found", "`test_marker_finds_a_reference_level_the_executor_names_as_a_string` (`test_covariate_resolution.py`)"],
        ["executor (the grouping of a step)", "sample-data acceptance on the thirteen datasets",
         "a step of a module that cannot run without a grouping, in a plan that names none, is grouped by the session's own visit or time column, else by a column named like a grouping variable, disclosed as a correction; a session with neither is refused before the module is called",
         "`test_a_grouping_left_unnamed_is_taken_from_the_session`, `test_the_sessions_time_column_is_the_grouping_when_it_has_one`, `test_a_grouping_named_by_the_plan_is_never_second_guessed`, `test_a_session_without_any_grouping_is_refused_in_one_sentence`, `test_a_module_that_runs_ungrouped_is_left_alone`, `test_the_marker_step_runs_where_it_failed_on_the_demo_default` (`test_executor_default_group.py`)"],
        ["API (`POST /agent/analyze`)", "sample-data acceptance on the thirteen datasets",
         "the one-shot endpoint plans with the session's metadata table, as the plan endpoint does, so that the design-aware adjustments fire and no column of another dataset is named",
         "`test_one_shot_plan_receives_the_sessions_metadata` (`test_analyze_plan_context.py`)"],
        ["API (`POST /sessions/{id}/analyze/pathway`)", "reading of the analysis-page endpoint check's record",
         "a KO-to-pathway map that cannot be fetched or found in the cache is refused, with the reason and the remedy, as a 400, where the route raised and the page saw a 500; the endpoint check records a route that raises as a failure and exits non-zero on any call that neither returns content nor is refused with an explanation",
         "`test_unreachable_kegg_is_refused_with_the_explanation_not_a_500` (`test_sample_data_refusals.py`)"],
        ["web interface (the data source selector and the account page)", "browser suite on the no-key stack",
         "every dataset of the account is listed under My Data and can be chosen, however many the account holds; the list is read page by page to its end where one page of a hundred was read",
         "`a dataset created after a hundred others is listed under My Data and can be chosen` (`frontend/e2e/my_data_paging.spec.ts`; it failed before the fix)"],
        ["`enterotype`", "blind second reading of a stratified sample of completed cells",
         "the explained variance of the ordination is each retained axis's share of the whole positive inertia, not of the retained axes' own sum",
         "`test_variance_explained_is_against_the_whole_inertia` (`test_p1_modules.py`)"],
    ]
    B.add("defects_found", "Properties the protocols checked in the platform under test, and the regression test that holds each",
          ["Each property is held by the test named, a file under `backend/tests` of the software repository. "
           "The acceptance matrix's readings reach a property only where a completed or refused status did not show it; the preview against the run, the reference test and the planted failures are the protocols that reach the rest.", ""] +
          pipe(["Module or component", "Protocol", "Property held", "Regression test"], held_rows),
          "Properties the protocols checked in the platform under test, and the regression test that holds each.")
    # the preview against the run, the retry on planted failures, the canvas's own round trip and the two blind readings of completed cells
    _pr = N.get("v9", {}).get("preview_run") or {}
    if _pr:
        B.add("preview_run", "The preview against the run, step by step, on the frozen paper plans",
              ["For every step of the five replays the corrections and the refusal the preview endpoint foresees were compared with the corrections and the outcome the live replay recorded (`scripts/paper_plan_preview_vs_run.py`; Methods). "
               f"Of {_pr.get('n_compared')} steps the replays reached, {_pr.get('n_agree_ran')} completed with the corrections foreseen and {_pr.get('n_agree_refused')} were refused as foreseen; "
               f"{_pr.get('n_not_foreseen')} failed inside their modules (not foreseen by any preview), {_pr.get('n_corrections_differ')} refused steps carried a different corrections record (the step-error frame holds no corrections), {_pr.get('n_not_reached')} were never reached and are not compared. "
               f"Foreseen refusals: {_pr.get('n_foreseen_refusals')}; of them run to completion: {_pr.get('n_foreseen_but_ran')}.", ""] +
              pipe(["Plan", "Dataset", "Steps", "Compared", "Agree: ran as foreseen", "Agree: refused as foreseen", "Failed inside the module", "Corrections differ", "Not reached"],
                   [[x["plan"], x["dataset"], x["n_steps"], x["n_compared"], (x.get("classes") or {}).get("agree: ran, no refusal foreseen", 0), (x.get("classes") or {}).get("agree: refused, refusal foreseen", 0),
                     (x.get("classes") or {}).get("refused in the run, not foreseen (a failure inside the module)", 0), (x.get("classes") or {}).get("corrections differ", 0), (x.get("classes") or {}).get("not reached in the run", 0)]
                    for x in (load(R / "paper_plan_provenance" / "PREVIEW_VS_RUN.json").get("pairs", []) if (R / "paper_plan_provenance" / "PREVIEW_VS_RUN.json").exists() else [])]),
              "The preview against the run, step by step.")
    _rl = N.get("v9", {}).get("retry_live") or {}
    if _rl:
        B.add("retry_live", "The executor's retry on planted failures, through the live endpoints",
              ["Nine single-step plans carrying the failures the retry's rule names were sent through the preview and the execution endpoint of a stack built from the software under test "
               f"(`scripts/retry_live.py`; Methods). The retry fired on {_rl.get('n_retry_fired')} of {_rl.get('n_cases')} and each retried result equalled the run of the repaired plan; {_rl.get('n_refused_without_retry')} {'step was' if _rl.get('n_refused_without_retry') == 1 else 'steps were'} refused without a retry; "
               f"{_rl.get('n_with_a_correction')} carried a correction the preview had foreseen.", ""] +
              pipe(["Case", "Module", "Parameters as written", "Outcome", "Corrections foreseen", "Retry", "Identical to the repaired plan"],
                   [[c["case"], f"`{c['module']}`", ", ".join(f"{k}={v}" for k, v in (c.get("params") or {}).items()) or "—",
                     (c.get("outcome") or "").replace("step_", "").replace("_", " "),
                     "; ".join(f"{x['parameter']}: {x['from']} → {x['to']} ({x['kind']})" for x in (c.get("corrections") or [])) or "—",
                     "; ".join(f"{x['parameter']}: {x['from']} → {x['to']}" + (f" ({x['note']})" if x.get('note') else "") for x in (c.get("repairs") or [])) or "none",
                     ("yes" if c.get("repaired_identical") else ("—" if c.get("outcome") != "step_complete" else "not compared"))]
                    for c in (_rl.get("cases") or [])]),
              "The retry measured on planted failures.")
    _cv = N.get("v9", {}).get("canvas") or {}
    if _cv:
        B.add("canvas_roundtrip", "The Workflow Builder round trip on plans drawn on the canvas, through the page's own controls",
              ["Six plans were drawn in the browser (bricks dragged from the palette, parameters typed in the panel, nodes placed), saved with the page's Save control (A), loaded on a fresh page with its Load control and saved again (B); A and B must be equal as plan and as layout, and what the server keeps must equal what was posted. "
               "One edit was then made (a parameter, a node moved, a brick added) and the third payload (C) must equal A plus exactly that edit. The loaded plan A was run twice from the Run button on each of two sessions; the two streams are compared without their timing fields and, per step, the summary statistics. "
               f"The canvas draws no edge, so every drawn plan's steps have no dependencies ({_cv.get('n_dependencies')} dependencies over {_cv.get('n_steps')} steps). Record: `results/v9/workflow_builder_canvas_roundtrip.json`.", ""] +
              pipe(["Plan", "Bricks", "Parameters typed", "A = B (plan and layout)", "Server keeps what was posted", "C = A + the edit", "Session", "Steps", "Complete", "Outcomes equal on a second run", "Stream equal without timing", "Statistics identical"],
                   [[p["plan"], p["n_steps"], p["n_params_typed"], "yes" if p["identity"]["plan_equal"] and p["identity"]["layout_equal"] else "no", "yes" if p.get("stored_equals_posted") else "no",
                     "yes" if p["edit"]["expected_plan_equals"] and p["edit"]["expected_layout_equals"] else "no", sess, v["n_steps"], v["n_complete"],
                     "yes" if v["outcomes_equal"] else "no", "yes" if v.get("stream_identical_without_timing") else "no", f"{v['n_statistics_identical']} of {v['n_statistics_compared']}"]
                    for p in (_cv.get("rows") or []) for sess, v in p["per_session"].items()]),
              "Plans drawn on the canvas: identity after the page's own save and load, the edit carried, two runs per session.")
    _sr, _ss = N.get("v9", {}).get("second_reading") or {}, N.get("v9", {}).get("second_reading_sample") or {}
    if _sr or _ss:
        def _flag_txt(reading_dir):
            rd_ = R / "v9" / reading_dir
            return json.loads((rd_ / "reading.json").read_text()).get("defects", []) if (rd_ / "reading.json").exists() else []
        _rows = []
        if _sr:
            _rows.append(["All completed cells of one dataset (Multi-omics)", _sr.get("n_cells"), _sr.get("n_unjudgeable"), _sr.get("n_judged"), _sr.get("n_flagged"),
                          "; ".join(f"`{d.get('module')}`" for d in _flag_txt("matrix_completed_second_reading")) or "—", "none a defect on examination (`ADJUDICATION.md`)"])
        if _ss:
            _rows.append(["Stratified random sample, ten completed cells per dataset (seed " + str(_ss.get("seed")) + ")", _ss.get("n_cells"), _ss.get("n_unjudgeable"), _ss.get("n_judged"), _ss.get("n_flagged"),
                          "; ".join(f"`{d.get('dataset')}`/`{d.get('module')}`" for d in _flag_txt("matrix_completed_second_reading_sample")) or "—", "two flags no defect on examination; two cells hold one, corrected (`ADJUDICATION.md`: the enterotype ordination's explained variance was taken over the retained axes alone)"])
        B.add("second_reading", "The blind second reading of completed acceptance-matrix cells",
              ["Each reading was made by one isolated session given the cells' module, data description, parameters as run and recorded summary, and a written rule, blind to the first reading and to every other file (`BRIEF.md` in each directory; the sample's rule of draw is `PREREGISTRATION.md`). "
               "Unjudgeable: the summary carries no number to judge. The flags and what became of them are in each directory's `ADJUDICATION.md`.", ""] +
              pipe(["Population", "Cells read", "Unjudgeable", "Judged", "Flagged", "Flagged cells", "On examination"], _rows),
              "The blind second reading of completed cells, on one dataset and on a stratified sample over all nine.")
    B.add("abbreviations", "Abbreviations",
          ["Expanded at first use in the main text where the text allows; listed here once for reference.", ""] +
          pipe(["Abbreviation", "Meaning"],
               [["2bRAD", "2b-restriction site-associated DNA"], ["ANI", "average nucleotide identity"], ["ANOSIM", "analysis of similarities"], ["API", "application programming interface"],
                ["AUC", "area under the receiver-operating characteristic curve"], ["CCA", "canonical correlation analysis (sparse CCA, the penalized matrix decomposition)"], ["CLR", "centered log-ratio"],
                ["DIABLO", "data integration analysis for biomarker discovery using latent components"], ["FDR", "false discovery rate"], ["HAllA", "hierarchical all-against-all association"],
                ["HUMAnN", "HMP Unified Metabolic Analysis Network"], ["ICC", "intraclass correlation coefficient"], ["KEGG", "Kyoto Encyclopedia of Genes and Genomes"], ["KO", "KEGG orthology"],
                ["KS", "Kolmogorov–Smirnov"], ["MaAsLin", "multivariable association with linear models"], ["MCP", "Model Context Protocol"], ["MIMOSA2", "metabolic network-based tool for inferring mechanism-supported relationships in microbiome–metabolome data (a method, named in its paper's title)"],
                ["MOFA", "multi-omics factor analysis"], ["OPLS-DA", "orthogonal partial least-squares discriminant analysis"], ["PMA", "penalized multivariate analysis (the R package of sparse CCA)"],
                ["PERMANOVA", "permutational multivariate analysis of variance"], ["RGCCA", "regularized generalized canonical correlation analysis"], ["SSE", "server-sent events"], ["SNF", "similarity network fusion"],
                ["SPIEC-EASI", "sparse inverse covariance estimation for ecological association and statistical inference"], ["StARS", "stability approach to regularization selection"],
                ["VIP", "variable importance in projection"]]),
          "Abbreviations used in the main text and the Supplementary Information.")
    eq9 = maybe("workflow_builder_equivalence.json")
    if eq9:
        B.add("builder_v9", "Workflow Builder round trip: every playbook, three runs each",
              pipe(["Playbook", "Steps", "Plan identical after save and load", "Layout identical", "Same steps and outcomes", "Statistics identical (engine repeat)", "Statistics identical (round trip)", "Steps with statistics compared", "Largest relative difference", "Seconds (run 1 + run 2 + reloaded)"],
                   [[r["playbook"], r.get("n_steps"), r.get("plan_identical_after_round_trip"), r.get("layout_identical_after_round_trip"), r.get("same_steps_and_outcomes"),
                     r.get("engine_repeat", {}).get("statistics_identical"), r.get("statistics_identical"), r.get("statistics_compared_steps"),
                     r.get("statistics_max_relative_difference"), f"{r.get('direct_a_seconds')} + {r.get('direct_b_seconds')} + {r.get('reloaded_seconds')}"]
                    for r in eq9["round_trips"]]) +
              ["What the save endpoint refuses", ""] +
              pipe(["Case", "Status", "Expected", "Detail"],
                   [[x["case"], x["status"], x["expected"], x.get("detail", "")] for x in eq9["refusals"]]) +
              [f"Frames of the event stream the browser could not parse: {eq9['summary'].get('sse_frames_the_browser_cannot_parse')}.", ""],
              "Workflow Builder round trip: every playbook, three runs each.")
    acc9 = maybe("access_control.json")
    if acc9:
        pins = {"test_mcp_server_auth.py": "The MCP endpoint refuses a request without a token; a deployment token enters as the service identity; a user's own token enters as that user and is what the loopback sends; a disabled account's token is refused; with accounts off everything passes",
                "test_session_access_guard.py": "The agent endpoints that carry the session id in the body: another user's session is refused, a guest is asked to sign in, the owner is served",
                "test_api_workflows.py::TestWorkflowOwnership": "A saved workflow is visible, overwritable and deletable only by its owner or an administrator; workflows saved before accounts existed are shared and read-only; the same name in two accounts gives two workflows",
                "test_api_workflows.py::TestOwnershipMigration": "A workflow table without an owner column is migrated at start-up with its rows kept, once",
                "test_sse_json.py": "Every frame of the execution stream is JSON a browser can parse; a step whose statistics hold empty cells sends them as null, through the real route",
                "test_deterministic.py": "Permutation tests run on one thread and repeat bit for bit; every PCA call in the services carries a seed"}
        B.add("access_v9", "Tests of account isolation, of the execution stream and of determinism",
              pipe(["Test file (class)", "Tests", "What it pins"], [[k, v, pins.get(k, "")] for k, v in acc9["tests"].items()]) +
              [f"End-to-end specifications of the software repository (`frontend/e2e/`): {', '.join('`' + x + '`' for x in acc9['e2e_specs'])}; the continuous-integration workflow runs `modules`, `workflow_builder`, `mcp_access` and `paper2agent`.", ""],
              "Tests of account isolation, of the execution stream and of determinism.")
    heldout_t1 = (R / "table1_heldout.md")
    if heldout_t1.exists():
        B.add("versions_x_sets", "Planner versions against request sets",
              [re.sub(r"^\*\*Table 1\.", "**Table S§VERSIONS§.", heldout_t1.read_text().strip(), count=1, flags=re.M).replace("§VERSIONS§", str(-1)).replace("§", "‖"), ""],
              "Planner versions against request sets.")
    # ── round-4 review: the design in one table; what was measured against what ships; the ablation; every false hit ──
    cells_tl = {(c["set"], c["version"]): c["status"] for c in tl.get("cells", [])}
    vers = ["base", "it1", "it2", "it3", "it4"]
    def blind_to_every_version(s_: str) -> str:
        sts = {cells_tl.get((s_, v), "") for v in vers}
        if sts == {"blind"}:
            return "yes"
        if sts <= {"blind", "qualified"}:
            return "qualified"
        return "no (" + ", ".join(sorted(sts - {"blind"})) + ")"
    def blind_to_every_prompt(s_: str) -> str:
        sts = {N["lm"]["per_set"][s_][p_]["status"] for p_ in ("llmv0", "llmv1") if s_ in N["lm"]["per_set"] and p_ in N["lm"]["per_set"][s_]}
        return "yes" if sts == {"blind"} else "no (" + ", ".join(sorted(sts - {"blind"})) + ")"
    design_rows = []
    for s_ in "ABCDEFGH":
        ps = N["sets"]["per_set"][s_]
        committed = (tl.get("sets", {}).get(s_, {}) or {}).get("items", {}).get("time", "")[:10]
        design_rows.append([f"Set {s_}", f"{ps['items']} ({ps['plan']} / {ps['refusal']})", ps["sources"],
                            "the working session, no fixed rule" if s_ == "A" else ("an isolated agent session; dated before its first run; decision rule fixed in advance" if s_ >= "C" else "an isolated agent session; dated before its first run; no rule fixed in advance"),
                            committed or "—", blind_to_every_version(s_), blind_to_every_prompt(s_),
                            "every comparison" if blind_to_every_version(s_) == "yes" else "the comparisons its status allows (SM4)"])
    B.add("design", "The design of the planner evaluation in one table: request sets, what each is blind to, and the comparisons each enters",
          ["One row per request set. Requests are given as all (supported / refusal); sources are the papers and reviews the requests were derived from. "
           "Blinding status is derived from the histories of both repositories by script (SM4; Supplementary Fig. 3; Table S§Ltimeline§): a set is blind to every rule-planner version when no version was written with knowledge of it, "
           "qualified when one cell is qualified, and otherwise in-distribution for the versions written from it. The language-model prompts were frozen separately: version 0 before any set, version 1 from set F alone.", ""] +
          pipe(["Set", "Requests (supported / refusal)", "Sources", "Authored by", "Items dated", "Blind to every rule-planner version", "Blind to every prompt", "Enters"], design_rows),
          "The design of the planner evaluation.")
    B.add("configurations", "What was measured against what ships: the three gaps between the evaluated and the released configurations, and the matrix measured as shipped",
          ["Each gap is disclosed where its numbers appear (Results; Discussion). The first two need the paid model endpoint, which the automated workflow does not use; the third is a property of the calendar: no request set was written after the release planner's added lines existed. "
           "The acceptance matrix was measured as shipped and has no gap; its row records that.", ""] +
          pipe(["Component", "Measured in this paper", "What ships", "Why not measured as shipped", "Where stated"],
               [["Paper-derived plans",
                 f"four plans captured on 2026-11-06 (three) and frozen on 2026-11-12 (one), by Moonshot's `moonshot-v1-8k` or a model not recorded, over a {N['v9']['registry_at_capture']}-module registry; replayed and audited as captured",
                 f"the current model over the release registry ({N['v9']['modules']['n']} modules), with the reading model, its date and the registry recorded with every plan (`built_with`)",
                 "making the four plans with the current model needs the paid model endpoint (author item U13); the resolver probes use no model and describe the release resolver",
                 "Results (paper-derived plans); Discussion; Table 1"],
                ["Production configuration of the planner",
                 "simulated from recorded outputs: on every request the rule planner marked as a plain clarification, the recorded language-model output was substituted for the rule output; the fallback's own prompt was not run on the sets (SM7)",
                 "the rule planner, with the language model consulted through the platform's fallback prompt where the rules return a plain clarification",
                 "running the fallback prompt on eight sets needs the paid model endpoint",
                 "Results (planner); SM7; Table 1"],
                ["The release planner",
                 "run once on every set, in rule and in production mode, after the evaluations (Table S§Lship§); it gives the last revision's verdict on every request but HF74 of set F, which the last revision refused and it planned, and its plans differ on two requests both get wrong (HF66 of set F and HH31 of set H)",
                 "the release planner itself",
                 "its source postdates every set, so it enters no blinded comparison; the sets were written before its added lines existed",
                 "Results (planner); Methods (Planner evaluation); Table S§Lship§"],
                ["The acceptance matrix",
                 "the acceptance matrix on the software under test, its record in the evidence repository; the properties its readings reach are held by regression tests (Table S§Ldefects_found§)",
                 "the software under test, which holds every correction (Table S§Ldefects_found§)",
                 "no gap: measured as shipped",
                 "Results (acceptance matrix); Methods (Acceptance matrix); Table S§Ldefects_found§"]]),
          "What was measured against what ships.")
    ab = N.get("ablation")
    if ab:
        bc = ab["bridge"]["cells"]
        br_txt = (f"of the {bc.get('replay complete | ablation complete', 0) + bc.get('replay complete | ablation error', 0)} steps the replay completed, "
                  f"{bc.get('replay complete | ablation complete', 0)} complete here and {bc.get('replay complete | ablation error', 0)} are refused here (run alone, without the retry); "
                  f"of the {bc.get('replay refused | ablation complete', 0) + bc.get('replay refused | ablation error', 0)} the replay refused, "
                  f"{bc.get('replay refused | ablation error', 0)} are refused here and {bc.get('replay refused | ablation complete', 0)} complete here; "
                  f"of the {bc.get('replay not reached | ablation complete', 0) + bc.get('replay not reached | ablation error', 0)} the replay did not reach (a dependency had failed), "
                  f"{bc.get('replay not reached | ablation complete', 0)} complete and {bc.get('replay not reached | ablation error', 0)} are refused here; "
                  f"among the steps complete in both, run as written {bc.get('both complete | as written identical', 0)} give the same result, {bc.get('both complete | as written different', 0)} a different result "
                  f"and {bc.get('both complete | as written refused as written', 0)} are refused"
                  + (f"; {bc['replay complete after a retry']} of the replay's completions came after a retry" if bc.get("replay complete after a retry") else "") + ".")
        B.add("ablation", "The reconciling layer switched off: every analysis step of the frozen paper plans run with its parameters as written",
              [f"Every analysis step of the five replays (the four plans on the bundled gingival cohort; the IBD plan on the HMP2/IBDMDB tables) ran twice inside the backend container: reconciled, as the executor runs it, and as written, "
               f"with the executor's parameter normalisation replaced by a no-op and the tables wired by the module's declared inputs as before (Methods). Of {ab['n']} analysis steps ({ab['left_out']} that summarise or read other steps' results left out), "
               f"{ab['uncorrected']} carried no record and {ab['written_identical']} gave the same result in both runs; of the {ab['corrected']} with a record, {ab['written_different']} completed as written with a different result and no error, "
               f"{ab['written_refused']} were refused as written and completed reconciled, {ab['corrected_identical']} gave the same result; {ab['refused_both']} steps refused in both runs. The {ab['changed']} steps the layer changed are listed with what the live replay recorded for each. "
               "The outcome of a run is read as the live execution path reads a step: an exception, an error the module returned in its result, or a validation report that finds the data unusable is a refusal; anything else is complete. "
               "This table counts runs of a step alone, without the retry; the replay of the same plans through the execution endpoint (Results; SM10) counts a step only when it was reached and keeps its record only when it completed. "
               f"The two records joined on plan, dataset and step: {br_txt} "
               f"Two results are identical when every top-level value is equal, timing excepted. The container's application code was compared file by file with the software under test before the run (`results/paper_plan_ablation.json`). "
               f"Run on {ab['date']} by `scripts/paper_plan_ablation.py`.", ""] +
              pipe(["Plan and dataset", "Step", "Module", "Records before execution (parameter: from -> to, kind)", "Run as written", "Error as written", "Live replay"],
                   [[f"{r['plan']} on {r['dataset']}", r["step"], f"`{r['module']}`", r["corrections"] or "—",
                     "completed with a different result" if r["as_written"] == "written_different" else "refused", r["error_as_written"] or "—", r.get("replay", "—")] for r in ab["rows"]]),
              "The reconciling layer switched off on the frozen paper plans.")
    en = N.get("v9", {}).get("engine")
    if en:
        bf = en["by_fidelity"]
        not_run_txt = ((f"The {len(en['not_run'])} modules that complete on no dataset of the matrix were not run: " + ", ".join(f"`{m}`" for m in en["not_run"]) + ". ") if en.get("not_run") else "")
        B.add("engine_statement", "Which modules state in their result what computed it",
              ["Every module's whole result was searched for an engine statement: each module was run inside the backend image of the software under test, through the acceptance matrix's own session loading, parameters and plan, on one dataset on which the matrix recorded it complete; "
               "an engine statement is a key named `engine`, `r_engine_used`, `is_approximation` or `fidelity` at any depth, a provenance record carrying one of them, or a string value in the form of an engine identifier; a figure's plot data was excluded. "
               f"Of {en['n_modules']} modules, {en['n_ran']} ran and {en['n_complete']} completed on the dataset chosen; {en['n_states']} state an engine and {en['n_complete'] - en['n_states']} do not. "
               "By the fidelity class of the registry: "
               + "; ".join(f"{bf.get(f'{cl}|states', 0)} of {bf.get(f'{cl}|states', 0) + bf.get(f'{cl}|silent', 0)} {cl}" for cl in ("published software", "reimplementation", "in the style of", "approximation", "not stated") if bf.get(f"{cl}|states", 0) + bf.get(f"{cl}|silent", 0)) + ". "
               f"{not_run_txt}"
               "The statement is the convention of the modules built for the eight-step protocol (a `provenance` record naming the engine and the reference), of the modules with an R bridge (which name the engine that ran, or say whether the R engine ran) and of six modules without a fidelity record, which keep it beside their statistics or parameters. "
               f"A module with one Python implementation and no such convention carries none: among the {N['v9']['engine']['n_silent']} are the two that run a published Python library (the cross-omics correlation and PERMANOVA), four reimplementations and the two approximations MaAsLin3 and the metabolic contribution, which the registry names as approximations and their results do not. "
               "Run by `scripts/engine_statement_check.py` (`results/v9/engine_statement.json`).", ""] +
              pipe(["Module", "Fidelity class (registry)", "Dataset run on", "States an engine", "Where in the result", "Value"],
                   [[f"`{r['module']}`", r["fidelity"], r["dataset"], "yes" if r["states"] else "no", r["where"] if r["states"] else "—", r["value"] if r["states"] else "—"] for r in en["rows"]]),
              "Which modules state in their result what computed it.")
    if N.get("probes", {}).get("false_hit_list"):
        B.add("probe_false_hits", "Every false hit of the cross-study entity-resolution probes: the value named, the column returned and the method",
              ["A false hit is a returned column where the target schema holds no column of the probe's class (age, sex, diagnosis), whatever the returned column's own meaning (Methods; SM11). "
               "The method is the tier of the resolver that produced the hit: exact name, role synonym or normalized form. Probes whose value is not in one of the three classes are marked as such. "
               "Name alone produces the hits marked exact name; the role-synonym tier produces the rest except two.", ""] +
              pipe(["Source schema", "Value named by the probe", "Class", "Target schema", "Column returned", "Method"],
                   [[r["source"], f"`{r['value']}`", r["class"] or "not in a class", r["target"], f"`{r['returned']}`", r["method"]] for r in N["probes"]["false_hit_list"]]),
              "Every false hit of the cross-study entity-resolution probes.")
    # the placeholder table number of the moved table is resolved after numbering
    # ── resolve table references, write ──────────────────────────────────
    numbers = B.numbers()
    text = "\n".join(B.lines)

    def sub_tq(m):
        key = m.group(1)
        if key not in numbers:
            sys.exit(f"unknown Supplementary table key: {key}")
        return str(numbers[key])

    text = re.sub(r"\{\{T:([a-z0-9_]+)\}\}", sub_tq, text)
    text = text.replace("Table S-1.", f"Table S{numbers['versions_x_sets']}.") if "versions_x_sets" in numbers else text
    text = re.sub(r"S§L([a-z_]+)§", lambda m: "S" + str(numbers[m.group(1)]), text)
    assert "{{" not in text and "§" not in text, "unresolved table reference"
    (R / "supplementary_tables.md").write_text("\n".join(out) + "\n" + text + "\n")
    (R / "si_table_numbers.json").write_text(json.dumps(numbers, indent=1) + "\n")

    # ── Supplementary Information document ───────────────────────────────
    title = (ROOT / "manuscript" / "meta2banalyst_manuscript.md").read_text().splitlines()[0].lstrip("# ")
    S = numbers
    n_sets = len(sets)
    push_sentence = load(R / "paper_numbers.json")["timeline"]["push"]["ghera_legend"]
    # the detailed protocols of the planner evaluation, moved from the main Methods of the previous version
    moved = {}
    for block in re.split(r"\n(?=## )", (ROOT / "manuscript" / "planner_evaluation_methods.md").read_text().split("-->", 1)[1]):
        head, _, body = block.partition("\n")
        if head.startswith("## "):
            moved[head.strip("# \n")] = body.strip()
    eval_protocol, eval_record = [x.strip() for x in moved["Evaluation protocol and the blinding record"].split("\n\n", 1)]
    # the protocol paragraph opens with a summary of the record paragraph that follows it; one of the two is enough
    eval_protocol = re.sub(r"^For every set and version:.*?edited after a run\.\s*", "", eval_protocol, count=1, flags=re.S)
    # the members of each strictly blind transfer pool with each member's open refusal failures (round-7 review, R3-M2)
    _pools_txt = "; ".join(f"revision {i + 1}, sets {N['repair_strict_sets'][i]} ({N['repair_strict_open_list'][i]})" for i in range(len(N['repair_strict_sets'])))
    devbench = moved["Development benchmark and parity probes"].replace(" [[glm47]]", "")
    assert len(moved) == 10, sorted(moved)
    si = f"""# Supplementary Information

**{title}**

Yufeng Zhang, Shi Huang

## Supplementary Methods

**SM1. Scoring of planning accuracy.** Per item, the planned module set is compared with the reference set after removing the auto-injected scaffolding steps (validation, normalization, imputation, report generation) from both sides, unless the request names one. A plan is exact when the two sets are equal. A refusal item is correct when the planner sets its clarification flag. Every cell carries Wilson 95% intervals; failure classes are assigned by a fixed rule from the recorded planner output alone (`scripts/heldout_taxonomy.py`, Table S{S['taxonomy_it4']}). The 50 development requests are `results/planner_benchmark/items.json` (Tables S{S['dev_items']}–S{S['dev_aggregates']}); the development benchmark itself is Supplementary Figure 2.

**SM2. Request sets and their validation.** {moved['Request sets']}\n\nThe composition, provenance and sources of every set are in Tables S{S['sets']}, S{S['set_provenance']} and S{S['sources']}.\n\n`scripts/validate_heldout_items.py` checks, independently of the authoring session: consecutive identifiers; exactly one of `ref` / `expect_refusal` per request; every referenced module registered; no two-layer module in a one-layer session; every Methods quote verbatim in the saved source text (whitespace-insensitive, nothing else removed); language alternation within each paper; no source shared with an earlier set; no near-duplicate request (similarity ratio above 0.8); session context constant within each paper. Sets D to H pass every check with every quote verbatim. Sets A, B and C carry listed problems that predate the written validation and were accepted with them: set A 13 (non-consecutive identifiers, several reference modules with a mid difficulty tier, refusals without a stated reason, context changing within the paper), set B 6 (three items with several reference modules but a mid tier, context changing within three papers), set C 3 (one item whose reference needs a metabolome layer the session does not hold, context changing within one paper); none of these changes a reference after any run. The saved sources are under `results/planner_benchmark/sources/`.

**SM3. Held-out evaluation protocol.** {eval_protocol}\n\nFor every set and version: the planner source frozen and hashed; the item file validated and dated before the first run for every set from the second on (the pre-registrations `heldout_{{c,d,e,f}}_preregistration.md` and `heldout_gh_preregistration.md` are each dated before the first run of their set); for set A, the first, the item file and its first results carry the same date ({N['set_a_commit']['items_time']}), so their order is not on record; the planner run once in rule mode and once in production mode with the language-model endpoint disabled (`scripts/heldout_benchmark.py` inside a container holding the version's whole application tree; `scripts/heldout_run_set.py` drove sets F to H), the two agreeing on every item; then aggregates (`scripts/planner_aggregate.py`), clarification flags (`scripts/heldout_planner_flags.py`), failure classes (`scripts/heldout_taxonomy.py`; the language model's in Table S{S['taxonomy_llmv0']}), cells, transfer matrix, pools and the paired analysis (`scripts/heldout_transfer_analysis.py`; the cells in Table S{S['cells']}, every version against every set in Table S{S['versions_x_sets']}), the second labels (`scripts/reference_adjudication_score.py`) and every table, all generated by script from the recorded rows. No item, reference or score was edited after a run. The pre-registrations call the planner the platform shipped when the sets were run the *shipped planner*; that planner is this paper's last revision. This paper reserves *release planner* for the planner as released, which descends from the last revision (Methods, Terms; Table S{S['ship']}).

**SM4. Blinding status and timeline.** `scripts/heldout_timeline.py` derives the timeline from the histories of the paper repository and the software repository (Table S{S['timeline']}; `results/planner_benchmark/BLINDING_TIMELINE.md`) and derives the status of every cell by one rule. A rule-planner version is frozen at the earliest time its exact `planner.py` content is evidenced; a language-model prompt at the earliest change that holds the prompt file. A cell is *blind* only when that evidence predates the change holding the set's items and the first run; when the evidence and the items carry the same change the cell is qualified; when it is later the cell is *in-distribution*, whatever the intentions of the sessions. The timeline was derived after all runs: it is a check of the record, not a pre-registration. The record cannot show what a session read: the briefs that bound each session are in the record of agent sessions (Table S{S['sessions']}). Every request with both labels and every planner's outcome is listed per set (Tables S{S['items_A']} to S{S['items_H']}).

{eval_record}

**SM5. Correction of the measurement environment.** {moved['Correction of the measurement environment']}\n\nSix cells of sets C to E are scored from runs in a container whose module registry matched the frozen versions; the rule that identified them was written and dated before those runs (Table S{S['correction']}), and the files it set aside are kept under `superseded_stale_registry/`.

**SM6. Language-model planner.** {moved['Language-model planner']}\n\n`scripts/llm_planner_pack.py` writes, per set, a file with each request's identifier, language, session files, omics availability and text, and no reference; its hash is in `llm_planner/v{{version}}/INPUT_MANIFEST.json`. A planning session read that file, the one-line catalogue and the frozen prompt (Table S{S['prompts']}). `scripts/llm_planner_score.py` scores the written plans with the scoring function of the benchmark runner, taken from its source text and executed unchanged. The repeat runs are in Table S{S['repeats']}. Prompt v0 was written and dated on 14 December 2026 at 13:12, after the rule planner had been run on sets A to E; prompt v1 was written by an isolated session from set F and dated before sets G and H (Table S{S['timeline']}).

**SM7. Production-like configuration, simulated.** {moved['Production-like configuration, simulated']}\n\n`scripts/llm_planner_production_sim.py` substitutes the recorded language-model output for the recorded rule output on exactly the requests whose flags say the rule planner returned a plain clarification (Table S{S['prodsim']}); its size, pooled over sets A to F for the last iteration, is stated in the Results.

**SM8. Reference re-labelling.** {moved['Reference re-labelling']}\n\nThe rule is `reference_adjudication/RULE.md`; `scripts/reference_adjudication_pack.py` writes what a labelling session may see (request, session, Methods quote; no label) and the full module specifications. Two sessions per set wrote one line per request; `scripts/reference_adjudication_score.py` forms the agreed label and the disputed set and re-scores every frozen run under both label sets (Tables S{S['cells_labels']} and S{S['relabel']}). Set F's first labels were themselves written under this rule. Both labelling sessions of a set ran under the model version that wrote the set's first labels, GLM-5.4 for sets A to F and GLM-5.3 for sets G and H (Table S{S['sessions']}), so the re-labelling compares two sessions of one model under the rule; the first and second labels of no set span the version change. Per set, the two second sessions agree with each other at κ {N['relabel']['kappa_min']} to {N['relabel']['kappa_max']} and either of them with the first labels at κ {N['relabel']['kappa_first_min']} to {N['relabel']['kappa_first_max']} (Table S{S['relabel']}, columns κ r1–r2 and κ r1–first): the instrument's error is measured against its own second reading, not against a person. The release planner is scored under both label sets by the same script (Table S{S['ship']}).

**SM9. Analysis.** {moved['Analysis']}\n\nEvery bootstrap resamples papers with a fixed seed (`SEED = 20261214` in `scripts/heldout_transfer_analysis.py`), so each interval reproduces exactly. An open refusal failure, the denominator of the transfer percentages, is a request to refuse that the earlier version did not refuse (Table S{S['transfer_first']}). The transfer percentages of the Results are read on the pools blind to both the earlier and the later version (the pre-registrations call them strictly blind; a qualified cell is not blind), with each member set's open refusal failures before the revision in parentheses: {_pools_txt}. Requests are classed as upstream when both labelling sessions placed them before an abundance table. Each pre-registered reading (Table S{S['prereg']}) is applied verbatim to the cell it was written for; the pools are in Table S{S['pools']}, and the cells by stratum, per paper and cumulatively against the baseline in Tables S{S['strata']}, S{S['per_paper']} and S{S['cumulative']}.

**SM10. Paper-derived plans.** `scripts/paper_plan_provenance.py` replays the frozen plans through the execution endpoint of a stack built from the software under test (no language-model key configured; the backend container's application code compared file by file with it before the first upload, `REPLAY_PROVENANCE.json`) and records every event; `scripts/ibd_own_data_platform.py` copies the platform's outputs of the IBD plan from those records into the own-data comparison; `scripts/paper_plan_entities.py` lists every metadata entity and its tier (Table S{S['entities']}); `scripts/paper_plan_coverage_summary.py` summarises four isolated audits made under `COVERAGE_AUDIT_RULE.md` (Table S{S['coverage']}; a plan step carries an analysis with the paper's parameters only when its model, grouping variable, distance and correction are those the Methods state, one that carries it with any of these changed or with fewer factors is planned differently, one that covers part of it is planned in part, and the rest are not planned; wet-lab work, sample collection, ethics and deposition are excluded); `scripts/coverage_second_audit.py` matches a second, blind audit of every paper to the first by quote, compares verdicts, gives the ratio under each enumeration as a whole and repeats the matching on a grid of its two constants (Tables S{S['coverage_second']} and S{S['coverage_grid']}); each audited analysis was classed as before a table or on a table by an isolated session under `COVERAGE_LEVEL_RULE.md` (Table S{S['coverage_level']}); `scripts/ibd_own_data_comparison.py` and `scripts/ibd_corrected_permanova.py` give the own-data comparison (Table S{S['own_data']}). The first report's four-paper and playbook outcomes, superseded for the paper plans by the tables above, are kept as Table S{S['fourpaper']}.


**SM11. Cross-study entity-resolution probes.** `scripts/entity_cross_study_probes.py` (software repository), rule fixed in `ENTITY_CROSS_STUDY_PROBES_PREREGISTRATION.md` before the run (Table S{S['probes']}); the false hits are listed in Table S{S['probe_false_hits']}. One role was probed, the grouping variable, over three classes of counterpart.

**SM12. Planner versions, development benchmark and parity probes.** {moved['Planner and planner versions']}\n\n{devbench}\n\n`backend/tests/fixtures/planner_parity_probes.json`, run by `scripts/planner_parity.py`; results `results/planner_registry_parity_{{prefix,postfix,post2,post3,post4}}.json`.

**SM13. Null-calibration simulations.** {moved['Null calibration']}\n\nThe two modules whose null P values depart from uniformity are differential prevalence (KS D = {{{{N:null.differential_prevalence.ks_uniformity.D}}}}, n = {{{{N:null.differential_prevalence.n_pvalues|comm}}}} P values) and metabolite class enrichment (KS D = {{{{N:null.metabolite_class_enrichment.ks_uniformity.D}}}}, n = {{{{N:null.metabolite_class_enrichment.n_pvalues}}}}); environmental-vector fitting does not depart (KS D = {{{{N:null.envfit.ks_uniformity.D}}}}, p = {{{{N:null.envfit.ks_uniformity.p}}}}); the fourth module, causal-effect estimation, was calibrated by coverage, not uniformity: its 95% intervals covered the planted effect in {{{{N:null.causal_effect.coverage_cs}}}}% of 400 cross-sectional replicates and {{{{N:null.causal_effect.coverage_cl}}}}% of 400 longitudinal-clustered replicates, with a mean bias of {{{{N:null.causal_effect.bias}}}} on an effect of {{{{N:null.causal_effect.planted_ate}}}}. The two departing modules carry a calibration note in their statistics (shown on the analysis page), a registry constraint and a method-database caution, pinned by `backend/tests/test_null_calibration_disclosure.py`.\n\nDesigns and seeds in `scripts/null_calibration.py` (run inside the backend container): (A) 200 replicates of 30 features, equal prevalence across two 20-sample groups; (B) 1,000 draws of 12 significant features from 60 across six balanced classes; (C) 300 random tables with two random numeric metadata variables, 199 permutations; (D) 400 replicates each of cross-sectional (n = 120) and longitudinal-clustered (40 subjects × 3) planted-effect designs. Results in Table S{S['null_calibration']}; the mediation module's planted-chain recovery, Supplementary Figure 1.

**SM14. Adversarial entity-resolution evaluation within a study.** `scripts/entity_resolution_eval.py`: for each collection's design column, perturbations of seven kinds (case, separator, decoration, truncation and deletion typos) are resolved in group mode; near-duplicate decoy columns are planted, and a refusal or either near-duplicate is accepted; fuzzy hits on outcome-typed lookups are guarded (Table S{S['adversarial_entity']}). Of {{{{N:adversarial.n_probes}}}} probes, {{{{N:adversarial.correct}}}} resolved to the target, {{{{N:adversarial.mis_resolution}}}} to a different real column and {{{{N:adversarial.unresolved}}}} was left unresolved; the acceptable-answer rate on the decoy cases was {{{{N:adversarial.decoy_acceptable_rate}}}} and the guard held on every outcome-typed lookup ({{{{N:adversarial.outcome_guard_ok_rate}}}}). The evaluation is within one study's schema; it does not ask whether a column of another study means the same thing, which is what the cross-study probes of SM11 ask.

**SM15. Record of agent sessions.** `scripts/agent_sessions.py` reads the agent runtime's session records and lists every session of this study with its first message, times, duration and token counts (Table S{S['sessions']}). `scripts/heldout_session_briefs.py` renders the briefs of the authoring, planning and labelling sessions of a set.

**SM16. Runnable environment.** Service-level scripts run in the platform's backend container (Docker Compose stack, `/app`). Figure and table generators run on Python 3.14 with matplotlib against the frozen JSON files. `figures/src/make_fig1_architecture_v9.py`, `make_fig2_library_matrix_v9.py`, `make_fig3_builder_v9.py`, `make_fig4_plans_entities_v9.py` and `make_fig5_blind_evaluation_v9.py` generate the five main figures (the last two and Supplementary Figures 3–5 draw the panels of `make_fig5_plans_entities_v5.py`, `make_fig2_transfer_v5.py`, `make_fig1_protocol_v5.py`, `make_fig3_lm_prompt_v5.py` and `make_fig4_relabel_v5.py` under the numbers of this version); `make_suppfig2_development_v1.py` generates the second supplementary figure (the first is a static asset); `scripts/coverage_second_audit.py` matches the second coverage audit to the first and reports the agreement on a grid of its matching constants; `scripts/matrix_refusal_reading.py` records two blind readings of every refusal text of the acceptance matrix and the fault-signature screen; `scripts/engine_statement_check.py` runs every module and searches its whole result for an engine statement; `scripts/registry_count_at.py` imports the registry at the dates the text names, in the deployment image, and counts it; `scripts/round_trip_x86.py` reads the record of the round trip run by the hosted workflow on an x86 runner and compares it with the arm64 record; `scripts/paper_numbers.py` computes every number quoted in the text, `scripts/build_manuscript.py` substitutes them and `scripts/check_claims.py` verifies the result. The checks are that every placeholder resolves and the recorded substitution equals a fresh derivation; that the journal limits hold, with the abstract counted two ways; that every figure, table and panel is cited; that the cover letter carries the record's numbers and scopes the show-before-run claim to the interface; that the abstract does the same and quotes the coverage count under both enumerations wherever it quotes the first; that the Discussion's language-model comparison carries the second-label qualifier; that every figure the built texts embed is one the package builder ships; that the numerals printed in the titles and labels of Figs. 2 and 4, read back from the vector files, are those of the records; that the figures say retry and Revision; and, through `scripts/audit_literal_numbers.py`, that every numeral typed by hand rather than substituted appears in `results/literal_numerals_allowlist.json` with a reason. `scripts/null_calibration_shape.py` records the shape of the two null distributions the text describes, `scripts/paper_plan_ablation.py` the ablation of the reconciling layer, and `scripts/build_submission_package.py` assembles the package after running the steps above.

**SM17. Planted-structure tests of the reimplementations.** Each test builds synthetic tables with a known structure, runs the module through its service function and requires the structure to be recovered; seeds are fixed, so a pass is reproducible. For every test below the pass condition stated is the whole of what it checks: one planted structure, in one design, under one seed; the mediation module's ground truth and recovery are in Table S{S['mediation']}. None of them measures calibration, power, behaviour on real data or agreement with a reference implementation on real data; the comparisons with reference software are the cross-site PERMANOVA's equality with vegan's adonis2, sparse CCA's with the singular value decomposition at its unpenalised limit and with PMA's `CCA` where that package is installed, and Procrustes's with SciPy's statistic and with vegan's `protest` under one permutation set. Table S{S['defects_found']} names, for each property the protocols checked, the regression test that holds it. Files are under `backend/tests` of the software repository; the counts of the main text are computed by `scripts/v9_software_facts.py`, which verifies each file and the tests named here.

- *mmvec* (`test_mmvec.py`, `test_ranks_recover_planted_cooccurrence`). 150 samples of three sample types; 15 microbes (5 per type) and 12 metabolites (4 per type) drawn from multinomials of 8,000 and 6,000 reads, in which a microbe's own type raises its share nine-fold and the metabolites of its type nine-fold; the planted pairs are microbe with a metabolite of the same type. Pass: the area under the curve of planted against unplanted pairs in the rank table exceeds 0.85, and for at least 80% of microbes the top-ranked metabolite is of the microbe's own type (60 epochs, seed 3).
- *HAllA* (`test_halla.py`, `test_planted_modules_recovered_with_precision_and_recall`). 100 samples; 38 microbes and 38 metabolites; two independent latent variables each drive five microbes and five metabolites (modules A–B and C–D), the other features are noise (multinomial, 20,000 reads; log-normal intensities). Pass with 300 permutations: precision of at least 0.9 and recall of at least 0.7 over the 50 planted pairs, and every reported pair has q < 0.05.
- *adjusted association* (`test_adjusted_association.py`, `test_confounded_pair_is_lost_after_adjustment` and `test_direct_effect_survives_adjustment_and_ranks_first`). 80 samples; one microbe–metabolite pair driven by a covariate (age) and one by its own latent variable, with 18 noise features per layer (multinomial, 10,000 reads; log-normal intensities); covariates age and sex. Pass: the confounded pair is significant before adjustment (q < 0.05) and not after (q ≥ 0.05); the direct pair ranks first with |partial r| > 0.5; the residual degrees of freedom are n − 3.
- *partial Mantel* (`test_partial_mantel.py`, `test_batch_confounding_is_removed_by_partial_mantel` and `test_mrm_recovers_true_predictor_not_the_nuisance`). (i) 24 samples in two batches, both layers shifted by batch and no cross-omics link (999 permutations): plain Mantel p < 0.05, partial Mantel given batch p > 0.05, and the verdict names the batch. (ii) 24 samples in which every metabolite tracks two taxa, with an unrelated site covariate (multiple regression on distance matrices, 499 permutations): the microbiome term has p < 0.05, the site term p > 0.05, the standardised microbiome coefficient exceeds the site coefficient in absolute value, and the model R² exceeds 0.3 with p < 0.05.
- *bidirectional mediation* (`test_mediation_analysis.py`, `test_planted_chain_detected_forward`). 60 samples; one chain X → M → Y (coefficients 0.8 and 0.7, noise 0.2) with four noise features per layer; 200 bootstrap draws, seed 5. Pass: the forward chain X1 → M1 → Y is in the significant table with a positive indirect effect and a lower confidence bound above zero. A second, smaller planted chain (seed 42, 24 samples, path coefficients 1.2 and 1.2) is the one the module recovered in the replication of the mediation analysis of Zhang et al.; it is not a test but the record of that run (Table S{S['mediation']}).
- *OPLS-DA* (`test_opls_da.py`, `test_discriminative_features_top_vip`). 25 samples per group; 8 discriminative features (shift 2.0) and 40 noise features; 50 permutations, seed 3. Pass: at least 6 of the 8 discriminative features are among the 8 highest variable-importance scores.
- *similarity network fusion* (`test_subtyping.py`, `test_recovers_cross_layer_subtypes_better_than_single_layers`, `test_recommends_the_planted_k_and_is_stable`, `test_group_column_crosstab_supports_planted_groups`). 120 samples in three groups: A differs in 30 of 80 microbiome features (25-fold), B in 40 of 100 metabolites (30-fold), N in neither; seed 7, 15 bootstrap draws. Pass: the adjusted Rand index against the planted types exceeds 0.8 and is higher than that of either layer clustered alone at k = 3; k = 3 is selected; the mean stability Jaccard exceeds 0.8 (minimum 0.5); a group column equal to the types gives Cramér's V above 0.8 with p below 10⁻⁶.
- *iCluster* (`test_subtyping.py`, `test_recovers_shared_factor_subtypes`, `test_latent_dim_close_to_planted_and_stable`). 90 samples; three groups formed from two latent factors that drive both blocks; seed 7, 15 bootstrap draws. Pass: adjusted Rand index above 0.8; the selected latent dimension is 1, 2 or 3 (two planted); k = 3; mean stability Jaccard above 0.8.
- *Procrustes* (`test_verification_fixes.py`, `test_matches_scipy_and_is_bounded`, `test_rotated_scaled_copy_fits_perfectly`, `test_unrelated_configurations_are_not_significant`). The statistic equals that of SciPy's `procrustes` to 10⁻¹² (50 samples); a rotated (0.7 rad), scaled (3-fold) and shifted copy of a configuration of 30 samples gives m² of 0 within 10⁻¹⁰ and P at the floor of 1/100 with 99 permutations; two unrelated configurations of 40 samples give m² above 0.8 and P above 0.05 with 199 permutations. `test_procrustes_vegan.py` adds the reference implementation: vegan's `protest` given the module's own permutation matrix returns the same m², the same correlation and the same P on four designs (25, 30, 20 and 40 samples; two to five dimensions).
- *cross-site PERMANOVA* (`test_cross_site_omics.py`, `test_signal_site_outranks_noise_site`; `test_public_demo_fixes.py`, `test_db_permanova_matches_vegan_adonis2`). 60 samples; a latent variable drives the metabolome and two features of the signal site while the noise site's features are noise; 99 permutations. Pass: the signal site's cumulative R² exceeds the noise site's and the planted driver is among its significant features. The equivalence test gives the NumPy sequential model and `vegan::adonis2` (vegan 2.7-8) the same 199 permutations of 30 samples and requires the same R², F, residual degrees of freedom and P for every term, the same model R², and for each single-feature model the same F and P; it runs where R is installed and is skipped elsewhere.

- *SPIEC-EASI* (`test_spiec_easi_stars.py`, `test_planted_edges_are_recovered_and_the_network_is_far_from_complete`; `test_stars_index_is_the_densest_lambda_before_the_instability_crosses`; `test_instability_is_pulsar_formula_over_the_whole_matrix`; `test_neighborhood_path_agrees_with_one_cold_fit_per_lambda`). 800 compositional count samples of 24 features from a sparse Gaussian model: six isolated pairs with precision entry −0.5 and two equicorrelated blocks of five (26 planted edges of 276 possible), 20,000 reads per sample; seed 3; the module's defaults (neighborhood selection, 40 lambdas, 20 subsamples, threshold 0.05). Pass: every planted pair is in the network, at least 0.8 of its edges are planted, and it holds at most half the possible edges; the instability at the selected lambda is below the threshold and non-decreasing along the path. The selection rule and the instability formula are additionally pinned to pulsar's and huge's code by unit tests, and the warm-started neighborhood path to one cold Lasso fit per lambda (coefficients within 5 × 10⁻³, the same edges). The deployment image has no build of the SpiecEasi package, so the engine every run uses is this implementation (`python::spiec-easi`); no equivalence test against the package exists. The selection rule takes the lambda at which the selection path becomes unstable, not the densest end of the path, and the test pins it.

Sparse CCA is PMA's `CCA` (standard type) in NumPy, held to `test_sparse_cca_reference.py` (9 tests): at sparsity 1 the canonical vectors are the leading singular vectors of the standardised cross-covariance, component by component, and each correlation is the Pearson correlation of the two composite scores; the L1 bounds hold and the solution is a fixed point of the alternating update; three planted features of each block that share one latent factor are all kept in the support at sparsity 0.3 while the dense solution puts weight on every feature; and the result states its method and its validation status. `test_sparse_cca_pma.py` (5 designs) calls `PMA::CCA` through rpy2 with the same penalties and requires the same canonical vectors up to sign (max absolute difference below 1e-4) and the same correlations (below 1e-5); PMA is among the image's optional packages and the image built for this study does not carry it, so the test skips there and its record is a run in a throwaway container with PMA 1.2.4 from CRAN (`results/v9/reference_equivalence/`). The equivalence test for the penalised solution is the one with PMA; the unpenalised limit is where the module and any implementation of the method must agree. For Procrustes the statistic is compared with SciPy's, and `test_procrustes_vegan.py` (4 designs) gives vegan's `protest` the module's own permutation matrix and requires the same m², the same correlation and the same P.

## Supplementary Tables

""" + "\n".join(f"- **Table S{numbers[k]}.** {listing}" for k, _, _, listing in B.tables) + f"""

Full tables: `results/supplementary_tables.md`.

## Supplementary Figures

**Supplementary Figure 1. Bidirectional mediation on a planted chain.** a, Recovered forward path with path coefficients and the indirect effect. b, Forest plot of screened triplets in both directions under the dual false-discovery-plus-interval criterion. Source data `results/zhang2026_mediation/`.

![Supplementary Figure 1](../figures/submission/SupplementaryFig1_mediation.png){{width=6.5in}}

**Supplementary Figure 2. Development planning benchmark.** a, Per-tier precision, recall and F1 of the planner configurations. b, Refusal correctness. c, Over-planning by the context-blind single model on one cross-omics request. d, Measured model cost of the single model (50 calls, 123,107 tokens; none for the rule planner). e, Summary: exact plans and F1 per configuration, the single model's precision, and its refusal misses. The benchmark is the set the rule planner was tuned on.

![Supplementary Figure 2](../figures/submission/SupplementaryFig2_development_benchmark.png){{width=6.5in}}

**Supplementary Figure 3. The record of the planner evaluation in time.** Timeline (local time; earlier events pinned at the left edge with their dates) derived from the histories of both repositories: when each planner version's source is first evidenced—the five rule-planner versions and the two language-model prompts—and when each request set's authoring brief, items, pre-registration and first run are dated. The public repositories' history corroborates every artefact dated 13–14 December before 15:36 local time; the four G/H-era artefacts, {push_sentence}; the baseline freeze, in no retained event (Methods). The baseline's content dates from 4 December, its freeze; its hash was first recorded at 09:17 on 14 December, the morning of the evaluation: content and record are two kinds of evidence, and the freeze is the content's. Five rule-planner versions were frozen before the sets they are blind to; prompt v1 was frozen before the sets authored to test it; the two qualified cells are iteration 2 on set C and iteration 3 on set D, whose freezes are recorded in the same change as those sets' items; iteration 1's hash is first recorded with its run on set B, and that cell is in-distribution; set A was authored in the working session. Source data `results/source_data/SuppFig3_*.csv`.

![Supplementary Figure 3](../figures/submission/SupplementaryFig3_timeline.png){{width=6.5in}}

**Supplementary Figure 4. A language-model prompt written from one set, under the same protocol.** a, The prompt written from set F (version 1) against the generic one (version 0), on the set it was written from, every run of each shown (run-level values in the source data of d). b, The same comparison on the sets blind to both prompts, with the reading fixed before the run. c, Rule planner and language-model planner on one common basis, the sets blind to every version of either: under the first labels, the last revision planned {{{{N:lm_side.G.rule_exact}}}} of {{{{N:lm_side.G.rule_n_plan}}}} supported requests exactly and refused {{{{N:lm_side.G.rule_refusals}}}} of {{{{N:lm_side.G.rule_n_refusal}}}} refusal requests correctly on set G, and {{{{N:lm_side.H.rule_exact}}}} of {{{{N:lm_side.H.rule_n_plan}}}} and {{{{N:lm_side.H.rule_refusals}}}} of {{{{N:lm_side.H.rule_n_refusal}}}} on set H, against the language model's first runs of {{{{N:lm_side.G.lm_exact}}}} of {{{{N:lm_side.G.lm_n_plan}}}} and {{{{N:lm_side.G.lm_refusals}}}} of {{{{N:lm_side.G.lm_n_refusal}}}} on G and {{{{N:lm_side.H.lm_exact}}}} of {{{{N:lm_side.H.lm_n_plan}}}} and {{{{N:lm_side.H.lm_refusals}}}} of {{{{N:lm_side.H.lm_n_refusal}}}} on H; its three runs of the generic prompt gave exact counts of {{{{N:lm_side.G.lm_runs_exact|joinint}}}} on G and {{{{N:lm_side.H.lm_runs_exact|joinint}}}} on H and refusals correct of {{{{N:lm_side.G.lm_runs_refusals|joinint}}}} and {{{{N:lm_side.H.lm_runs_refusals|joinint}}}}, the rule planner being deterministic. d, Run-to-run spread: three independent runs of the generic prompt on sets E, F, G and H and of the version-1 prompt on F, G and H, first run marked; between runs of one prompt on one set the number of requests answered differently is {{{{N:repeats_summary.min_differ}}}} to {{{{N:repeats_summary.max_differ}}}} of each set's {{{{N:repeats_summary.min_n}}}} to {{{{N:repeats_summary.max_n}}}} requests, where the rule planner does not differ at all. Source data `results/source_data/SuppFig4_*.csv`.

![Supplementary Figure 4](../figures/submission/SupplementaryFig4_language_model.png){{width=6.5in}}

**Supplementary Figure 5. Reference answers labelled again under one written rule.** a, Requests to plan and to refuse per set under the first labels ({{{{N:sets.plan}}}} to plan and {{{{N:sets.refusal}}}} to refuse over the eight sets) and under the labels agreed by two independent sessions ({{{{N:relabel.v2_plans}}}}, {{{{N:relabel.v2_refusals}}}} and {{{{N:relabel.v2_unlabelled}}}} left unresolved). b, Requests a labelling session flagged debatable, by set and label type. c, Agreement between the two sessions and against the first labels, by set. d, Every planner on the sets blind to it, under both label sets and without the debatable requests. Source data `results/source_data/SuppFig5_*.csv`.

![Supplementary Figure 5](../figures/submission/SupplementaryFig5_relabel.png){{width=6.5in}}

**Supplementary Figure 6. The plan-review interface.** The Agent page of the platform, version 0.9.0 (a deployment without a language-model key) after a user uploaded the PDF of a paper the platform holds a saved plan for (Shibl 2025) on the bundled Multi-omics demo dataset. The saved plan shown is the audited fixture of that paper, the same 17 steps and parameters (Table S{S['replay']}), frozen on 2026-11-12 with its generating model not recorded, which is what the card states; the three other audited plans were captured on 2026-11-06. The card says which plan this is, when it was built and over which registry, and that modules added since are not in it; lists all 17 steps with their parameters and descriptions before anything runs, including the step whose engine is a disclosed approximation and is refused unless the user asks for the platform's demonstration mode, which runs a fixed example in place of the analysis; and, read from the executor before any module runs, what it will change in the plan and which steps it will refuse on this session's data: here the three metabolome steps have their data layer recorded and nine steps name a grouping column (`obesity`) that the gingival cohort's metadata does not hold, so the user sees before confirming that the paper's analysis cannot be reconstructed on this dataset as the plan stands. Each step's parameters can be edited (pencil) before confirmation; the one retry a failing step may receive cannot be foreseen and is recorded when it happens. Captured with Playwright (`figures/src/suppfig6_capture.spec.ts`; viewport 1,200 by 3,400 pixels, cropped to the card) with no change to the content.

![Supplementary Figure 6](../figures/submission/SupplementaryFig6_plan_card.png){{width=6.5in}}
"""
    si = re.sub(r"\{\{T:([a-z0-9_]+)\}\}", sub_tq, si)
    assert not re.search(r"\{\{(?!N:)|§", si), "unresolved table reference in the Supplementary Information"
    (ROOT / "manuscript" / "SUPPLEMENTARY_INFORMATION.md").write_text(si)
    print("wrote results/supplementary_tables.md, results/si_table_numbers.json and manuscript/SUPPLEMENTARY_INFORMATION.md;", len(B.tables), "tables")
    return 0


if __name__ == "__main__":
    sys.exit(main())
