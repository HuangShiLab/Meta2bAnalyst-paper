"""Check every machine-checkable claim of the manuscript against the frozen evidence.

The registry is results/claim_evidence_matrix.json. For each claim listed
below the number is recomputed from the files under results/ and compared with
the value the manuscript states; a difference fails the run. Headline numbers
are also looked up as strings in the built manuscript, so that a number can
not drift between the evidence and the text. Claims marked user_gated are
listed, not checked.

Usage:  python3 scripts/check_claims.py      (after scripts/build_manuscript.py)
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "results"
PB = R / "planner_benchmark"
MS = ROOT / "manuscript" / "meta2banalyst_manuscript_numbered.md"

failures: list = []
passed = 0


def load(p: Path):
    return json.loads(p.read_text())


def eq(claim, what, got, want):
    global passed
    if got == want:
        passed += 1
    else:
        failures.append(f"{claim}: {what}: manuscript says {want!r}, evidence gives {got!r}")


def close(claim, what, got, want, tol=0.0006):
    if abs(got - want) <= tol:
        globals()["passed"] += 1
    else:
        failures.append(f"{claim}: {what}: manuscript says {want!r}, evidence gives {got!r}")


def cell(set_, run):
    a = load(PB / f"heldout_{set_}_{run}_aggregate.json")
    return (f"{a['exact_items']}/{a['n_module_items']}", f"{a['refusals_correct']}/{a['refusals_total']}")


def main() -> int:
    matrix = load(R / "claim_evidence_matrix.json")
    ids = {c["id"] for c in matrix["claims"]}
    text = MS.read_text()
    plain = re.sub(r"\s+", " ", text)

    reg = load(R / "module_registry_dump.json")
    eq("C01", "modules", reg["n_modules"], 66)
    cats = Counter(m["category"] for m in reg["modules"].values())
    eq("C02", "categories", (cats["preprocessing"], cats["individual_omics"], cats["marker"], cats["integration"], cats["visualization"]),
       (6, 23, 10, 20, 7))
    mx = load(R / "module_exec_matrix.json")
    eq("C02", "acceptance matrix", (mx["summary"]["by_status"]["complete"], mx["summary"]["by_status"]["error"]), (63, 3))
    sm = load(R / "module_service_map.json")
    cls = Counter(v["class"] for k, v in sm.items() if k != "_meta")
    eq("C03", "implementation classes", (cls["R"], cls["PY"], cls["NATIVE"], cls["APPROX"]), (8, 45, 11, 2))
    fc = load(R / "format_live_check.json")
    eq("C04", "format families audited live", sum(1 for v in fc["runs"].values() if v.get("ok")), 7)
    eq("C04", "normalization methods", (load(R / "normalization_live_check.json")["n_ok"], load(R / "normalization_live_check.json")["n_total"]), (11, 11))
    eq("C04", "export checks", (load(R / "export_surface_check.json")["n_ok"], load(R / "export_surface_check.json")["n_total"]), (11, 11))
    f3 = load(R / "fig3_validation_data.json")
    ex = sum(p["executed"] for p in f3["papers"]); fa = sum(p["failed"] for p in f3["papers"]); sk = sum(p["skipped"] for p in f3["papers"])
    eq("C05", "paper steps", (ex, fa, sk, ex + fa + sk), (49, 7, 4, 60))
    eq("C05", "plan lengths", (min(sum(p[k] for k in ("executed", "failed", "skipped")) for p in f3["papers"]),
                             max(sum(p[k] for k in ("executed", "failed", "skipped")) for p in f3["papers"])), (11, 19))
    huang = (R / "paper2agent_huang2021_report.md").read_text()
    eq("C06", "Huang anchor in report", all(x in huang for x in ("2.49", "0.194", "0.301")), True)
    eq("C07", "playbooks", [(p["executed"], p["steps"]) for p in f3["playbooks"]], [(13, 13), (13, 13), (13, 13), (5, 5), (9, 9)])
    er = load(R / "entity_resolution_eval.json")
    eq("C09", "entity resolution", (er["n_probes"], er["correct"], er["mis_resolution"]), (32, 31, 0))
    dev = load(PB / "aggregate.json")
    rf, lo = dev["rule_final"], dev["llm_only_glm47"]
    eq("C10", "rule planner", (rf["exact_items"], rf["n_module_items"], rf["refusals_correct"], rf["refusals_total"]), (46, 46, 4, 4))
    close("C10", "rule macro-F1", rf["macro"]["f1"], 1.0)
    eq("C10", "exact-item interval", [round(v, 3) for v in rf["exact_rate_wilson95"]], [0.923, 1.0])
    close("C10", "single model macro-F1", lo["macro"]["f1"], 0.874)
    eq("C10", "single model exact and refusals", (lo["exact_items"], lo["refusals_correct"], lo["refusals_total"]), (35, 2, 4))
    cost = load(PB / "cost.json")
    eq("C10", "single model cost", (cost["llm_only_glm47"]["calls"], cost["llm_only_glm47"]["tokens"], cost["production"]["calls"]), (50, 123107, 0))
    items = load(PB / "items.json")["items"]
    eq("C10", "development set size", (len(items), sum(1 for i in items if i.get("language") == "zh"), sum(1 for i in items if i.get("language") == "en")), (50, 47, 3))
    par = {t: load(R / f"planner_registry_parity_{t}.json") for t in ("prefix", "postfix", "post2", "post3", "post4")}
    eq("C11", "parity total", [par[t]["n_pass"] for t in par], [165, 201, 201, 201, 201])
    eq("C11", "parity probes", par["prefix"]["n_probes"], 204)
    fails = [r for r in par["prefix"]["rows"] if not r["pass"]]
    eq("C11", "baseline unrequested plans among failures", (sum(1 for r in fails if r["planned"]), len(fails)), (35, 39))
    cmp_ = load(PB / "heldout_comparison.json")
    sets = cmp_["sets"]
    eq("C12", "held-out totals", (sum(s["items"] for s in sets.values()), sum(s["to_plan"] for s in sets.values()),
                               sum(s["to_refuse"] for s in sets.values())), (290, 103, 187))
    lang = Counter(); sess = Counter()
    for s in sets.values():
        lang.update(s["languages"]); sess.update(s["sessions"])
    eq("C12", "languages", (lang["en"], lang["zh"]), (149, 141))
    eq("C12", "sessions", (sess["microbiome_only"], sess["two-omics"], sess["metabolome_only"], sess["none"]), (168, 98, 19, 5))
    eq("C12", "research papers with PMC records (B-E)", sum(len(s["papers"]) for s in sets.values()), 18)
    rows = {r["set"][-1]: r["cells"] for r in cmp_["rows"][1:]}
    table = [
        ("A", {"base": ("11/18", "3/5"), "it1": ("15/18", "5/5"), "it2": ("14/18", "5/5"), "it3": ("14/18", "5/5"), "it4": ("14/18", "5/5")}),
        ("B", {"base": ("20/40", "24/46"), "it1": ("20/40", "25/46"), "it2": ("31/40", "41/46"), "it3": ("32/40", "42/46"), "it4": ("33/40", "42/46")}),
        ("C", {"base": ("7/12", "15/23"), "it1": ("7/12", "15/23"), "it2": ("7/12", "16/23"), "it3": ("10/12", "23/23"), "it4": ("10/12", "23/23")}),
        ("D", {"base": ("5/18", "30/58"), "it1": ("6/18", "32/58"), "it2": ("9/18", "34/58"), "it3": ("9/18", "35/58"), "it4": ("18/18", "47/58")}),
        ("E", {"base": ("4/15", "34/55"), "it1": ("2/15", "40/55"), "it2": ("6/15", "46/55"), "it3": ("6/15", "46/55"), "it4": ("5/15", "46/55")}),
    ]
    for s, want in table:
        for v, w in want.items():
            eq("C13", f"Table 1 cell {s} x {v}", (rows[s][v]["exact"], rows[s][v]["refusals"]), w)
    eq("C13", "Table 1 embedded verbatim in the manuscript",
       re.sub(r"\s+", " ", (R / "table1_heldout.md").read_text().strip()) in plain, True)
    g = cmp_["gains"]
    eq("C14", "gain on repair source (points)", [g[k]["on_repair_source"]["gain_points"] for k in ("it1", "it2", "it3", "it4")], [40.0, 34.8, 30.4, 20.7])
    eq("C14", "gain on next blind set (points)", [g[k]["on_next_blind_set"]["gain_points"] for k in ("it1", "it2", "it3", "it4")], [2.2, 4.3, 1.7, 0.0])
    E = {v: load(PB / f"heldout_E_{v}_aggregate.json") for v in ("base", "it1", "it2", "it3", "it4")}
    eq("C15", "set E refusals", [E[v]["refusals_correct"] for v in E], [34, 40, 46, 46, 46])
    eq("C15", "set E exact", [E[v]["exact_items"] for v in E], [4, 2, 6, 6, 5])
    eq("C15", "shipped planner interval, refusals", [round(v, 3) for v in E["it4"]["refusal_rate_wilson95"]], [0.717, 0.911])
    eq("C15", "shipped planner interval, exact", [round(v, 3) for v in E["it4"]["exact_rate_wilson95"]], [0.152, 0.583])
    close("C15", "shipped planner macro-F1 on set E", E["it4"]["macro"]["f1"], 0.496)
    p = cmp_["pooled"]
    eq("C16", "pooled blind refusals", [p[k]["blind"]["refusals"] for k in ("base", "it1", "it2", "it3")], ["106/187", "112/182", "96/136", "81/113"])
    eq("C16", "pooled in-distribution refusals", [p[k]["in-distribution"]["refusals"] for k in ("it1", "it2", "it3", "it4")], ["5/5", "46/51", "70/74", "117/132"])
    eq("C16", "pooled blind percentages", [p[k]["blind"]["refusals_pct"] for k in ("base", "it1", "it2", "it3")], [56.7, 61.5, 70.6, 71.7])
    # each iteration on its own repair source (Discussion: "81-100% refusal accuracy on each repair source")
    own = [g[k]["on_repair_source"]["after"].split("/") for k in ("it1", "it2", "it3", "it4")]
    eq("C16", "refusal accuracy on each repair source",
       [round(100 * int(a) / int(b), 1) for a, b in own], [100.0, 89.1, 100.0, 81.0])
    eq("C17", "rule vs production", (cmp_["rule_production_agreement"]["agree"], cmp_["rule_production_agreement"]["total"]), (1450, 1450))
    tax = load(PB / "heldout_E_it4_taxonomy.json")["class_counts"]
    cc = tax
    eq("C18", "residual failures, fixed taxonomy", (tax["n_failures"] if "n_failures" in tax else sum(cc.values())), 19)
    eq("C18", "missed refusals on set E", cc["missed_refusal: default pipeline returned"] + cc["missed_refusal: unrelated plan returned"]
       + cc["missed_refusal: scaffolding-only plan"], 9)
    fr = load(PB / "heldout_E_it4_failure_reasons.json")
    kinds = {"template": {"HE32", "HE39", "HE40", "HE54", "HE55", "HE57"}, "nearest": {"HE02", "HE12", "HE23", "HE45", "HE67"},
             "scaffold": {"HE42", "HE48", "HE50", "HE56"}, "guard": {"HE22", "HE53"}, "clarify": {"HE08", "HE43"}}
    got = {f["item_id"] for f in fr["failures"]}
    eq("C18", "five kinds cover the 19 failures", (got == set().union(*kinds.values()), [len(v) for v in kinds.values()]), (True, [6, 5, 4, 2, 2]))
    eq("C19", "preregistration documents", [sets[s]["preregistration_document"] for s in "BCDE"],
       [None, "heldout_c_preregistration.md", "heldout_d_preregistration.md", "heldout_e_preregistration.md"])
    eq("C21", "modules referenced by held-out references", cmp_["modules_referenced_by_held_out_references"], 32)
    nc = load(R / "null_calibration.json")
    close("C22", "differential prevalence per feature", nc["differential_prevalence"]["typeI_alpha0.05"], 0.049)
    close("C22", "differential prevalence per run", nc["differential_prevalence"]["per_run_any_significant"], 0.095)
    close("C22", "class enrichment", nc["metabolite_class_enrichment"]["typeI_alpha0.05"], 0.020)
    close("C22", "envfit", nc["envfit"]["typeI_alpha0.05"], 0.043)
    close("C22", "IPTW coverage cross-sectional", nc["causal_effect"]["cross_sectional_WLS_HC1"]["coverage"], 0.955)
    close("C22", "IPTW coverage longitudinal", nc["causal_effect"]["longitudinal_clustered"]["coverage"], 0.9575, tol=0.0006)
    eq("C22", "IPTW replicates", (nc["causal_effect"]["cross_sectional_WLS_HC1"]["reps"], nc["causal_effect"]["longitudinal_clustered"]["reps"]), (400, 400))
    gt = load(R / "zhang2026_mediation" / "ground_truth.json")
    gt_text = json.dumps(gt)
    eq("C22", "mediation ground truth file mentions planted indirect effect", ("1.44" in gt_text), True)
    ts = load(R / "test_suite_summary.json")
    eq("C23", "test suite", (ts["passed"], ts["skipped"], ts["failed"]), (993, 1, 0))
    eq("C23", "planner tests", (ts["planner_tests"]["tests_in_files_test_planner_py"], ts["planner_tests"]["mechanism_tests_iterations_2_to_4"]), (357, 48))
    ac = load(R / "sample_data_acceptance.json")
    eq("C24", "acceptance", (ac["n_passed"], ac["n_datasets"]), (10, 10))
    dc = R / "deployment_check"
    eq("C25", "deployed parity", load(dc / "planner_registry_parity_deployed.json")["n_pass"], 201)
    for mode in ("rule", "production"):
        rows_ = load(dc / f"development_{mode}_deployed.json")
        eq("C25", f"deployed development {mode}", (sum(1 for x in rows_ if x["kind"] == "modules" and x["ok"]),
                                                 sum(1 for x in rows_ if x["kind"] == "refusal" and x["ok"])), (46, 4))
    e2e = load(R / "e2e_summary.json")
    eq("C26", "e2e totals", e2e["passed"] + e2e["failed"] + e2e["skipped"], e2e["total"])

    # ── headline numbers as strings in the built manuscript ─────────────
    for needle in ["66 modules", "49 of 60", "46 of 55", "5 of 15", "21–40 points", "0–4 points", "1,450", "290 requests",
                   "24 research papers", "165 of 204", "201 of 204", "35 of its 39", "993 passing tests", "63 of 66",
                   "31 resolved to the intended column", "123,107 tokens", "macro-F1 0.874", "72–91%", "15–58%",
                   "81–100% refusal accuracy", "seven input families"]:
        if needle not in plain:
            failures.append(f"headline number not found in the manuscript: {needle!r}")
        else:
            globals()["passed"] += 1
    eq("build", "no unresolved tokens", bool(re.search(r"\{\{|\[\[", text)), False)
    eq("build", "reference count", len(re.findall(r"^\d+\. ", text, flags=re.M)), 37)

    print(f"{passed} checks passed, {len(failures)} failed")
    for f in failures:
        print("  FAIL", f)
    gated = [c["id"] + " " + c["claim"][:60] for c in matrix["claims"] if c["status"] == "user_gated"]
    print(f"user-gated (not checkable here): {len(gated)}")
    for g in gated:
        print("  ", g)
    need = [c["id"] for c in matrix["claims"] if c["status"] == "needs_recompute"]
    print("needs_recompute:", need)
    return 1 if failures or need else 0


if __name__ == "__main__":
    sys.exit(main())
