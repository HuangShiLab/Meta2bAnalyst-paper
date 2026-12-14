"""Assemble the Supplementary Information from frozen evidence.

Every cell of every table is read from a file under results/. The only text
typed here is the Supplementary Methods, the table titles and the platform
comparison, which is architectural.

Order of the tables
  S1      module library (results/table1_modules.md)
  S2–S4   development benchmark: requests, per-item outcomes, aggregates
  S5      request sets A–F: composition
  S6      held-out comparison, first labels: every cell with intervals and status
  S7      the same cells under the second labels and without disputed requests
  S8      blinding timeline derived from the two commit histories
  S9      transfer matrix under both label sets; the four repairs together
  S10     like-for-like pools with intervals over papers
  S11     per-paper view
  S12     production-like configuration, simulated
  S13     failure classes of the shipped planner on every set
  S14     second labelling: agreement and changes by set
  S15–S20 sets A–F: every request with both labels and every planner's outcome
  S21     paper plans: per-step provenance
  S22     entities named by the paper plans and their tiers
  S23     coverage audit per paper
  S24     own-data comparison of the IBD plan
  S25     cross-study entity-resolution probes
  S26–S31 null calibration, entity resolution within a study, registry by
          implementation class, language-model usage, mediation, four-paper
          and playbook outcomes (scripts/export_supplementary.py, renumbered)
  S32     tests, acceptance and browser-level runs
  S33     correction of the measurement environment (record kept as written)
  S34     platform comparison (architectural)

Usage:  python3 scripts/build_supplementary.py
Writes results/supplementary_tables.md and manuscript/SUPPLEMENTARY_INFORMATION.md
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
VERSIONS = ["base", "it1", "it2", "it3", "it4"]
PLANNERS = VERSIONS + ["llmv0"]
NAME = {"base": "Baseline", "it1": "Iter. 1", "it2": "Iter. 2", "it3": "Iter. 3", "it4": "Iter. 4 (shipped)", "llmv0": "Language model"}
LEGACY = {1: 2, 2: 3, 3: 4, 4: 26, 5: 27, 6: 28, 7: 29, 8: 30, 9: 31}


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


def main() -> int:
    subprocess.run([sys.executable, str(ROOT / "scripts" / "export_supplementary.py")], check=True, capture_output=True, text=True)
    legacy = (R / "supplementary_tables.md").read_text()
    blocks = {}
    for m in re.finditer(r"^## Table S(\d+)\..*?(?=^## Table S|\Z)", legacy, flags=re.M | re.S):
        blocks[int(m.group(1))] = re.sub(r"Table S(\d+)", lambda q: f"Table S{LEGACY.get(int(q.group(1)), int(q.group(1)))}", m.group(0).strip())
    assert len(blocks) >= 9, sorted(blocks)
    t = load(PB / "transfer_analysis.json")
    tl = load(PB / "blinding_timeline.json")
    ra = load(RA / "summary.json")
    attrs = load(RA / "item_attributes.json")
    sets = sorted({k.split("|")[0] for k in t["cells"]["first"]})
    items = {s: load(PB / f"heldout_{s.lower()}_items.json")["items"] for s in sets}
    tag = {(c["set"], c["version"]): c["tag"] for c in tl["cells"]}
    rows_of = {(s, v): {x["item_id"]: x for x in load(PB / f"heldout_{s}_{tag[(s, v)]}_rule.json")} for s in sets for v in VERSIONS}
    lm_rows = {s: {x["item_id"]: x for x in load(PB / f"heldout_{s}_llmv0_rule.json")} for s in sets if (PB / f"heldout_{s}_llmv0_rule.json").exists()}
    out = ["# Supplementary Tables (generated from frozen evidence; do not edit)", ""]

    # S1 ────────────────────────────────────────────────────────────────
    out += [re.sub(r"^\*\*Table 1\.", "**Table S1.", (R / "table1_modules.md").read_text().strip(), count=1, flags=re.M), ""]

    # S2–S4: development benchmark; the language-model planner's run added to the aggregates
    dev_items = load(PB / "items.json")["items"]
    plan_ids = [i["id"] for i in dev_items if not i.get("expect_refusal")]
    ref_ids = [i["id"] for i in dev_items if i.get("expect_refusal")]
    count = lambda rows: (sum(1 for x in rows if x["item_id"] in plan_ids and x["ok"]), sum(1 for x in rows if x["item_id"] in ref_ids and x["ok"]))
    rule, model = count(load(PB / "rule_final.json")), count(load(PB / "heldout_DEV_llmv0_rule.json"))
    out += [blocks[1], "", blocks[2], "",
            "## Table S4. Development benchmark: aggregates of every configuration, with Wilson 95% intervals", "",
            *blocks[3].splitlines()[1:], "",
            "| Configuration | Requests planned exactly (of 46) | Requests correctly refused (of 4) |", "|---|---|---|",
            f"| Rule planner, tuned on these requests | {rule[0]} | {rule[1]} |",
            f"| Language-model planner, prompt v0, with the session context | {model[0]} | {model[1]} |", ""]

    # S5: composition
    rows = []
    for s in sets:
        c = Counter()
        for it in items[s]:
            ctx = it["ctx"]
            files = "+".join(sorted(f.split("_")[0] for f in ctx["files"] if "metadata" not in f))
            c[ctx.get("available_data") or ("two-omics" if files == "metabolome+microbiome" else files or "empty")] += 1
        v2 = ra["sets"].get(s, {}).get("v2_labels")
        rows.append([s, len(items[s]), len(set((it.get("paper") or (it.get("provenance") or {}).get("source")) for it in items[s])),
                     sum(1 for i in items[s] if i.get("ref")), sum(1 for i in items[s] if i.get("expect_refusal")),
                     f"{v2['plan']} / {v2['refusal']}" if v2 else "–",
                     sum(1 for i in items[s] if i.get("lang") == "en"), sum(1 for i in items[s] if i.get("lang") == "zh"),
                     c.get("microbiome", 0) + c.get("microbiome_only", 0), c.get("metabolome", 0) + c.get("metabolome_only", 0), c.get("two-omics", 0), c.get("empty", 0),
                     ", ".join(sorted({m for i in items[s] for m in (i.get("ref") or [])}))])
    out += ["## Table S5. The request sets: composition", "",
            "Sessions are file-name presets. Second labels are the labels agreed by two independent sessions (Table S14).", ""] + \
           pipe(["Set", "Requests", "Sources", "To plan (first labels)", "To refuse (first labels)", "To plan / to refuse (second labels)", "English", "Chinese",
                 "Microbiome-only", "Metabolome-only", "Two-omics", "No data", "Modules referenced"], rows)

    # S6: cells, first labels
    rows = []
    for s in sets:
        for v in PLANNERS:
            c = t["cells"]["first"].get(f"{s}|{v}")
            if c:
                d = c["decomposition"]
                rows.append([s, NAME[v], c["status"], f"{c['exact']}/{c['n_plan']}", c["exact_wilson"], f"{c['refusals']}/{c['n_refusal']}", c["refusal_wilson"],
                             d["exact"], d["extra only"], d["part of reference"], d["refused"], d["without reference"], c["macro_precision"], c["macro_recall"]])
    out += ["## Table S6. Held-out comparison under the first labels: every set × planner cell", "",
            "Decomposition of the plan items: exact; reference planned with extra modules only; part of the reference; refused; planned without the reference.", ""] + \
           pipe(["Set", "Planner", "Status", "Exact", "Wilson 95%", "Refusals", "Wilson 95%", "Exact", "Extra only", "Part", "Refused", "Without", "Macro P", "Macro R"], rows)

    # S7: cells under the second labels, without disputed requests
    rows = []
    for s in sets:
        for v in PLANNERS:
            r = {k: ra["runs"].get(f"{s}_{v}|{k}") for k in ("first", "v2", "first_minus_disputed", "v2_minus_disputed")}
            if all(r.values()):
                f = lambda x: f"{x['exact']}/{x['n_exact']}; {x['refusals']}/{x['n_refusals']}"
                rows.append([s, NAME[v], f(r["first"]), f(r["v2"]), f(r["first_minus_disputed"]), f(r["v2_minus_disputed"])])
    out += ["## Table S7. Every frozen run under both label sets and without the disputed requests", "",
            "Each cell: requests planned exactly; requests correctly refused. Every run was re-scored from its recorded output; nothing was run again.", ""] + \
           pipe(["Set", "Planner", "First labels", "Labels agreed by both sessions", "First labels, without disputed", "Agreed labels, without disputed"], rows)

    # S8: blinding timeline
    out += ["## Table S8. Blinding timeline, derived from the commit histories of both repositories", "",
            "Local time (UTC+8). " + tl["derived"] + ". A version is frozen at the earliest time its exact planner source is evidenced.", "",
            "| Version | planner.py sha256 (prefix) | Content first in the software repository | Hash first recorded in the paper repository | Frozen at | Software commit | Registry = shipped |", "|---|---|---|---|---|---|---|"]
    for v, e in tl["versions"].items():
        a, b = e["content_first_in_software"], e["hash_first_recorded_in_paper"]
        out.append(f"| {NAME[v]} | {e['planner_sha256_prefix']} | {a['time']} ({a['commit']}) | {b['time']} ({b['commit']}) | {tl['frozen_at'][v]} | "
                   f"{e['software_commit']} {e['software_commit_time']} | {'yes' if e['registry_same_as_shipped'] else 'no'} |")
    out += ["", "| Set | Authoring brief committed | Items committed | Pre-registration committed | A run of any version first committed |", "|---|---|---|---|---|"]
    for s in sets:
        r = tl["sets"][s]
        out.append(f"| {s} | " + " | ".join(f"{r[k]['time']} ({r[k]['commit']})" if k in r else "–" for k in ("authoring brief", "items", "preregistration"))
                  + f" | {tl['first_run_of_any_version'][s]['time']} ({tl['first_run_of_any_version'][s]['commit']}) |")
    out += ["", "| Set | Version | File tag | Status | Version frozen | Items committed | This version's run first committed | Check |", "|---|---|---|---|---|---|---|---|"]
    for c in tl["cells"]:
        v = "not applicable" if c["check_passes"] is None else ("passes" if c["check_passes"] else "FAILS")
        out.append(f"| {c['set']} | {NAME[c['version']]} | {c['tag']} | {c['status']} | {c['version_frozen']} | {c['items_committed']} | {c['this_version_first_run_committed']} | {v} |")
    out.append("")

    # S9: transfer matrix and the repairs together
    for labels in ("first", "v2"):
        rows = []
        for k, e in t["transfer"].get(labels, {}).items():
            for s, d in e["sets"].items():
                rows.append([k, s, d["status"], f"{d['refusals_before']} → {d['refusals_after']} of {d['n_refusal']}", len(d["refusal_gained"]), len(d["refusal_lost"]),
                             d["open_refusal_failures_before"], f"{d['exact_before']} → {d['exact_after']} of {d['n_plan']}", len(d["exact_gained"]), len(d["exact_lost"]), d.get("preregistered", "")])
            for name in ("strict_blind_pool", "blind_pool"):
                p = e[name]
                rows.append([k, f"{name.replace('_', ' ')}: {', '.join(p['sets'])}", "blind", f"{p['refusal_delta']:+d} of {p['n_refusal']}", p["refusal_gained"], p["refusal_lost"],
                             p["open_refusal_failures_before"], f"{p['exact_delta']:+d} of {p['n_plan']}", "", "", ""])
        out += [f"## Table S9{'a' if labels == 'first' else 'b'}. Transfer matrix under the {'first' if labels == 'first' else 'second'} labels: each iteration against the version before it, in requests", "",
                "Open refusal failures: requests to refuse that the earlier version did not refuse. The strictly blind pool leaves out the two qualified cells (Table 1).", ""] + \
               pipe(["Iteration", "Set or pool", "Status", "Refusals correct", "Gained", "Lost", "Open failures before", "Exact", "Gained", "Lost", "Pre-registered reading"], rows)
    blind_all = [s for s in sets if all(t["status"].get(f"{s}|{v}") == "blind" for v in VERSIONS)]
    lookup = {s: {it["id"]: it for it in items[s]} for s in sets}
    rows = []
    for group, ss in [("E + F", blind_all)] + [(s, [s]) for s in blind_all]:
        plan = [i for s in ss for i in lookup[s] if lookup[s][i].get("ref")]
        ref = [i for s in ss for i in lookup[s] if lookup[s][i].get("expect_refusal")]
        own = {i: s for s in ss for i in lookup[s]}
        okv = lambda v, i: rows_of[(own[i], v)][i]["ok"]
        for v in VERSIONS:
            tail = ["", "", "", ""] if v == "base" else [sum(1 for i in plan if okv(v, i) and not okv("base", i)), sum(1 for i in plan if okv("base", i) and not okv(v, i)),
                                                         sum(1 for i in ref if okv(v, i) and not okv("base", i)), sum(1 for i in ref if okv("base", i) and not okv(v, i))]
            rows.append([group, NAME[v], f"{sum(1 for i in plan if okv(v, i))}/{len(plan)}", f"{sum(1 for i in ref if okv(v, i))}/{len(ref)}", *tail])
    out += ["## Table S9c. The four repairs together (each version against the baseline) on the sets blind to every version, first labels", ""] + \
           pipe(["Sets", "Version", "Exact", "Refusals", "Exact gained", "Exact lost", "Refusals gained", "Refusals lost"], rows)

    # S10: pools
    rows = [[name, NAME[v], ", ".join(p["sets"]), r["n_papers"], f"{r['plan']['k']}/{r['plan']['n']}", r["plan"]["cluster_bootstrap95"], r["plan"]["wilson"],
             f"{r['refusal']['k']}/{r['refusal']['n']}", r["refusal"]["cluster_bootstrap95"], r["refusal"]["wilson"]]
            for name, p in t["pools"].items() for v, r in p["versions"].items()]
    out += ["## Table S10. Like-for-like pools under both label sets, with a percentile interval from 4,000 bootstrap resamples of papers and Wilson intervals", "",
            "Pool names: sets blind to a version, or blind to both versions compared (\"strictly blind\" leaves out the qualified cells).", ""] + \
           pipe(["Pool", "Planner", "Sets", "Papers", "Exact", "Bootstrap 95%", "Wilson 95%", "Refusals", "Bootstrap 95%", "Wilson 95%"], rows)

    # S11: per-paper view
    rows = [[key.split("|")[0], NAME[key.split("|")[1]], paper, f"{x['plan'][0]}/{x['plan'][1]}", f"{x['refusal'][0]}/{x['refusal'][1]}"]
            for key, d in sorted(t["per_paper"]["first"].items()) for paper, x in sorted(d.items())]
    out += ["## Table S11. Per-paper view under the first labels", ""] + pipe(["Set", "Planner", "Paper", "Exact", "Refusals"], rows)

    # S12: production-like simulation
    ps = load(PB / "llm_planner" / "production_simulation_summary.json")
    rows = [[k.split("_")[0], NAME[k.split("_")[1]], x["handed_to_model"], f"{x['exact']}/{x['n_plan']}", f"{x['refusals']}/{x['n_refusal']}",
             x["plan_items_changed_by_model"], x["refusal_items_changed_by_model"]] for k, x in sorted(ps.items())]
    out += ["## Table S12. Production-like configuration, simulated: rule output except on plain clarifications, where the recorded language-model output is substituted", "",
            "A simulation, not a measurement: the platform's fallback has its own prompt, which was not run on these sets.", ""] + \
           pipe(["Set", "Version", "Requests handed to the model", "Exact", "Refusals", "Plan items whose score the model changed", "Refusal items whose score the model changed"], rows)

    # S13: failure classes of the shipped planner
    rows, per_set = [], []
    for s in sets:
        x = load(PB / f"heldout_{s}_{tag[(s, 'it4')]}_taxonomy.json")
        per_set.append([s, x["n_items"], x["n_failures"], "; ".join(f"{k.split(': ')[-1] if ': ' in k else k} ({v})" for k, v in x["class_counts"].items())])
        for it in x["items"]:
            got = "clarification" if it["got_refusal"] else "plan: " + (", ".join(it["planned"]) or "preprocessing only")
            rows.append([s, it["id"], it["class_by_rule"], ", ".join(it["reference"]) or "refusal", got, it["query"][:120]])
    out += ["## Table S13. Failure classes of the shipped planner on every set, assigned by a fixed rule from the recorded output", ""] + \
           pipe(["Set", "Requests", "Failures", "Classes (count)"], per_set) + pipe(["Set", "Item", "Class", "Reference", "Planner output", "Request"], rows)

    # S14: second labelling
    rows = []
    for s, x in ra["sets"].items():
        a = x["agreement"]
        rows.append([s, x["n_items"], f"{x['first_labels']['plan']} / {x['first_labels']['refusal']}", f"{x['v2_labels']['plan']} / {x['v2_labels']['refusal']}",
                     a["decision_r1_r2"], a["full_r1_r2"], a["decision_r1_first"], a["decision_r2_first"], a["full_r1_first"], a["full_r2_first"],
                     a["kappa_decision_r1_r2"], a["kappa_decision_r1_first"], x["n_changed_from_first"], x["n_unresolved"], x["n_debatable"], x["n_disputed"]])
    out += ["## Table S14. Second labelling under one written rule: agreement by set", "",
            f"Rule sha256 prefix `{ra['rule_sha256'][:8]}`. Sessions r1 and r2 are blind to the first labels and to every planner output.", ""] + \
           pipe(["Set", "Requests", "First labels: plan / refusal", "Agreed labels: plan / refusal", "Decisions agree r1–r2", "Decision and modules agree r1–r2",
                 "Decisions agree r1–first", "Decisions agree r2–first", "Full agree r1–first", "Full agree r2–first", "κ r1–r2", "κ r1–first",
                 "Changed from first", "Unresolved", "Debatable", "Disputed"], rows)

    # S15–S20: per-item listings
    lm_plans = {}
    for s in sets:
        p = PB / "llm_planner" / "v0" / f"set_{s}.plans.jsonl"
        if p.exists():
            for line in p.read_text().splitlines():
                if line.strip():
                    o = json.loads(line)
                    lm_plans[(s, o["id"])] = o
    flags = {(s, v): load(PB / "flags" / f"heldout_{s}_{tag[(s, v)]}_flags.json")["flags"] for s in sets for v in VERSIONS}
    for n, s in enumerate(sets):
        rows = []
        for it in items[s]:
            i = it["id"]
            cells = []
            for v in VERSIONS:
                if rows_of[(s, v)][i]["ok"]:
                    cells.append("✓")
                else:
                    f = flags[(s, v)][i]
                    cells.append("✗ refused" if f["clarification_needed"] else "✗ " + (", ".join(f["analysis_steps"]) or "preprocessing only"))
            if s in lm_rows:
                o = lm_plans.get((s, i), {})
                cells.append("✓" if lm_rows[s][i]["ok"] else ("✗ refused" if o.get("clarification") and not o.get("modules") else "✗ " + ", ".join(o.get("modules") or [])))
            else:
                cells.append("–")
            v2 = attrs.get(s, {}).get(i, {}).get("v2")
            first = ("plan " + ", ".join(it["ref"])) if it.get("ref") else "refusal"
            rows.append([i, it.get("paper"), it.get("lang"), it.get("tier"), first,
                         (v2["decision"] + (" " + ", ".join(v2["modules"]) if v2["modules"] else "")) if v2 else "unresolved", *cells, it["query"][:140]])
        out += [f"## Table S{15 + n}. Held-out set {s}: every request with both labels and every planner's outcome ({len(items[s])} requests)", "",
                "✓, correct under the first labels; ✗, not correct, with what the planner returned.", ""] + \
               pipe(["Item", "Paper", "Lang", "Tier", "First label", "Second label", "Baseline", "Iter. 1", "Iter. 2", "Iter. 3", "Iter. 4", "Language model", "Request"], rows)

    # S21–S24: paper plans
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
    out += ["## Table S21. Paper plans: per-step provenance of the recorded replay", ""] + \
           pipe(["Run", "Step", "Module", "Outcome", "Repair attempted", "Corrections by the executor", "Error"], rows)
    ent = load(PP / "entities_table.json")
    rows = [[r["run"], r["step"], r["module"], r["parameter"], json.dumps(r["value_as_generated"], ensure_ascii=False), json.dumps(r["value_after"], ensure_ascii=False), r["tier"], r["step_outcome"]] for r in ent["rows"]]
    out += ["## Table S22. Every metadata entity the paper plans name, and the tier it received", ""] + \
           pipe(["Run", "Step", "Module", "Parameter", "As generated", "After the executor", "Tier", "Step outcome"], rows)
    rows = [[p["paper"], it["n"], it["verdict"], it["plan"] or "", it["analysis"][:150], (it.get("note") or "")[:160]]
            for p in load(PP / "coverage_summary.json")["papers"] for it in p["items"]]
    out += ["## Table S23. Coverage audit: every analysis in the four Methods sections against its frozen plan", ""] + \
           pipe(["Paper", "n", "Verdict", "Plan step", "Analysis", "Note"], rows)
    own = load(PP / "own_data_comparison.json")
    rows = [[k, v["paper"], json.dumps({q: v[q] for q in v if q not in ("paper", "reading")}, ensure_ascii=False)[:900], v["reading"]] for k, v in own.items() if k.startswith("S")]
    out += ["## Table S24. The IBD plan on its own cohort's data: four statements fixed in advance, the platform's result and an independent computation", ""] + \
           pipe(["Statement", "In the paper", "Platform and independent computation", "Reading"], rows)

    # S25: probes
    pro = load(R / "entity_cross_study_probes.json")
    sm = pro["summary"]
    fh = [x for x in pro["probes"] if x["verdict"] in ("false hit", "miss")]
    out += ["## Table S25. Cross-study entity-resolution probes", "",
            f"{sm['n_probes']} probes over {sm['n_schemas']} schemas: {sm['probes_without_counterpart']} without a counterpart ({sm['false_hits']} false hits, {100 * sm['false_hit_rate']:.1f}%) and "
            f"{sm['probes_with_counterpart']} with one ({sm['right_hits']} right hits, {sm['misses']} misses). The table lists every false hit and every miss.", ""] + \
           pipe(["Verdict", "Source schema", "Column probed", "Class", "Target schema", "Returned", "Tier"],
                [[x["verdict"], x["source"], x["column"], x["class"] or "", x["target"], x["hit"], x["method"] or ""] for x in fh])

    # S26–S31: from the legacy exporter
    for n in range(4, 10):
        out += [blocks[n], ""]

    # S32: tests, acceptance, browser-level runs
    ts, ac, e2 = load(R / "test_suite_summary.json"), load(R / "sample_data_acceptance.json"), load(R / "e2e_summary.json")
    out += ["## Table S32. Tests, sample-data acceptance and browser-level runs", "",
            f"Backend test suite at the shipped commit ({ts['software_commit']}): {ts['passed']} passed, {ts['failed']} failed, {ts['skipped']} skipped of {ts['total']}; {ts['planner_tests']['tests_in_files_test_planner_py']} in planner test files.",
            f"Sample-data acceptance: {ac['n_passed']} of {ac['n_datasets']} datasets pass. A dataset passes when no step fails or when the plan returns a clarification; a clarification counts as a pass whether or not it is right.",
            f"Browser-level suite: {e2['passed']} of {e2['total']} pass; failing: {', '.join(e2.get('failing') or []) or 'none'}; recorded cause: {e2.get('cause') or 'none'}.", ""] + \
           pipe(["Dataset", "Passed", "Detail"], [[d.get("dataset"), d.get("passed"), str(d.get("detail") or "")[:200]] for d in ac["datasets"]])

    # S33: the correction record
    out += ["## Table S33. Correction of the measurement environment: the record as written before the corrected runs", "",
            (PB / "MEASUREMENT_ENVIRONMENT_CORRECTION.md").read_text().strip().replace("\n# ", "\n#### "), ""]

    # S34: platform comparison
    s34 = [
        ["Capability", "MicrobiomeAnalyst", "QIIME 2", "Galaxy (with nf-core)", "MetaboT", "Meta2bAnalyst"],
        ["Microbiome and metabolome in one session", "Separate modules", "Microbiome-centred (plugins)", "Any (per pipeline)", "Metabolomics knowledge graph", "Native"],
        ["Routes can be recomposed", "No (fixed routes)", "Plugin composition, command line", "Workflow editor", "Not applicable", "Registry-constrained recomposition"],
        ["Published paper as input", "No", "No", "No", "No", "Paper to plan (Methods to a confirmed plan)"],
        ["Study-type templates", "No", "No", "Shared workflows and nf-core pipelines (file-level parameters)", "No", "Playbooks (design roles resolved against user metadata, with disclosure and refusal)"],
        ["Language-model planning", "No", "No", "No", "Specialised agents (5–8 model calls per question)", "Rules first, model fallback behind guards"],
        ["Deterministic reliability layer", "No", "No", "No", "Agent-side resolvers (model calls)", "Entity resolution, one-shot repair, refusal finality, on every plan"],
        ["Planning-accuracy evaluation", "None reported", "None reported", "None reported", "49-question expert-authored benchmark", "50-request development benchmark and six blind, pre-registered request sets (Tables S6–S10)"],
        ["Regression testing of plans", "Not applicable", "Software tests", "Workflow tests", "None reported", "Frozen plan fixtures replayed through the real executor"],
        ["Measured model cost per scenario", "Not applicable", "Not applicable", "Not applicable", "About 22,240 tokens per question, as reported by that system", "Metered per call (Table S29)"],
        ["Deployment", "Public web server", "Local", "Local or public server", "Public demonstrator", "Docker Compose"]]
    out += ["## Table S34. Platform comparison", ""] + pipe(s34[0], s34[1:]) + [
        "The comparison is architectural. The figures quoted for other systems are theirs and are not comparable to module-set accuracy.", ""]
    (R / "supplementary_tables.md").write_text("\n".join(out) + "\n")

    # ── Supplementary Information document ─────────────────────────────
    si = f"""# Supplementary Information

**Benchmark repair of an analysis planner transfers unevenly to unseen studies: blind, run-once tests in a microbiome–metabolome platform**

Yufeng Zhang, Shi Huang

## Supplementary Methods

**SM1. Scoring of planning accuracy.** Per item, the planned module set is compared with the reference set after removing the auto-injected scaffolding steps (validation, normalization, imputation, report generation) from both sides, unless the request names one. A plan is exact when the two sets are equal. A refusal item is correct when the planner sets its clarification flag. Every cell carries Wilson 95% intervals; failure classes are assigned by a fixed rule from the recorded planner output alone (`scripts/heldout_taxonomy.py`, Table S13). The 50 development requests are `results/planner_benchmark/items.json` (Tables S2–S4).

**SM2. Request sets and their validation.** `scripts/validate_heldout_items.py` checks, independently of the authoring session: consecutive identifiers; exactly one of `ref` / `expect_refusal` per request; every referenced module registered; no two-layer module in a one-layer session; every Methods quote verbatim in the saved source text (whitespace-insensitive, nothing else removed); language alternation within each paper; no source shared with an earlier set; no near-duplicate request (similarity ratio above 0.8); session context constant within each paper. Result: 86 of 86, 35 of 35, 76 of 76, 70 of 70 and 91 of 91 quotes verbatim for sets B to F; the source texts of set A were no longer available. The saved sources are under `results/planner_benchmark/sources/`.

**SM3. Held-out evaluation protocol.** For every set and version: the planner source frozen and hashed; the item file validated and committed before the first run (the pre-registrations `heldout_{{c,d,e,f}}_preregistration.md` were each committed before the first run of their set); the planner run once in rule mode and once in production mode with the language-model endpoint disabled (`scripts/heldout_benchmark.py` inside a container holding the version's whole application tree; `scripts/heldout_run_set.py` drove set F), the two agreeing on every item; then aggregates (`scripts/planner_aggregate.py`), clarification flags (`scripts/heldout_planner_flags.py`), failure classes (`scripts/heldout_taxonomy.py`), cells, transfer matrix and pools (`scripts/heldout_transfer_analysis.py`), the second labels (`scripts/reference_adjudication_score.py`) and every table, all generated by script from the recorded rows. No item, reference or score was edited after a run.

**SM4. Blinding status and timeline.** `scripts/heldout_timeline.py` derives the timeline from the commit histories of the paper repository and the software repository (Table S8; `results/planner_benchmark/BLINDING_TIMELINE.md`). A version is frozen at the earliest time its exact `planner.py` content is evidenced. A cell is *blind* when the version is frozen no later than the commit of the set's items and was derived without the set; two cells carry a qualifier (Table 1). A cell is *in-distribution* when the set, or a set whose repairs the version inherits, was used to repair it. The timeline was derived after all runs: it is a check of the record, not a pre-registration.

**SM5. Correction of the measurement environment.** Six cells of sets C to E had first been run in a container whose module registry predated the frozen commits. The correction rule was written and committed before the corrected runs (Table S33); the first files are kept under `superseded_stale_registry/`.

**SM6. Language-model planner.** `scripts/llm_planner_pack.py` writes, per set, a file with each request's identifier, language, session files, omics availability and text, and no reference; its hash is in `llm_planner/v0/INPUT_MANIFEST.json`. The planning session read that file, the one-line catalogue and the frozen prompt (`prompt_v0.md`). `scripts/llm_planner_score.py` scores the written plans with the scoring function of the benchmark runner, taken from its source text and executed unchanged. One run per set.

**SM7. Production-like configuration, simulated.** `scripts/llm_planner_production_sim.py` substitutes the recorded language-model output for the recorded rule output on exactly the requests whose flags say the rule planner returned a plain clarification (Table S12).

**SM8. Reference re-labelling.** The rule is `reference_adjudication/RULE.md`; `scripts/reference_adjudication_pack.py` writes what a labelling session may see (request, session, Methods quote; no label) and the full module specifications. Two sessions per set wrote one line per request; `scripts/reference_adjudication_score.py` forms the agreed label and the disputed set and re-scores every frozen run under both label sets (Tables S7 and S14). Set F's first labels were themselves written under this rule.

**SM9. Analysis.** Transfer matrix: each iteration against the version before it, per set, in requests gained and lost, with pools of the sets blind to both (strictly blind: without the two qualified cells). Like-for-like pools with a percentile interval from 4,000 bootstrap resamples of papers. Requests are classed as upstream when both labelling sessions placed them before an abundance table. Each pre-registered reading is applied verbatim to the cell it was written for.

**SM10. Paper-derived plans.** `scripts/paper_plan_provenance.py` replays the frozen plans through the execution endpoint of the live stack and records every event; `scripts/paper_plan_entities.py` lists every metadata entity and its tier (Table S22); `scripts/paper_plan_coverage_summary.py` summarises four isolated audits made under `COVERAGE_AUDIT_RULE.md` (Table S23); `scripts/ibd_own_data_comparison.py` and `scripts/ibd_corrected_permanova.py` give the own-data comparison (Table S24).

**SM11. Cross-study entity-resolution probes.** `scripts/entity_cross_study_probes.py` (software repository), rule fixed in `ENTITY_CROSS_STUDY_PROBES_PREREGISTRATION.md` before the run (Table S25).

**SM12. Planner–registry parity probes.** `backend/tests/fixtures/planner_parity_probes.json` (software commit 5d5039b), run by `scripts/planner_parity.py`; results `results/planner_registry_parity_{{prefix,postfix,post2,post3,post4}}.json`.

**SM13. Null-calibration simulations.** Designs and seeds in `scripts/null_calibration.py` (run inside the backend container): (A) 200 replicates of 30 features, equal prevalence across two 20-sample groups; (B) 1,000 draws of 12 significant features from 60 across six balanced classes; (C) 300 random tables with two random numeric metadata variables, 199 permutations; (D) 400 replicates each of cross-sectional (n = 120) and longitudinal-clustered (40 subjects × 3) planted-effect designs. Results in Table S26.

**SM14. Adversarial entity-resolution evaluation within a study.** `scripts/entity_resolution_eval.py`: for each collection's design column, perturbations of seven kinds are resolved in group mode; near-duplicate decoy columns are planted (Table S27).

**SM15. Runnable environment.** Service-level scripts run in the platform's backend container (Docker Compose stack, `/app`). Figure and table generators run on Python 3.14 with matplotlib against the frozen JSON files. `figures/src/make_fig1_protocol_v5.py` to `make_fig4_plans_entities_v5.py` generate the main figures; `scripts/paper_numbers.py` computes every number quoted in the text and `scripts/check_claims.py` verifies the text against it.

## Supplementary Tables

""" + "\n".join(
        f"- **Table S{n}.** {x}" for n, x in [
            (1, "The module library (66 modules): description, required inputs and implementation provenance."),
            (2, "Development benchmark: the 50 requests with reference sets and session contexts."),
            (3, "Development benchmark: per-item outcome of the planner configurations."),
            (4, "Development benchmark: aggregates of every configuration with intervals."),
            (5, "The request sets: composition."),
            (6, "Held-out comparison under the first labels: every set × planner cell with intervals, status and decomposition."),
            (7, "Every frozen run under both label sets and without the disputed requests."),
            (8, "Blinding timeline derived from the commit histories, with the check of every cell."),
            (9, "Transfer matrix under both label sets, and the four repairs together on the sets blind to every version."),
            (10, "Like-for-like pools with intervals over papers."),
            (11, "Per-paper view."),
            (12, "Production-like configuration, simulated."),
            (13, "Failure classes of the shipped planner on every set."),
            (14, "Second labelling: agreement and changes by set."),
            (15, "Held-out set A: every request with both labels and every planner's outcome."),
            (16, "Held-out set B: every request with both labels and every planner's outcome."),
            (17, "Held-out set C: every request with both labels and every planner's outcome."),
            (18, "Held-out set D: every request with both labels and every planner's outcome."),
            (19, "Held-out set E: every request with both labels and every planner's outcome."),
            (20, "Held-out set F: every request with both labels and every planner's outcome."),
            (21, "Paper plans: per-step provenance of the recorded replay."),
            (22, "Every metadata entity the paper plans name, and its tier."),
            (23, "Coverage audit: every analysis in the four Methods sections against its plan."),
            (24, "The IBD plan on its own cohort's data."),
            (25, "Cross-study entity-resolution probes: every false hit and every miss."),
            (26, "Null-calibration simulations."),
            (27, "Adversarial entity-resolution evaluation within a study."),
            (28, "Module registry by category and implementation class."),
            (29, "Measured language-model usage by scenario (platform log)."),
            (30, "Planted-chain mediation: ground truth versus recovery."),
            (31, "Four-paper and playbook outcomes."),
            (32, "Tests, sample-data acceptance and browser-level runs."),
            (33, "Correction of the measurement environment: the record as written before the corrected runs."),
            (34, "Platform comparison (architectural)."),
        ]) + """

Full tables: `results/supplementary_tables.md`.

## Supplementary Figures

**Supplementary Figure 1. Bidirectional mediation on a planted chain.** a, Recovered forward path with path coefficients and the indirect effect. b, Forest plot of screened triplets in both directions under the dual false-discovery-plus-interval criterion. Source data `results/zhang2026_mediation/`.

![Supplementary Figure 1](../figures/submission/SupplementaryFig1_mediation.png){{width=6.5in}}

**Supplementary Figure 2. Development planning benchmark.** a, Per-tier precision, recall and F1 of the planner configurations. b, Refusal correctness. c, Over-planning by the context-blind single model on one cross-omics request. d, Measured model cost of the single model (50 calls, 123,107 tokens; none for the rule planner). The benchmark is the set the rule planner was tuned on.

![Supplementary Figure 2](../figures/submission/SupplementaryFig2_development_benchmark.png){{width=6.5in}}
"""
    (ROOT / "manuscript" / "SUPPLEMENTARY_INFORMATION.md").write_text(si)
    print("wrote results/supplementary_tables.md and manuscript/SUPPLEMENTARY_INFORMATION.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
