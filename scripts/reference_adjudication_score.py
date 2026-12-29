"""Score the second labelling and re-score every frozen run under both label sets.

The first labels of the five held-out sets were written by four sessions under
rules that were made explicit only before set D. Under one written rule
(results/planner_benchmark/reference_adjudication/RULE.md, committed before the
labelling) two independent sessions labelled every item again without seeing
the first label or any planner output. This script

1. measures agreement: between the two sessions, and between each session and
   the first label (decision, and decision plus module set);
2. builds the version-2 labels: an item keeps the label both sessions agree on;
   an item on which they differ is left unresolved;
3. lists the disputed items: the two sessions differ, or the second label is
   not the first label; items a session marked debatable are counted beside them;
4. re-scores every frozen run (five rule-planner versions and the language-model
   planner) from the recorded planner output, without running any planner
   again, under four variants: the first labels; the version-2 labels; the
   first labels without the disputed items; the version-2 labels without the
   disputed items.

Usage:  python3 scripts/reference_adjudication_score.py
Writes results/planner_benchmark/reference_adjudication/summary.json,
        results/reference_adjudication_report.md and, per set,
        results/planner_benchmark/heldout_<x>_items_v2.json.
"""
from __future__ import annotations

import ast
import json
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
PB = ROOT / "results" / "planner_benchmark"
RA = PB / "reference_adjudication"
CATALOGUE = {line.split(" [", 1)[0].strip() for line in (PB / "heldout_b_module_catalogue.txt").read_text().splitlines() if line.strip()}
_IDENT = {v: v for v in ("base", "it1", "it2", "it3", "it4")}
SETS = {"A": {"base": "prefix", "it1": "postfix", "it2": "post2", "it3": "post3", "it4": "post4"},
        "B": {"base": "prefix", "it1": "postfix", "it2": "post2", "it3": "post3", "it4": "post4"},
        "C": {"base": "base", "it1": "prefix", "it2": "postfix", "it3": "post3", "it4": "post4"}}
SETS["D"] = {"base": "base", "it1": "it1", "it2": "it2", "it3": "it3", "it4": "post4"}
for _s in "EFGH":                      # sets measured after all five versions were frozen
    SETS[_s] = dict(_IDENT)
# the planner file the platform ships was run once on every set after the evaluations (heldout_ship_run.json); its flags are
# scored here under both label sets too, so that its absolute level is reported under the second labels (round-7 review, R2-M4)
for _s in SETS:
    SETS[_s]["ship"] = "ship"
VERSIONS = ["base", "it1", "it2", "it3", "it4", "llmv0", "llmv1", "ship"]
SCAFFOLD = {"data_validator", "normalization", "imputation", "report_generator"}
REASONS_UPSTREAM = {"before an abundance table"}


def load_score():
    src = (ROOT / "scripts" / "heldout_benchmark.py").read_text()
    tree = ast.parse(src)
    keep = [n for n in tree.body if (isinstance(n, ast.FunctionDef) and n.name == "_score")
            or (isinstance(n, ast.Assign) and any(getattr(t, "id", None) == "BENIGN" for t in n.targets))]
    ns = {"Dict": dict}
    exec(compile(ast.Module(body=keep, type_ignores=[]), "heldout_benchmark.py (_score)", "exec"), ns)
    return ns["_score"]


def read_labels(s: str, rnd: str) -> tuple:
    files = sorted((RA / rnd).glob(f"set_{s}*.jsonl"))
    labels, problems = {}, []
    for f in files:
        for n, line in enumerate(f.read_text().splitlines(), 1):
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError:
                problems.append(f"{f.name}:{n} not JSON")
                continue
            if obj.get("id") in labels:
                problems.append(f"{f.name}:{n} duplicate {obj.get('id')}")
            labels[obj.get("id")] = obj
            bad = [m for m in (obj.get("modules") or []) if m not in CATALOGUE]
            if bad:
                problems.append(f"{f.name}:{n} module not in catalogue {bad}")
    return labels, problems


def plan_object(s: str, v: str, item_id: str):
    """What the planner output for one item, in the form the scorer reads."""
    if v in ("llmv0", "llmv1"):
        written = PLAN_CACHE.setdefault((s, v), {})
        if not written:
            lines = []
            p1 = PB / "llm_planner" / f"v{v[-1]}" / f"set_{s}.plans.part1.jsonl"
            single = PB / "llm_planner" / f"v{v[-1]}" / f"set_{s}.plans.jsonl"
            for f in ([single] if single.exists() else [p1, PB / "llm_planner" / f"v{v[-1]}" / f"set_{s}.plans.part2.jsonl"]):
                lines += f.read_text().splitlines()
            for line in lines:
                if line.strip():
                    o = json.loads(line)
                    written[o["id"]] = o
        o = written.get(item_id)
        if o is None:
            return None
        if o.get("clarification") is True and not o.get("modules"):
            return SimpleNamespace(clarification_needed=True, unavailable_methods=[], steps=[])
        return SimpleNamespace(clarification_needed=bool(o.get("clarification")), unavailable_methods=[],
                               steps=[SimpleNamespace(module=m) for m in o["modules"]])
    flags = FLAG_CACHE.setdefault((s, v), {})
    if not flags:
        f = json.loads((PB / "flags" / f"heldout_{s}_{SETS[s][v]}_flags.json").read_text())["flags"]
        for k, val in f.items():
            flags[k] = val
    fl = flags.get(item_id)
    if fl is None:
        return None
    return SimpleNamespace(clarification_needed=bool(fl["clarification_needed"]), unavailable_methods=[],
                           steps=[SimpleNamespace(module=m) for m in fl["all_modules"]])


PLAN_CACHE: dict = {}
FLAG_CACHE: dict = {}


def kappa(a: list, b: list) -> float:
    n = len(a)
    if not n:
        return float("nan")
    po = sum(x == y for x, y in zip(a, b)) / n
    cats = set(a) | set(b)
    pe = sum((a.count(c) / n) * (b.count(c) / n) for c in cats)
    return float("nan") if pe == 1 else round((po - pe) / (1 - pe), 3)


def main() -> None:
    score = load_score()
    manifest = json.loads((RA / "INPUT_MANIFEST.json").read_text())
    summary = {"rule_sha256": manifest["rule_sha256"], "input_manifest": {k: manifest["sets"][k]["sha256"] for k in manifest["sets"]},
               "sets": {}, "runs": {}}
    md = ["# Reference answers labelled again under one written rule", "",
          "Two independent sessions per set (r1, r2), each blind to the first label and to every planner output,",
          "labelled every item under `RULE.md` (sha256 prefix `" + manifest["rule_sha256"][:8] + "`).", ""]
    for s in SETS:
        items = json.loads((PB / f"heldout_{s.lower()}_items.json").read_text())["items"]
        r1, p1 = read_labels(s, "r1")
        r2, p2 = read_labels(s, "r2")
        orig = {it["id"]: {"decision": "refusal" if it.get("expect_refusal") else "plan", "modules": sorted(it.get("ref") or [])} for it in items}
        ids = [it["id"] for it in items]
        problems = [x for x in p1 + p2] + [f"missing in r1: {i}" for i in ids if i not in r1] + [f"missing in r2: {i}" for i in ids if i not in r2]
        rows = []
        for i in ids:
            a, b = r1.get(i, {}), r2.get(i, {})
            da, db = ("refusal" if a.get("label") == "refusal" else "plan") if a else None, ("refusal" if b.get("label") == "refusal" else "plan") if b else None
            ma, mb = sorted(a.get("modules") or []), sorted(b.get("modules") or [])
            o = orig[i]
            full_ab = da == db and ma == mb
            full_a_o = da == o["decision"] and ma == o["modules"]
            full_b_o = db == o["decision"] and mb == o["modules"]
            resolved = full_ab and da is not None
            v2 = {"decision": da, "modules": ma} if resolved else None
            changed = resolved and not full_a_o
            debatable = bool(a.get("debatable")) or bool(b.get("debatable"))
            # the core of a dispute is a label the sessions cannot agree on or that differs from the
            # first label; a session's "debatable" mark is recorded beside it and not removed here
            disputed = (not resolved) or changed
            rows.append({"id": i, "paper": it_paper(items, i), "original": o, "r1": {"decision": da, "modules": ma, "reason": a.get("reason"), "debatable": bool(a.get("debatable")), "note": a.get("note")},
                         "r2": {"decision": db, "modules": mb, "reason": b.get("reason"), "debatable": bool(b.get("debatable")), "note": b.get("note")},
                         "sessions_agree": full_ab, "v2": v2, "changed_from_first": changed, "debatable": debatable, "disputed": disputed,
                         "upstream": bool(a.get("reason") in REASONS_UPSTREAM and b.get("reason") in REASONS_UPSTREAM)})
        n = len(rows)
        dec_r1 = [r["r1"]["decision"] for r in rows]; dec_r2 = [r["r2"]["decision"] for r in rows]; dec_o = [r["original"]["decision"] for r in rows]
        full_r1_r2 = sum(r["sessions_agree"] for r in rows)
        full_r1_o = sum(1 for r in rows if r["r1"]["decision"] == r["original"]["decision"] and r["r1"]["modules"] == r["original"]["modules"])
        full_r2_o = sum(1 for r in rows if r["r2"]["decision"] == r["original"]["decision"] and r["r2"]["modules"] == r["original"]["modules"])
        set_summary = {
            "n_items": n,
            "first_labels": {"plan": dec_o.count("plan"), "refusal": dec_o.count("refusal")},
            "r1_labels": {"plan": dec_r1.count("plan"), "refusal": dec_r1.count("refusal")},
            "r2_labels": {"plan": dec_r2.count("plan"), "refusal": dec_r2.count("refusal")},
            "agreement": {
                "decision_r1_r2": sum(a == b for a, b in zip(dec_r1, dec_r2)), "decision_r1_first": sum(a == b for a, b in zip(dec_r1, dec_o)),
                "decision_r2_first": sum(a == b for a, b in zip(dec_r2, dec_o)),
                "full_r1_r2": full_r1_r2, "full_r1_first": full_r1_o, "full_r2_first": full_r2_o,
                "kappa_decision_r1_r2": kappa(dec_r1, dec_r2), "kappa_decision_r1_first": kappa(dec_r1, dec_o), "kappa_decision_r2_first": kappa(dec_r2, dec_o)},
            "n_unresolved": sum(1 for r in rows if r["v2"] is None),
            "n_changed_from_first": sum(r["changed_from_first"] for r in rows),
            "n_debatable": sum(r["debatable"] for r in rows),
            "n_disputed": sum(r["disputed"] for r in rows),
            "v2_labels": {"plan": sum(1 for r in rows if r["v2"] and r["v2"]["decision"] == "plan"),
                          "refusal": sum(1 for r in rows if r["v2"] and r["v2"]["decision"] == "refusal")},
            "upstream_by_both_sessions": sum(r["upstream"] for r in rows),
            "problems": problems,
            "items": rows,
        }
        summary["sets"][s] = set_summary
        # version-2 item file (resolved items keep the original fields with the agreed label)
        v2_items = []
        for it, r in zip(items, rows):
            if r["v2"] is None:
                continue
            new = dict(it)
            new.pop("ref", None); new.pop("expect_refusal", None); new.pop("refusal_reason", None)
            if r["v2"]["decision"] == "refusal":
                new["expect_refusal"] = True
                new["refusal_reason"] = "; ".join(x for x in (r["r1"]["reason"], r["r2"]["reason"]) if x) or "refusal under RULE.md"
            else:
                new["ref"] = r["v2"]["modules"]
            new["v2"] = {"changed_from_first": r["changed_from_first"], "debatable": r["debatable"], "r1_note": r["r1"]["note"], "r2_note": r["r2"]["note"]}
            v2_items.append(new)
        (PB / f"heldout_{s.lower()}_items_v2.json").write_text(json.dumps(
            {"_meta": f"Set {s}: items whose label two independent sessions agreed on under RULE.md (unresolved items removed); fields as in the first item file",
             "n_items": len(v2_items), "items": v2_items}, ensure_ascii=False, indent=1))
        # re-score
        subsets = {
            "first": ids,
            "v2": [r["id"] for r in rows if r["v2"]],
            "first_minus_disputed": [r["id"] for r in rows if not r["disputed"]],
            "v2_minus_disputed": [r["id"] for r in rows if r["v2"] and not r["disputed"]],
        }
        label_sets = {
            "first": {i: orig[i] for i in ids},
            "v2": {r["id"]: r["v2"] for r in rows if r["v2"]},
        }
        (RA / "rows_v2").mkdir(exist_ok=True)
        for v in VERSIONS:
            for variant, sub in subsets.items():
                lab = "v2" if variant.startswith("v2") else "first"
                ex = re = 0; ne = nr = 0; ref_hit = plan_n = 0
                v2_rows = []
                for i in sub:
                    obj = plan_object(s, v, i)
                    if obj is None:
                        continue
                    L = label_sets[lab][i]
                    item = {"expect_refusal": L["decision"] == "refusal"} if L["decision"] == "refusal" else {"ref": L["modules"]}
                    res = score(obj, item)
                    if variant == "v2":   # per-item rows under the version-2 labels, for the transfer analysis
                        v2_rows.append(dict(item_id=i, tier=next(it.get("tier") for it in items if it["id"] == i), **res))
                    if res["kind"] == "refusal":
                        nr += 1; re += res["ok"]
                    else:
                        ne += 1; ex += res["ok"]
                        plan_n += 1
                        ref_hit += bool(res["planned"]) and set(L["modules"]) <= set(res["planned"])
                summary["runs"][f"{s}_{v}|{variant}"] = {"exact": ex, "n_exact": ne, "refusals": re, "n_refusals": nr, "reference_inside_plan": ref_hit}
                if variant == "v2":
                    (RA / "rows_v2" / f"{s}_{v}.json").write_text(json.dumps(v2_rows, ensure_ascii=False, indent=1))
        a = set_summary["agreement"]
        md += [f"## Set {s}", "",
               f"- items: {n}; first labels: {set_summary['first_labels']['plan']} to plan, {set_summary['first_labels']['refusal']} to refuse",
               f"- the two sessions agree on the decision for {a['decision_r1_r2']} of {n} (kappa {a['kappa_decision_r1_r2']}) and on decision and module set for {a['full_r1_r2']}",
               f"- each session against the first label, decision and module set: r1 {a['full_r1_first']}, r2 {a['full_r2_first']} of {n}",
               f"- changed from the first label (both sessions agree on a different answer): {set_summary['n_changed_from_first']}; unresolved: {set_summary['n_unresolved']}; marked debatable by at least one session: {set_summary['n_debatable']}; of which also disputed: {sum(1 for r in set_summary['items'] if r['debatable'] and r['disputed'])}; disputed (removed in the last two variants): {set_summary['n_disputed']}",
               f"- version-2 labels: {set_summary['v2_labels']['plan']} to plan, {set_summary['v2_labels']['refusal']} to refuse; upstream of an abundance table by both sessions: {set_summary['upstream_by_both_sessions']}", ""]
    # item attributes that do not depend on any planner: the paper, whether both labelling
    # sessions place the request before an abundance table, and the label history
    (RA / "item_attributes.json").write_text(json.dumps({s: {r["id"]: {"paper": r["paper"], "upstream": r["upstream"], "first": r["original"], "v2": r["v2"],
                                                             "disputed": r["disputed"], "debatable": r["debatable"],
                                                             "r1_reason": r["r1"]["reason"], "r2_reason": r["r2"]["reason"]}
                                                        for r in summary["sets"][s]["items"]} for s in SETS}, ensure_ascii=False, indent=1))
    (RA / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1))
    tot = {k: sum(summary["sets"][s]["agreement"][k] for s in SETS) for k in ("decision_r1_r2", "full_r1_r2", "full_r1_first", "full_r2_first")}
    N = sum(summary["sets"][s]["n_items"] for s in SETS)
    md += ["## All sets", "", f"- {N} items; the two sessions agree on the decision for {tot['decision_r1_r2']} and on decision and module set for {tot['full_r1_r2']}; against the first label, r1 {tot['full_r1_first']}, r2 {tot['full_r2_first']}",
           f"- changed from the first label: {sum(summary['sets'][s]['n_changed_from_first'] for s in SETS)}; unresolved: {sum(summary['sets'][s]['n_unresolved'] for s in SETS)}; disputed: {sum(summary['sets'][s]['n_disputed'] for s in SETS)}", "",
           "## Every frozen run under the four variants (exact / refusal items correct)", "",
           "| set | planner | first labels | version-2 labels | first, without disputed | version-2, without disputed |", "|---|---|---|---|---|---|"]
    for s in SETS:
        for v in VERSIONS:
            cells = []
            for variant in ("first", "v2", "first_minus_disputed", "v2_minus_disputed"):
                r = summary["runs"][f"{s}_{v}|{variant}"]
                cells.append(f"{r['exact']}/{r['n_exact']}; {r['refusals']}/{r['n_refusals']}")
            md.append(f"| {s} | {v} | " + " | ".join(cells) + " |")
    (ROOT / "results" / "reference_adjudication_report.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))


def it_paper(items: list, item_id: str) -> str:
    for it in items:
        if it["id"] == item_id:
            return it.get("paper") or (it.get("provenance") or {}).get("source") or ""
    return ""


if __name__ == "__main__":
    main()
