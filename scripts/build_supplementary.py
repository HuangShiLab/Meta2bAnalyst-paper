"""Assemble the Supplementary Information from frozen evidence.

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
NAME = {"base": "Baseline", "it1": "Iteration 1", "it2": "Iteration 2", "it3": "Iteration 3", "it4": "Iteration 4 (rule mode)",
        "llmv0": "Language model, prompt v0", "llmv1": "Language model, prompt v1"}
LEGACY = {1: "dev_items", 2: "dev_outcomes", 3: "dev_aggregates", 4: "null_calibration", 5: "adversarial_entity", 6: "registry_classes",
          7: "llm_usage", 8: "mediation", 9: "fourpaper"}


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
    ra = load(RA / "summary.json")
    attrs = load(RA / "item_attributes.json")
    sets = sorted({k.split("|")[0] for k in t["cells"]["first"]})
    planners = [v for v in RULE + LM if any(f"{s}|{v}" in t["cells"]["first"] for s in sets)]
    items = {s: load(PB / f"heldout_{s.lower()}_items.json") for s in sets}
    tag = {(c["set"], c["version"]): c["tag"] for c in tl["cells"]}
    rule_rows = {(s, v): {x["item_id"]: x for x in load(PB / f"heldout_{s}_{tag[(s, v)]}_rule.json")} for s in sets for v in RULE}
    lm_rows = {(s, v): {x["item_id"]: x for x in load(PB / f"heldout_{s}_{v}_rule.json")} for s in sets for v in LM if (PB / f"heldout_{s}_{v}_rule.json").exists()}
    every_rule = [s for s in sets if all(t["status"].get(f"{s}|{v}") == "blind" for v in RULE)]
    B = Book()
    out: list[str] = ["# Supplementary Tables (generated from frozen evidence; do not edit)", ""]

    # ── module library ───────────────────────────────────────────────────
    B.add("modules", "The module library (66 modules): description, required inputs and implementation provenance",
          [re.sub(r"^\*\*Table 1\.", "**Table S1.", (R / "table1_modules.md").read_text().strip(), count=1, flags=re.M), ""],
          "The module library (66 modules): description, required inputs and implementation provenance.")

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
          ["Sessions are file-name presets. Second labels are the labels agreed by two independent sessions ({{T:relabel}}).", ""] +
          pipe(["Set", "Requests", "Sources", "To plan (first labels)", "To refuse (first labels)", "To plan / to refuse (second labels)", "English", "Chinese",
                "Microbiome-only", "Metabolome-only", "Two-omics", "No data", "Modules referenced"], rows),
          "The request sets: composition.")
    rows = []
    for s in sets:
        meta = items[s].get("_meta") or ""
        rows.append([s, "working session" if s == "A" else "isolated session",
                     "development working session; source texts not kept" if s == "A" else ("prescribed searches, fixed in a committed brief" if s in ("F", "G", "H") else "prescribed searches given in the session's brief ({{T:ledger}})"),
                     (meta if isinstance(meta, str) else json.dumps(meta, ensure_ascii=False))[:900]])
    B.add("set_provenance", "How each request set was authored, in the words of its item file",
          [pipe(["Set", "Author", "Papers chosen by", "Record of the item file"], rows),
           "The authoring briefs of sets F, G and H are `heldout_{f,g,h}_authoring_brief.md`; the briefs of sets B to E were given in the first message of their sessions and are kept verbatim under `results/session_ledger/briefs/` ({{T:ledger}}).", ""],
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
            body += [f"**{v}** (`{f.name}`, sha256 {tl['versions'][v]['planner_sha256_prefix']}, first committed {tl['versions'][v]['frozen_evidence']['time']}, {len(f.read_text().split())} words)", "", "```", f.read_text().strip(), "```", ""]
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
          ["Status is derived from the commit histories ({{T:timeline}}). Decomposition of the plan items: exact; reference planned with extra modules only; part of the reference; refused; planned without the reference.", ""] +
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
          ["Each cell: requests planned exactly; requests correctly refused. Every run was re-scored from its recorded output; nothing was run again. "
           "A request is disputed when the two labelling sessions differ or the agreed label is not the first label; debatable when at least one session flagged the rule as leaving room for another decision. "
           "Without the disputed requests the two label sets give the same score by construction, since an undisputed request keeps its first label.", ""] +
          pipe(["Set", "Planner", "First labels", "Labels agreed by both sessions", "First labels, without disputed", "Agreed labels, without disputed", "First labels, without debatable", "Agreed labels, without debatable"], rows),
          "Every frozen run under both label sets, without the disputed requests and without the debatable requests.")

    # ── blinding timeline ────────────────────────────────────────────────
    body = ["Local time (UTC+8). " + tl["derived"] + ". A rule-planner version is frozen at the earliest time its exact planner source is evidenced; a language-model prompt at the first commit that holds the prompt file. " + tl["rule"], "",
            f"| Version | Kind | sha256 (prefix) | Frozen at | Evidenced by | Hash first recorded in the paper repository | Content first in the software repository | Software commit | Hours from freeze to software commit | Registry = registry at {tl.get('registry_reference_commit', 'the shipped commit')} |", "|---|---|---|---|---|---|---|---|---|---|"]
    for v, e in tl["versions"].items():
        if e["kind"] == "rule planner":
            a, b = e["content_first_in_software"], e["hash_first_recorded_in_paper"]
            body.append(f"| {NAME[v]} | rule planner | {e['planner_sha256_prefix']} | {e['frozen_at'][v] if False else tl['frozen_at'][v]} | {e['frozen_evidence']['repository']} ({e['frozen_evidence']['commit']}) | "
                        f"{b['time']} ({b['commit']}) | {a['time']} ({a['commit']}) | {e['software_commit']} {e['software_commit_time']} | {e['hours_from_freeze_to_software_commit']} | {'yes' if e['registry_same_as_shipped'] else 'no'} |")
        else:
            body.append(f"| {NAME[v]} | language-model prompt | {e['planner_sha256_prefix']} | {tl['frozen_at'][v]} | paper repository ({e['frozen_evidence']['commit']}) | – | – | – | – | – |")
    body += ["", "| Set | Authoring brief committed | Items committed | Pre-registration committed | A run of any version first committed |", "|---|---|---|---|---|"]
    for s in sets:
        r = tl["sets"][s]
        body.append(f"| {s} | " + " | ".join(f"{r[k]['time']} ({r[k]['commit']})" if k in r else "–" for k in ("authoring brief", "items", "preregistration"))
                    + f" | {tl['first_run_of_any_version'][s]['time']} ({tl['first_run_of_any_version'][s]['commit']}) |")
    body += ["", "| Set | Version | File tag | Status | Partly exposed | Version frozen | Evidenced in | Items committed | This version's run first committed | Check |", "|---|---|---|---|---|---|---|---|---|---|"]
    for c in tl["cells"]:
        v = "passes" if c["check_passes"] else "FAILS"
        body.append(f"| {c['set']} | {NAME.get(c['version'], c['version'])} | {c['tag']} | {c['status']} | {'yes' if c['partly_exposed'] else 'no'} | {c['version_frozen']} | {c['frozen_evidenced_in']} | "
                    f"{c['items_committed']} | {c['this_version_first_run_committed']} | {v} |")
    pr = tl.get("github_push_record", {})
    body += ["", f"GitHub's public activity feed, fetched {pr.get('fetched')}, lists {len(pr.get('events', []))} push events; " +
             (f"{pr.get('note')}. " if pr.get("note") else "") +
             "The earliest event that contains each commit is in `results/planner_benchmark/BLINDING_TIMELINE.md`.", ""]
    B.add("timeline", "Blinding timeline, derived from the commit histories of both repositories, with the status of every cell", body,
          "Blinding timeline derived from the commit histories, with the status of every cell.")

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
        B.add(f"transfer_{labels}", f"Transfer matrix under the {'first' if labels == 'first' else 'second'} labels: each repair against the version before it, in requests",
              ["Open refusal failures: requests to refuse that the earlier version did not refuse. A reading fixed in advance exists only for the cells that carry one ({{T:prereg}}). The strictly blind pool leaves out the qualified cells (Table 1).", ""] +
              pipe(["Repair", "Set or pool", "Status of the later version", "Refusals correct", "Gained", "Lost", "Open failures before", "Exact", "Gained", "Lost", "Reading fixed in advance"], rows),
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
            taxonomy_table(f"taxonomy_{v}", f"Failure classes of the language-model planner, {NAME[v]}, on every set, assigned by the same fixed rule", v, f"Failure classes of the language-model planner, {NAME[v]}.")

    # ── re-labelling ─────────────────────────────────────────────────────
    rows = []
    for s, x in ra["sets"].items():
        a = x["agreement"]
        d = t.get("debatable", {}).get(s, {})
        rows.append([s, x["n_items"], f"{x['first_labels']['plan']} / {x['first_labels']['refusal']}", f"{x['v2_labels']['plan']} / {x['v2_labels']['refusal']}",
                     a["decision_r1_r2"], a["full_r1_r2"], a["decision_r1_first"], a["decision_r2_first"], a["full_r1_first"], a["full_r2_first"],
                     a["kappa_decision_r1_r2"], a["kappa_decision_r1_first"], x["n_changed_from_first"], x["n_unresolved"], x["n_debatable"],
                     f"{d.get('plan_flagged', '–')} of {d.get('plan_total', '–')}", f"{d.get('refusal_flagged', '–')} of {d.get('refusal_total', '–')}", x["n_disputed"]])
    B.add("relabel", "Second labelling under one written rule: agreement by set, with the debatable flags by label type",
          [f"Rule sha256 prefix `{ra['rule_sha256'][:8]}`. Sessions r1 and r2 are blind to the first labels and to every planner output. Debatable: the session judged that the rule left room for another decision.", ""] +
          pipe(["Set", "Requests", "First labels: plan / refusal", "Agreed labels: plan / refusal", "Decisions agree r1–r2", "Decision and modules agree r1–r2",
                "Decisions agree r1–first", "Decisions agree r2–first", "Full agree r1–first", "Full agree r2–first", "κ r1–r2", "κ r1–first",
                "Changed from first", "Unresolved", "Debatable", "Debatable plan items", "Debatable refusal items", "Disputed"], rows),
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
          ["Level and data type were classed by an isolated session under a rule committed before the classification (`COVERAGE_LEVEL_RULE.md`). The rows at the end are plan steps the first audit neither linked to an analysis nor listed; they were audited later by another isolated session under the same audit rule.", ""] +
          pipe(["Paper", "n", "Level", "Data", "Verdict", "Plan step", "Analysis", "Note"], rows),
          "Coverage audit: every analysis in the four Methods sections against its plan, with its level and data type.")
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
        name = [x for x in fh if x["method"] == "exact_name"]
        return [len(ps), len(fh), f"{100 * len(fh) / max(1, len(ps)):.1f}%", len(name), len(fh) - len(name), len(wc), sum(1 for x in wc if x["verdict"] == "right hit"), sum(1 for x in wc if x["verdict"] == "miss")]
    rows = [["all probes", *rates(probes)], [f"without the {len(emp)} probes from emp_release1", *rates(rest)]] + [[f"probes from {s}", *rates([x for x in probes if x["source"] == s])] for s in sorted({x["source"] for x in probes})]
    fh = [x for x in probes if x["verdict"] in ("false hit", "miss")]
    B.add("probes", "Cross-study entity-resolution probes: rates by probe set, and every false hit and every miss",
          [f"Rule fixed before the run (`ENTITY_CROSS_STUDY_PROBES_PREREGISTRATION.md`). Right hits: {sum(1 for x in probes if x['verdict'] == 'right hit')}.", ""] +
          pipe(["Probe set", "Probes", "False hits", "False-hit rate", "False hits by identical name", "False hits by role synonym or class", "Probes with a counterpart", "Right hits", "Misses"], rows) +
          pipe(["Verdict", "Source schema", "Column probed", "Class", "Target schema", "Returned", "Tier"],
               [[x["verdict"], x["source"], x["column"], x["class"] or "", x["target"], x["hit"], x["method"] or ""] for x in fh]),
          "Cross-study entity-resolution probes: rates by probe set, and every false hit and every miss.")

    # ── legacy blocks ────────────────────────────────────────────────────
    for n in range(4, 10):
        body = [blocks[n], ""]
        if n == 9:
            body = ["The first report of the four replays, made before the recorded replay of the same plans ({{T:replay}}); where the two differ the recorded replay is the evidence the text uses.", ""] + body
        B.add(LEGACY[n], {4: "Null-calibration simulations", 5: "Adversarial entity-resolution evaluation within a study", 6: "Module registry: category by implementation class",
                          7: "Measured language-model usage by scenario (platform log)", 8: "Planted-chain mediation: ground truth versus recovery",
                          9: "Four-paper and playbook outcomes: the first report (superseded for the four paper plans by the recorded replay)"}[n], body,
              {4: "Null-calibration simulations.", 5: "Adversarial entity-resolution evaluation within a study.", 6: "Module registry by category and implementation class.",
               7: "Measured language-model usage by scenario (platform log).", 8: "Planted-chain mediation: ground truth versus recovery.",
               9: "Four-paper and playbook outcomes: the first report."}[n])

    # ── tests, correction, ledger, platform comparison ───────────────────
    ts, ac, e2 = load(R / "test_suite_summary.json"), load(R / "sample_data_acceptance.json"), load(R / "e2e_summary.json")
    B.add("tests", "Tests, sample-data acceptance and browser-level runs",
          [f"Backend test suite at the shipped commit ({ts['software_commit']}): {ts['passed']} passed, {ts['failed']} failed, {ts['skipped']} skipped of {ts['total']}; {ts['planner_tests']['tests_in_files_test_planner_py']} in planner test files.",
           f"Sample-data acceptance: {ac['n_passed']} of {ac['n_datasets']} datasets pass. A dataset passes when no step fails or when the plan returns a clarification; a clarification counts as a pass whether or not it is right.",
           f"Browser-level suite: {e2['passed']} of {e2['total']} pass; failing: {', '.join(e2.get('failing') or []) or 'none'}; recorded cause: {e2.get('cause') or 'none'}.", ""] +
          pipe(["Dataset", "Passed", "Detail"], [[d.get("dataset"), d.get("passed"), str(d.get("detail") or "")[:200]] for d in ac["datasets"]]),
          "Tests, sample-data acceptance and browser-level runs.")
    B.add("correction", "Correction of the measurement environment: the record as written before the corrected runs",
          [(PB / "MEASUREMENT_ENVIRONMENT_CORRECTION.md").read_text().strip().replace("\n# ", "\n#### "), ""],
          "Correction of the measurement environment: the record as written before the corrected runs.")
    led = load(R / "session_ledger.json")
    B.add("ledger", "Session ledger: every agent session of this study since 13 December 2026",
          ["From the agent runtime's session records. " + led["limit"] + ". Each session's first message is kept verbatim under `results/session_ledger/briefs/`.", ""] +
          pipe(["Started", "Ended", "Minutes", "Tokens in (cache read) / out", "Tool uses", "Kind", "Brief (words)"],
               [[r["started"][5:], (r["ended"] or "running")[11:] if r["ended"] else "running", r["duration_min"], (f"{(r['tokens_input'] or 0):,} ({(r['tokens_cache_read'] or 0):,}) / {(r['tokens_output'] or 0):,}" if r["tokens_input"] is not None else "– (–) / –"), (r["tool_uses"] if r["tool_uses"] is not None else "–"), r["kind"], r["brief_words"]] for r in led["sessions"]]),
          "Session ledger: every agent session of this study.")
    s34 = [
        ["Capability", "MicrobiomeAnalyst [[dhariwal2017,lu2023]]", "QIIME 2 [[bolyen2019]]", "Galaxy (with nf-core) [[afgan2018,ewels2020]]", "MetaboT [[bekbergenova2026]]", "Meta2bAnalyst"],
        ["Microbiome and metabolome in one session", "Separate modules", "Microbiome-centred (plugins)", "Any (per pipeline)", "Metabolomics knowledge graph", "Native"],
        ["Routes can be recomposed", "No (fixed routes)", "Plugin composition, command line", "Workflow editor", "Not applicable", "Registry-constrained recomposition"],
        ["Published paper as input", "No", "No", "No", "No", "Paper to plan (Methods to a confirmed plan)"],
        ["Study-type templates", "No", "No", "Shared workflows and nf-core pipelines (file-level parameters)", "No", "Playbooks (design roles resolved against user metadata, with disclosure and refusal)"],
        ["Language-model planning", "No", "No", "No", "Specialised agents (5–8 model calls per question)", "Rules first, model fallback behind guards"],
        ["Deterministic reliability layer", "No", "No", "No", "Agent-side resolvers (model calls)", "Entity resolution, one-shot repair, refusal finality, on every plan"],
        ["Planning-accuracy evaluation", "None reported", "None reported", "None reported", "49-question expert-authored benchmark", "50-request development benchmark; request sets blind to frozen planner versions ({{T:cells}} to {{T:pools}})"],
        ["Regression testing of plans", "Not applicable", "Software tests", "Workflow tests", "None reported", "Frozen plan fixtures replayed through the real executor"],
        ["Measured model cost per scenario", "Not applicable", "Not applicable", "Not applicable", "About 22,240 tokens per question, as reported by that system", "Metered per call ({{T:llm_usage}})"],
        ["Deployment", "Public web server", "Local", "Local or public server", "Public demonstrator", "Docker Compose"]]
    B.add("platform", "Platform comparison (architectural)",
          pipe(s34[0], s34[1:]) + ["The comparison is architectural. The figures quoted for other systems are theirs and are not comparable to module-set accuracy.", ""],
          "Platform comparison (architectural).")

    # ── resolve table references, write ──────────────────────────────────
    numbers = B.numbers()
    text = "\n".join(B.lines)

    def sub_tq(m):
        key = m.group(1)
        if key not in numbers:
            sys.exit(f"unknown Supplementary table key: {key}")
        return str(numbers[key])

    text = re.sub(r"\{\{T:([a-z0-9_]+)\}\}", sub_tq, text)
    text = re.sub(r"S§L([a-z_]+)§", lambda m: "S" + str(numbers[m.group(1)]), text)
    assert "{{" not in text and "§" not in text, "unresolved table reference"
    (R / "supplementary_tables.md").write_text("\n".join(out) + "\n" + text + "\n")
    (R / "si_table_numbers.json").write_text(json.dumps(numbers, indent=1) + "\n")

    # ── Supplementary Information document ───────────────────────────────
    title = (ROOT / "manuscript" / "meta2banalyst_manuscript.md").read_text().splitlines()[0].lstrip("# ")
    S = numbers
    n_sets = len(sets)
    si = f"""# Supplementary Information

**{title}**

Yufeng Zhang, Shi Huang

## Supplementary Methods

**SM1. Scoring of planning accuracy.** Per item, the planned module set is compared with the reference set after removing the auto-injected scaffolding steps (validation, normalization, imputation, report generation) from both sides, unless the request names one. A plan is exact when the two sets are equal. A refusal item is correct when the planner sets its clarification flag. Every cell carries Wilson 95% intervals; failure classes are assigned by a fixed rule from the recorded planner output alone (`scripts/heldout_taxonomy.py`, Table S{S['taxonomy_it4']}). The 50 development requests are `results/planner_benchmark/items.json` (Tables S{S['dev_items']}–S{S['dev_aggregates']}); the development benchmark itself is Supplementary Figure 2.

**SM2. Request sets and their validation.** `scripts/validate_heldout_items.py` checks, independently of the authoring session: consecutive identifiers; exactly one of `ref` / `expect_refusal` per request; every referenced module registered; no two-layer module in a one-layer session; every Methods quote verbatim in the saved source text (whitespace-insensitive, nothing else removed); language alternation within each paper; no source shared with an earlier set; no near-duplicate request (similarity ratio above 0.8); session context constant within each paper. Sets D to H pass every check with every quote verbatim. Sets A, B and C carry listed problems that predate the written validation and were accepted with them: set A 13 (non-consecutive identifiers, several reference modules with a mid difficulty tier, refusals without a stated reason, context changing within the paper), set B 6 (three items with several reference modules but a mid tier, context changing within three papers), set C 3 (one item whose reference needs a metabolome layer the session does not hold, context changing within one paper); none of these changes a reference after any run. The source texts of set A were no longer available, so its quotes could not be re-verified. The saved sources are under `results/planner_benchmark/sources/`.

**SM3. Held-out evaluation protocol.** For every set and version: the planner source frozen and hashed; the item file validated and committed before the first run (the pre-registrations `heldout_{{c,d,e,f}}_preregistration.md` and `heldout_gh_preregistration.md` were each committed before the first run of their set); the planner run once in rule mode and once in production mode with the language-model endpoint disabled (`scripts/heldout_benchmark.py` inside a container holding the version's whole application tree; `scripts/heldout_run_set.py` drove sets F to H), the two agreeing on every item; then aggregates (`scripts/planner_aggregate.py`), clarification flags (`scripts/heldout_planner_flags.py`), failure classes (`scripts/heldout_taxonomy.py`), cells, transfer matrix, pools and the paired analysis (`scripts/heldout_transfer_analysis.py`), the second labels (`scripts/reference_adjudication_score.py`) and every table, all generated by script from the recorded rows. No item, reference or score was edited after a run.

**SM4. Blinding status and timeline.** `scripts/heldout_timeline.py` derives the timeline from the commit histories of the paper repository and the software repository (Table S{S['timeline']}; `results/planner_benchmark/BLINDING_TIMELINE.md`) and derives the status of every cell by one rule. A rule-planner version is frozen at the earliest time its exact `planner.py` content is evidenced; a language-model prompt at the first commit that holds the prompt file. A cell is *blind* only when that evidence is in an earlier commit than the one holding the set's items and earlier than the first committed run; when the evidence is in the same commit as the items the cell is qualified; when it is later the cell is *in-distribution*, whatever the intentions of the sessions. The timeline was derived after all runs: it is a check of the record, not a pre-registration. The record cannot show what a session read: the briefs that bound each session are in the session ledger (Table S{S['ledger']}).

**SM5. Correction of the measurement environment.** Six cells of sets C to E had first been run in a container whose module registry predated the frozen commits. The correction rule was written and committed before the corrected runs (Table S{S['correction']}); the first files are kept under `superseded_stale_registry/`.

**SM6. Language-model planner.** `scripts/llm_planner_pack.py` writes, per set, a file with each request's identifier, language, session files, omics availability and text, and no reference; its hash is in `llm_planner/v{{version}}/INPUT_MANIFEST.json`. A planning session read that file, the one-line catalogue and the frozen prompt (Table S{S['prompts']}). `scripts/llm_planner_score.py` scores the written plans with the scoring function of the benchmark runner, taken from its source text and executed unchanged. One run per set and prompt version is the scored run; further independent sessions with the same prompt measure run-to-run spread only (Table S{S['repeats']}). Prompt v0 was written and committed on 14 December 2026 at 13:12, after the rule planner had been run on sets A to E; prompt v1 was written by an isolated session from set F and committed before sets G and H were committed (Table S{S['timeline']}).

**SM7. Production-like configuration, simulated.** `scripts/llm_planner_production_sim.py` substitutes the recorded language-model output for the recorded rule output on exactly the requests whose flags say the rule planner returned a plain clarification (Table S{S['prodsim']}).

**SM8. Reference re-labelling.** The rule is `reference_adjudication/RULE.md`; `scripts/reference_adjudication_pack.py` writes what a labelling session may see (request, session, Methods quote; no label) and the full module specifications. Two sessions per set wrote one line per request; `scripts/reference_adjudication_score.py` forms the agreed label and the disputed set and re-scores every frozen run under both label sets (Tables S{S['cells_labels']} and S{S['relabel']}). Set F's first labels were themselves written under this rule.

**SM9. Analysis.** Transfer matrix: each repair against the version before it, per set, in requests gained and lost, with pools of the sets blind to both (strictly blind: without the qualified cells). Like-for-like pools with a percentile interval from 4,000 bootstrap resamples of papers. Paired paper-level analysis: per-paper changes, a paired cluster bootstrap of the difference and a sign count (Table S{S['paired']}). Requests are classed as upstream when both labelling sessions placed them before an abundance table. Each pre-registered reading is applied verbatim to the cell it was written for.

**SM10. Paper-derived plans.** `scripts/paper_plan_provenance.py` replays the frozen plans through the execution endpoint of the live stack and records every event; `scripts/paper_plan_entities.py` lists every metadata entity and its tier (Table S{S['entities']}); `scripts/paper_plan_coverage_summary.py` summarises four isolated audits made under `COVERAGE_AUDIT_RULE.md` (Table S{S['coverage']}); each audited analysis was classed as before a table or on a table by an isolated session under `COVERAGE_LEVEL_RULE.md` (Table S{S['coverage_level']}); `scripts/ibd_own_data_comparison.py` and `scripts/ibd_corrected_permanova.py` give the own-data comparison (Table S{S['own_data']}).

**SM11. Cross-study entity-resolution probes.** `scripts/entity_cross_study_probes.py` (software repository), rule fixed in `ENTITY_CROSS_STUDY_PROBES_PREREGISTRATION.md` before the run (Table S{S['probes']}).

**SM12. Planner–registry parity probes.** `backend/tests/fixtures/planner_parity_probes.json` (software commit 5d5039b), run by `scripts/planner_parity.py`; results `results/planner_registry_parity_{{prefix,postfix,post2,post3,post4}}.json`.

**SM13. Null-calibration simulations.** Designs and seeds in `scripts/null_calibration.py` (run inside the backend container): (A) 200 replicates of 30 features, equal prevalence across two 20-sample groups; (B) 1,000 draws of 12 significant features from 60 across six balanced classes; (C) 300 random tables with two random numeric metadata variables, 199 permutations; (D) 400 replicates each of cross-sectional (n = 120) and longitudinal-clustered (40 subjects × 3) planted-effect designs. Results in Table S{S['null_calibration']}; the mediation module's planted-chain recovery, Supplementary Figure 1.

**SM14. Adversarial entity-resolution evaluation within a study.** `scripts/entity_resolution_eval.py`: for each collection's design column, perturbations of seven kinds are resolved in group mode; near-duplicate decoy columns are planted (Table S{S['adversarial_entity']}).

**SM15. Session ledger.** `scripts/session_ledger.py` reads the agent runtime's session records and lists every session of this study with its first message, times, duration and token counts (Table S{S['ledger']}). `scripts/heldout_session_briefs.py` renders the briefs of the authoring, planning and labelling sessions of a set.

**SM16. Runnable environment.** Service-level scripts run in the platform's backend container (Docker Compose stack, `/app`). Figure and table generators run on Python 3.14 with matplotlib against the frozen JSON files. `figures/src/make_fig1_protocol_v5.py`, `make_fig2_transfer_v5.py`, `make_fig3_lm_prompt_v5.py`, `make_fig4_relabel_v5.py` and `make_fig5_plans_entities_v5.py` generate the five main figures and `make_suppfig2_development_v1.py` the second supplementary figure (the first is a static asset); `scripts/paper_numbers.py` computes every number quoted in the text, `scripts/build_manuscript.py` substitutes them and `scripts/check_claims.py` verifies the result.

## Supplementary Tables

""" + "\n".join(f"- **Table S{numbers[k]}.** {listing}" for k, _, _, listing in B.tables) + f"""

Full tables: `results/supplementary_tables.md`.

## Supplementary Figures

**Supplementary Figure 1. Bidirectional mediation on a planted chain.** a, Recovered forward path with path coefficients and the indirect effect. b, Forest plot of screened triplets in both directions under the dual false-discovery-plus-interval criterion. Source data `results/zhang2026_mediation/`.

![Supplementary Figure 1](../figures/submission/SupplementaryFig1_mediation.png){{width=6.5in}}

**Supplementary Figure 2. Development planning benchmark.** a, Per-tier precision, recall and F1 of the planner configurations. b, Refusal correctness. c, Over-planning by the context-blind single model on one cross-omics request. d, Measured model cost of the single model (50 calls, 123,107 tokens; none for the rule planner). e, Summary: exact plans and F1 per configuration, the single model's precision, and its refusal misses. The benchmark is the set the rule planner was tuned on.

![Supplementary Figure 2](../figures/submission/SupplementaryFig2_development_benchmark.png){{width=6.5in}}
"""
    (ROOT / "manuscript" / "SUPPLEMENTARY_INFORMATION.md").write_text(si)
    print("wrote results/supplementary_tables.md, results/si_table_numbers.json and manuscript/SUPPLEMENTARY_INFORMATION.md;", len(B.tables), "tables")
    return 0


if __name__ == "__main__":
    sys.exit(main())
