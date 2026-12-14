"""Build the planner comparison table from frozen aggregates.

Nothing is typed by hand: every cell is read from an aggregate written by
scripts/planner_aggregate.py (or the frozen development aggregate).

Rows are benchmark sets; columns are frozen planner versions. A cell is marked
BLIND when that planner version had not seen the set (the set had not been used
to repair the planner when the version was frozen) and IN-DISTRIBUTION when the
set was the repair source of that version or of an earlier one.

Outputs
  results/planner_benchmark/heldout_comparison.json    machine-readable
  results/heldout_comparison_table.md                  wide table for the manuscript
  results/heldout_items_supplementary.md               per-item listing with provenance

Usage:
  python3 scripts/heldout_report.py
A cell is left empty when its run has not been measured.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PB = ROOT / "results" / "planner_benchmark"
RES = ROOT / "results"

#: planner versions in order: key, label, sha256 prefix
VERSIONS = [
    ("base", "Baseline", "30454f79"),
    ("it1", "Iteration 1", "dabd9295"),
    ("it2", "Iteration 2", "879badb7"),
    ("it3", "Iteration 3", "dc776d57"),
    ("it4", "Iteration 4", "60646d33"),
]
#: set -> (items file, role, {version key: (run tag, blind?)})
SETS = {
    # A is in-distribution for every version after iteration 1 as well: each
    # later version is built on the previous one and inherits the set-A repairs
    "A": ("heldout_a_items.json",
          "repair source of iteration 1 (inherited by every later version)",
          {"base": ("prefix", True), "it1": ("postfix", False), "it2": ("post2", False),
           "it3": ("post3", False), "it4": ("post4", False)}),
    "B": ("heldout_b_items.json",
          "authored blind to set A; repair source of iteration 2",
          {"base": ("prefix", True), "it1": ("postfix", True), "it2": ("post2", False),
           "it3": ("post3", False), "it4": ("post4", False)}),
    "C": ("heldout_c_items.json",
          "authored blind to sets A and B; repair source of iteration 3",
          {"base": ("base", True), "it1": ("prefix", True), "it2": ("postfix", True),
           "it3": ("post3", False), "it4": ("post4", False)}),
    "D": ("heldout_d_items.json",
          "authored blind to sets A, B and C; repair source of iteration 4",
          {"base": ("base", True), "it1": ("it1", True), "it2": ("it2", True),
           "it3": ("it3", True), "it4": ("post4", False)}),
    "E": ("heldout_e_items.json",
          "authored blind to sets A, B, C and D",
          {"base": ("base", True), "it1": ("it1", True), "it2": ("it2", True),
           "it3": ("it3", True), "it4": ("it4", True)}),
}


def load(p: Path):
    return json.loads(p.read_text()) if p.exists() else None


def _widths(headers, rows, lo=3, hi=48):
    """Relative column widths for a pandoc pipe table, from typical cell length."""
    out = []
    for j in range(len(headers)):
        lens = sorted(len(str(r[j])) for r in rows) or [0]
        out.append(max(lo, min(hi, max(6, lens[int(0.8 * (len(lens) - 1))] // 3))))
    return out


def cell(a: dict, blind: bool) -> dict:
    return {
        "exact": f"{a['exact_items']}/{a['n_module_items']}",
        "exact_wilson95": "–".join(str(v) for v in a["exact_rate_wilson95"]),
        "macro_f1": f"{a['macro']['f1']:.3f}",
        "micro_f1": f"{a['micro']['f1']:.3f}",
        "refusals": f"{a['refusals_correct']}/{a['refusals_total']}",
        "relation": "blind" if blind else "in-distribution",
    }


def routed_breakdown(rows: list) -> dict:
    """How the requests to plan were answered, beyond exact or not: the
    reference module planned together with others, part of a multi-module
    reference planned, refused, or planned without the reference."""
    mod = [r for r in rows if r.get("kind") == "modules"]
    bad = [r for r in mod if not r.get("ok")]
    return {
        "n": len(mod),
        "exact": len(mod) - len(bad),
        "reference_planned_with_extra_modules": sum(1 for r in bad if r.get("recall") == 1.0),
        "part_of_reference_planned": sum(1 for r in bad if 0 < r.get("recall", 0) < 1),
        "refused": sum(1 for r in bad if r.get("got_refusal")),
        "planned_without_reference": sum(1 for r in bad if not r.get("got_refusal") and r.get("recall", 0) < 1),
    }


def main() -> None:
    dev = load(PB / "aggregate.json")
    rows = [{
        "set": "Development benchmark",
        "role": "the set the planner was tuned on",
        "items": "46 module / 4 refusal",
        "cells": {"development": cell(dev["rule_final"], False)},
        "single_model": cell(dev["llm_only_glm47"], False),
    }]
    for name, (items_file, role, runs) in SETS.items():
        items = load(PB / items_file)
        if not items:
            continue
        n_mod = sum(1 for i in items["items"] if not i.get("expect_refusal"))
        n_ref = sum(1 for i in items["items"] if i.get("expect_refusal"))
        langs: dict = {}
        for i in items["items"]:
            langs[i.get("lang", i.get("language", "?"))] = langs.get(i.get("lang"), 0) + 1
        cells = {}
        for key, label, sha in VERSIONS:
            if key not in runs:
                continue
            tag, blind = runs[key]
            agg = load(PB / f"heldout_{name}_{tag}_aggregate.json")
            if agg:
                cells[key] = {**cell(agg, blind), "planner_sha256_prefix": sha, "run": tag,
                              "routed_breakdown": routed_breakdown(load(PB / f"heldout_{name}_{tag}_rule.json"))}
        rows.append({
            "set": f"Held-out set {name}", "role": role,
            "items": f"{n_mod} module / {n_ref} refusal", "languages": langs,
            "sources": len(items.get("papers", [])) if isinstance(items.get("papers"), list) else None,
            "cells": cells,
            "single_model": "not run (provider balance exhausted)",
        })

    parity = {}
    for key, tag in (("base", "prefix"), ("it1", "postfix"), ("it2", "post2"), ("it3", "post3"),
                     ("it4", "post4")):
        a = load(RES / f"planner_registry_parity_{tag}.json")
        if not a:
            continue
        f = a["by_family"]
        en = [r for r in a["rows"] if r["family"] == "canonical" and r["lang"] == "en"]
        zh = [r for r in a["rows"] if r["family"] == "canonical" and r["lang"] == "zh"]
        fails = [r for r in a["rows"] if not r["pass"]]
        parity[key] = {"all": f"{a['n_pass']}/{a['n_probes']}",
                       "canonical_en": f"{sum(1 for r in en if r['pass'])}/{len(en)}",
                       "canonical_zh": f"{sum(1 for r in zh if r['pass'])}/{len(zh)}",
                       "description": f"{f['description']['pass']}/{f['description']['n']}",
                       "unrequested_plans_among_failed": f"{sum(1 for r in fails if r['planned'])}/{len(fails)}"}

    # ── pooled over the cells that are blind / in-distribution for a version ─
    pooled: dict = {}
    for key, label, _ in VERSIONS:
        for rel in ("blind", "in-distribution"):
            e = n = r = m = 0
            sets_ = []
            for name, (_, _, runs) in SETS.items():
                if key in runs and runs[key][1] == (rel == "blind"):
                    agg = load(PB / f"heldout_{name}_{runs[key][0]}_aggregate.json")
                    if agg:
                        e += agg["exact_items"]; n += agg["n_module_items"]
                        r += agg["refusals_correct"]; m += agg["refusals_total"]
                        sets_.append(name)
            if n:
                pooled.setdefault(key, {})[rel] = {
                    "sets": "".join(sets_), "exact": f"{e}/{n}", "exact_pct": round(100 * e / n, 1),
                    "refusals": f"{r}/{m}", "refusals_pct": round(100 * r / m, 1)}

    # ── rule mode against production mode on every measured item ──────────
    agree = total = 0
    for name, (_, _, runs) in SETS.items():
        for key, (tag, _) in runs.items():
            rule, prod = load(PB / f"heldout_{name}_{tag}_rule.json"), load(PB / f"heldout_{name}_{tag}_production.json")
            if not rule or not prod:
                continue
            by_id = {x["item_id"]: x for x in prod}
            for x in rule:
                total += 1
                y = by_id.get(x["item_id"])
                agree += bool(y) and (x.get("planned"), x.get("got_refusal"), x.get("ok")) == (
                    y.get("planned"), y.get("got_refusal"), y.get("ok"))

    # ── what each set contains, and the gain each iteration made ─────────
    sets_out = {}
    referenced = set()
    for name, (items_file, role, runs) in SETS.items():
        items = load(PB / items_file)
        if not items:
            continue
        langs, sess, tiers = {}, {}, {}
        for i in items["items"]:
            langs[i.get("lang")] = langs.get(i.get("lang"), 0) + 1
            tiers[i.get("tier")] = tiers.get(i.get("tier"), 0) + 1
            referenced |= set(i.get("ref") or [])
            files = i["ctx"]["files"]
            key = ("none" if not files else i["ctx"].get("available_data")
                   or ("two-omics" if len(files) >= 3 else "one-omics"))
            sess[key] = sess.get(key, 0) + 1
        sets_out[name] = {
            "items": len(items["items"]),
            "to_plan": sum(1 for i in items["items"] if i.get("ref")),
            "to_refuse": sum(1 for i in items["items"] if i.get("expect_refusal")),
            "languages": langs, "sessions": sess, "tiers": tiers,
            "papers": [{"first_author": p["citation"].split(",")[0], "year": p.get("year"), "url": p.get("url")}
                       for p in (items.get("papers") or [])],
            "preregistration_document": (PB / f"heldout_{name.lower()}_preregistration.md").name
            if (PB / f"heldout_{name.lower()}_preregistration.md").exists() else None,
        }
    gains = {}
    source = {"it1": "A", "it2": "B", "it3": "C", "it4": "D"}
    next_blind = {"it1": "B", "it2": "C", "it3": "D", "it4": "E"}
    keys_ = [k for k, _, _ in VERSIONS]
    for k in keys_[1:]:
        prev = keys_[keys_.index(k) - 1]
        def get(s, v):
            return load(PB / f"heldout_{s}_{SETS[s][2][v][0]}_aggregate.json")
        a0, a1 = get(source[k], prev), get(source[k], k)
        entry = {"repair_source": source[k],
                 "on_repair_source": {"before": f"{a0['refusals_correct']}/{a0['refusals_total']}",
                                      "after": f"{a1['refusals_correct']}/{a1['refusals_total']}",
                                      "gain_points": round(100 * (a1["refusals_correct"] - a0["refusals_correct"]) / a1["refusals_total"], 1)}}
        b0, b1 = get(next_blind[k], prev), get(next_blind[k], k)
        if b0 and b1:
            entry["next_blind_set"] = next_blind[k]
            entry["on_next_blind_set"] = {"before": f"{b0['refusals_correct']}/{b0['refusals_total']}",
                                          "after": f"{b1['refusals_correct']}/{b1['refusals_total']}",
                                          "gain_points": round(100 * (b1["refusals_correct"] - b0["refusals_correct"]) / b1["refusals_total"], 1)}
        gains[k] = entry

    (PB / "heldout_comparison.json").write_text(
        json.dumps({"rows": rows, "pooled": pooled, "sets": sets_out,
                    "modules_referenced_by_held_out_references": len(referenced),
                    "gains": gains,
                    "rule_production_agreement": {"agree": agree, "total": total},
                    "planner_registry_parity": parity}, ensure_ascii=False, indent=1))

    # ── wide table ──────────────────────────────────────────────────────
    head = ["| Set | Items | Language | Sources |"]
    for key, label, _ in VERSIONS:
        head.append(f" {label}: exact (95% CI) | macro-F1 | refusals |")
    md = ["".join(head), "|" + "---|" * (4 + 3 * len(VERSIONS))]
    for r in rows:
        line = [f"| {r['set']} | {r['items']} | "
                + (", ".join(f"{k} {v}" for k, v in sorted(r["languages"].items())) if r.get("languages") else "–")
                + f" | {r.get('sources') or '–'} |"]
        for key, label, _ in VERSIONS:
            c = r["cells"].get(key)
            if c:
                mark = "" if c["relation"] == "blind" else "†"
                line.append(f" {c['exact']} ({c['exact_wilson95']}){mark} | {c['macro_f1']} | {c['refusals']} |")
            else:
                line.append(" – | – | – |")
        md.append("".join(line))
    md += ["", "† in-distribution: the set had been used to repair the planner before this version "
           "was frozen. Unmarked cells are blind: the version was frozen before the set's first run. "
           "The development benchmark has no pre-fix column: it is the set the planner was tuned on."]
    if pooled:
        md += ["", "| Planner version | Blind sets | Blind: exact | Blind: refusals | In-distribution sets | "
               "In-distribution: exact | In-distribution: refusals |", "|---|---|---|---|---|---|---|"]
        for key, label, _ in VERSIONS:
            b, i = pooled.get(key, {}).get("blind"), pooled.get(key, {}).get("in-distribution")
            md.append(f"| {label} | {b['sets'] if b else '–'} | {b['exact'] if b else '–'} | "
                      f"{b['refusals'] if b else '–'} | {i['sets'] if i else '–'} | {i['exact'] if i else '–'} | "
                      f"{i['refusals'] if i else '–'} |")
        md += ["", f"Rule mode and production mode (LLM endpoint disabled) agree on {agree} of {total} "
               "set × version × item results."]
    if parity:
        md += ["", "| Planner–registry parity probes | All probes | Module names, English | "
               "Module names, Chinese | Registry-description terms | Unrequested plans among failed probes |",
               "|---|---|---|---|---|---|"]
        for key, label, _ in VERSIONS:
            c = parity.get(key)
            if c:
                md.append(f"| {label} | {c['all']} | {c['canonical_en']} | {c['canonical_zh']} | "
                          f"{c['description']} | {c['unrequested_plans_among_failed']} |")
    (RES / "heldout_comparison_table.md").write_text("\n".join(md) + "\n")

    # ── Supplementary: per-item listing with provenance ─────────────────
    sup = ["# Held-out items with provenance", ""]
    for name, (items_file, role, runs) in SETS.items():
        items = load(PB / items_file)
        if not items:
            continue
        sup += [f"## Held-out set {name}", "", items.get("_meta", ""), ""]
        papers = items.get("papers")
        if isinstance(papers, list):
            sup += ["| Source | Design |", "|---|---|"]
            sup += [f"| {p.get('citation', '')} ({p.get('url', '')}) | {p.get('design', '')} |"
                    for p in papers]
            sup.append("")
        present = [(label, runs[key][0]) for key, label, _ in VERSIONS if key in runs]
        table_rows = {label: {r["item_id"]: r for r in (load(PB / f"heldout_{name}_{tag}_rule.json") or [])}
                      for label, tag in present}

        def outcome(r):
            if not r:
                return "–"
            if r.get("kind") == "refusal":
                return "refused" if r.get("got_refusal") else "planned " + ", ".join(r.get("planned") or [])
            if r.get("ok"):
                return "exact"
            return ("asked for clarification" if r.get("got_refusal")
                    else "planned " + ", ".join(r.get("planned") or ["nothing"]))

        head = ["ID", "Tier", "Lang.", "Session", "Request", "Reference"] + [label for label, _ in present] + ["Source sentence"]
        body = [[it["id"], it.get("tier", ""), it.get("lang", it.get("language", "")),
                 ", ".join(Path(f).name for f in it["ctx"]["files"]) or "no data",
                 it["query"], ", ".join(it["ref"]) if it.get("ref") else "must be refused"]
                + [outcome(table_rows[label].get(it["id"])) for label, _ in present]
                + [(it.get("provenance") or {}).get("quote", "")] for it in items["items"]]
        sup.append("| " + " | ".join(head) + " |")
        sup.append("|" + "|".join("-" * n for n in _widths(head, body)) + "|")
        for row in body:
            sup.append("| " + " | ".join(str(x).replace("|", "/") for x in row) + " |")
        sup.append("")
    (RES / "heldout_items_supplementary.md").write_text("\n".join(sup) + "\n")
    print("wrote heldout_comparison.json, heldout_comparison_table.md, heldout_items_supplementary.md")
    for r in rows[1:]:
        print(" ", r["set"], {k: f"{c['exact']} / {c['refusals']} ({c['relation']})" for k, c in r["cells"].items()})


if __name__ == "__main__":
    main()
