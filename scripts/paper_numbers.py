"""Every number the manuscript quotes, computed from the frozen files.

Prints a readable sheet and writes results/paper_numbers.json. The text of
the manuscript is written from this sheet, and scripts/check_claims.py
verifies that every quoted figure still matches it.

Usage:  python3 scripts/paper_numbers.py
"""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "results"
PB = RES / "planner_benchmark"
RA = PB / "reference_adjudication"
VERSIONS = ["base", "it1", "it2", "it3", "it4"]
PLANNERS = VERSIONS + ["llmv0"]
NAME = {"base": "baseline", "it1": "iter1", "it2": "iter2", "it3": "iter3", "it4": "iter4 (shipped)", "llmv0": "LM"}


def load(p: Path):
    return json.loads(p.read_text()) if p.exists() else None


def main() -> None:
    out = {}
    t = load(PB / "transfer_analysis.json")
    ra = load(RA / "summary.json")
    tl = load(PB / "blinding_timeline.json")
    sets = sorted({k.split("|")[0] for k in t["cells"]["first"]})
    assert set(sets) <= set(tl["sets"]), "run scripts/heldout_timeline.py first"
    tag = {(c["set"], c["version"]): c["tag"] for c in tl["cells"]}
    items = {s: load(PB / f"heldout_{s.lower()}_items.json")["items"] for s in sets}
    lookup = {s: {it["id"]: it for it in items[s]} for s in sets}
    papers = {s: items[s][0].get("papers") or [] for s in sets}
    paper_of = {s: {it["id"]: (it.get("paper") or (it.get("provenance") or {}).get("source") or "single") for it in items[s]} for s in sets}
    print("=" * 100, "\nSETS")
    comp = {}
    for s in sets:
        c = Counter()
        for it in items[s]:
            ctx = it["ctx"]
            files = "+".join(sorted(f.split("_")[0] for f in ctx["files"] if "metadata" not in f))
            c[ctx.get("available_data") or ("two-omics" if files == "metabolome+microbiome" else ("microbiome" if files == "microbiome" else ("metabolome" if files == "metabolome" else "empty")))] += 1
        comp[s] = {"items": len(items[s]), "plan": sum(1 for i in items[s] if i.get("ref")), "refusal": sum(1 for i in items[s] if i.get("expect_refusal")),
                   "lang": dict(Counter(i.get("lang") for i in items[s])), "sessions": dict(c), "papers": len(set(paper_of[s].values())),
                   "tier": dict(Counter(i.get("tier") for i in items[s]))}
        print(s, comp[s])
    tot = {"items": sum(c["items"] for c in comp.values()), "plan": sum(c["plan"] for c in comp.values()), "refusal": sum(c["refusal"] for c in comp.values()),
           "papers": sum(c["papers"] for c in comp.values()), "en": sum(c["lang"].get("en", 0) for c in comp.values()), "zh": sum(c["lang"].get("zh", 0) for c in comp.values())}
    sess = Counter()
    for c in comp.values():
        sess.update(c["sessions"])
    print("TOTAL", tot, "sessions", dict(sess))
    out["sets"] = {"per_set": comp, "total": tot, "sessions": dict(sess)}

    print("=" * 100, "\nCELLS (first labels): exact/n ; refusals/n [Wilson]")
    for s in sets:
        print(s, " | ".join(f"{v}: {t['cells']['first'][f'{s}|{v}']['exact']}/{t['cells']['first'][f'{s}|{v}']['n_plan']}; "
                              f"{t['cells']['first'][f'{s}|{v}']['refusals']}/{t['cells']['first'][f'{s}|{v}']['n_refusal']} {t['status'][f'{s}|{v}']}" for v in PLANNERS if f"{s}|{v}" in t["cells"]["first"]))
    out["cells_first"] = t["cells"]["first"]
    out["cells_v2"] = t["cells"].get("v2", {})

    print("=" * 100, "\nITERATIONS on their repair source")
    for k, e in t["transfer"]["first"].items():
        src = e["sets"][e["repair_source"]]
        b, sb = e["blind_pool"], e["strict_blind_pool"]
        print(f"{k} (from {e['from']}; source {e['repair_source']}): refusals {src['refusals_before']}->{src['refusals_after']} of {src['n_refusal']} "
              f"({src['refusal_points']} pts; open {src['open_refusal_failures_before']}, fixed {len(src['refusal_gained'])}); exact {src['exact_before']}->{src['exact_after']} of {src['n_plan']}")
        print(f"   strict blind {sb['sets']}: refusals +{sb['refusal_gained']}/-{sb['refusal_lost']} (open {sb['open_refusal_failures_before']}, fixed {sb['open_fixed']} = "
              f"{100 * sb['open_fixed'] / max(1, sb['open_refusal_failures_before']):.0f}%); exact {sb['exact_delta']:+d} of {sb['n_plan']}")
        print(f"   every blind status {b['sets']}: refusals +{b['refusal_gained']}/-{b['refusal_lost']} (open {b['open_refusal_failures_before']}, fixed {b['open_fixed']} = "
              f"{100 * b['open_fixed'] / max(1, b['open_refusal_failures_before']):.0f}%); exact {b['exact_delta']:+d} of {b['n_plan']}")
        for s, d in e["sets"].items():
            print(f"      {s} [{d['status']}]: ref +{len(d['refusal_gained'])}/-{len(d['refusal_lost'])} (open {d['open_refusal_failures_before']}); exact +{len(d['exact_gained'])}/-{len(d['exact_lost'])}"
                  + (f" prereg: {d['preregistered']}" if d.get("preregistered") else ""))
    out["transfer_first"] = t["transfer"]["first"]
    out["transfer_v2"] = t["transfer"].get("v2", {})

    print("=" * 100, "\nPOOLS")
    for name, p in t["pools"].items():
        for v, r in p["versions"].items():
            print(f"{name:45} {v:6} sets {','.join(p['sets']):10} papers {r['n_papers']:3}  exact {r['plan']['k']}/{r['plan']['n']} {r['plan']['cluster_bootstrap95']} {r['plan']['wilson']}  "
                  f"refusals {r['refusal']['k']}/{r['refusal']['n']} {r['refusal']['cluster_bootstrap95']} {r['refusal']['wilson']}")
    out["pools"] = t["pools"]

    blind_all = [s for s in sets if all(t["status"].get(f"{s}|{v}") == "blind" for v in VERSIONS)]
    print("sets blind to every rule-planner version:", blind_all)
    out["blind_to_every_version"] = blind_all

    print("=" * 100, "\nCUMULATIVE REPAIR: shipped against baseline, item level")
    rows = {s: {v: {r["item_id"]: r for r in load(PB / f"heldout_{s}_{tag[(s, v)]}_rule.json")} for v in VERSIONS} for s in sets}
    cum = {}
    for group, ss in [("pooled " + "+".join(blind_all), blind_all)] + [(s, [s]) for s in blind_all]:
        plan = [i for s in ss for i in lookup[s] if lookup[s][i].get("ref")]
        ref = [i for s in ss for i in lookup[s] if lookup[s][i].get("expect_refusal")]
        own = {i: s for s in ss for i in lookup[s]}
        d = {v: {"exact": sum(1 for i in plan if rows[own[i]][v][i]["ok"]), "n_plan": len(plan),
                 "refusals": sum(1 for i in ref if rows[own[i]][v][i]["ok"]), "n_refusal": len(ref)} for v in VERSIONS}
        ok = lambda v, i: rows[own[i]][v][i]["ok"]
        cum[group] = {"per_version": d,
                      "exact_gained": [i for i in plan if ok("it4", i) and not ok("base", i)], "exact_lost": [i for i in plan if ok("base", i) and not ok("it4", i)],
                      "refusal_gained": [i for i in ref if ok("it4", i) and not ok("base", i)], "refusal_lost": [i for i in ref if ok("base", i) and not ok("it4", i)]}
        print(group, {v: (x["exact"], x["n_plan"], x["refusals"], x["n_refusal"]) for v, x in d.items()},
              f"shipped against baseline: exact +{len(cum[group]['exact_gained'])}/-{len(cum[group]['exact_lost'])} refusals +{len(cum[group]['refusal_gained'])}/-{len(cum[group]['refusal_lost'])}")
    out["cumulative"] = cum

    if ra:
        print("=" * 100, "\nRE-LABELLING")
        S = ra["sets"]
        n = sum(x["n_items"] for x in S.values())
        agg = {k: sum(x["agreement"][k] for x in S.values()) for k in next(iter(S.values()))["agreement"] if k.startswith(("decision_", "full_"))}
        print("items", n, agg, "kappa r1-r2 by set", {s: x["agreement"]["kappa_decision_r1_r2"] for s, x in S.items()},
              "changed", sum(x["n_changed_from_first"] for x in S.values()), "unresolved", sum(x["n_unresolved"] for x in S.values()), "disputed", sum(x["n_disputed"] for x in S.values()))
        print("v2 plan/refusal per set", {s: x["v2_labels"] for s, x in S.items()})
        for group, ss in (("every set", list(S)), ("blind to every version", [s for s in S if s in blind_all])):
            for key in ("first", "v2", "first_minus_disputed", "v2_minus_disputed"):
                line = []
                for v in PLANNERS:
                    if all(f"{s}_{v}|{key}" in ra["runs"] for s in ss):
                        e = sum(ra["runs"][f"{s}_{v}|{key}"]["exact"] for s in ss); en = sum(ra["runs"][f"{s}_{v}|{key}"]["n_exact"] for s in ss)
                        r_ = sum(ra["runs"][f"{s}_{v}|{key}"]["refusals"] for s in ss); rn = sum(ra["runs"][f"{s}_{v}|{key}"]["n_refusals"] for s in ss)
                        line.append(f"{v} {e}/{en};{r_}/{rn}")
                print(f"   {group:26} {key:22} " + "  ".join(line))
        out["relabel"] = {"n": n, "agreement": agg, "changed": sum(x["n_changed_from_first"] for x in S.values()),
                          "unresolved": sum(x["n_unresolved"] for x in S.values()), "disputed": sum(x["n_disputed"] for x in S.values()),
                          "v2": {s: x["v2_labels"] for s, x in S.items()}, "runs": ra["runs"]}

    ps = load(PB / "llm_planner" / "production_simulation_summary.json")
    if ps:
        print("=" * 100, "\nPRODUCTION-LIKE SIMULATION")
        for k, x in ps.items():
            print(f"   {k:7} handed {x['handed_to_model']:3} -> exact {x['exact']}/{x['n_plan']}, refusals {x['refusals']}/{x['n_refusal']}")
        out["prodsim"] = ps

    print("=" * 100, "\nSTRATA (first labels)")
    for key, d in t["strata"]["first"].items():
        if key.split("|")[0] in blind_all or key.startswith(("E|", "F|")):
            print(f"   {key:22} plan {d['plan'][0]}/{d['plan'][1]} refusals {d['refusal'][0]}/{d['refusal'][1]}")
    out["strata_first"] = t["strata"]["first"]

    print("=" * 100, "\nTAXONOMY of the shipped planner (fixed rule)")
    tax = {}
    for s in sets:
        f = PB / f"heldout_{s}_{tag[(s, 'it4')]}_taxonomy.json"
        if f.exists():
            x = load(f)
            tax[s] = x["class_counts"]
            print(f"   {s}: {x['n_failures']} failures: {x['class_counts']}")
    out["taxonomy_shipped"] = tax

    print("=" * 100, "\nTIMELINE")
    print("frozen", tl["frozen_at"])
    for s in sets:
        print("  ", s, {k: v["time"] for k, v in tl["sets"][s].items()}, "first run committed", tl["first_run_of_any_version"][s]["time"])
    out["timeline"] = tl

    other = {"entities": load(RES / "paper_plan_provenance" / "entities_table.json")["totals"] if (RES / "paper_plan_provenance" / "entities_table.json").exists() else None,
             "coverage": load(RES / "paper_plan_provenance" / "coverage_summary.json")["totals"] if (RES / "paper_plan_provenance" / "coverage_summary.json").exists() else None,
             "probes": load(RES / "entity_cross_study_probes.json")["summary"] if (RES / "entity_cross_study_probes.json").exists() else None}
    print("=" * 100, "\nOTHER", json.dumps(other)[:1500])
    out["other"] = other
    (RES / "paper_numbers.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print("\nwrote results/paper_numbers.json")


if __name__ == "__main__":
    main()
