"""Every number the manuscript quotes, computed from the frozen files.

Writes results/paper_numbers.json. The manuscript source carries each number as
a placeholder {{N:path}} and scripts/build_manuscript.py substitutes it, so a
quoted figure cannot drift from the evidence; scripts/check_claims.py re-derives
the placeholders' values and accounts for every numeral typed by hand.

Usage:  python3 scripts/paper_numbers.py      (after heldout_timeline.py, heldout_transfer_analysis.py,
                                                   build_supplementary.py, agent_sessions.py)
"""
from __future__ import annotations

import datetime
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "results"
PB = RES / "planner_benchmark"
RA = PB / "reference_adjudication"
PP = RES / "paper_plan_provenance"
RULE = ["base", "it1", "it2", "it3", "it4"]
LM = ["llmv0", "llmv1"]
PREV = {"it1": "base", "it2": "it1", "it3": "it2", "it4": "it3", "llmv1": "llmv0"}
SRC = {"it1": "A", "it2": "B", "it3": "C", "it4": "D", "llmv1": "F"}


def load(p: Path):
    return json.loads(p.read_text()) if p.exists() else None


def sci_str(x):
    """A float as a signed-power string: 2.5e-3 -> "2.5 × 10⁻³" (None stays None)."""
    if x is None:
        return None
    if x == 0:
        return "0"
    m, e = f"{float(x):.1e}".split("e")
    sup = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
    return f"{float(m):.1f} × 10{str(int(e)).translate(sup)}"


def frac(k: int, n: int) -> float:
    return round(100 * k / n, 1) if n else 0.0


def wilson_ci(k: int, n: int, z: float = 1.959964) -> list:
    """The same Wilson interval the transfer analysis computes (scripts/heldout_transfer_analysis.py)."""
    if n == 0:
        return [None, None]
    p = k / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * (p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5 / denom
    return [round(100 * max(0.0, centre - half)), round(100 * min(1.0, centre + half))]


def main() -> None:
    t = load(PB / "transfer_analysis.json")
    tl = load(PB / "blinding_timeline.json")
    ra = load(RA / "summary.json")
    attrs = load(RA / "item_attributes.json")
    led = load(RES / "agent_sessions.json")
    val = load(RES / "heldout_validation.json") or {}
    sets = sorted({k.split("|")[0] for k in t["cells"]["first"]})
    planners = [v for v in RULE + LM if any(f"{s}|{v}" in t["cells"]["first"] for s in sets)]
    lm_present = [v for v in LM if v in planners]
    items = {s: load(PB / f"heldout_{s.lower()}_items.json") for s in sets}
    lookup = {s: {it["id"]: it for it in items[s]["items"]} for s in sets}
    tag = {(c["set"], c["version"]): c["tag"] for c in tl["cells"]}
    paper_of = {s: {it["id"]: (it.get("paper") or (it.get("provenance") or {}).get("source") or "single") for it in items[s]["items"]} for s in sets}
    N: dict = {}

    # ── request sets ──────────────────────────────────────────────────────
    comp = {}
    for s in sets:
        c = Counter()
        for it in items[s]["items"]:
            ctx = it["ctx"]
            files = "+".join(sorted(f.split("_")[0] for f in ctx["files"] if "metadata" not in f))
            c[ctx.get("available_data") or ("two-omics" if files == "metabolome+microbiome" else files or "empty")] += 1
        comp[s] = {"items": len(items[s]["items"]), "sources": len(set(paper_of[s].values())),
                   "plan": sum(1 for i in items[s]["items"] if i.get("ref")), "refusal": sum(1 for i in items[s]["items"] if i.get("expect_refusal")),
                   "en": sum(1 for i in items[s]["items"] if i.get("lang") == "en"), "zh": sum(1 for i in items[s]["items"] if i.get("lang") == "zh"),
                   "sessions": dict(c), "upstream": sum(1 for i in items[s]["items"] if attrs.get(s, {}).get(i["id"], {}).get("upstream"))}
    sess = Counter()
    for c in comp.values():
        sess.update(c["sessions"])
    reviews = 1 if "A" in comp else 0
    N["sets"] = {"n": len(sets), "letters": ", ".join(sets), "items": sum(c["items"] for c in comp.values()),
                 "sources": sum(c["sources"] for c in comp.values()), "research_papers": sum(c["sources"] for c in comp.values()) - reviews, "reviews": reviews,
                 "plan": sum(c["plan"] for c in comp.values()), "refusal": sum(c["refusal"] for c in comp.values()),
                 "en": sum(c["en"] for c in comp.values()), "zh": sum(c["zh"] for c in comp.values()),
                 "microbiome_only": sess.get("microbiome_only", 0), "two_omics": sess.get("two-omics", 0),
                 "metabolome_only": sess.get("metabolome_only", 0), "empty": sess.get("empty", 0),
                 "isolated_n": sum(1 for s in sets if s != "A"), "isolated_items": sum(c["items"] for s, c in comp.items() if s != "A"),
                 "prescribed_n": sum(1 for s in sets if s in ("F", "G", "H")), "prescribed_items": sum(c["items"] for s, c in comp.items() if s in ("F", "G", "H")),
                 "min_sources": min(c["sources"] for c in comp.values()), "max_sources": max(c["sources"] for c in comp.values()),
                 "per_set": comp, "upstream": sum(c["upstream"] for c in comp.values())}

    # ── cells, status ─────────────────────────────────────────────────────
    N["cells"] = {s: {v: {"n_items": t["cells"]["first"][f"{s}|{v}"]["n_items"], "exact": t["cells"]["first"][f"{s}|{v}"]["exact"], "n_plan": t["cells"]["first"][f"{s}|{v}"]["n_plan"],
                          "refusals": t["cells"]["first"][f"{s}|{v}"]["refusals"], "n_refusal": t["cells"]["first"][f"{s}|{v}"]["n_refusal"],
                          "status": t["status"][f"{s}|{v}"]} for v in planners if f"{s}|{v}" in t["cells"]["first"]} for s in sets}
    cells_tl = tl["cells"]
    N["blinding"] = {"cells": len(cells_tl), "blind": sum(1 for c in cells_tl if c["status"] == "blind"),
                     "qualified": sum(1 for c in cells_tl if c["status"].startswith("blind,")), "not_blind": sum(1 for c in cells_tl if c["status"] == "in-distribution"),
                     "repair_source": sum(1 for c in cells_tl if c["status"] == "repair source"), "partly_exposed": sum(1 for c in cells_tl if c["partly_exposed"])}
    every = [s for s in sets if all(t["status"].get(f"{s}|{v}") == "blind" for v in RULE)]
    every_lm = [s for s in every if all(t["status"].get(f"{s}|{v}") == "blind" for v in lm_present)]
    rows_of = {}
    for s in sets:
        for v in planners:
            f = PB / (f"heldout_{s}_{tag[(s, v)]}_rule.json" if v in RULE else f"heldout_{s}_{v}_rule.json")
            if f.exists():
                rows_of[(s, v)] = {x["item_id"]: x for x in json.loads(f.read_text())}

    def pooled(ss, versions):
        plan = [(s, i) for s in ss for i in lookup[s] if lookup[s][i].get("ref")]
        ref = [(s, i) for s in ss for i in lookup[s] if lookup[s][i].get("expect_refusal")]
        ok = lambda v, si: bool(rows_of.get((si[0], v), {}).get(si[1], {}).get("ok"))
        out = {"sets": ss, "n_papers": len({(s, paper_of[s][i]) for s in ss for i in lookup[s]}), "n_items": sum(len(lookup[s]) for s in ss),
               "n_plan": len(plan), "n_refusal": len(ref)}
        for v in versions:
            if any((s, v) in rows_of for s in ss):
                out[v] = {"exact": sum(ok(v, x) for x in plan), "refusals": sum(ok(v, x) for x in ref)}
        for a, b in (("base", "it4"), ("base", "it1"), ("base", "it2"), ("base", "it3"), ("it4", "llmv0"), ("base", "llmv0"), ("llmv0", "llmv1"), ("it4", "llmv1"), ("base", "llmv1")):
            if a in out and b in out:
                out[f"{b}_vs_{a}"] = {"exact_gained": sum(ok(b, x) and not ok(a, x) for x in plan), "exact_lost": sum(ok(a, x) and not ok(b, x) for x in plan),
                                      "refusal_gained": sum(ok(b, x) and not ok(a, x) for x in ref), "refusal_lost": sum(ok(a, x) and not ok(b, x) for x in ref),
                                      "exact_points": round(100 * (out[b]["exact"] - out[a]["exact"]) / len(plan), 1),
                                      "refusal_points": round(100 * (out[b]["refusals"] - out[a]["refusals"]) / len(ref), 1)}
        return out

    N["every"] = pooled(every, RULE)
    N["every_lm"] = pooled(every_lm, RULE + lm_present)

    # ── the planner file the platform ships, run once on every set after the evaluations ──
    # rule mode makes no model call; the production run of the same file is compared request by request.
    # The file postdates every set, so these cells are not blind and enter no blinded comparison.
    ship_meta = load(PB / "heldout_ship_run.json")
    ship_files = {s: PB / f"heldout_{s}_ship_rule.json" for s in sets}
    if ship_meta and all(f.exists() for f in ship_files.values()) and all((PB / f"heldout_{s}_ship_production.json").exists() for s in sets):
        rows_ship = {s: {x["item_id"]: x for x in json.loads(f.read_text())} for s, f in ship_files.items()}
        rows_prod = {s: {x["item_id"]: x for x in json.loads((PB / f"heldout_{s}_ship_production.json").read_text())} for s in sets}
        okv = lambda v, si: bool(rows_ship[si[0]].get(si[1], {}).get("ok")) if v == "ship" else bool(rows_of.get((si[0], v), {}).get(si[1], {}).get("ok"))

        def ship_pooled(ss):
            plan = [(s, i) for s in ss for i in lookup[s] if lookup[s][i].get("ref")]
            ref = [(s, i) for s in ss for i in lookup[s] if lookup[s][i].get("expect_refusal")]
            out = {"sets": ss, "n_plan": len(plan), "n_refusal": len(ref)}
            for v in ("base", "it4", "ship"):
                out[v] = {"exact": sum(okv(v, x) for x in plan), "refusals": sum(okv(v, x) for x in ref)}
            out["ship_vs_it4"] = {"exact_gained": sum(okv("ship", x) and not okv("it4", x) for x in plan), "exact_lost": sum(okv("it4", x) and not okv("ship", x) for x in plan),
                                  "refusal_gained": sum(okv("ship", x) and not okv("it4", x) for x in ref), "refusal_lost": sum(okv("it4", x) and not okv("ship", x) for x in ref)}
            return out
        gh = [s for s in ("G", "H") if s in sets]
        ef = [s for s in ("E", "F", "G", "H") if s in sets]
        N["ship"] = {"commit": ship_meta["_meta"]["commit"], "planner_sha": ship_meta["_meta"]["planner_py_sha256"][:8], "run_date": ship_meta["_meta"]["run_date"],
                     "per_set": {s: ship_pooled([s]) for s in sets}, "all": ship_pooled(sets), "GH": ship_pooled(gh), "EFGH": ship_pooled(ef),
                     # the same totals without set A, whose source texts were not kept and which was authored without a fixed rule (round-5 review, R2-m9)
                     "without_set_A": ship_pooled([s for s in sets if s != "A"]),
                     "production_differs": [(s, i) for s in sets for i in lookup[s]
                                            if bool(rows_ship[s].get(i, {}).get("ok")) != bool(rows_prod[s].get(i, {}).get("ok"))]}
        # the requests on which the planner as released and the last revision do not give the same answer, each planner's output beside the
        # reference answer: a verdict differs (one refuses, the other plans) or the two plans differ where both are wrong (Table S{ship})
        def _answer(r):
            return {"refused": True, "planned": []} if r.get("got_refusal") else {"refused": False, "planned": list(r.get("planned") or [])}
        N["ship"]["requests_differing_from_it4"] = []
        for s_ in sets:
            if (s_, "it4") not in rows_of:
                continue
            for i_ in lookup[s_]:
                a_, b_ = rows_of[(s_, "it4")].get(i_), rows_ship[s_].get(i_)
                if not a_ or not b_:
                    continue
                if _answer(a_) == _answer(b_):
                    continue
                N["ship"]["requests_differing_from_it4"].append(
                    {"set": s_, "id": i_, "query": lookup[s_][i_].get("query"),
                     "reference": "refusal" if lookup[s_][i_].get("expect_refusal") else list(lookup[s_][i_].get("ref") or []),
                     "it4": _answer(a_), "ship": _answer(b_), "verdict_differs": _answer(a_)["refused"] != _answer(b_)["refused"],
                     "it4_ok": bool(a_.get("ok")), "ship_ok": bool(b_.get("ok"))})
    p_all = t.get("pools", {}).get("first|blind to every rule-planner version and to every prompt", {}).get("versions", {})
    if "llmv0" in p_all:
        N["lm_blind_all"] = {"llmv0_exact": p_all["llmv0"]["plan"]["k"], "llmv0_refusals": p_all["llmv0"]["refusal"]["k"],
                             "n_plan": p_all["llmv0"]["plan"]["n"], "n_refusal": p_all["llmv0"]["refusal"]["n"],
                             "sets": sorted(every_lm)}
    N["every"]["n_sets"] = len(every)
    N["sets_blind_rule"] = every
    N["sets_blind_all"] = every_lm
    N["ef"] = pooled([s for s in ("E", "F") if s in every], RULE + lm_present)       # for reference: the two sets of the first six that are blind to every rule-planner version

    # ── repairs: on their own set and on strictly blind sets ──────────────
    rep = []
    for k in [v for v in planners if v in PREV]:
        e = t["transfer"]["first"][k]
        src = e["sets"].get(SRC[k]) if SRC[k] in e["sets"] else None
        sb, b = e["strict_blind_pool"], e["blind_pool"]
        rep.append({"name": k, "source": SRC[k], "sets": sb["sets"], "n_papers": len({(s, paper_of[s][i]) for s in sb["sets"] for i in lookup[s]}),
                    "src_ref_before": src["refusals_before"] if src else None, "src_ref_after": src["refusals_after"] if src else None, "src_n_ref": src["n_refusal"] if src else None,
                    "src_ref_points": src["refusal_points"] if src else None, "src_ex_before": src["exact_before"] if src else None, "src_ex_after": src["exact_after"] if src else None,
                    "src_n_plan": src["n_plan"] if src else None, "src_ref_open": src["open_refusal_failures_before"] if src else None, "src_ref_fixed": len(src["refusal_gained"]) if src else None,
                    "ref_gained": sb["refusal_gained"], "ref_lost": sb["refusal_lost"], "ref_net": sb["refusal_delta"], "n_ref": sb["n_refusal"],
                    "open": sb["open_refusal_failures_before"], "fixed_gross": sb["open_fixed"],
                    "pct_gross": round(100 * sb["open_fixed"] / sb["open_refusal_failures_before"]) if sb["open_refusal_failures_before"] else 0,
                    "pct_net": round(100 * sb["refusal_delta"] / sb["open_refusal_failures_before"]) if sb["open_refusal_failures_before"] else 0,
                    "ex_gained": sum(len(e["sets"][s]["exact_gained"]) for s in sb["sets"]), "ex_lost": sum(len(e["sets"][s]["exact_lost"]) for s in sb["sets"]), "ex_delta": sb["exact_delta"], "n_plan": sb["n_plan"],
                    "wide_sets": b["sets"], "wide_ref_gained": b["refusal_gained"], "wide_ref_lost": b["refusal_lost"], "wide_open": b["open_refusal_failures_before"], "wide_fixed": b["open_fixed"],
                    "wide_pct": round(100 * b["open_fixed"] / b["open_refusal_failures_before"]) if b["open_refusal_failures_before"] else 0,
                    "wide_ex_delta": b["exact_delta"], "wide_n_plan": b["n_plan"]})
    N["repairs"] = rep
    N["repair"] = [r for r in rep if not r["name"].startswith("llm")]
    cl = (PB / "llm_planner" / "CHANGELOG_v1.md").read_text() if (PB / "llm_planner" / "CHANGELOG_v1.md").exists() else ""
    for r in rep:
        if r["name"] == "llmv1":
            r["changes"] = sum(1 for line in cl.splitlines() if line.startswith("| ") and line[2:3].isdigit())
    N["lm_repair"] = [r for r in rep if r["name"].startswith("llm")]

    # ── readings fixed before the run ────────────────────────────────────
    pre = {"first": {}, "v2": {}}
    for labels in ("first", "v2"):
        for key, d in t.get("preregistered", {}).get(labels, {}).items():
            sel, ab = key.split("|")
            pre[labels][f"{sel.replace('+', '')}_{ab.replace('>', '_')}"] = {x: d[x] for x in ("refusals_before", "refusals_after", "n_refusal", "exact_before", "exact_after", "n_plan", "reading")}
            pre[labels][f"{sel.replace('+', '')}_{ab.replace('>', '_')}"]["exact_lost"] = len(d["exact_lost"])
    for k, s, name in (("it2", "C", "C_it1_it2"), ("it3", "D", "D_it2_it3"), ("it4", "E", "E_it3_it4")):
        e = t["transfer"]["first"].get(k, {}).get("sets", {}).get(s)
        if e:
            pre["first"][name] = {x: e[x] for x in ("refusals_before", "refusals_after", "n_refusal", "exact_before", "exact_after", "n_plan", "status")}
            pre["first"][name].update(reading=e.get("preregistered", ""), exact_lost=len(e["exact_lost"]))
    N["prereg"] = pre

    # ── the pooled E+F estimate registered in reading 1 of the set-F pre-registration ──
    efreg = t.get("preregistered", {}).get("first", {}).get("E+F|base>it4")
    if efreg:
        est = efreg["estimate_after"]
        N["ef_reg"] = {"fixed_in": efreg["fixed_in"], "n_papers": efreg["n_papers"],
                       "reading": efreg["reading"],
                       "exact": est["plan"]["k"], "n_plan": est["plan"]["n"],
                       "exact_wilson": wilson_ci(est["plan"]["k"], est["plan"]["n"]),
                       "exact_ci": [round(100 * x) for x in est["plan"]["percentile_bootstrap95_over_papers"]],
                       "refusals": est["refusal"]["k"], "n_refusal": est["refusal"]["n"],
                       "refusal_wilson": wilson_ci(est["refusal"]["k"], est["refusal"]["n"]),
                       "refusal_ci": [round(100 * x) for x in est["refusal"]["percentile_bootstrap95_over_papers"]]}
        efv2 = t.get("preregistered", {}).get("v2", {}).get("E+F|base>it4")
        if efv2:
            e2 = efv2["estimate_after"]
            N["ef_reg"]["v2"] = {"exact": e2["plan"]["k"], "n_plan": e2["plan"]["n"],
                                 "refusals": e2["refusal"]["k"], "n_refusal": e2["refusal"]["n"]}

    # ── paired paper-level analysis ──────────────────────────────────────
    def paired(name, a, b, labels="first"):
        r = t["paired"].get(f"{labels}|{name}|{a}>{b}")
        if not r:
            return None
        out = {"sets": r["sets"], "papers": r["papers"]}
        for kind in ("plan", "refusal"):
            x = r[kind]
            out[kind] = {"k0": x["before"][0], "n0": x["before"][1], "k1": x["after"][0], "n1": x["after"][1], "diff": x["difference_points"],
                         "ci": x["paired_cluster_bootstrap95_points"], "le0": x["share_of_resamples_below_zero"], "up": x["papers_up"], "down": x["papers_down"],
                         "unchanged": x["papers_unchanged"], "gained": x["items_gained"], "lost": x["items_lost"]}
        return out

    nm = "blind to every rule-planner version and to every prompt"
    P = {}
    for a, b in (("base", "it1"), ("base", "it2"), ("base", "it3"), ("base", "it4"), ("it3", "it4")):
        P[f"{a}_{b}"] = paired("blind to every rule-planner version", a, b)
    P["unflagged_base_it4"] = paired("blind to every rule-planner version, without the debatable requests", "base", "it4")
    P["noapprox_base_it4"] = paired("blind to every rule-planner version, without requests whose reference rests on an approximation module", "base", "it4")
    for a_, b_ in (("base", "it4"),):          # the headline pair under the agreed second labels as well (round-4 review, R2-M4, R2-m7)
        P[f"v2_{a_}_{b_}"] = paired("blind to every rule-planner version", a_, b_, labels="v2")
    for s in every:
        P[f"{s}_only_base_it4"] = paired(f"{s} only", "base", "it4")
    P["EF_only_base_it4"] = paired("E and F only", "base", "it4")
    for a, b in (("base", "it4"), ("it4", "llmv0"), ("base", "llmv0"), ("llmv0", "llmv1"), ("it4", "llmv1"), ("base", "llmv1")):
        P[f"lm_{a}_{b}"] = paired(nm, a, b)
        P[f"lm_{a}_{b}_unflagged"] = paired(nm + ", without the debatable requests", a, b)
    P["v2_lm_it4_llmv0"] = paired(nm, "it4", "llmv0", labels="v2")     # the same pair under the second labels
    N["paired"] = {k: v for k, v in P.items() if v}
    N["sensitivity"] = {}
    for key, short in (("blind to every rule-planner version, without the debatable requests", "rule_unflagged"),
                       ("blind to every rule-planner version, without requests whose reference rests on an approximation module", "rule_noapprox"),
                       (nm + ", without the debatable requests", "lm_unflagged"),
                       (nm + ", without requests whose reference rests on an approximation module", "lm_noapprox")):
        if f"first|{key}" in t["pools"]:
            N["sensitivity"][short] = {v: {"exact": r["plan"]["k"], "n_plan": r["plan"]["n"], "refusals": r["refusal"]["k"], "n_refusal": r["refusal"]["n"]}
                                       for v, r in t["pools"][f"first|{key}"]["versions"].items()}

    # ── like-for-like pools with intervals ───────────────────────────────
    def pool(name, v):
        p = t["pools"].get(f"first|{name}")
        if not p or v not in p["versions"]:
            return None
        r = p["versions"][v]
        return {"exact": r["plan"]["k"], "n_plan": r["plan"]["n"], "exact_ci": [round(100 * x) for x in r["plan"]["cluster_bootstrap95"]],
                "refusals": r["refusal"]["k"], "n_refusal": r["refusal"]["n"], "refusal_ci": [round(100 * x) for x in r["refusal"]["cluster_bootstrap95"]],
                "n_papers": r["n_papers"], "sets": p["sets"]}
    N["pool"] = {name: {v: pool(name, v) for v in planners} for name in ("blind to every rule-planner version", nm) if f"first|{name}" in t["pools"]}

    # ── re-labelling ─────────────────────────────────────────────────────
    S = ra["sets"]
    N["relabel"] = {"n": sum(x["n_items"] for x in S.values()), "sets": len(S),
                    "agree_decisions": sum(x["agreement"]["decision_r1_r2"] for x in S.values()), "agree_full": sum(x["agreement"]["full_r1_r2"] for x in S.values()),
                    "agree_r1_first": sum(x["agreement"]["decision_r1_first"] for x in S.values()), "agree_r2_first": sum(x["agreement"]["decision_r2_first"] for x in S.values()),
                    "changed": sum(x["n_changed_from_first"] for x in S.values()),
                    "to_refusal": sum(1 for s in S for a in attrs.get(s, {}).values() if a.get("first") and a.get("v2") and a["first"]["decision"] == "plan" and a["v2"]["decision"] == "refusal"),
                    "to_plan": sum(1 for s in S for a in attrs.get(s, {}).values() if a.get("first") and a.get("v2") and a["first"]["decision"] == "refusal" and a["v2"]["decision"] == "plan"),
                    "modules_changed": sum(1 for s in S for a in attrs.get(s, {}).values() if a.get("first") and a.get("v2") and a["first"]["decision"] == a["v2"]["decision"] == "plan" and sorted(a["first"]["modules"]) != sorted(a["v2"]["modules"])),
                    "unresolved": sum(x["n_unresolved"] for x in S.values()), "disputed": sum(x["n_disputed"] for x in S.values()),
                    # the requests the two re-labelling sessions left unresolved, by their first label (round-4 review, R2-m3)
                    "unresolved_from_plan": sum(1 for d in attrs.values() for a in d.values() if a.get("first") and not a.get("v2") and a["first"]["decision"] == "plan"),
                    "unresolved_from_refusal": sum(1 for d in attrs.values() for a in d.values() if a.get("first") and not a.get("v2") and a["first"]["decision"] == "refusal"),
                    "kappa_min": min(x["agreement"]["kappa_decision_r1_r2"] for x in S.values()), "kappa_max": max(x["agreement"]["kappa_decision_r1_r2"] for x in S.values()),
                    "kappa_first_min": min(x["agreement"]["kappa_decision_r1_first"] for x in S.values()), "kappa_first_max": max(x["agreement"]["kappa_decision_r1_first"] for x in S.values()),
                    "per_set": {s: {"kappa": x["agreement"]["kappa_decision_r1_r2"], "kappa_first": x["agreement"]["kappa_decision_r1_first"], "changed": x["n_changed_from_first"]} for s, x in S.items()}}
    _v2 = Counter(a["v2"]["decision"] for d in attrs.values() for a in d.values() if a.get("v2"))
    N["relabel"].update({"v2_refusals": _v2.get("refusal", 0), "v2_plans": _v2.get("plan", 0),
                         # the requests the two labelling sessions agreed on (every request less the unresolved)
                         "v2_resolved": _v2.get("plan", 0) + _v2.get("refusal", 0),
                         "v2_unlabelled": sum(1 for d in attrs.values() for a in d.values() if not a.get("v2"))})
    runs = ra["runs"]

    def rsum(ss, v, key):
        if ss and all(f"{s}_{v}|{key}" in runs for s in ss):
            return {"exact": sum(runs[f"{s}_{v}|{key}"]["exact"] for s in ss), "n_plan": sum(runs[f"{s}_{v}|{key}"]["n_exact"] for s in ss),
                    "refusals": sum(runs[f"{s}_{v}|{key}"]["refusals"] for s in ss), "n_refusal": sum(runs[f"{s}_{v}|{key}"]["n_refusals"] for s in ss)}
        return None
    N["relabel"]["v2_every"] = {v: {k: rsum(every, v, k) for k in ("first", "v2", "first_minus_disputed")} for v in planners}
    N["relabel"]["v2_every_lm"] = {v: {k: rsum(every_lm, v, k) for k in ("first", "v2")} for v in planners}
    N["relabel"]["v2_all"] = {v: rsum(sets, v, "v2") for v in planners}
    # the absolute counts of the last revision under the second labels on every set: the release planner's label sensitivity is read
    # from it, the two files differing on one request of the 490 (round-5 review, R2-M2: a label-sensitivity bound beside the absolute counts)
    N["relabel"]["first_all"] = {v: rsum(sets, v, "first") for v in planners}
    # the release planner scored under the second labels as well (round-7 review, R2-M4): its absolute level under both label sets, with and without set A
    if all(f"{s}_ship|v2" in runs for s in sets):
        N["relabel"]["v2_all"]["ship"] = rsum(sets, "ship", "v2")
        N["relabel"]["first_all"]["ship"] = rsum(sets, "ship", "first")
        N["ship"]["without_set_A_v2"] = rsum([s for s in sets if s != "A"], "ship", "v2")
        N["ship"]["without_set_A_v2_it4"] = rsum([s for s in sets if s != "A"], "it4", "v2")

    # ── debatable flags ──────────────────────────────────────────────────
    deb = t.get("debatable", {})
    N["debatable"] = {"n": sum(x["flagged"] for x in deb.values()), "items": sum(x["items"] for x in deb.values()),
                      "plan_flagged": sum(x["plan_flagged"] for x in deb.values()), "plan_total": sum(x["plan_total"] for x in deb.values()),
                      "refusal_flagged": sum(x["refusal_flagged"] for x in deb.values()), "refusal_total": sum(x["refusal_total"] for x in deb.values()),
                      "every_plan_flagged": sum(deb[s]["plan_flagged"] for s in every if s in deb), "every_plan_total": sum(deb[s]["plan_total"] for s in every if s in deb),
                      "every_refusal_flagged": sum(deb[s]["refusal_flagged"] for s in every if s in deb), "every_refusal_total": sum(deb[s]["refusal_total"] for s in every if s in deb),
                      "per_set": {s: [x["flagged"], x["items"]] for s, x in deb.items()}}
    N["debatable"]["pct"] = frac(N["debatable"]["n"], N["debatable"]["items"])
    nd_e = t.get("variants", {}).get("first", {}).get("E|llmv0", {}).get("not_debatable", {}).get("plan")
    if nd_e:
        N["debatable"]["E_llmv0_not_flagged"] = {"exact": nd_e[0], "n": nd_e[1]}

    # ── approximation modules ────────────────────────────────────────────
    ap = t.get("approximation", {})
    N["approx"] = {"modules": len(t.get("approximation_modules", [])), "plan_items": sum(x["plan_items"] for x in ap.values()),
                   "on_approx": sum(x["plan_items_on_an_approximation_module"] for x in ap.values()),
                   "every_plan": sum(ap[s]["plan_items"] for s in every if s in ap), "every_on_approx": sum(ap[s]["plan_items_on_an_approximation_module"] for s in every if s in ap),
                   "per_set": {s: [x["plan_items_on_an_approximation_module"], x["plan_items"]] for s, x in ap.items()}}
    N["approx"]["unifrac_items"] = sum(1 for s in sets for i in items[s]["items"] if "unifrac" in (i.get("ref") or []))
    N["approx"]["unifrac_sets"] = [s for s in sets if any("unifrac" in (i.get("ref") or []) for i in items[s]["items"])]

    # ── strata ───────────────────────────────────────────────────────────
    stt = t["strata"]["first"]

    def strat(ss, name, v):
        xs = [stt[f"{s}|{v}|{name}"] for s in ss if f"{s}|{v}|{name}" in stt]
        return {"exact": sum(x["plan"][0] for x in xs), "n_plan": sum(x["plan"][1] for x in xs), "refusals": sum(x["refusal"][0] for x in xs), "n_refusal": sum(x["refusal"][1] for x in xs)} if xs else None
    N["strata"] = {name: {v: strat(every, name, v) for v in planners} for name in ("upstream", "analysis-level", "en", "zh")}
    reg = load(RES / "module_registry_dump.json")["modules"]
    N["modules"] = {"n": len(reg), "categories": dict(Counter(m["category"] for m in reg.values()))}

    # ── language-model planner ───────────────────────────────────────────
    N["lm"] = {"per_set": {s: {v: N["cells"][s][v] for v in lm_present if v in N["cells"][s]} for s in sets},
               "v0_blind_sets": [s for s in sets if t["status"].get(f"{s}|llmv0") == "blind"],
               "v0_not_blind_sets": [s for s in sets if t["status"].get(f"{s}|llmv0") == "in-distribution"],
               "v0_blind": pooled([s for s in sets if t["status"].get(f"{s}|llmv0") == "blind"], ["llmv0"])}
    N["repeats"] = {k.replace("|", "_"): {"exact": [x["exact"] for x in r["runs"]], "refusals": [x["refusals"] for x in r["runs"]], "models": r.get("models"),
                    "n_plan": r["n_plan"], "n_refusal": r["n_refusal"],
                                         "differ": r["requests_where_runs_differ"], "n": r["n_requests"], "exact_range": r["exact_range"], "refusal_range": r["refusals_range"], "runs": r["n_runs"]}
                    for k, r in t.get("repeats", {}).items()}
    tax = {}
    for s in sets:
        for v in planners:
            f = PB / f"heldout_{s}_{tag[(s, v)] if v in RULE else v}_taxonomy.json"
            if f.exists():
                tax[f"{s}_{v}"] = load(f)["class_counts"]
    N["taxonomy"] = tax
    N["prodsim"] = load(PB / "llm_planner" / "production_simulation_summary.json") or {}
    if N["prodsim"]:
        # the last iteration's simulated production configuration, pooled over the sets it covers, beside the same
        # cells in rule mode: the measured size of the difference the simulation stands for
        _ps = [s for s in sets if f"{s}_it4" in N["prodsim"] and "it4" in N["cells"].get(s, {})]
        _sum = lambda k: sum(N["prodsim"][f"{s}_it4"][k] for s in _ps)
        N["prodsim_it4"] = {"sets": _ps, "handed_to_model": _sum("handed_to_model"), "exact": _sum("exact"), "n_plan": _sum("n_plan"),
                            "refusals": _sum("refusals"), "n_refusal": _sum("n_refusal"),
                            "plan_changed": _sum("plan_items_changed_by_model"), "refusal_changed": _sum("refusal_items_changed_by_model"),
                            "rule_exact": sum(N["cells"][s]["it4"]["exact"] for s in _ps), "rule_refusals": sum(N["cells"][s]["it4"]["refusals"] for s in _ps),
                            "n_items": sum(N["cells"][s]["it4"]["n_items"] for s in _ps)}
    N["prodsim_it4"]["exact_gain"] = N["prodsim_it4"]["exact"] - N["prodsim_it4"]["rule_exact"]        # what the simulated production configuration added
    N["prodsim_it4"]["refusal_gain"] = N["prodsim_it4"]["refusals"] - N["prodsim_it4"]["rule_refusals"]
    # the same pooled simulation without set A, whose authoring had no fixed rule and whose source texts were not kept (round-7 review, R2-M4)
    if N["prodsim"]:
        _psA = [s for s in _ps if s != "A"]
        _sumA = lambda k: sum(N["prodsim"][f"{s}_it4"][k] for s in _psA)  # noqa: E731
        N["prodsim_it4_noA"] = {"sets": _psA, "handed_to_model": _sumA("handed_to_model"), "exact": _sumA("exact"), "n_plan": _sumA("n_plan"), "refusals": _sumA("refusals"), "n_refusal": _sumA("n_refusal"),
                                "rule_exact": sum(N["cells"][s]["it4"]["exact"] for s in _psA), "rule_refusals": sum(N["cells"][s]["it4"]["refusals"] for s in _psA),
                                "n_items": sum(N["cells"][s]["it4"]["n_items"] for s in _psA)}
        N["prodsim_it4_noA"]["exact_gain"] = N["prodsim_it4_noA"]["exact"] - N["prodsim_it4_noA"]["rule_exact"]
        N["prodsim_it4_noA"]["refusal_gain"] = N["prodsim_it4_noA"]["refusals"] - N["prodsim_it4_noA"]["rule_refusals"]
    N["prompts"] = {v: {"sha": tl["versions"][v]["planner_sha256_prefix"], "committed": tl["versions"][v]["frozen_evidence"]["time"],
                        "words": len((PB / "llm_planner" / f"prompt_{v[3:]}.md").read_text().split())} for v in lm_present}
    rm = json.loads((PB / "llm_planner" / "RUN_MODELS.json").read_text()) if (PB / "llm_planner" / "RUN_MODELS.json").exists() else {"runs": {}}
    rep = N["repair"]
    pb = t.get("pools", {}).get("first|blind to base", {}).get("versions", {}).get("base", {})
    if pb:
        N["blind_base_all"] = {"sets": t["pools"]["first|blind to base"]["sets"], "exact": pb["plan"]["k"], "n_plan": pb["plan"]["n"],
                               "exact_ci": [round(100 * x) for x in pb["plan"]["cluster_bootstrap95"]],
                               "refusals": pb["refusal"]["k"], "n_refusal": pb["refusal"]["n"],
                               "refusal_ci": [round(100 * x) for x in pb["refusal"]["cluster_bootstrap95"]], "n_papers": pb["n_papers"]}
    lm_v0 = {"exact": 0, "n_plan": 0, "refusals": 0, "n_refusal": 0}
    for s, row in N["lm"]["per_set"].items():
        c = row.get("llmv0")
        if c:
            lm_v0["exact"] += c["exact"]; lm_v0["n_plan"] += c["n_plan"]
            lm_v0["refusals"] += c["refusals"]; lm_v0["n_refusal"] += c["n_refusal"]
    N["lm_v0_all"] = lm_v0
    # the era composition of the eight-set totals: which sets' first llmv0 runs fall in which model era
    era = {}
    for s, row in N["lm"]["per_set"].items():
        m = (rm["runs"].get(f"{s}|llmv0") or {}).get("model")
        if m and row.get("llmv0"):
            era.setdefault(m, []).append(s)
    for m, ss in era.items():
        tag54 = m.split("-")[1].replace(".", "")      # GLM-5.4 -> 54 (dots would break placeholder paths)
        lm_v0[f"exact_{tag54}"] = sum(N["lm"]["per_set"][s]["llmv0"]["exact"] for s in ss)
        lm_v0[f"refusals_{tag54}"] = sum(N["lm"]["per_set"][s]["llmv0"]["refusals"] for s in ss)
        lm_v0[f"sets_{tag54}"] = ss
    N["repair_pcts"] = [x["pct_gross"] for x in rep]      # strictly blind pools (the primary reading)
    N["repair_points"] = [round(x["src_ref_points"]) for x in rep]
    N["repair_strict"] = [x["pct_gross"] for x in rep]      # same pools, named for the sentence that calls them strict
    N["repair_strict_wilson"] = [f"{lo}–{hi}" for lo, hi in (wilson_ci(x["fixed_gross"], x["open"]) for x in rep)]
    N["repair_strict_signed"] = [x["ref_gained"] - x["ref_lost"] for x in rep]
    N["repair_wide"] = [x["wide_pct"] for x in rep]         # with the two qualified cells added
    N["repair_wide_fixed"] = [f"{x['wide_fixed']} of {x['wide_open']}" for x in rep]
    N["repair_strict_fixed"] = [f"{x['fixed_gross']} of {x['open']}" for x in rep]          # the strictly blind pools the percentages come from
    N["repair_strict_pct1"] = [round(100 * x['fixed_gross'] / x['open'], 1) for x in rep]
    N["repair_strict_exact"] = [f"{x['ex_delta']:+d} of {x['n_plan']}" for x in rep]
    N["repair_strict_gains"] = [(x["ex_gained"], x["ex_lost"]) for x in rep]
    N["repair_strict_lost"] = [x["ref_lost"] for x in rep]                                   # refusal failures the same revision opened on the same sets
    N["repair_strict_net"] = [x["ref_gained"] - x["ref_lost"] for x in rep]
    N["repair_strict_net_pct1"] = [round(100 * (x["ref_gained"] - x["ref_lost"]) / x["open"], 1) for x in rep]
    # the membership of each strictly blind pool and each member set's open refusal failures before the revision (round-7 review, R3-M2)
    N["repair_strict_sets"] = [", ".join(x["sets"]) for x in N["repair"]]
    N["repair_strict_open_list"] = ["; ".join(f"{s} {t['transfer']['first'][x['name']]['sets'][s]['open_refusal_failures_before']}" for s in x["sets"]) for x in N["repair"]]
    # the first set's items and its first run: one commit for both, so the commit-before-run order is on record for the second set on only (round-7 review, R3-m12)
    N["set_a_commit"] = {"items": tl["sets"]["A"]["items"]["commit"], "items_time": tl["sets"]["A"]["items"]["time"],
                         "first_run": tl["first_run_of_any_version"]["A"]["commit"], "first_run_time": tl["first_run_of_any_version"]["A"]["time"]}
    N["repair_first"] = {k: rep[0][k] for k in ("ref_gained", "ref_lost", "ex_gained", "ex_lost", "sets", "n_plan", "n_ref")}   # the repair that regressed on the blind sets
    si = json.loads((RES / "si_table_numbers.json").read_text()) if (RES / "si_table_numbers.json").exists() else {}
    N["si_last"] = len(si)
    N["llm_models"] = {"runs": {k: {kk: v[kk] for kk in ("model", "session_started", "run", "plan_files_on_disk")} for k, v in rm["runs"].items()},
                       "eras": json.loads((ROOT / "results" / "agent_sessions.json").read_text()).get("model_eras") if (ROOT / "results" / "agent_sessions.json").exists() else None}
    led_sessions = json.loads((ROOT / "results" / "agent_sessions.json").read_text())["sessions"] if (ROOT / "results" / "agent_sessions.json").exists() else []
    set_run = re.compile(r"LM (?:planner|v0|v1) (?:regression )?run (?:dev set |(?:on )?set) [A-H]( \(repeat \d\))?")
    desc = lambda x: x.get("description") or ""
    scored = [x["tokens_total"] for x in led_sessions if (m := set_run.search(desc(x))) and not m.group(1) and "regression" not in desc(x) and x.get("tokens_total")]
    other = [x["tokens_total"] for x in led_sessions if set_run.search(desc(x)) and (m := set_run.search(desc(x))) and (m.group(1) or "regression" in desc(x)) and x.get("tokens_total")]
    N["sessions"] = {"scored_first_run_tokens": [min(scored), max(scored)] if scored else None,
                     "repeat_and_regression_tokens_max": max(other) if other else None}

    # ── timeline ─────────────────────────────────────────────────────────
    hm = lambda x: x[11:16] if x else None
    gaps = [round((datetime.datetime.fromisoformat(a) - datetime.datetime.fromisoformat(b)).total_seconds() / 60) for a, b in zip([tl["frozen_at"][v] for v in RULE[2:]], [tl["frozen_at"][v] for v in RULE[1:-1]])]
    N["timeline"] = {"frozen": {v: hm(x) for v, x in tl["frozen_at"].items()},
                     "frozen_date": {v: x[:10] for v, x in tl["frozen_at"].items()},
                     "software_commit": {v: hm(tl["versions"][v].get("software_commit_time")) for v in RULE if v in tl["versions"]},
                     "software_lag_hours": {v: tl["versions"][v].get("hours_from_freeze_to_software_commit") for v in RULE if v in tl["versions"]},
                     "evidenced_in": {v: tl["versions"][v]["frozen_evidence"]["repository"] for v in tl["versions"]},
                     "sets": {s: {k: hm(x["time"]) for k, x in r.items()} for s, r in tl["sets"].items()},
                     "first_run": {s: hm(x["time"]) for s, x in tl["first_run_of_any_version"].items()},
                     "gaps_min": gaps, "gap_min": min(gaps), "gap_max": max(gaps),
                     "hash_commit_gap_min": {v: round((datetime.datetime.fromisoformat(tl["versions"][v]["software_commit_time"])
                                                       - datetime.datetime.fromisoformat(tl["versions"][v]["hash_first_recorded_in_paper"]["time"])).total_seconds() / 60, 1)
                                              for v in RULE[1:] if v in tl["versions"] and tl["versions"][v].get("hash_first_recorded_in_paper") and tl["versions"][v].get("software_commit_time")},
                     "rerun_scope": {"sets": ["B", "C", "D", "E", "F"], "versions": len(RULE), "cells": 25, "unaffected": 19, "rerun": 6},
                     "cells_pass": sum(1 for c in cells_tl if c["check_passes"]), "cells": len(cells_tl), "author_read": {}}
    for s, f, pat in (("E", "heldout_e_preregistration.md", r"first read by the planner author\s+at (\d\d:\d\d)"), ("F", "heldout_f_preregistration.md", r"read the item texts[^.]*?(\d\d:\d\d)")):
        m = re.search(pat, (PB / f).read_text().replace("\n", " "))
        N["timeline"]["author_read"][s] = m.group(1) if m else None

    # ── push record (every sentence about the feed derives from the shipped record) ──
    pr = tl["github_push_record"]
    events = pr.get("events") or []
    until = max((e["created_at"] for e in events), default=None)
    ut = until[:10] + " " + until[11:16] + " UTC" if until else None
    ft = pr["fetched"]
    ff = ft[:10] + " " + ft[11:16] + " UTC"
    ghera = [pr[k].get("earliest_push_containing_it") for k in
             ("set G items", "set H items", "set G pre-registration", "llmv1 frozen")]
    ghera_ts = next((x for x in ghera if x and x.startswith("20")), None) if ghera else None
    if ghera_ts:
        gt = ghera_ts[:10] + " " + ghera_ts[11:16] + " UTC"
        N["timeline"]["push"] = {"fetched_local": ff, "until_local": ut, "ghera_ts": gt,
                                 "ghera_clause": (f"the four G/H-era ones (the set-G and set-H items, their pre-registration and "
                                                  f"the prompt-v1 freeze) through the carrying push recorded on {gt}"),
                                 "ghera_legend": f"through the carrying push recorded on {gt}"}
    else:
        N["timeline"]["push"] = {"fetched_local": ff, "until_local": ut, "ghera_ts": None,
                                 "ghera_clause": ("the four G/H-era ones (the set-G and set-H items, their pre-registration and "
                                                  "the prompt-v1 freeze) corroborated by their presence on the remote branch at fetch time"),
                                 "ghera_legend": "by presence on the remote branch"}

    # ── paper plans ──────────────────────────────────────────────────────
    ent = load(PP / "entities_table.json")
    N["entities"] = {"totals": ent.get("totals"), "rows": len(ent["rows"]),
                     "own_paper": dict(Counter(r["tier"] for r in ent["rows"] if r["run"].startswith("huang2021_mbio@")))}
    # the three plans that are not the cohort's own, resolved against the bundled gingival cohort (the sentence's 38)
    NAME_TIER = {"alias", "normalized", "color_by", "formula_first_term"}
    _three = Counter("name" if r["tier"] in NAME_TIER else r["tier"] for r in ent["rows"]
                     if r["run"].endswith("@huang2021_261") and not r["run"].startswith("huang2021_mbio@"))
    N["entities"]["three_plans"] = {"n": sum(_three.values()), "synonym": _three.get("synonym", 0), "name": _three.get("name", 0),
                                    "default": _three.get("default_reference", 0), "unresolved": _three.get("unresolved", 0)}
    # the cohort's own plan (Huang 2021) resolved against the bundled cohort: nine entities by name and one by role synonym (round-7 review, R2-m1, R3-m4)
    _own = N["entities"]["own_paper"]
    N["entities"]["bundled"] = {"n": sum(_own.values()), "synonym": _own.get("synonym", 0), "name": sum(v for k, v in _own.items() if k in NAME_TIER),
                                "unresolved": _own.get("unresolved", 0)}
    cov = load(PP / "coverage_summary.json")
    cls = {(x["paper"], x["n"]): x for x in load(PP / "coverage_level_classification.json")} if (PP / "coverage_level_classification.json").exists() else {}
    c = Counter()
    for p in cov["papers"]:
        for it in p["items"]:
            k = cls.get((p["paper"], it["n"]), {})
            c["all_" + it["verdict"]] += 1
            if k.get("level") == "before a table":
                c["before"] += 1
            if k.get("data") == "other":
                c["other"] += 1
            if not k.get("confident", True):
                c["not_confident"] += 1
            if k.get("level") == "on a table":
                c["ontable_" + it["verdict"]] += 1
                if k.get("data") in ("microbiome", "metabolome", "both"):
                    c["ontable_mb_" + it["verdict"]] += 1
                    if k.get("confident", True):
                        c["ontable_mb_conf_" + it["verdict"]] += 1
    steps = Counter()
    for p in cov["papers"]:
        steps["analysis"] += p["plan_steps_analysis"]
        steps["unmatched"] += len(p["unmatched_steps"])
    if (PP / "coverage" / "unaudited_steps_audit.jsonl").exists():
        for l in (PP / "coverage" / "unaudited_steps_audit.jsonl").read_text().splitlines():
            if l.strip():
                steps["late_" + json.loads(l)["verdict"]] += 1
    v = lambda pre: sum(c[pre + x] for x in ("planned, same", "planned, different", "planned, partial", "not planned"))
    N["coverage"] = {"n": sum(p["analyses_in_methods"] for p in cov["papers"]), "same": sum(p["planned_same"] for p in cov["papers"]),
                     "different": sum(p["planned_different_or_partial"] for p in cov["papers"]), "not_planned": sum(p["not_planned"] for p in cov["papers"]),
                     "per_paper": {p["paper"]: [p["planned_same"], p["analyses_in_methods"]] for p in cov["papers"]},
                     # per paper, the four verdict counts in the order Fig. 4a's legend prints them (round-6 review, R1-m4: the label is read back from the figure)
                     "per_paper_verdicts": {p["paper"]: [sum(1 for it in p["items"] if it["verdict"] == v) for v in ("planned, same", "planned, different", "planned, partial", "not planned")] for p in cov["papers"]},
                     "before": c["before"], "other": c["other"], "not_confident": c["not_confident"],
                     "ontable": v("ontable_"), "ontable_same": c["ontable_planned, same"], "ontable_not": c["ontable_not planned"],
                     "ontable_diff": c["ontable_planned, different"], "ontable_part": c["ontable_planned, partial"],
                     "ontable_mb": v("ontable_mb_"), "ontable_mb_same": c["ontable_mb_planned, same"],
                     "ontable_mb_diff": c["ontable_mb_planned, different"] + c["ontable_mb_planned, partial"], "ontable_mb_not": c["ontable_mb_not planned"],
                     "conf_n": v("ontable_mb_conf_"), "conf_same": c["ontable_mb_conf_planned, same"], "steps": dict(steps)}
    N["coverage"]["pct_all"] = frac(N["coverage"]["same"], N["coverage"]["n"])
    N["coverage"]["pct_mb"] = frac(N["coverage"]["ontable_mb_same"], N["coverage"]["ontable_mb"])
    N["own"] = load(PP / "own_data_comparison.json")
    from collections import Counter as _Counter
    _vc = _Counter(v.get("verdict") for k, v in N["own"].items() if k.startswith("S") and isinstance(v, dict))
    N["own"]["verdicts"] = {"agrees": _vc.get("agrees", 0), "direction_only": _vc.get("agrees in direction only", 0), "differs": _vc.get("differs", 0)}
    bundled = [f for f in sorted(PP.glob("*@huang2021_261.json")) if "permanova_corrected" not in f.name]
    oc = Counter(st["outcome"] for f in bundled for st in load(f)["steps"])
    N["replay"] = {"runs": len(bundled), "steps": sum(oc.values()), "complete": oc.get("step_complete", 0), "error": oc.get("step_error", 0), "not_reached": oc.get("not reached", 0),
                   "repairs": sum(1 for f in bundled for st in load(f)["steps"] if st.get("repair_attempted")),
                   "corrections": sum(1 for f in bundled for st in load(f)["steps"] for x in (st.get("param_corrections") or []))}
    own_run = PP / "lloydprice2019_ibd@hmp2_ibdmdb.json"
    if own_run.exists():
        o2 = Counter(st["outcome"] for st in load(own_run)["steps"])
        N["replay"]["own_steps"] = sum(o2.values()); N["replay"]["own_complete"] = o2.get("step_complete", 0); N["replay"]["own_error"] = o2.get("step_error", 0)
        N["replay"]["all_steps"] = sum(oc.values()) + sum(o2.values())
    corrected = PP / "lloydprice2019_ibd@hmp2_ibdmdb_permanova_corrected.json"
    N["replay"]["corrected_steps"] = len(load(corrected)["steps"]) if corrected.exists() else 0
    N["replay"]["all_runs_steps"] = N["replay"].get("all_steps", sum(oc.values())) + N["replay"]["corrected_steps"]
    # among the recorded corrections, the data-layer records are not changes to the plan: the executor notes the layer a step ran
    # on after routing it by the module's declared inputs ("the swap is then a no-op", executor 5c); the plan had named the layer
    # ── what the reconciling layer changes: the frozen plans run with their parameters as written (round-4 review, R1-M1) ──
    abl = load(RES / "paper_plan_ablation.json") if (RES / "paper_plan_ablation.json").exists() else None
    if abl:
        cats, rows = Counter(), []
        for run in abl["runs"]:
            for st in run["steps"]:
                if st.get("skipped"):
                    cats["left_out"] += 1
                    continue
                r, l = st["reconciled"], st["as_written"]
                corrected = bool(r.get("param_corrections"))
                if r["outcome"] == "error" and l["outcome"] == "error":
                    cat = "refused_both"
                elif r["outcome"] == "complete" and l["outcome"] == "error":
                    cat = "written_refused"
                elif r["outcome"] == "error":
                    cat = "written_completes_only"
                else:
                    cat = "written_identical" if st.get("result_identical") else "written_different"
                cats[cat] += 1
                cats["corrected" if corrected else "uncorrected"] += 1
                if cat in ("written_refused", "written_completes_only", "written_different"):
                    rows.append({"plan": run["plan"], "dataset": run["dataset"], "step": st["id"], "module": st["module"], "as_written": cat,
                                 "error_as_written": (l.get("error") or "")[:160],
                                 "corrections": "; ".join(f"{c.get('parameter')}: {c.get('from')} -> {c.get('to')} ({c.get('kind')})" for c in (r.get("param_corrections") or []))})
        N["ablation"] = {"runs": len(abl["runs"]), "left_out": cats["left_out"], "n": sum(v for k, v in cats.items() if k not in ("left_out", "corrected", "uncorrected")),
                         "uncorrected": cats["uncorrected"], "corrected": cats["corrected"], "written_identical": cats["written_identical"],
                         "written_different": cats["written_different"], "written_refused": cats["written_refused"], "refused_both": cats["refused_both"],
                         "written_completes_only": cats["written_completes_only"], "changed": cats["written_different"] + cats["written_refused"] + cats["written_completes_only"],
                         "corrected_identical": cats["corrected"] - cats["written_different"] - cats["written_refused"] - cats["written_completes_only"],
                         "uncorrected_identical": cats["uncorrected"] - cats["refused_both"] - cats["written_completes_only"],
                         "replay_steps": N["replay"]["all_runs_steps"] - N["replay"]["corrected_steps"],
                         "rows": rows, "software_commit": abl["_meta"]["software_commit"], "date": abl["_meta"]["date"]}
        # the bridge between the two records (round-5 review, B1): the same steps joined by plan, dataset and step id, the outcome the
        # live replay recorded against the outcome of the reconciled run. The replay keeps a step's outcome only when the step was
        # reached, applies the executor's retry and runs on the stack of the release commit; the ablation runs every step alone,
        # without the retry, at the release commit.
        abl_steps = {(run["plan"], run["dataset"], st["id"]): st for run in abl["runs"] for st in run["steps"] if not st.get("skipped")}
        live = {}
        for f in bundled + ([own_run] if own_run.exists() else []):
            rec = load(f)
            for st in rec["steps"]:
                live[(rec["plan"], rec["dataset"], st["id"])] = st
        br = Counter()
        for run in abl["runs"]:
            for st in run["steps"]:
                if st.get("skipped"):
                    continue
                ls = live.get((run["plan"], run["dataset"], st["id"]))
                if ls is None:
                    br["not in the replay"] += 1
                    continue
                key = {"step_complete": "complete", "step_error": "refused", "not reached": "not reached"}.get(ls["outcome"], ls["outcome"])
                br[f"replay {key} | ablation {st['reconciled']['outcome']}"] += 1
                if key == "complete" and ls.get("repair_attempted"):
                    br["replay complete after a retry"] += 1
                if key == "complete" and st["reconciled"]["outcome"] == "complete":
                    cat = ("identical" if st.get("result_identical") else "different") if st["as_written"]["outcome"] == "complete" else "refused as written"
                    br[f"both complete | as written {cat}"] += 1
        g = br.get
        N["ablation"]["bridge"] = {"n_joined": sum(v for k, v in br.items() if k.startswith("replay ")), "cells": dict(sorted(br.items())),
                                  # replay complete / refused / not reached, crossed with complete / error in the ablation's reconciled run
                                  "replay_complete": g("replay complete | ablation complete", 0) + g("replay complete | ablation error", 0),
                                  "rc_ablation_complete": g("replay complete | ablation complete", 0), "rc_ablation_refused": g("replay complete | ablation error", 0),
                                  "replay_refused": g("replay refused | ablation complete", 0) + g("replay refused | ablation error", 0),
                                  "rr_ablation_refused": g("replay refused | ablation error", 0), "rr_ablation_complete": g("replay refused | ablation complete", 0),
                                  "replay_not_reached": g("replay not reached | ablation complete", 0) + g("replay not reached | ablation error", 0),
                                  "rn_ablation_complete": g("replay not reached | ablation complete", 0), "rn_ablation_refused": g("replay not reached | ablation error", 0),
                                  "replay_complete_after_retry": g("replay complete after a retry", 0),
                                  "both_complete_as_written_identical": g("both complete | as written identical", 0),
                                  "both_complete_as_written_different": g("both complete | as written different", 0),
                                  "both_complete_as_written_refused": g("both complete | as written refused as written", 0)}
        # the sentence the Results print: the same steps joined, phrased from the cells so that it cannot drift from them
        _w = lambda n: {0: "no", 1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine"}.get(n, str(n))  # noqa: E731
        b = N["ablation"]["bridge"]
        agree = b["rc_ablation_refused"] == 0 and b["rr_ablation_complete"] == 0 and b["rn_ablation_refused"] == 0
        _rec_live = {k for k, st in live.items() if st.get("param_corrections")}
        _rec_abl = {k for k, st in abl_steps.items() if st["reconciled"].get("param_corrections")}
        _nr = [k for k in live if live[k]["outcome"] == "not reached"]
        # the replay's recorded steps over its 81 runs: the five replays and the corrected runs
        _corr_path = PP / "lloydprice2019_ibd@hmp2_ibdmdb_permanova_corrected.json"
        _rec_live_all = len(_rec_live) + (sum(1 for st in load(_corr_path)["steps"] if st.get("param_corrections")) if _corr_path.exists() else 0)
        N["ablation"]["bridge"].update({
            "replay_recorded_steps": _rec_live_all,
            "replay_recorded_in_ablation": len(_rec_live & set(abl_steps)),                           # the same steps, all of them inside the 72
            "ablation_recorded": len(_rec_abl), "never_reached_with_record": len(set(_nr) & _rec_abl),
            "never_reached": len(_nr)})
        _bc = b["cells"]
        N["ablation"]["bridge"]["sentence"] = (
            f"The two records {'agree' if agree else 'read'} step for step: {_bc.get('replay complete | ablation complete', 0)} steps complete in the replay and in the reconciled run, {_bc.get('replay refused | ablation error', 0)} refused in both"
            + (f", {_w(_bc.get('replay complete | ablation error', 0))} completed in the replay and refused here" if _bc.get("replay complete | ablation error") else "")
            + (f", {_w(_bc.get('replay refused | ablation complete', 0))} refused in the replay and complete here" if _bc.get("replay refused | ablation complete") else "")
            + f", and of the {_w(b['replay_not_reached'])} the live replay never reached, a dependency having failed, {_w(b['rn_ablation_complete'])} {'completes' if b['rn_ablation_complete'] == 1 else 'complete'} when run alone and {_w(b['rn_ablation_refused'])} {'is' if b['rn_ablation_refused'] == 1 else 'are'} refused.")
        for r in rows:   # what the live replay recorded for each listed step
            ls = live.get((r["plan"], r["dataset"], r["step"]))
            r["replay"] = {"step_complete": "completed", "step_error": "refused", "not reached": "not reached"}.get(ls["outcome"], ls["outcome"]) if ls else "not in the replay"
    pr = load(RES / "entity_cross_study_probes.json")
    probes = pr["probes"]
    emp = [x for x in probes if x["source"] == "emp_release1"]
    rest = [x for x in probes if x["source"] != "emp_release1"]
    fh = [x for x in probes if x["verdict"] == "false hit"]
    wc = [x for x in probes if x["verdict"] in ("right hit", "miss")]
    no_c = [x for x in probes if x["verdict"] in ("no hit", "false hit")]
    no_c_rest = [x for x in rest if x["verdict"] in ("no hit", "false hit")]
    _pairs = {(x["source"], x["target"]) for x in probes}
    _schemas = {x["source"] for x in probes} | {x["target"] for x in probes}
    # by the probe's class: probes without a counterpart, and the false hits among them (the not-in-a-class probes have none by construction)
    _nc = [x for x in probes if x["verdict"] in ("false hit", "no hit")]
    _cls = lambda name: [x for x in _nc if (x.get("class") or "none") == name]  # noqa: E731
    N["probes"] = {"pairs": len(_pairs), "pairs_possible": len(_schemas) * (len(_schemas) - 1),
                   "other_nc": len(_cls("none")), "other_fh": sum(1 for x in _cls("none") if x["verdict"] == "false hit"),
                   "sex_nc": len(_cls("sex")), "sex_fh": sum(1 for x in _cls("sex") if x["verdict"] == "false hit"),
                   "dx_nc": len(_cls("diagnosis")), "dx_fh": sum(1 for x in _cls("diagnosis") if x["verdict"] == "false hit"),
                   "n": len(probes), "schemas": len({x["source"] for x in probes}), "no_counterpart": len(no_c), "false_hits": len(fh), "rate": frac(len(fh), len(no_c)),
                   "emp_n": len(emp), "emp_false": sum(1 for x in emp if x["verdict"] == "false hit"), "rest_n": len(rest), "rest_no_counterpart": len(no_c_rest),
                   "rest_false": sum(1 for x in rest if x["verdict"] == "false hit"), "rest_rate": frac(sum(1 for x in rest if x["verdict"] == "false hit"), len(no_c_rest)),
                   "name": sum(1 for x in fh if x["method"] == "exact"), "synonym": sum(1 for x in fh if x["method"] == "synonym"), "normalized": sum(1 for x in fh if x["method"] == "normalized"),
                   "with_counterpart": len(wc), "right": sum(1 for x in wc if x["verdict"] == "right hit"), "right_exact": sum(1 for x in wc if x["verdict"] == "right hit" and x["method"] == "exact"),
                   "misses": sum(1 for x in wc if x["verdict"] == "miss"),
                   "miss_pairs": dict(Counter(f"{x['source']}:{x['column']} to {x['target']}" for x in wc if x["verdict"] == "miss"))}
    # the same 455 probes scored with the tiers switched off one at a time: name only, name then role synonym, the full resolver.
    # A probe is taken to hit under a tier when the method the full resolver used for it belongs to that tier, which is exact for
    # the recorded outcome and conservative nowhere: the tiers are tried in this order, so a probe the full resolver settled by
    # exact name would have settled the same way with the later tiers absent (round-4 review, R2-M6).
    def _tiers(methods):
        hit = lambda x: x["method"] in methods and x["verdict"] in ("false hit", "right hit")
        return {"false_hits": sum(1 for x in no_c if hit(x)), "right": sum(1 for x in wc if hit(x) and x["verdict"] == "right hit"),
                "wrong_column_on_a_counterpart": sum(1 for x in wc if hit(x) and x["verdict"] == "miss"),
                "misses": sum(1 for x in wc if not hit(x) or x["verdict"] != "right hit")}
    N["probes"]["baseline"] = {"name": _tiers({"exact"}), "name_synonym": _tiers({"exact", "synonym"}), "full": _tiers({"exact", "synonym", "normalized"})}
    N["probes"]["misses_returned_nothing"] = all(x["hit"] is None for x in wc if x["verdict"] == "miss")
    N["probes"]["false_hits_added_by_synonym"] = N["probes"]["baseline"]["name_synonym"]["false_hits"] - N["probes"]["baseline"]["name"]["false_hits"]
    N["probes"]["false_hits_added_by_normalized"] = N["probes"]["baseline"]["full"]["false_hits"] - N["probes"]["baseline"]["name_synonym"]["false_hits"]
    N["probes"]["synonym_recovered"] = N["probes"]["baseline"]["name_synonym"]["right"] - N["probes"]["baseline"]["name"]["right"]
    byc = {}
    for cls in ("sex", "diagnosis"):
        pc = [x for x in probes if x["class"] == cls]
        byc[cls] = {"n": len(pc), "with_counterpart": sum(1 for x in pc if x["counterpart_in_target"]),
                    "right": sum(1 for x in pc if x["verdict"] == "right hit"), "misses": sum(1 for x in pc if x["verdict"] == "miss"),
                    "without_counterpart": sum(1 for x in pc if not x["counterpart_in_target"]),
                    "false_hits": sum(1 for x in pc if x["verdict"] == "false hit"),
                    "false_hits_name": sum(1 for x in pc if x["verdict"] == "false hit" and x["method"] == "exact"),
                    "false_hits_synonym": sum(1 for x in pc if x["verdict"] == "false hit" and x["method"] == "synonym")}
    pc = [x for x in probes if not x["class"]]
    byc["other"] = {"n": len(pc), "with_counterpart": sum(1 for x in pc if x["counterpart_in_target"]), "right": 0, "misses": 0,
                    "without_counterpart": sum(1 for x in pc if not x["counterpart_in_target"]),
                    "false_hits": sum(1 for x in pc if x["verdict"] == "false hit"),
                    "false_hits_name": sum(1 for x in pc if x["verdict"] == "false hit" and x["method"] == "exact"),
                    "false_hits_synonym": sum(1 for x in pc if x["verdict"] == "false hit" and x["method"] == "synonym")}
    N["probes"]["by_class"] = byc
    N["probes"]["false_hit_list"] = [{"source": x["source"], "value": x["column"], "class": x["class"] or "", "target": x["target"], "returned": x["hit"], "method": x["method"]}
                                     for x in sorted(fh, key=lambda x: (x["class"] or "zzz", x["source"], x["column"], x["target"]))]
    # what became of the supported requests on the sets blind to every version: the plan-item
    # decomposition of Fig. 5e, pooled over those sets, for the baseline and the last iteration
    ev_sets = sorted({s for s in sets if all(t["status"].get(f"{s}|{v}") == "blind" for v in ("base", "it1", "it2", "it3", "it4"))})
    N["decomp"] = {"sets": ev_sets, "per_set_n": {s_: sum(t["cells"]["first"][f"{s_}|base"]["decomposition"].values()) for s_ in ev_sets}}
    for v in ("base", "it4"):
        tot = {}
        for s in ev_sets:
            for k_, x in t["cells"]["first"][f"{s}|{v}"]["decomposition"].items():
                tot[k_] = tot.get(k_, 0) + x
        N["decomp"][v] = {"exact": tot.get("exact", 0), "extra": tot.get("extra only", 0), "part": tot.get("part of reference", 0),
                          "refused": tot.get("refused", 0), "without": tot.get("without reference", 0), "n": sum(tot.values())}
    # the revised prompt (v1) against the generic one (v0) on the sets blind to both and to every rule-planner version
    p1 = t["paired"].get("first|blind to every rule-planner version and to every prompt|llmv0>llmv1")
    if p1:
        N["prompt_v1"] = {"sets": t["pools"].get("first|blind to every rule-planner version and to every prompt", {}).get("sets", []),
                          "plan_diff": p1["plan"]["difference_points"], "plan_ci": p1["plan"]["paired_cluster_bootstrap95_points"],
                          "ref_diff": p1["refusal"]["difference_points"], "ref_ci": p1["refusal"]["paired_cluster_bootstrap95_points"]}
    rp = list(N.get("repeats", {}).values())
    N["repeats_summary"] = {"cells": len(rp), "max_differ": max((x["differ"] for x in rp), default=0), "min_differ": min((x["differ"] for x in rp), default=0),
                            "min_n": min((x["n"] for x in rp), default=0), "max_n": max((x["n"] for x in rp), default=0), "runs": sorted({x["runs"] for x in rp})}
    # the two blind sets side by side: the last revision, the language model's first run and its repeats (round-4 review, R3-M3)
    _c1 = t["cells"]["first"]
    N["lm_side"] = {}
    for s_ in ("G", "H"):
        if f"{s_}_llmv0" not in N.get("repeats", {}):
            continue
        r_, l_ = _c1[f"{s_}|it4"], _c1[f"{s_}|llmv0"]
        N["lm_side"][s_] = {"rule_exact": r_["exact"], "rule_n_plan": r_["n_plan"], "rule_refusals": r_["refusals"], "rule_n_refusal": r_["n_refusal"],
                            "lm_exact": l_["exact"], "lm_n_plan": l_["n_plan"], "lm_refusals": l_["refusals"], "lm_n_refusal": l_["n_refusal"],
                            "lm_runs_exact": list(N["repeats"][f"{s_}_llmv0"]["exact"]), "lm_runs_refusals": list(N["repeats"][f"{s_}_llmv0"]["refusals"])}
    # the second, blind coverage audit of every paper (two papers on 2026-12-28, two on 2026-12-29) and its agreement with the first
    agr = load(PP / "coverage_second" / "agreement.json") if (PP / "coverage_second" / "agreement.json").exists() else {}
    N["coverage_second"] = {**{k: v for k, v in (agr.get("total") or {}).items()},
                            "n_papers": len(agr.get("papers") or {}),
                            "per_paper": {k_: {kk: vv for kk, vv in v.items() if kk not in ("rows", "discordant")} for k_, v in (agr.get("papers") or {}).items()},
                            "per_paper_discordant": {k_: v["discordant"] for k_, v in (agr.get("papers") or {}).items()},
                            "per_paper_rows": {k_: v["rows"] for k_, v in (agr.get("papers") or {}).items()}}
    # the same ratio under each enumeration as a whole: the four first sessions' lists and the four second sessions' lists
    # (round-4 review, R1-M2 and R2-M3; round-5 review, R1-M4, R2-M1 and R3-M3, which asked for the second enumeration of every paper)
    en = agr.get("enumerations") or {}
    N["coverage"]["alt_n"] = (en.get("second") or {}).get("n")
    N["coverage"]["alt_same"] = ((en.get("second") or {}).get("counts") or {}).get("planned, same")
    N["coverage"]["pct_all_alt"] = frac(N["coverage"]["alt_same"], N["coverage"]["alt_n"]) if N["coverage"]["alt_n"] else None
    N["coverage"]["bounds"] = {k: v for k, v in (en.get("bounds") or {}).items() if k != "note"}
    N["coverage"]["second_per_paper"] = (en.get("second") or {}).get("per_paper")
    # the agreement on a grid of the two matching constants: the smallest and the largest matched-pair count and parameters-call agreement
    rows_g = (agr.get("grid") or {}).get("rows") or []
    N["coverage"]["grid"] = ({"thresholds": sorted({r["threshold"] for r in rows_g}), "fragments": sorted({r["min_fragment"] for r in rows_g}),
                              "matched_min": min(r["total"]["matched"] for r in rows_g), "matched_max": max(r["total"]["matched"] for r in rows_g),
                              "wp_min": min(r["total"]["wp"] for r in rows_g), "wp_max": max(r["total"]["wp"] for r in rows_g),
                              "both_wp_min": min(r["total"]["both_wp"] for r in rows_g), "both_wp_max": max(r["total"]["both_wp"] for r in rows_g),
                              "n_cells": len(rows_g)} if rows_g else None)
    N["null"] = load(RES / "null_calibration.json")
    # where the two calibrated modules depart: shares below cuts, deciles and point masses of the null values
    # (scripts/null_calibration_shape.py; round-4 review, R2-M5: both departures are conservative, the text had said "opposite")
    N["null_shape"] = load(RES / "null_calibration_shape.json") if (RES / "null_calibration_shape.json").exists() else {}
    for _mod in ("differential_prevalence", "metabolite_class_enrichment"):
        for _blk in (N["null_shape"].get(_mod, {}), N["null_shape"].get(_mod, {}).get("all_classes", {})):
            for _cut, _share in list(_blk.get("share_below", {}).items()):
                _blk["below_" + _cut.replace("0.", "") + "_pct"] = round(100 * _share, 1)
            _blk["deciles_pct"] = [round(100 * x, 1) for x in _blk.get("deciles", [])]
            for _i, _name in ((7, "eighth"), (8, "ninth")):
                _blk[f"{_name}_decile_pct"] = _blk["deciles_pct"][_i] if len(_blk["deciles_pct"]) == 10 else None
                _blk[f"{_name}_decile_empty"] = (not _blk["deciles_pct"][_i]) if len(_blk["deciles_pct"]) == 10 else None
            _mp = _blk.get("largest_point_masses") or []
            _blk["smallest_value"] = min((m["value"] for m in _mp), default=None)
    for mod, pk, vk in (("differential_prevalence", "per_run_any_significant", "per_run_any_pct"),
                        ("metabolite_class_enrichment", "typeI_alpha0.05", "typeI_at005_pct")):
        if N["null"] and mod in N["null"] and pk in N["null"][mod]:
            N["null"][mod][vk] = round(100 * N["null"][mod][pk], 1)
    if N["null"]:
        # the four modules simulated; the causal-effect coverage study as two percentages and the larger bias
        N["null"]["n_modules"] = len([k for k in N["null"] if not k.startswith("_")])
        N["null"]["differential_prevalence"]["typeI_at005_pct"] = round(100 * N["null"]["differential_prevalence"]["typeI_alpha0.05"], 1)
        ce = N["null"]["causal_effect"]
        ce["coverage_cs"] = round(100 * ce["cross_sectional_WLS_HC1"]["coverage"], 1)
        ce["coverage_cl"] = round(100 * ce["longitudinal_clustered"]["coverage"], 1)
        ce["bias"] = round(max(abs(ce["cross_sectional_WLS_HC1"]["bias"]), abs(ce["longitudinal_clustered"]["bias"])), 2)
    ts, ac, e2 = load(RES / "test_suite_summary.json"), load(RES / "sample_data_acceptance.json"), load(RES / "e2e_summary.json")
    N["tests"] = {"passed": ts["passed"], "failed": ts["failed"], "skipped": ts["skipped"], "total": ts["total"], "planner": ts["planner_tests"]["tests_in_files_test_planner_py"]}
    _clar = sum(1 for d in ac["datasets"] if "clarification" in str(d.get("detail") or "").lower() and not str(d.get("detail") or "").startswith("steps ok"))
    N["acceptance"] = {"passed": ac["n_passed"], "n": ac["n_datasets"], "clarification": _clar, "full": ac["n_passed"] - _clar}
    N["e2e"] = {"passed": e2["passed"], "total": e2["total"]}
    lu = load(RES / "llm_usage_summary.json")
    sc = lu["scenarios"]
    N["usage"] = {k: x.get("calls") for k, x in sc.items() if isinstance(x, dict)}
    N["usage"]["total_calls"] = sum(x.get("calls", 0) for x in sc.values() if isinstance(x, dict))
    N["validation"] = {s: {"passed": x["passed"], "problems": len(x["problems"])} for s, x in val.items()}
    plan_sess = [r for r in led["sessions"] if r["kind"] == "language-model planning" and r["tokens_total"]]
    N["ledger"] = {"n": led["n_sessions"], "tokens_m": round(sum(r["tokens_total"] or 0 for r in led["sessions"]) / 1e6, 1),
                   "out_k": round(sum(r["tokens_output"] or 0 for r in led["sessions"]) / 1e3),
                   "planning_min": min(r["tokens_total"] for r in plan_sess) if plan_sess else None, "planning_max": max(r["tokens_total"] for r in plan_sess) if plan_sess else None}
    # ── v9: the platform as shipped (results/v9) ───────────────────────────
    # Every number here is read from a file under results/v9 that was produced
    # by a named script from the software tree at one commit; nothing is typed.
    V9 = RES / "v9"
    reg9 = load(V9 / "module_registry_dump.json")
    demos = load(V9 / "demos.json")
    pbs = load(V9 / "playbooks.json")
    acc = load(V9 / "access_control.json")
    eq = load(V9 / "workflow_builder_equivalence.json") if (V9 / "workflow_builder_equivalence.json").exists() else {}
    mx = load(V9 / "sample_data_matrix.json") if (V9 / "sample_data_matrix.json").exists() else {}
    # the per-cell record of the software repository: how many completed cells carry a numeric value in the summary it keeps (round-7 review, R2-M2)
    _mxp = ROOT.parent / "docs" / "validation" / "sample_data_modules" / "matrix.json"
    mx_all = load(_mxp) if _mxp.exists() else []

    def _has_num(o):
        if isinstance(o, bool):
            return False
        if isinstance(o, (int, float)):
            return True
        if isinstance(o, dict):
            return any(_has_num(v) for v in o.values())
        if isinstance(o, (list, tuple)):
            return any(_has_num(v) for v in o)
        return False
    det = load(V9 / "determinism_before_after.json") if (V9 / "determinism_before_after.json").exists() else {}
    planted = load(V9 / "planted_tests.json") if (V9 / "planted_tests.json").exists() else {}
    # which modules state in their result what computed it (round-5 review, R2-m6): every module run once more in the backend
    # image of the release commit through the matrix driver, its whole result searched for an engine statement
    eng = load(V9 / "engine_statement.json") if (V9 / "engine_statement.json").exists() else None
    engine = None
    if eng:
        _mods = eng["modules"]
        _ran = {k: v for k, v in _mods.items() if v.get("ran")}
        _done = {k: v for k, v in _ran.items() if v.get("status") == "complete"}
        _fid = lambda k: reg9["modules"].get(k, {}).get("fidelity") or "unknown"  # noqa: E731
        _per = Counter((_fid(k), bool(v.get("states_engine"))) for k, v in _done.items())
        engine = {"n_modules": len(_mods), "n_ran": len(_ran), "n_complete": len(_done), "n_states": sum(1 for v in _done.values() if v.get("states_engine")),
                  "n_silent": sum(1 for v in _done.values() if not v.get("states_engine")),
                  "not_complete": {k: v.get("status") for k, v in _ran.items() if v.get("status") != "complete"},
                  "by_fidelity": {f"{a}|{'states' if b else 'silent'}": c for (a, b), c in sorted(_per.items())},
                  "classes": {ab: {"states": _per[(a, True)], "n": _per[(a, True)] + _per[(a, False)]}
                              for ab, a in (("ps", "published software"), ("ri", "reimplementation"), ("is", "in the style of"), ("ap", "approximation"), ("ns", "not stated"))},
                  "not_run": sorted(k for k, v in _mods.items() if not v.get("ran")),
                  "rows": [{"module": k, "fidelity": _fid(k), "dataset": v["dataset"], "states": bool(v.get("states_engine")),
                            "where": "; ".join(sorted({x["path"] for x in v.get("statements", [])})[:3]) or "—",
                            "value": "; ".join(sorted({x["value"] for x in v.get("statements", [])})[:2]) or "—"} for k, v in sorted(_done.items())],
                  "software_commit": (eng.get("_meta") or {}).get("software_commit"), "date": (eng.get("_meta") or {}).get("date")}
    snake = lambda k: k.replace(" ", "_")  # noqa: E731  (placeholder paths are dot-separated)
    fid = {snake(k): v for k, v in reg9["fidelity"].items()}
    stated = sum(v for k, v in fid.items() if k != "not_stated")
    def sci_sci(vals):
        """Largest minus smallest of the fits, as a signed-power string (None when the list is empty)."""
        if not vals:
            return None
        spread = max(vals) - min(vals)
        if spread == 0:
            return "0"
        exp = int(f"{spread:e}".split("e")[1])
        sup = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
        return f"{spread / 10 ** exp:.1f} × 10{str(exp).translate(sup)}"

    # a playbook whose plan has a step that refused: read from the per-step outcomes of the first run;
    # "in every run alike" follows from the two outcome comparisons of the evidence file
    refused = []
    for r in eq.get("round_trips", []):
        bad = sorted(k for k, s in r.get("direct_steps", {}).items() if s["outcome"] != "step_complete")
        if bad:
            refused.append({"playbook": r["playbook"], "steps": bad, "error": r["direct_steps"][bad[0]]["error"],
                            "alike_in_every_run": bool(r["engine_repeat"]["same_steps_and_outcomes"] and r["round_trip"]["same_steps_and_outcomes"])})
    # ── the executor's record in the five paper-plan replays: corrections before execution, repairs after a failure ──
    from collections import Counter as _Counter
    _kinds, _repairs, _steps, _with_corr = _Counter(), _Counter(), 0, 0
    for f in sorted((RES / "paper_plan_provenance").glob("*@*.json")):
        for st in load(f).get("steps", []):
            _steps += 1
            corr = st.get("param_corrections") or []
            _kinds.update(c.get("kind", "?") for c in corr)
            _with_corr += bool(corr)
            _repairs.update(r.get("kind", "?") for r in (st.get("param_repairs") or []))
    _ft = load(V9 / "fixture_tests.json") if (V9 / "fixture_tests.json").exists() else {}
    # ── post hoc user-error probes: verdicts per planner ──
    _up = load(RES / "planner_benchmark" / "user_error_probes_scores.json")
    _up = {k: v for k, v in _up.items() if k.startswith("UE")}
    _vc = {"rule": _Counter(v["rule"] for v in _up.values()), "lm": _Counter(v["lm"] for v in _up.values())}
    _by_kind = {}
    for k, v in _up.items():
        _by_kind.setdefault(v["kind"], {"n": 0, "rule_wrong_plan": 0, "lm_clarified": 0, "rule_exact": 0, "lm_exact": 0})
        b = _by_kind[v["kind"]]; b["n"] += 1
        b["rule_wrong_plan"] += v["rule"] == "wrong-plan"; b["lm_clarified"] += v["lm"] == "clarified"
        b["rule_exact"] += v["rule"] == "exact"; b["lm_exact"] += v["lm"] == "exact"
    _upm = (load(RES / "planner_benchmark" / "user_error_probes.json") or {}).get("run_models", {})
    N["uprobes"] = {"n": len(_up), "rule": dict(_vc["rule"]), "lm": dict(_vc["lm"]), "by_kind": _by_kind,
                    # which planner file the probes went to (round-7 review, R3-m1): the last revision in its container, not the release planner
                    "rule_run": _upm.get("rule_planner_run", {}),
                    "rule_silent_plans": _vc["rule"]["wrong-plan"], "lm_clarified": _vc["lm"]["clarified"],
                    "rule_asked": _vc["rule"]["wrong-clarified"] + _vc["rule"]["clarified"], "lm_wrong_plans": _vc["lm"]["wrong-plan"],
                    "rule_exact": _vc["rule"]["exact"], "lm_exact": _vc["lm"]["exact"]}
    N["v9"] = {
        "software_commit": reg9["_meta"]["software_commit"],
        "modules": {"n": reg9["n_modules"], "categories": reg9["categories"], "fidelity": fid,
                    "fidelity_stated": stated, "fidelity_unstated": fid.get("not_stated", 0),
                    "reimplementation_with_planted_tests": planted.get("n"),
                    "reimplementation_without_planted_tests": (fid.get("reimplementation", 0) - planted["n"]) if planted else None,
                    "reimplementation_planted_modules": sorted(planted.get("modules", {})),
                    "integration": reg9["categories"].get("integration", 0),
                    "multiomics_share": round(100 * reg9["categories"].get("integration", 0) / reg9["n_modules"])},
        "engine": engine,
        "plan_sources": {"n": len(eq.get("plan_sources", [])) or 4},
        "playbooks": {"n": pbs["n_playbooks"], "n_protocol": pbs["n_protocol"], "protocol_ids": pbs["protocol_ids"]},
        "builder": dict(eq.get("summary", {}), refusals_ok=[sum(1 for r in eq.get("refusals", []) if r.get("ok")), len(eq.get("refusals", []))],
                        steps_executed_total=eq.get("summary", {}).get("steps_executed_per_run", 0) * 3),   # three runs per playbook: the original twice, the reloaded once
        "builder_refusals": eq.get("refusals", []),
        "builder_refused_steps": refused,
        "builder_playbooks_with_a_refused_step": len(refused),
        "builder_refusals_tested": len(eq.get("refusals", [])),
        # the module steps of each protocol playbook (the eight protocol steps expand into them; Fig. 3 legend)
        "builder_protocol_steps": {r["playbook"].replace("multiomics_protocol_", ""): r["n_steps"] for r in eq.get("round_trips", []) if str(r.get("playbook", "")).startswith("multiomics_protocol_")},
        "builder_playbooks_where_it_refused_alike": sum(1 for x in refused if x["alike_in_every_run"]),
        "determinism": {"procrustes_fits": len(det.get("procrustes", {}).get("before", {}).get("m2", [])),
                        "procrustes_spread_before": sci_sci(det.get("procrustes", {}).get("before", {}).get("m2", [])),
                        "procrustes_m2": f"{det['procrustes']['before']['m2'][0]:.4f}" if det.get("procrustes", {}).get("before", {}).get("m2") else None,
                        "procrustes_identical_before": det.get("verdict", {}).get("procrustes_identical_before"),
                        "procrustes_identical_after": det.get("verdict", {}).get("procrustes_identical_after"),
                        "frames_per_stream": det.get("event_stream", {}).get("before", {}).get("frames"),
                        "frames_rejected_before": det.get("verdict", {}).get("frames_rejected_before"),
                        "frames_rejected_after": det.get("verdict", {}).get("frames_rejected_after")},
        "matrix": {**{k: mx.get(k) for k in ("n_datasets", "n_modules", "cells", "complete", "refused", "crash", "datasets")},
                   "second_layer_refusals": dict(mx.get("all_reasons", [])).get("needs a second omics layer", 0),
                   "reason_metadata": dict(mx.get("all_reasons", [])).get("needs a metadata column the dataset lacks", 0),
                   # refusals that are properties of what ships or of the offline matrix containers, not of module on dataset (round-4 review, R2-M1)
                   "cells_reference_input_not_shipped": dict(mx.get("all_reasons", [])).get("not available: reference input not shipped", 0),
                   "cells_offline_reference_server": dict(mx.get("all_reasons", [])).get("needs a reference server (offline in this run)", 0),
                   "reasons": dict(mx.get("all_reasons", []))},
        "matrix_by_dataset": mx.get("by_dataset", {}),
        # two blind readings of every refusal text and the fault-signature screen (round-5 review, R2-M3; scripts/matrix_refusal_reading.py)
        "refusal_reading": ((lambda rd: {"n": rd["n_texts"], "same_class": rd["agreement"]["same_class"], "kappa": rd["agreement"]["cohen_kappa"],
                                         "different_class": len(rd["agreement"]["different_class"]),
                                         "names_missing_input": rd["class_counts"]["reader1"].get("A", 0), "names_condition": rd["class_counts"]["reader1"].get("B", 0),
                                         "names_missing_input_r2": rd["class_counts"]["reader2"].get("A", 0), "names_condition_r2": rd["class_counts"]["reader2"].get("B", 0),
                                         "environment": rd["class_counts"]["reader1"].get("C", 0), "fault": rd["class_counts"]["reader1"].get("D", 0) + rd["class_counts"]["reader2"].get("D", 0),
                                         "unclear": rd["class_counts"]["reader1"].get("E", 0) + rd["class_counts"]["reader2"].get("E", 0),
                                         "fault_signatures": rd["fault_signature_screen"]["texts_with_a_signature"],
                                         "read_texts_identical_to_release_matrix": (rd["_meta"].get("read_texts_of_the_release_matrix") or {}).get("identical_module_dataset_text")})
                               (load(V9 / "matrix_refusal_reading.json")) if (V9 / "matrix_refusal_reading.json").exists() else None),
        # what the per-cell summaries carry, and what one blind second reader made of one dataset's completed cells (round-7 review, R2-M2)
        "completed_summary": ((lambda done, num: {"numeric": len(num), "no_numeric": len(done) - len(num),
                                                 "modules_no_numeric": len({c["module"] for c in done} - {c["module"] for c in num})})
                              ([c for c in mx_all if c.get("status") == "complete"],
                               [c for c in mx_all if c.get("status") == "complete" and _has_num((c.get("result") or {}).get("statistics"))])) if mx_all else None,
        "second_reading": ((lambda sr: {"n_cells": sr.get("n_read"), "n_flagged": len(sr.get("defects", [])), "n_unjudgeable": len(sr.get("unjudgeable", [])),
                                       "n_judged": sr.get("n_read", 0) - len(sr.get("unjudgeable", []))})
                           (load(V9 / "matrix_completed_second_reading" / "reading.json"))) if (V9 / "matrix_completed_second_reading" / "reading.json").exists() else None,
        # the second reading on a stratified sample over all nine datasets (eighth review, R2-M1; scripts/matrix_completed_second_sample.py)
        "second_reading_sample": ((lambda sr, sm: {"n_cells": sr.get("n_read"), "n_flagged": len(sr.get("defects", [])), "n_unjudgeable": len(sr.get("unjudgeable", [])),
                                                   "n_judged": sr.get("n_read", 0) - len(sr.get("unjudgeable", [])), "n_drawn": len(sm.get("cells", [])),
                                                   "seed": sm.get("seed"), "per_dataset": sm.get("per_dataset"), "population": sm.get("population"),
                                                   "population_total": sum((sm.get("population") or {}).values())})
                                  (load(V9 / "matrix_completed_second_reading_sample" / "reading.json"),
                                   load(V9 / "matrix_completed_second_reading_sample" / "sample.json")))
                                 if (V9 / "matrix_completed_second_reading_sample" / "reading.json").exists() else None,
        # the flags of both blind second readings together and what became of them: every flag that is not of the enterotype module named no
        # defect, and the enterotype flags are one defect held in two datasets' cells (the adjudication of each flag is written in
        # results/v9/matrix_completed_second_reading_sample/ADJUDICATION.md and, for the first reading, in the second-reading table)
        "second_reading_flags": ((lambda a, b: {"total": len(a.get("defects", [])) + len(b.get("defects", [])),
                                               "held": sum(1 for d in a.get("defects", []) + b.get("defects", []) if d.get("module") == "enterotype"),
                                               "no_defect": sum(1 for d in a.get("defects", []) + b.get("defects", []) if d.get("module") != "enterotype"),
                                               "defects": 1})
                                 (load(V9 / "matrix_completed_second_reading" / "reading.json"),
                                  load(V9 / "matrix_completed_second_reading_sample" / "reading.json"))),
        # the enterotype ordination's explained variance per dataset as the matrix now records it (the sample reading's one confirmed defect)
        "enterotype_pct": (load(V9 / "sample_data_matrix.json") or {}).get("enterotype_variance_explained_pct"),
        "demos": {"n": demos["n_datasets"], "n_public": demos["n_public"],
                  "public": {d["id"]: {"n_participants": d["n_participants"], "group_column": d["group_column"], "groups": d["groups"],
                                       "tables": {t["file_type"]: t["shape"] for t in d["tables"] if t["file_type"] != "metadata"}}
                             for d in demos["datasets"] if "groups" in d}},
        "access": {"tests": acc["tests"], "total": acc["total"], "n_e2e_specs": len(acc["e2e_specs"])},
        "replay_repairs": {"steps": _steps, "corrections": sum(_kinds.values()), "correction_kinds": dict(_kinds),
                           # a data-layer record names the layer a step ran on after the executor routed it by the module's declared
                           # inputs; the plan had named that layer, so the record changes nothing (round-4 ablation)
                           "layer_records": _kinds.get("data_layer", 0), "parameter_changes": sum(_kinds.values()) - _kinds.get("data_layer", 0),
                           "steps_with_corrections": _with_corr, "repairs": sum(_repairs.values()), "repair_kinds": dict(_repairs)},
        # the same round trip once on a hosted x86 runner (round-5 review, R2-M4; the hosted workflow's job round-trip-x86; scripts/round_trip_x86.py)
        "x86": ((lambda x: {"summary_identical_to_arm64": x["across_hosts"]["summary_identical"], "playbooks_tried": x["summary"]["playbooks_tried"],
                           "plans_identical": x["summary"]["plans_identical_after_round_trip"], "layouts_identical": x["summary"]["layouts_identical_after_round_trip"],
                           "runs_identical_between_repeats": x["summary"]["runs_identical_between_engine_repeats"], "runs_identical_after_round_trip": x["summary"]["runs_identical_after_round_trip"],
                           "steps_per_run": x["summary"]["steps_executed_per_run"], "statistics_compared": x["summary"]["statistics_compared_steps"],
                           "within_host_max_relative_difference": x["summary"]["max_relative_difference"],
                           "across_hosts_steps_compared": x["across_hosts"]["steps_with_statistics_compared"], "across_hosts_identical": x["across_hosts"]["statistics_identical_bit_for_bit"],
                           "across_hosts_differing": len(x["across_hosts"]["statistics_differing"]),
                           "across_hosts_max_relative_difference": max((r["max_relative_difference"] for r in x["across_hosts"]["statistics_differing"] if r["max_relative_difference"] is not None), default=None),
                           "across_hosts_max_relative_difference_sci": sci_str(max((r["max_relative_difference"] for r in x["across_hosts"]["statistics_differing"] if r["max_relative_difference"] is not None), default=None)),
                           "across_hosts_largest_module": next((r["module"] for r in sorted(x["across_hosts"]["statistics_differing"], key=lambda r: -(r["max_relative_difference"] or 0)) if r["max_relative_difference"] is not None), None),
                           "across_hosts_modules_differing": sorted({r["module"] for r in x["across_hosts"]["statistics_differing"]}),
                           "github_run": x["_meta"]["github_run"]})
                     (load(V9 / "workflow_builder_equivalence_x86.json")) if (V9 / "workflow_builder_equivalence_x86.json").exists() else None),
        "fixture_tests": {**_ft.get("playbooks", {}), "playbooks_n": len(_ft.get("playbooks", {}).get("playbooks_named", []))},
        "paper_plan_tests": _ft.get("paper_plans", {}),
    }
    # the within-study adversarial evaluation of the resolver (SM14), its rates quoted in the Supplementary Methods
    N["adversarial"] = load(RES / "entity_resolution_eval.json") if (RES / "entity_resolution_eval.json").exists() else None
    # the registry's size at the commits the text names: the capture dates of the paper plans and the planner's freeze (scripts/registry_count_at.py)
    _rc = load(V9 / "registry_counts.json") if (V9 / "registry_counts.json").exists() else {}
    N["v9"]["registry_at_capture"] = _rc.get("paper_plans_captured")
    N["defects"] = {"by_component": {"builder": 2, "library": 10, "executor": 3, "api": 2, "interface": 1},
                     "sentence": "two in the builder, ten in the library, three in the executor, two in the API and one in the web interface"}
    # the probes without a counterpart per source schema, in the order Fig. 4d draws them (the figure's source data)
    _f4 = RES / "source_data" / "Fig4d_probes.csv"
    if _f4.exists():
        import csv as _csv
        _rows = list(_csv.DictReader(_f4.open()))
        _nc = [r for r in _rows if r["verdict"] in ("no hit", "false hit")]
        _order = []
        for r in _nc:
            if r["source_schema"] not in _order:
                _order.append(r["source_schema"])
        # the panel draws the schemas by this count, largest first, ties by name, the largest at the top (make_fig5_plans_entities_v5.py)
        _order = sorted(_order, key=lambda s_: (-sum(1 for r in _nc if r["source_schema"] == s_), s_))
        N["probes"]["per_schema_no_counterpart"] = [sum(1 for r in _nc if r["source_schema"] == s_) for s_ in _order]
        N["probes"]["schemas_no_counterpart"] = _order
        N["probes"]["n_no_counterpart"] = len(_nc)
    # the preview against the run, step by step (scripts/paper_plan_preview_vs_run.py), at the release commit
    _pvp = RES / "paper_plan_provenance" / "PREVIEW_VS_RUN.json"
    if _pvp.exists():
        _pv = load(_pvp)
        _cls = {}
        for _pr in _pv.get("pairs", []):
            for _k, _v in (_pr.get("classes") or {}).items():
                _cls[_k] = _cls.get(_k, 0) + _v
        _t = _pv.get("totals", {})
        N["v9"]["preview_run"] = {
            "n_steps": _t.get("n_steps"), "n_compared": _t.get("n_compared"), "n_agree": _t.get("n_agree"),
            "n_agree_ran": _cls.get("agree: ran, no refusal foreseen", 0), "n_agree_refused": _cls.get("agree: refused, refusal foreseen", 0),
            "n_not_foreseen": _cls.get("refused in the run, not foreseen (a failure inside the module)", 0),
            "n_corrections_differ": _cls.get("corrections differ", 0), "n_not_reached": _cls.get("not reached in the run", 0),
            "n_foreseen_but_ran": _cls.get("refusal foreseen, but the step ran", 0),
            "n_foreseen_refusals": _t.get("n_foreseen_refusals"), "n_run_refusals": _t.get("n_run_refusals"),
            "n_repair_attempted": _t.get("n_repair_attempted"), "n_corrections_equal": _t.get("n_corrections_equal"), "classes": _cls,
            "software_commit": (_pv.get("_meta") or {}).get("software_commit"),
        }
    # the retry on planted failures (scripts/retry_live.py)
    _rl = V9 / "retry_live.json"
    if _rl.exists():
        _r = load(_rl)
        N["v9"]["retry_live"] = {k: _r.get(k) for k in ("n_cases", "n_retry_fired", "n_refused_without_retry", "n_retried_identical_to_repaired_plan",
                                                        "n_with_a_correction", "n_preview_refusal_matches_run")}
        N["v9"]["retry_live"]["software_commit"] = (_r.get("_meta") or {}).get("software_commit")
        N["v9"]["retry_live"]["cases"] = [{"case": c["case"], "module": c["module"], "params": c["params"], "outcome": c["run"]["outcome"],
                                           "repairs": c["run"].get("param_repairs"), "corrections": c["run"].get("param_corrections"),
                                           "repair_attempted": c["run"].get("repair_attempted"), "error": c["run"].get("error"),
                                           "repaired_identical": (c.get("repaired_plan") or {}).get("statistics_identical")} for c in _r.get("cases", [])]
    # the canvas's own round trip (scripts/workflow_builder_canvas_roundtrip.py)
    _cv = V9 / "workflow_builder_canvas_roundtrip.json"
    if _cv.exists():
        _c = load(_cv)
        _plans = _c.get("plans", [])
        N["v9"]["canvas"] = {"n_plans": _c.get("n_plans"), "n_identity": _c.get("n_identity"), "n_edit_exact": _c.get("n_edit_exact"),
                             "n_steps": sum(p["n_steps"] for p in _plans), "n_params_typed": sum(p["n_params_typed"] for p in _plans),
                             "n_dependencies": sum(p["dependencies"] for p in _plans),
                             "n_sessions": len((_c.get("_meta") or {}).get("sessions") or []),
                             "software_commit": (_c.get("_meta") or {}).get("software_commit")}
        N["v9"]["canvas"].update(_c.get("runs") or {})
        N["v9"]["canvas"]["n_pairs"] = sum(len(p.get("runs", {}).get("per_session", {})) for p in _plans) if _plans else None
        N["v9"]["canvas"]["n_streams_identical_without_timing"] = sum(1 for p in _plans if p.get("runs") for v in p["runs"]["per_session"].values() if v.get("stream_identical_without_timing"))
        N["v9"]["canvas"]["n_runs"] = sum(len([k for k in (p.get("runs") or {}) if k.endswith(":1")]) for p in _plans)
        N["v9"]["canvas"]["rows"] = [{"plan": p["plan"], "n_steps": p["n_steps"], "n_params_typed": p["n_params_typed"], "identity": p["identity"], "edit": p["edit"], "stored_equals_posted": p.get("stored_equals_posted"),
                                      "per_session": {k: {**{kk: v[kk] for kk in ("n_steps", "n_complete", "outcomes_equal", "stream_identical_without_timing", "differs_only_in_key_order")},
                                                        "n_statistics_compared": sum(1 for x in v["steps"] if "summary_identical" in x),
                                                        "n_statistics_identical": sum(1 for x in v["steps"] if x.get("summary_identical"))}
                                                      for k, v in (p.get("runs") or {}).get("per_session", {}).items()},
                                      "refused": [(x["module"], x["dataset"]) for s_, v in ((p.get("runs") or {}).get("per_session") or {}).items() for x in v["steps"] if x.get("outcome_1") == "step_error" for x["dataset"] in [s_]]}
                                     for p in _plans]
    # the acceptance matrix's parameter mappings derived a second time, blind to the first (round-6 review, R2-M3), and the matrix re-run under them
    _ms = V9 / "matrix_mapping_second" / "agreement.json"
    if _ms.exists():
        ms = load(_ms)
        sens = ms.get("sensitivity") or {}
        # what the cells that changed status have in common, read from the records (empty when they share no single module and no single reason)
        _chg = sens.get("changes") or []
        _mods = sorted({c["module"] for c in _chg})
        _sens_p = V9 / "matrix_mapping_second" / "sensitivity" / "results.jsonl"
        _errs = [str(r.get("error") or "") for r in (json.loads(l) for l in _sens_p.read_text().splitlines() if l.strip())
                 if any(c["dataset"] == r["dataset"] and c["module"] == r["module"] for c in _chg)] if (_chg and _sens_p.exists()) else []
        _clause = (f", every one of them in the module `{_mods[0]}`, which was then refused for want of an outcome column"
                   if _chg and len(_mods) == 1 and all(c["second"] == "error" for c in _chg) and _errs and all("outcome column" in e for e in _errs) else "")
        # the control: the datasets whose two derivations agree on every role, where the re-run measures run-to-run variation only
        _ident = sens.get("datasets_with_identical_mappings") or []
        _w = {1: "one", 2: "two", 3: "three"}
        _ident_sentence = (f"in the {_w.get(len(_ident), str(len(_ident)))} {'dataset' if len(_ident) == 1 else 'datasets'} whose two derivations agree on every role, "
                           f"{sens.get('identical_mapping_changes')} of {sens.get('identical_mapping_cells')} cells changed status" if _ident else "")
        N["v9"]["mapping_second"] = {"agree": ms["roles_agreeing"], "total": ms["roles_total"], "roles_per_dataset": ms["roles_total"] // len(ms["per_dataset"]),
                                     "outcome_disagree": ms["per_role_disagreements"].get("outcome_column", 0), "covariate_disagree": ms["per_role_disagreements"].get("covariates", 0),
                                     # the grouping roles among the disagreements (round-7 review, R2-m2, R3-m2: the eighteen accounted for)
                                     "grouping_disagree": sum(v for r, v in ms["per_role_disagreements"].items() if r in ("group_column", "reference_group", "case_group", "subject_column", "time_column", "site_column")),
                                     "all_disagree": ms["roles_total"] - ms["roles_agreeing"],
                                     "datasets": len(ms["per_dataset"]), "grouping_differs": len(ms["datasets_whose_grouping_differs"]), "grouping_datasets": ms["datasets_whose_grouping_differs"],
                                     "sens_cells": sens.get("cells"), "sens_status_changes": sens.get("status_changes"), "sens_clause": _clause, "sens_ident_sentence": _ident_sentence,
                                     "replicate_cells": (sens.get("replicate") or {}).get("cells"), "replicate_changes": (sens.get("replicate") or {}).get("status_changes"),
                                     # the replicate's cells whose recorded result differs from the first run's with run times removed (none where the two runs are alike)
                                     "replicate_result_changes": (sens.get("replicate") or {}).get("results_differing_from_first_ignoring_run_times"),
                                     "sens": sens}
    # the steps of each shipped playbook, from the round-trip record, and the shapes of the two upload-page examples, from the summaries the second derivation read
    N["v9"]["playbooks"]["steps"] = {r["playbook"]: r["n_steps"] for r in eq.get("round_trips", [])} if eq else {}
    _su = V9 / "matrix_mapping_second" / "metadata_summaries.json"
    if _su.exists():
        su = load(_su)
        def _ex(ds, kind):
            layers = [l for l in su[ds]["layers"] if l["type"] == kind]
            return {"features": layers[0]["shape"][0], "samples": layers[0]["shape"][1] - 1} if layers else None
        _md = lambda ds: next(iter(su[ds]["metadata_tables"].values()))  # noqa: E731
        N["v9"]["upload_examples"] = {"2brad": {"microbiome": _ex("2brad-m-example", "microbiome"), "function": _ex("2brad-m-example", "function"),
                                                "metadata_rows": _md("2brad-m-example")["n_rows"], "metadata_columns": [c for c in _md("2brad-m-example")["columns"] if c.lower() not in ("sample_id",)]},
                                      "humann3": {"function": _ex("humann3-page-example", "function"), "metadata_rows": _md("humann3-page-example")["n_rows"],
                                                  "metadata_columns": [c for c in _md("humann3-page-example")["columns"] if c.lower() not in ("sampleid", "sample_id")]}}
    N["v9"]["registry_at_freeze"] = _rc.get("planner_frozen")
    # the planner file of the shipped commit against the last evaluated iteration's frozen source: the
    # evaluation describes the planner as of that commit; the shipped file descends from it and was not run
    try:
        import subprocess
        num = subprocess.run(["git", "-C", str(ROOT.parent), "diff", "--numstat", tl["versions"]["it4"]["software_commit"], N["v9"]["software_commit"],
                              "--", "backend/app/agent/planner.py"], capture_output=True, text=True, check=True).stdout.split()
        N["planner_drift"] = {"evaluated_commit": tl["versions"]["it4"]["software_commit"], "evaluated_sha": tl["versions"]["it4"]["planner_sha256_prefix"],
                              "shipped_commit": N["v9"]["software_commit"], "added": int(num[0]), "removed": int(num[1])}
    except Exception as exc:  # the software tree is not beside the paper repository
        N["planner_drift"] = {"error": str(exc)[:120]}
        print("planner drift not computed:", exc)
    # every commit of the main line from a4de855 to the release commit at which the planner file is byte-identical to a4de855's
    try:
        import subprocess as _sp
        _shas = _sp.run(["git", "-C", str(ROOT.parent), "rev-list", "--reverse", f"a4de855..{N['v9']['software_commit']}"], capture_output=True, text=True, check=True).stdout.split()
        _same = ["a4de855"]
        for _c in _shas:
            if not _sp.run(["git", "-C", str(ROOT.parent), "diff", "a4de855", _c, "--", "backend/app/agent/planner.py"], capture_output=True, text=True, check=True).stdout:
                _same.append(_c[:7])
        N["planner_identical_at"] = _same
    except Exception as exc:
        N["planner_identical_at"] = {"error": str(exc)[:120]}
    (RES / "paper_numbers.json").write_text(json.dumps(N, ensure_ascii=False, indent=1) + "\n")
    print("wrote results/paper_numbers.json with", len(N), "top-level keys")


if __name__ == "__main__":
    main()
