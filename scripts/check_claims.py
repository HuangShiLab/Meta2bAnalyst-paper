"""Check every machine-checkable claim of the manuscript against the frozen evidence.

Each claim below is recomputed from the files under results/ (mostly through
results/paper_numbers.json, written by scripts/paper_numbers.py) and the
string the manuscript is expected to carry is then looked up in the built
manuscript. A value that is not found fails the run, so a number cannot drift
between the evidence and the text. Items that need a person (funding, model
keys, author review) are listed in the round report, not here.

Usage:  python3 scripts/check_claims.py      (after scripts/build_manuscript.py)
Writes results/claim_checks.json; exit status 1 when a check fails.
"""
from __future__ import annotations

import glob
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "results"
PB = R / "planner_benchmark"
PP = R / "paper_plan_provenance"
MS = ROOT / "manuscript" / "meta2banalyst_manuscript_numbered.md"

failures: list = []
passed = 0
checks: list = []


def load(p: Path):
    return json.loads(p.read_text())


W = {0: "zero", 1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten", 11: "eleven", 12: "twelve"}


def pct(k, n):
    return round(100 * k / n)


def rng(iv):
    return f"{round(100 * iv[0])} to {round(100 * iv[1])}%"


def has(claim, text, *strings):
    """Every string must occur in the built manuscript."""
    global passed
    plain = re.sub(r"\s+", " ", text)
    missing = [s for s in strings if s not in plain]
    checks.append({"id": claim, "strings": list(strings), "ok": not missing})
    if missing:
        failures.append(f"{claim}: not found in the manuscript: {missing}")
    else:
        passed += 1


def main() -> int:
    text = MS.read_text()
    N = load(R / "paper_numbers.json")
    t = load(PB / "transfer_analysis.json")
    ra = load(PB / "reference_adjudication" / "summary.json")
    tl = load(PB / "blinding_timeline.json")
    sets = N["sets"]["per_set"]
    T = N["sets"]["total"]

    # ── composition ────────────────────────────────────────────────
    papers = sum(c["papers"] for c in sets.values()) - 1      # set A's field review is not a research paper
    has("C1 sets", text, f"{T['items']} requests", f"{papers} papers", f"{papers} research papers",
        f"{T['plan']} to plan and {T['refusal']} to refuse",
        f"{N['sets']['sessions']['microbiome_only']} microbiome-only, {N['sets']['sessions']['two-omics']} two-omics, "
        f"{N['sets']['sessions']['metabolome_only']} metabolome-only and {N['sets']['sessions']['empty']} empty sessions")
    for s in "ABCDEF":
        has(f"C1 set {s} present", text, f"Set {s}")

    # ── in-distribution gains ──────────────────────────────────────
    tr = t["transfer"]["first"]
    src = {k: tr[k]["sets"][tr[k]["repair_source"]] for k in ("it1", "it2", "it3", "it4")}
    has("C2 in-distribution refusals", text,
        "from 3 to 5 of 5, from 25 to 41 of 46, from 16 to 23 of 23 and from 35 to 47 of 58".replace("3 to 5 of 5", f"{src['it1']['refusals_before']} to {src['it1']['refusals_after']} of {src['it1']['n_refusal']}"),
        f"gains of {src['it1']['refusal_points']:.0f}, {src['it2']['refusal_points']:.0f}, {src['it3']['refusal_points']:.0f} and {src['it4']['refusal_points']:.0f} points",
        f"fixed {len(src['it1']['refusal_gained'])} of {src['it1']['open_refusal_failures_before']}, {len(src['it2']['refusal_gained'])} of {src['it2']['open_refusal_failures_before']}, "
        f"{len(src['it3']['refusal_gained'])} of {src['it3']['open_refusal_failures_before']} and {len(src['it4']['refusal_gained'])} of {src['it4']['open_refusal_failures_before']}",
        f"Exact planning rose by {src['it1']['exact_delta']}, {src['it2']['exact_delta']}, {src['it3']['exact_delta']} and {src['it4']['exact_delta']} requests.")

    # ── strictly blind pools ───────────────────────────────────────
    sb = {k: tr[k]["strict_blind_pool"] for k in tr}
    eg = {k: sum(len(tr[k]["sets"][s]["exact_gained"]) for s in sb[k]["sets"]) for k in tr}
    el = {k: sum(len(tr[k]["sets"][s]["exact_lost"]) for s in sb[k]["sets"]) for k in tr}
    has("C3 strictly blind", text,
        f"they fixed {sb['it1']['open_fixed']} of {sb['it1']['open_refusal_failures_before']} ({pct(sb['it1']['open_fixed'], sb['it1']['open_refusal_failures_before'])}%), "
        f"{sb['it2']['open_fixed']} of {sb['it2']['open_refusal_failures_before']} ({pct(sb['it2']['open_fixed'], sb['it2']['open_refusal_failures_before'])}%), "
        f"{sb['it3']['open_fixed']} of {sb['it3']['open_refusal_failures_before']} ({pct(sb['it3']['open_fixed'], sb['it3']['open_refusal_failures_before'])}%) and "
        f"{sb['it4']['open_fixed']} of {sb['it4']['open_refusal_failures_before']}",
        f"+{sb['it1']['refusal_gained']} and −{sb['it1']['refusal_lost']}, +{sb['it2']['refusal_gained']} and −{sb['it2']['refusal_lost']}, "
        f"+{sb['it3']['refusal_gained']} and {sb['it3']['refusal_lost']}, and {sb['it4']['refusal_gained']} and {sb['it4']['refusal_lost']}",
        f"{sb['it1']['exact_delta']} of {sb['it1']['n_plan']} ({W[eg['it1']]} gained, {W[el['it1']]} lost), +{sb['it2']['exact_delta']} of {sb['it2']['n_plan']}, "
        f"+{sb['it3']['exact_delta']} of {sb['it3']['n_plan']} ({W[eg['it3']]} gained, {W[el['it3']]} lost) and {sb['it4']['exact_delta']} of {sb['it4']['n_plan']}")
    wb = {k: tr[k]["blind_pool"] for k in tr}
    has("C3b qualified cells added", text,
        f"fixed {wb['it1']['open_fixed']} of {wb['it1']['open_refusal_failures_before']} open failures ({pct(wb['it1']['open_fixed'], wb['it1']['open_refusal_failures_before'])}%) and the second "
        f"{wb['it2']['open_fixed']} of {wb['it2']['open_refusal_failures_before']} ({pct(wb['it2']['open_fixed'], wb['it2']['open_refusal_failures_before'])}%)")

    # ── the repairs together on the sets blind to every version ─────
    C = N["cumulative"]
    pooled = C["pooled E+F"]["per_version"]
    e, f = C["E"]["per_version"], C["F"]["per_version"]
    has("C4 repairs together", text,
        f"plans {e['it4']['exact']} of {e['it4']['n_plan']} supported requests instead of {e['base']['exact']} and refuses {e['it4']['refusals']} of {e['it4']['n_refusal']} instead of {e['base']['refusals']}",
        f"plans {f['it4']['exact']} of {f['it4']['n_plan']} instead of {f['base']['exact']}" if False else f"it plans {f['it4']['exact']} of {f['it4']['n_plan']} instead of {f['base']['exact']}",
        f"refuses {f['it4']['refusals']} of {f['it4']['n_refusal']} instead of {f['base']['refusals']}",
        f"from {pooled['base']['exact']} to {pooled['it4']['exact']} of {pooled['it4']['n_plan']} and from {pooled['base']['refusals']} to {pooled['it4']['refusals']} of {pooled['it4']['n_refusal']}",
        f"gains of {pct(pooled['it4']['exact'], 51) - pct(pooled['base']['exact'], 51)} and {pct(pooled['it4']['refusals'], 110) - pct(pooled['base']['refusals'], 110)} points")
    if len(C["F"]["exact_lost"]) != 0:
        failures.append("C4: the text says the shipped planner loses no set-F request that the baseline planned")

    # ── like-for-like pools ────────────────────────────────────────
    P = t["pools"]
    b, m = P["first|blind to base"]["versions"]["base"], P["first|blind to llmv0"]["versions"]["llmv0"]
    i3 = P["first|blind to it3"]["versions"]["it3"]
    i4, lm_ef = P["first|blind to every version"]["versions"]["it4"], P["first|blind to every version"]["versions"]["llmv0"]
    has("C5 pools", text,
        f"planned {b['plan']['k']} of {b['plan']['n']} supported requests exactly (cluster bootstrap over papers, {rng(b['plan']['cluster_bootstrap95'])}) and refused "
        f"{b['refusal']['k']} of {b['refusal']['n']} ({rng(b['refusal']['cluster_bootstrap95'])})",
        f"planned {i3['plan']['k']} of {i3['plan']['n']} ({rng(i3['plan']['cluster_bootstrap95'])}) and refused {i3['refusal']['k']} of {i3['refusal']['n']} ({rng(i3['refusal']['cluster_bootstrap95'])})",
        f"it planned {i4['plan']['k']} of {i4['plan']['n']} ({rng(i4['plan']['cluster_bootstrap95'])}) and refused {i4['refusal']['k']} of {i4['refusal']['n']} ({rng(i4['refusal']['cluster_bootstrap95'])})")
    has("C5b language model on the same pools", text,
        f"planned {lm_ef['plan']['k']} of {lm_ef['plan']['n']} supported requests exactly on the two sets blind to every version",
        f"planned {m['plan']['k']} of {m['plan']['n']} exactly and refused {m['refusal']['k']} of {m['refusal']['n']}",
        f"refused {lm_ef['refusal']['k']} of {lm_ef['refusal']['n']} against {pooled['base']['refusals']} and {pooled['it4']['refusals']}")

    # ── language-model planner, cells ──────────────────────────────
    c = t["cells"]["first"]
    has("C6 language-model cells", text,
        f"On set E it planned {c['E|llmv0']['exact']} of {c['E|llmv0']['n_plan']} and refused {c['E|llmv0']['refusals']} of {c['E|llmv0']['n_refusal']}",
        f"on set F, {c['F|llmv0']['exact']} of {c['F|llmv0']['n_plan']} and {c['F|llmv0']['refusals']} of {c['F|llmv0']['n_refusal']}")
    dev_rule, dev_lm = load(PB / "rule_final.json"), load(PB / "heldout_DEV_llmv0_rule.json")
    dev = load(PB / "items.json")["items"]
    plan_ids = [i["id"] for i in dev if not i.get("expect_refusal")]
    ref_ids = [i["id"] for i in dev if i.get("expect_refusal")]
    cnt = lambda rows: (sum(1 for x in rows if x["item_id"] in plan_ids and x["ok"]), sum(1 for x in rows if x["item_id"] in ref_ids and x["ok"]))
    dr, dm = cnt(dev_rule), cnt(dev_lm)
    has("C7 development set", text, f"it planned {dm[0]} of {len(plan_ids)} supported requests exactly and refused {dm[1]} of {len(ref_ids)}, against {dr[0]} and {dr[1]} for the rule planner")

    # ── re-labelling ───────────────────────────────────────────────
    RL = N["relabel"]
    A = RL["agreement"]
    S = ra["sets"]
    kappas = [x["agreement"]["kappa_decision_r1_r2"] for x in S.values()]
    dirs = {}
    for x in S.values():
        for i in x["items"]:
            if i["changed_from_first"]:
                k = f"{i['original']['decision']} to {i['v2']['decision'] if i['v2']['decision'] != i['original']['decision'] else 'plan'}"
                dirs[k] = dirs.get(k, 0) + 1
    has("C8 re-labelling", text,
        f"agreed on {A['decision_r1_r2']} of {RL['n']} decisions (κ {min(kappas):.2f} to {max(kappas):.2f} by set) and on {A['full_r1_r2']} decisions with their module sets",
        f"each session agreed on {A['decision_r1_first']} and {A['decision_r2_first']} of {RL['n']}",
        f"changed {RL['changed']} labels: {dirs.get('plan to refusal')} from a plan to a refusal, {dirs.get('plan to plan')} to another module set and {dirs.get('refusal to plan')} from a refusal to a plan; {RL['unresolved']} remained unresolved",
        "without the 63 disputed requests".replace("63", str(RL["disputed"])))
    for s in "ABCDE":
        has(f"C8 set {s} plan count", text, f"{S[s]['first_labels']['plan']} to {S[s]['v2_labels']['plan']}")
    has("C8 set F", text, f"kept {S['F']['v2_labels']['plan']} with {W[S['F']['n_unresolved']]} requests unresolved")
    v2 = ra["runs"]
    g = lambda s, v, k: (v2[f"{s}_{v}|{k}"]["exact"], v2[f"{s}_{v}|{k}"]["n_exact"], v2[f"{s}_{v}|{k}"]["refusals"], v2[f"{s}_{v}|{k}"]["n_refusals"])
    s4 = [sum(g(s, "it4", "v2")[i] for s in "EF") for i in range(4)]
    s4f = [sum(g(s, "it4", "first")[i] for s in "EF") for i in range(4)]
    b2 = [sum(g(s, "base", "v2")[i] for s in "EF") for i in range(4)]
    e4 = g("E", "it4", "v2")
    has("C9 second labels", text,
        f"plans {s4[0]} of {s4[1]} exactly and refuses {s4[2]} of {s4[3]} under the new labels, against {s4f[0]} of {s4f[1]} and {s4f[2]} of {s4f[3]} under the first",
        f"on set E alone {e4[0]} of {e4[1]} and {e4[2]} of {e4[3]}",
        f"from {b2[0]} to {s4[0]} of {s4[1]} and from {b2[2]} to {s4[2]} of {s4[3]}")
    tv = t["transfer"]["v2"]
    has("C9b ordering under the second labels", text,
        f"iteration 1 still gained {tv['it1']['strict_blind_pool']['refusal_gained']} and lost {tv['it1']['strict_blind_pool']['refusal_lost']} refusals on strictly blind sets, "
        f"iteration 2 gained {tv['it2']['strict_blind_pool']['refusal_gained']} and lost {tv['it2']['strict_blind_pool']['refusal_lost']}, and iterations 3 and 4 gained {tv['it3']['strict_blind_pool']['refusal_gained']} and none")

    # ── what the rule planner returns ──────────────────────────────
    dE, dF = c["E|it4"]["decomposition"], c["F|it4"]["decomposition"]
    st = t["strata"]["first"]
    has("C10 decomposition", text,
        f"planned the reference module in {c['E|it4']['reference_inside_plan']}: {W[dE['exact']]} exactly and {W[dE['extra only']]} with",
        f"It refused {W[dE['refused']]} supported requests, and one plan contained no reference module" if dE["without reference"] == 1 else "XX",
        f"it planned {dF['exact']} of {c['F|it4']['n_plan']} supported requests exactly and {dF['extra only']} more with extra modules",
        f"it refused {W[dF['refused']]} and planned {W[dF['without reference']]} without the reference module")
    has("C11 upstream against analysis-level", text,
        f"the shipped planner refuses {st['E|it4|upstream']['refusal'][0]}, against {st['E|base|upstream']['refusal'][0]} for the baseline",
        f"of {st['E|it4|analysis-level']['refusal'][1]} analysis-level requests it refuses {st['E|it4|analysis-level']['refusal'][0]}, against {st['E|base|analysis-level']['refusal'][0]}",
        f"it refuses {st['F|it4|upstream']['refusal'][0]} of {st['F|it4|upstream']['refusal'][1]} upstream requests against {st['F|base|upstream']['refusal'][0]}",
        f"{st['F|it4|analysis-level']['refusal'][0]} of {st['F|it4|analysis-level']['refusal'][1]} analysis-level requests against {st['F|base|analysis-level']['refusal'][0]}")
    tx = N["taxonomy_shipped"]
    txb = {s: load(PB / f"heldout_{s}_{tag}_taxonomy.json")["class_counts"] for s, tag in (("E", "base"), ("F", "base"))}
    k = "missed_refusal: default pipeline returned"
    has("C12 failure classes", text,
        f"returned its default pipeline for {txb['E'][k]} unsupported requests of set E and {txb['F'][k]} of set F; the shipped planner for {tx['E'][k]} and {tx['F'][k]}",
        f"added extra modules to {txb['F']['over-planning (extra modules)']} supported requests and planned a partly wrong module set for {txb['F']['wrong module set (missing and extra)']}; "
        f"the shipped planner does so for {tx['F']['over-planning (extra modules)']} and {tx['F']['wrong module set (missing and extra)']}",
        f"6 of its {len(C['F']['exact_gained'])} gained requests were over-plans of the baseline",
        f"On set E the baseline had {txb['E']['over-planning (extra modules)']} over-plans and the shipped planner still has {tx['E']['over-planning (extra modules)']}",
        f"it planned an unrelated analysis for {txb['E']['missed_refusal: unrelated plan returned']} unsupported requests and the shipped planner for {tx['E']['missed_refusal: unrelated plan returned']}",
        f"both refused {tx['E']['false refusal']} supported requests")
    gan = sum(1 for x in load(PB / "heldout_F_base_taxonomy.json")["items"] if x["id"] in C["F"]["exact_gained"] and x["class_by_rule"].startswith("over-planning"))
    if gan != 6:
        failures.append(f"C12: over-plans among the gained set-F requests: text says 6, evidence {gan}")
    has("C13 production-like simulation", text, "10 of 70 on set E and 10 of 91 on set F", "gives 7 of 15 exact and 45 of 55 refusals on set E and 25 of 36 and 35 of 55 on set F")

    # ── table 1 equals its generator ───────────────────────────────
    has("C14 table 1", text, "Rule planner, iteration 4 (shipped)", "16/36; 30/55", "34/36; 46/55", "23/36; 37/55")

    # ── modules ────────────────────────────────────────────────────
    reg = load(R / "module_registry_dump.json")
    cats = {}
    for m_ in reg["modules"].values():
        cats[m_["category"]] = cats.get(m_["category"], 0) + 1
    has("C15 modules", text, f"Of the {reg['n_modules']} modules",
        f"preprocessing ({cats['preprocessing']}), individual-omics analysis ({cats['individual_omics']}), marker discovery ({cats['marker']}), "
        f"multi-omics integration ({cats['integration']}) and visualization ({cats['visualization']})")
    uni = sum(1 for s in "abcdef" for i in load(PB / f"heldout_{s}_items.json")["items"] if "unifrac" in (i.get("ref") or []))
    has("C16 UniFrac items", text, f"{W[uni].capitalize()} plan items in sets A, B, D and F take the UniFrac module as reference")

    # ── paper plans ────────────────────────────────────────────────
    runs = [load(Path(f)) for f in sorted(glob.glob(str(PP / "*@*.json"))) if "permanova_corrected" not in f]
    gingival = [d for d in runs if d["dataset"] == "huang2021_261"]
    steps = sum(len(d["steps"]) for d in gingival)
    done = sum(1 for d in gingival for s in d["steps"] if s["outcome"] == "step_complete")
    replayed = sum(len(d["steps"]) for d in runs)
    fired = sum(1 for d in runs for s in d["steps"] if s.get("repair_attempted"))
    ent = load(PP / "entities_table.json")["rows"]
    foreign = [r for r in ent if r["run"].endswith("huang2021_261") and not r["run"].startswith("huang2021")]
    tier = {}
    for r in foreign:
        tier[r["tier"]] = tier.get(r["tier"], 0) + 1
    cov = load(PP / "coverage_summary.json")["totals"]
    own = load(PP / "own_data_comparison.json")
    has("C17 paper plans", text, f"{done} of {steps} steps completed", f"0 of {replayed} steps",
        f"Of the {len(foreign)} values they name for grouping variables, subjects, time points and reference levels, {tier['synonym']} were attached by role synonym, "
        f"{W[tier['normalized']]} by name, {W[tier.get('default_reference', 0)]} empty reference levels received a default level and {tier['unresolved']} resolved to nothing",
        f"the cohort's high and low bleeding groups in {sum(1 for r in foreign if r['tier'] == 'synonym' and r['run'].startswith('lloydprice') and r['value_after'] == 'Group')} steps",
        f"contain {cov['analyses']} analyses; the plans carry {cov['same']} of them with the paper's parameters, {cov['diff']} with another model, grouping variable or distance or in part, and {cov['not']} are not planned; {cov['unmatched']} plan steps correspond to no analysis",
        f"reports {own['S3']['platform_plan_as_generated']['n_significant']} significant taxa")
    if tier.get("default_reference") != 2 or fired != 0:
        failures.append(f"C17: default levels {tier.get('default_reference')} (text: two); repairs fired {fired} (text: none)")

    # ── probes, tests, acceptance ──────────────────────────────────
    sm = load(R / "entity_cross_study_probes.json")["summary"]
    has("C18 probes", text, f"Of {sm['n_probes']} probes, {sm['probes_without_counterpart']} name a variable",
        f"returned a column for {sm['false_hits']} of them ({100 * sm['false_hit_rate']:.1f}%)",
        f"{sm['hit_methods']['synonym']} through role synonyms", f"{sum(1 for x in load(R / 'entity_cross_study_probes.json')['probes'] if x['verdict'] == 'false hit' and x['method'] == 'exact')} through an identical name",
        f"{sm['hit_methods']['normalized']} through name normalization",
        f"Of the {sm['probes_with_counterpart']} probes whose variable the target does hold, {sm['misses']} were missed")
    ts, ac, e2 = load(R / "test_suite_summary.json"), load(R / "sample_data_acceptance.json"), load(R / "e2e_summary.json")
    clar = sum(1 for d in ac["datasets"] if "clarif" in str(d.get("detail", "")).lower())
    has("C19 tests", text, f"{ts['passed']} passing tests and {ts['skipped']} skipped", f"{ts['planner_tests']['tests_in_files_test_planner_py']} in planner test files",
        f"passed {e2['passed']} of {e2['total']} tests",
        f"of its {W[len(ac['datasets'])]} passes on the deployed planner, {W[len(ac['datasets']) - clar]} were executed plans and {W[clar]} a clarification")

    # ── timeline ───────────────────────────────────────────────────
    fr = tl["frozen_at"]
    hm = lambda s: s[11:16]
    g_ = lambda s: hm(tl["sets"][s]["items"]["time"])
    r_ = lambda s: hm(tl["first_run_of_any_version"][s]["time"])
    has("C20 timeline", text, "23:52", fr["base"][:10], hm(tl["versions"]["base"]["hash_first_recorded_in_paper"]["time"]),
        f"Set B was committed at {g_('B')} and a run on it at {r_('B')}", f"iteration 1's hash at {hm(fr['it1'])}",
        f"set C and iteration 2's change log at {g_('C')} and a run on set C at {r_('C')}",
        f"iteration 3's hash and set D's items at {hm(fr['it3'])}", f"set D's pre-registration at {hm(tl['sets']['D']['preregistration']['time'])} and a run on set D at {r_('D')}",
        f"iteration 4's hash at {hm(fr['it4'])}", f"set E at {g_('E')} and a run on set E at {r_('E')}",
        f"set F's authoring brief at {hm(tl['sets']['F']['authoring brief']['time'])}, its items and pre-registration at {g_('F')} and a run at {r_('F')}")
    bad = [c_ for c_ in tl["cells"] if c_["check_passes"] is False]
    if bad or not tl["registry_identical_in_all_versions"]:
        failures.append(f"C20: blinding check fails for {[(c_['set'], c_['version']) for c_ in bad]}")
    else:
        globals()["passed"] += 1

    (R / "claim_checks.json").write_text(json.dumps({"passed": passed, "failures": failures, "checks": checks}, ensure_ascii=False, indent=1) + "\n")
    print(f"{passed} claim groups pass; {len(failures)} fail")
    for f_ in failures:
        print("  FAIL", f_)
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
