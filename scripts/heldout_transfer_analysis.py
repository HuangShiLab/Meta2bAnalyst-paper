"""Transfer matrix, like-for-like pools, paired paper-level analysis and strata
for the held-out evaluation.

Reads the frozen rows of every planner (five rule-planner versions and the
language-model planner under each prompt version) under the first labels and,
where they exist, under the version-2 labels (scripts/reference_adjudication_score.py),
and the blinding status of every cell derived by scripts/heldout_timeline.py
(run it first). No planner is run.

What it writes (results/heldout_transfer_tables.md and
results/planner_benchmark/transfer_analysis.json):

1. every cell with Wilson intervals, macro precision and recall, and the
   decomposition of the plan items: exact; reference planned with extra
   modules; part of the reference planned; refused; planned without the
   reference;
2. the blinding status of every cell (from the timeline);
3. the transfer matrix: for each repair (a rule-planner iteration or a
   language-model prompt version), its gain in items on the set it was derived
   from and on every other set, with the items gained and lost, and the outcome
   under the rule pre-registered for that set;
4. like-for-like pools (sets blind to both versions compared) with a cluster
   bootstrap over papers, and the same pools without the requests a labelling
   session flagged debatable, or without the requests whose reference rests on
   an approximation module;
5. a paired paper-level analysis of the pooled comparisons: per-paper changes,
   a paired cluster bootstrap of the difference and a sign count;
6. the per-paper view of every cell;
7. strata: analysis-level against upstream requests, language, debatable flag,
   reference on an approximation module;
8. the run-to-run spread of the language-model planner where repeats exist.

Usage:  python3 scripts/heldout_transfer_analysis.py      (after scripts/heldout_timeline.py)
"""
from __future__ import annotations

import json
import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PB = ROOT / "results" / "planner_benchmark"
RA = PB / "reference_adjudication"
SETS = [s for s in "ABCDEFGH" if (PB / f"heldout_{s.lower()}_items.json").exists()]
RULE = ["base", "it1", "it2", "it3", "it4"]
LM = ["llmv0", "llmv1"]
PREV = {"it1": "base", "it2": "it1", "it3": "it2", "it4": "it3", "llmv1": "llmv0"}
SOURCE = {"it1": "A", "it2": "B", "it3": "C", "it4": "D", "llmv1": "F"}
#: cells whose pre-registration fixed a reading for a later version against the
#: one before it (per-set, not pooled)
PREREGISTERED = {("C", "it2"): (12,), ("D", "it3"): (18,), ("E", "it4"): (15,)}
#: pooled readings fixed before the run: (sets, earlier, later, source of the rule)
POOLED_PREREGISTERED = [(("E", "F"), "base", "it4", "heldout_f_preregistration.md, reading 1, pooled part (an estimate with pre-specified intervals, not a verdict)"),
                        (("F",), "base", "it4", "heldout_f_preregistration.md, reading 1"),
                        (("G",), "base", "it4", "heldout_gh_preregistration.md, reading 1"),
                        (("H",), "base", "it4", "heldout_gh_preregistration.md, reading 1"),
                        (("G", "H"), "base", "it4", "heldout_gh_preregistration.md, reading 1"),
                        (("G",), "llmv0", "llmv1", "heldout_gh_preregistration.md, reading 2"),
                        (("H",), "llmv0", "llmv1", "heldout_gh_preregistration.md, reading 2"),
                        (("G", "H"), "llmv0", "llmv1", "heldout_gh_preregistration.md, reading 2")]
SEED = 20261214
N_BOOT = 4000
REPEATS = ("", "rep2", "rep3")
RUN_MODELS_PATH = PB / "llm_planner" / "RUN_MODELS.json"


def wilson(k: int, n: int, z: float = 1.959964) -> list:
    if n == 0:
        return [None, None]
    p = k / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return [round(max(0.0, centre - half), 3), round(min(1.0, centre + half), 3)]


TL = json.loads((PB / "blinding_timeline.json").read_text())
TAG = {(c["set"], c["version"]): c["tag"] for c in TL["cells"]}


def status(s: str, v: str) -> str:
    st = TL["status"].get(f"{s}|{v}")
    if st is None:
        raise SystemExit(f"no blinding status for {s} x {v}: run scripts/heldout_timeline.py")
    return st


def load(s: str, v: str, labels: str, run: str = "") -> dict:
    if labels == "first":
        path = PB / f"heldout_{s}_{TAG.get((s, v), v)}{run}_rule.json"
    else:
        path = RA / "rows_v2" / f"{s}_{v}.json"
    if not path.exists():
        return {}
    return {r["item_id"]: r for r in json.loads(path.read_text())}


def strict(s: str, v: str) -> bool:
    return status(s, v) == "blind"


def reading(d: dict, tol: int = 1) -> str:
    """The rule fixed in advance for sets C to F and for G and H: a repair
    'transferred without loss' when it loses at most `tol` routed requests and
    the number of correct refusals rises."""
    return "transferred without loss" if (d["refusal_delta"] > 0 and d["exact_delta"] >= -tol) else "failure to transfer"


def compare(ids: list, lab: dict, ra: dict, rb: dict) -> dict:
    ref = [i for i in ids if lab[i][0] == "refusal"]
    pl = [i for i in ids if lab[i][0] == "plan"]
    rg = [i for i in ref if rb[i]["ok"] and not ra[i]["ok"]]
    rl = [i for i in ref if ra[i]["ok"] and not rb[i]["ok"]]
    eg = [i for i in pl if rb[i]["ok"] and not ra[i]["ok"]]
    el = [i for i in pl if ra[i]["ok"] and not rb[i]["ok"]]
    d = {"n_refusal": len(ref), "n_plan": len(pl),
         "refusals_before": sum(1 for i in ref if ra[i]["ok"]), "refusals_after": sum(1 for i in ref if rb[i]["ok"]),
         "exact_before": sum(1 for i in pl if ra[i]["ok"]), "exact_after": sum(1 for i in pl if rb[i]["ok"]),
         "refusal_gained": rg, "refusal_lost": rl, "exact_gained": eg, "exact_lost": el,
         "open_refusal_failures_before": sum(1 for i in ref if not ra[i]["ok"])}
    d["refusal_delta"] = len(rg) - len(rl)
    d["refusal_points"] = round(100 * d["refusal_delta"] / len(ref), 1) if ref else None
    d["exact_delta"] = len(eg) - len(el)
    return d


def main() -> None:
    items = {s: json.loads((PB / f"heldout_{s.lower()}_items.json").read_text())["items"] for s in SETS}
    attrs = json.loads((RA / "item_attributes.json").read_text()) if (RA / "item_attributes.json").exists() else {}
    registry = json.loads((ROOT / "results" / "module_registry_dump.json").read_text())["modules"]
    approx_modules = sorted(k for k, v in registry.items() if "-style" in v["description"].lower())
    lang_of = {s: {it["id"]: it.get("lang", "?") for it in items[s]} for s in SETS}
    debatable = {s: {i: bool(a.get("debatable")) for i, a in attrs.get(s, {}).items()} for s in SETS}
    planners = [v for v in RULE + LM if any(load(s, v, "first") for s in SETS)]
    out = {"cells": {}, "status": {}, "transfer": {}, "pools": {}, "paired": {}, "per_paper": {}, "strata": {}, "preregistered": {},
           "debatable": {}, "approximation_modules": approx_modules, "repeats": {}, "variants": {"first": {}, "v2": {}}}
    md = ["# Held-out evaluation: transfer matrix, pools, paired analysis, strata", ""]
    for labels in ("first", "v2"):
        rows = {(s, v): load(s, v, labels) for s in SETS for v in planners}
        lab = {}
        for s in SETS:
            if labels == "first":
                lab[s] = {it["id"]: ("refusal" if it.get("expect_refusal") else "plan", it.get("ref") or []) for it in items[s]}
            else:
                lab[s] = {i: (a["v2"]["decision"], a["v2"]["modules"]) for i, a in attrs.get(s, {}).items() if a.get("v2")}
        paper_of = {s: {it["id"]: (it.get("paper") or (it.get("provenance") or {}).get("source") or "single") for it in items[s]} for s in SETS}

        def keep_debatable(s: str, i: str) -> bool:      # keep a request no labelling session flagged
            return not debatable[s].get(i, False)

        def keep_exact_reference(s: str, i: str) -> bool:  # keep a request whose reference rests on no approximation module
            return not (set(lab[s][i][1]) & set(approx_modules))

        # 1. cells
        cells = {}
        for (s, v), r in rows.items():
            if not r:
                continue
            ids = [i for i in lab[s] if i in r]
            plan = [i for i in ids if lab[s][i][0] == "plan"]
            ref = [i for i in ids if lab[s][i][0] == "refusal"]
            dec = {"exact": 0, "extra only": 0, "part of reference": 0, "refused": 0, "without reference": 0}
            inside = 0
            precs, recs = [], []
            for i in plan:
                row = r[i]
                planned = set(row.get("planned") or [])
                want = set(lab[s][i][1])
                if row.get("got_refusal"):
                    dec["refused"] += 1
                    precs.append(0.0); recs.append(0.0)
                    continue
                if row["ok"]:
                    dec["exact"] += 1
                elif planned >= want and want:
                    dec["extra only"] += 1
                elif planned & want:
                    dec["part of reference"] += 1
                else:
                    dec["without reference"] += 1
                inside += bool(want) and want <= planned
                precs.append(len(planned & want) / len(planned) if planned else 0.0)
                recs.append(len(planned & want) / len(want) if want else 1.0)
            ex, rc = dec["exact"], sum(1 for i in ref if r[i]["ok"])
            cells[f"{s}|{v}"] = {
                "status": status(s, v), "n_items": len(ids), "n_plan": len(plan), "n_refusal": len(ref),
                "exact": ex, "exact_wilson": wilson(ex, len(plan)), "refusals": rc, "refusal_wilson": wilson(rc, len(ref)),
                "macro_precision": round(sum(precs) / len(precs), 3) if precs else None,
                "macro_recall": round(sum(recs) / len(recs), 3) if recs else None,
                "reference_inside_plan": inside, "decomposition": dec}
        out["cells"][labels] = cells
        out["status"] = {f"{s}|{v}": status(s, v) for s in SETS for v in planners}
        # 2. transfer matrix
        transfer = {}
        for k in [v for v in planners if v in PREV]:
            p = PREV[k]
            entry = {"from": p, "to": k, "repair_source": SOURCE[k], "sets": {}}
            for s in SETS:
                if not rows.get((s, p)) or not rows.get((s, k)):
                    continue
                ids = [i for i in lab[s] if i in rows[(s, p)] and i in rows[(s, k)]]
                d = compare(ids, lab[s], rows[(s, p)], rows[(s, k)])
                d["status"] = status(s, k)
                if (s, k) in PREREGISTERED:
                    d["preregistered"] = reading(d)
                entry["sets"][s] = d
            for name, want in (("blind_pool", lambda st: st.startswith("blind")), ("strict_blind_pool", lambda st: st == "blind")):
                sel = [s for s in entry["sets"] if want(entry["sets"][s]["status"])]
                entry[name] = {
                    "sets": sel,
                    "refusal_delta": sum(entry["sets"][s]["refusal_delta"] for s in sel),
                    "n_refusal": sum(entry["sets"][s]["n_refusal"] for s in sel),
                    "refusal_gained": sum(len(entry["sets"][s]["refusal_gained"]) for s in sel),
                    "refusal_lost": sum(len(entry["sets"][s]["refusal_lost"]) for s in sel),
                    "exact_delta": sum(entry["sets"][s]["exact_delta"] for s in sel),
                    "n_plan": sum(entry["sets"][s]["n_plan"] for s in sel),
                    "open_refusal_failures_before": sum(entry["sets"][s]["open_refusal_failures_before"] for s in sel),
                    "open_fixed": sum(len(entry["sets"][s]["refusal_gained"]) for s in sel)}
            src = entry["sets"].get(SOURCE[k]) if SOURCE[k] in SETS else None
            entry["source"] = {x: src[x] for x in ("refusal_delta", "n_refusal", "refusal_points", "exact_delta", "n_plan")} if src else None
            transfer[k] = entry
        out["transfer"][labels] = transfer
        # 2b. pooled readings fixed before the run
        prereg = {}
        for sel, a, b, where in POOLED_PREREGISTERED:
            if not all(rows.get((s, a)) and rows.get((s, b)) for s in sel):
                continue
            ids = [i for s in sel for i in lab[s] if i in rows[(s, a)] and i in rows[(s, b)]]
            labp = {i: lab[s][i] for s in sel for i in lab[s]}
            rap = {i: rows[(s, a)][i] for s in sel for i in lab[s] if i in rows[(s, a)]}
            rbp = {i: rows[(s, b)][i] for s in sel for i in lab[s] if i in rows[(s, b)]}
            d = compare(ids, labp, rap, rbp)
            per_set = {s: compare([i for i in lab[s] if i in rows[(s, a)] and i in rows[(s, b)]], lab[s], rows[(s, a)], rows[(s, b)]) for s in sel}
            per_set_exact_lost_ok = all(len(x["exact_lost"]) <= 1 for x in per_set.values())
            d["per_set"] = {s: {k: (len(v) if isinstance(v, list) else v) for k, v in x.items()} for s, x in per_set.items()}
            if where.endswith("(an estimate with pre-specified intervals, not a verdict)"):
                # reading 1 of the set-F pre-registration fixed a pooled estimate over E and F with
                # Wilson intervals and a percentile interval from 4,000 resamples of the eight papers
                d["reading"] = "registered estimate; no transfer verdict was registered for this pool"
                d["rule"] = ("requests planned exactly and correctly refused by the shipped planner, pooled over sets E and F by items, "
                             "with Wilson intervals and a percentile interval from 4,000 bootstrap resamples of the eight papers")
                papers = {}
                for s in sel:
                    for i in lab[s]:
                        if i in rows[(s, b)]:
                            q = papers.setdefault(f"{s}:{paper_of[s][i]}", {"plan": [0, 0], "refusal": [0, 0]})
                            kind = "refusal" if lab[s][i][0] == "refusal" else "plan"
                            q[kind][1] += 1
                            q[kind][0] += rows[(s, b)][i]["ok"]
                d["n_papers"] = len(papers)
                rngp = random.Random(SEED)
                keys_p = list(papers)
                d["estimate_after"] = {}
                for kind in ("plan", "refusal"):
                    k_ = sum(papers[q][kind][0] for q in keys_p)
                    n_ = sum(papers[q][kind][1] for q in keys_p)
                    boots = []
                    for _ in range(N_BOOT):
                        pick = [rngp.choice(keys_p) for _ in keys_p]
                        kk = sum(papers[q][kind][0] for q in pick)
                        nn = sum(papers[q][kind][1] for q in pick)
                        if nn:
                            boots.append(kk / nn)
                    boots.sort()
                    d["estimate_after"][kind] = {"k": k_, "n": n_, "wilson": wilson(k_, n_),
                                                 "percentile_bootstrap95_over_papers": [round(boots[int(0.025 * len(boots))], 3), round(boots[int(0.975 * len(boots)) - 1], 3)] if boots else None}
            else:
                d["reading"] = reading(d, tol=1 if len(sel) == 1 else 2) if per_set_exact_lost_ok else "failure to transfer"
                d["rule"] = ("transferred without loss only if the later version loses at most one routed request (two when pooled over two sets, "
                             "and at most one in each set) and the number of correct refusals rises")
            d["fixed_in"] = where
            prereg[f"{'+'.join(sel)}|{a}>{b}"] = d
        out["preregistered"][labels] = prereg

        # 3. like-for-like pools with a cluster bootstrap over papers
        def per_paper_counts(versions, sets, keep):
            res = {}
            for v in versions:
                pp = {}
                for s in sets:
                    for i, labv in lab[s].items():
                        row = rows.get((s, v), {}).get(i)
                        if row is None or not keep(s, i):
                            continue
                        q = pp.setdefault(f"{s}:{paper_of[s][i]}", {"plan": [0, 0], "refusal": [0, 0]})
                        kind = "refusal" if labv[0] == "refusal" else "plan"
                        q[kind][1] += 1
                        q[kind][0] += row["ok"]
                res[v] = pp
            return res

        def boot(pp, kind):
            rng = random.Random(SEED)
            keys = list(pp)
            b = []
            for _ in range(N_BOOT):
                pick = [rng.choice(keys) for _ in keys]
                k_ = sum(pp[q][kind][0] for q in pick); n_ = sum(pp[q][kind][1] for q in pick)
                if n_:
                    b.append(k_ / n_)
            b.sort()
            return [round(b[int(0.025 * len(b))], 3), round(b[int(0.975 * len(b)) - 1], 3)] if b else None

        def pool(versions, sets, name, keep=lambda s, i: True):
            pp_all = per_paper_counts(versions, sets, keep)
            res = {}
            for v in versions:
                pp = pp_all[v]
                res[v] = {kind: {"k": sum(x[kind][0] for x in pp.values()), "n": sum(x[kind][1] for x in pp.values())} for kind in ("plan", "refusal")}
                res[v]["n_papers"] = len(pp)
                for kind in ("plan", "refusal"):
                    res[v][kind]["cluster_bootstrap95"] = boot(pp, kind)
                    res[v][kind]["wilson"] = wilson(res[v][kind]["k"], res[v][kind]["n"])
            out["pools"][f"{labels}|{name}"] = {"sets": sets, "versions": res}
            out.setdefault("pools_per_paper", {})[f"{labels}|{name}"] = pp_all

        for v in planners:
            wide = [s for s in SETS if status(s, v).startswith("blind")]
            if wide:
                pool([v], wide, f"blind to {v}")
                strict_sets = [s for s in SETS if strict(s, v)]
                if strict_sets != wide:
                    pool([v], strict_sets, f"strictly blind to {v}")
        # the sets blind to every rule-planner version, with the planners that never saw them
        every = [s for s in SETS if all(strict(s, v) for v in RULE)]
        lm_present = [v for v in LM if v in planners]
        rule_blind = [v for v in RULE if all(status(s, v) == "blind" for s in every)]
        # sets blind to every rule-planner version and to every language-model prompt (a prompt
        # committed after a set's items were committed is not blind to that set)
        every_lm = [s for s in every if all(status(s, v) == "blind" for v in lm_present)]
        variants = {"": lambda s, i: True, ", without the debatable requests": keep_debatable,
                    ", without requests whose reference rests on an approximation module": keep_exact_reference,
                    ", without the debatable requests and without requests on an approximation module": lambda s, i: keep_debatable(s, i) and keep_exact_reference(s, i)}
        pairs = [(a, b) for a in planners for b in planners if a != b and planners.index(a) < planners.index(b)]
        for suffix, keep in variants.items():
            if every:
                pool(rule_blind, every, "blind to every rule-planner version" + suffix, keep)
            if every_lm and (every_lm != every or lm_present):
                pool(rule_blind + lm_present, every_lm, "blind to every rule-planner version and to every prompt" + suffix, keep)
            if not suffix:
                for a, b in pairs:
                    sets = [s for s in SETS if status(s, a) == "blind" and status(s, b) == "blind"]
                    if sets:
                        pool([a, b], sets, f"{a} vs {b}, both blind", keep)
                    wide = [s for s in SETS if status(s, a).startswith("blind") and status(s, b).startswith("blind")]
                    if wide != sets and wide:
                        pool([a, b], wide, f"{a} vs {b}, both blind or qualified", keep)
        # 4. paired paper-level analysis of pooled comparisons
        def paired(a, b, sets, name, keep=lambda s, i: True):
            pp = per_paper_counts([a, b], sets, keep)
            res = {"sets": sets, "before_version": a, "after_version": b, "papers": len(pp[a]), "plan": {}, "refusal": {}}
            for kind in ("plan", "refusal"):
                per = {q: {"before": pp[a][q][kind], "after": pp[b][q][kind]} for q in pp[a] if pp[a][q][kind][1]}
                ups = [q for q, x in per.items() if x["after"][0] - x["before"][0] > 0]
                downs = [q for q, x in per.items() if x["after"][0] - x["before"][0] < 0]
                ka, na = sum(x["before"][0] for x in per.values()), sum(x["before"][1] for x in per.values())
                kb, nb = sum(x["after"][0] for x in per.values()), sum(x["after"][1] for x in per.values())
                rng = random.Random(SEED)
                keys = list(per)
                diffs = []
                for _ in range(N_BOOT):
                    pick = [rng.choice(keys) for _ in keys]
                    k1 = sum(per[q]["before"][0] for q in pick); n1 = sum(per[q]["before"][1] for q in pick)
                    k2 = sum(per[q]["after"][0] for q in pick); n2 = sum(per[q]["after"][1] for q in pick)
                    if n1 and n2:
                        diffs.append(k2 / n2 - k1 / n1)
                diffs.sort()
                res[kind] = {"before": [ka, na], "after": [kb, nb], "difference_points": round(100 * (kb / nb - ka / na), 1) if na and nb else None,
                             "paired_cluster_bootstrap95_points": [round(100 * diffs[int(0.025 * len(diffs))], 1), round(100 * diffs[int(0.975 * len(diffs)) - 1], 1)] if diffs else None,
                             "share_of_resamples_below_zero": round(sum(1 for x in diffs if x <= 0) / len(diffs), 4) if diffs else None,
                             "papers_up": len(ups), "papers_down": len(downs), "papers_unchanged": len(per) - len(ups) - len(downs),
                             "items_gained": sum(max(0, x["after"][0] - x["before"][0]) for x in per.values()),
                             "items_lost": sum(max(0, x["before"][0] - x["after"][0]) for x in per.values()),
                             "per_paper": per}
            out["paired"][f"{labels}|{name}|{a}>{b}"] = res

        def both_blind(a, b, sets):
            return all(status(s, a) == "blind" and status(s, b) == "blind" for s in sets)

        if every:
            for a, b in (("base", "it1"), ("base", "it2"), ("base", "it3"), ("base", "it4"), ("it3", "it4")):
                paired(a, b, every, "blind to every rule-planner version")
            paired("base", "it4", every, "blind to every rule-planner version, without the debatable requests", keep_debatable)
            paired("base", "it4", every, "blind to every rule-planner version, without requests whose reference rests on an approximation module", keep_exact_reference)
        if every_lm:
            for a, b in (("base", "it4"), ("it4", "llmv0"), ("base", "llmv0"), ("llmv0", "llmv1"), ("it4", "llmv1"), ("base", "llmv1")):
                if a in planners and b in planners and both_blind(a, b, every_lm):
                    paired(a, b, every_lm, "blind to every rule-planner version and to every prompt")
            for a, b in (("base", "it4"), ("llmv0", "llmv1")):
                if a in planners and b in planners and both_blind(a, b, every_lm):
                    paired(a, b, every_lm, "blind to every rule-planner version and to every prompt, without the debatable requests", keep_debatable)
        for s in ("E", "F", "G", "H"):
            if s in SETS and strict(s, "base") and strict(s, "it4"):
                paired("base", "it4", [s], f"{s} only")
        if "E" in SETS and "F" in SETS and all(strict(s, v) for s in ("E", "F") for v in ("base", "it4")):
            paired("base", "it4", ["E", "F"], "E and F only")   # the pool of the F pre-registration's registered reading 1
        # 4b. every cell under label variants (all requests; without the debatable; without the disputed)
        var = {}
        for (s, v), r in rows.items():
            d = {}
            for name, test in (("all", lambda i: True), ("not_debatable", lambda i: not debatable[s].get(i, False)),
                               ("not_disputed", lambda i: not attrs.get(s, {}).get(i, {}).get("disputed", False)),
                               ("not_debatable_not_disputed", lambda i: not debatable[s].get(i, False) and not attrs.get(s, {}).get(i, {}).get("disputed", False))):
                dd = {}
                for k in ("plan", "refusal"):
                    ids_ = [i for i in lab[s] if i in r and lab[s][i][0] == k and test(i)]
                    dd[k] = [sum(1 for i in ids_ if r[i]["ok"]), len(ids_)]
                d[name] = dd
            var[f"{s}|{v}"] = d
        out["variants"][labels] = var
        # 5. per-paper view
        pp = {}
        for (s, v), r in rows.items():
            for i, row in r.items():
                if i not in lab[s]:
                    continue
                key = f"{s}:{paper_of[s][i]}"
                d = pp.setdefault(f"{s}|{v}", {}).setdefault(key, {"plan": [0, 0], "refusal": [0, 0]})
                kind = "refusal" if lab[s][i][0] == "refusal" else "plan"
                d[kind][1] += 1
                d[kind][0] += row["ok"]
        out["per_paper"][labels] = pp
        # 6. strata
        st = {}
        strata = {"upstream": lambda s, i: bool(attrs.get(s, {}).get(i, {}).get("upstream")),
                  "analysis-level": lambda s, i: not attrs.get(s, {}).get(i, {}).get("upstream"),
                  "en": lambda s, i: lang_of[s][i] == "en", "zh": lambda s, i: lang_of[s][i] == "zh",
                  "debatable (flagged by a labelling session)": lambda s, i: debatable[s].get(i, False),
                  "not flagged debatable": lambda s, i: not debatable[s].get(i, False),
                  "reference on an approximation module": lambda s, i: bool(set(lab[s][i][1]) & set(approx_modules)),
                  "reference on no approximation module (plan items)": lambda s, i: lab[s][i][0] == "plan" and not (set(lab[s][i][1]) & set(approx_modules))}
        for (s, v), r in rows.items():
            for name, test in strata.items():
                d = {"plan": [0, 0], "refusal": [0, 0]}
                for i, row in r.items():
                    if i not in lab[s] or not test(s, i):
                        continue
                    kind = "refusal" if lab[s][i][0] == "refusal" else "plan"
                    d[kind][1] += 1
                    d[kind][0] += row["ok"]
                st[f"{s}|{v}|{name}"] = d
        out["strata"][labels] = st
        if labels == "first":
            out["debatable"] = {s: {"items": len(items[s]), "flagged": sum(debatable[s].values()),
                                    "plan_flagged": sum(1 for i in lab[s] if lab[s][i][0] == "plan" and debatable[s].get(i)),
                                    "plan_total": sum(1 for i in lab[s] if lab[s][i][0] == "plan"),
                                    "refusal_flagged": sum(1 for i in lab[s] if lab[s][i][0] == "refusal" and debatable[s].get(i)),
                                    "refusal_total": sum(1 for i in lab[s] if lab[s][i][0] == "refusal")} for s in SETS}
            out["approximation"] = {s: {"plan_items_on_an_approximation_module": sum(1 for i in lab[s] if strata["reference on an approximation module"](s, i)),
                                        "plan_items": sum(1 for i in lab[s] if lab[s][i][0] == "plan")} for s in SETS}
        # ---- markdown
        md += [f"## Labels: {labels}", "", "### Cells (exact of plan items; refusals correct; Wilson 95%; decomposition of the plan items)", "",
               "| set | planner | status | plan items | exact | Wilson | refusals | Wilson | reference inside plan | extra only | part | refused | without | macro P | macro R |",
               "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for s in SETS:
            for v in planners:
                c = cells.get(f"{s}|{v}")
                if not c:
                    continue
                d = c["decomposition"]
                md.append(f"| {s} | {v} | {c['status']} | {c['n_plan']} | {c['exact']} | {c['exact_wilson']} | {c['refusals']}/{c['n_refusal']} | {c['refusal_wilson']} | {c['reference_inside_plan']} | {d['extra only']} | {d['part of reference']} | {d['refused']} | {d['without reference']} | {c['macro_precision']} | {c['macro_recall']} |")
        md += ["", "### Transfer matrix (items; gained and lost)", "",
               "| repair | set | status of the later version | refusals before → after | gained | lost | points | exact before → after | gained | lost | open refusal failures before | reading fixed in advance |",
               "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for k, e in transfer.items():
            for s, d in e["sets"].items():
                md.append(f"| {k} | {s} | {d['status']} | {d['refusals_before']} → {d['refusals_after']} of {d['n_refusal']} | {len(d['refusal_gained'])} | {len(d['refusal_lost'])} | {d['refusal_points']} | {d['exact_before']} → {d['exact_after']} of {d['n_plan']} | {len(d['exact_gained'])} | {len(d['exact_lost'])} | {d['open_refusal_failures_before']} | {d.get('preregistered', '')} |")
            b, sb, so = e["blind_pool"], e["strict_blind_pool"], e["source"]
            if sb["sets"]:
                md.append(f"| {k} | **strictly blind pool ({', '.join(sb['sets'])})** | blind | net {sb['refusal_delta']:+d} of {sb['n_refusal']} (gained {sb['refusal_gained']}, lost {sb['refusal_lost']}) | | | | net exact {sb['exact_delta']:+d} of {sb['n_plan']} | | | {sb['open_refusal_failures_before']} open; {sb['open_fixed']} fixed (post hoc) | |")
            if b["sets"] != sb["sets"] and b["sets"]:
                md.append(f"| {k} | **pool of every blind status ({', '.join(b['sets'])})** | blind or qualified | net {b['refusal_delta']:+d} of {b['n_refusal']} (gained {b['refusal_gained']}, lost {b['refusal_lost']}) | | | | net exact {b['exact_delta']:+d} of {b['n_plan']} | | | {b['open_refusal_failures_before']} open; {b['open_fixed']} fixed (post hoc) | |")
            if so:
                md.append(f"| {k} | **repair source {e['repair_source']}** | repair source | net {so['refusal_delta']:+d} of {so['n_refusal']} ({so['refusal_points']} points) | | | | net exact {so['exact_delta']:+d} of {so['n_plan']} | | | | |")
        if prereg:
            md += ["", "### Pooled readings fixed before the run", "", "| sets | comparison | refusals before → after | exact before → after | reading | fixed in |", "|---|---|---|---|---|---|"]
            for key, d in prereg.items():
                sel, ab = key.split("|")
                md.append(f"| {sel} | {ab.replace('>', ' against ')} | {d['refusals_before']} → {d['refusals_after']} of {d['n_refusal']} | {d['exact_before']} → {d['exact_after']} of {d['n_plan']} | **{d['reading']}** | {d['fixed_in']} |")
        md += ["", "### Like-for-like pools (cluster bootstrap over papers in brackets)", "", "| pool | planner | sets | papers | exact | [bootstrap] | refusals | [bootstrap] |", "|---|---|---|---|---|---|---|---|"]
        for name, p in out["pools"].items():
            if not name.startswith(labels + "|"):
                continue
            for v, r in p["versions"].items():
                md.append(f"| {name.split('|')[1]} | {v} | {', '.join(p['sets'])} | {r['n_papers']} | {r['plan']['k']}/{r['plan']['n']} | {r['plan']['cluster_bootstrap95']} | {r['refusal']['k']}/{r['refusal']['n']} | {r['refusal']['cluster_bootstrap95']} |")
        md += ["", "### Paired paper-level analysis", "", "| pool | comparison | endpoint | before | after | difference (points) | paired bootstrap 95% (points) | share of resamples ≤ 0 | papers up / down / unchanged | items gained / lost |",
               "|---|---|---|---|---|---|---|---|---|---|"]
        for key, r in out["paired"].items():
            if not key.startswith(labels + "|"):
                continue
            name = key.split("|")[1]
            for kind in ("plan", "refusal"):
                x = r[kind]
                fmt_pt = lambda v: "–" if v is None else f"{v:+.1f}"
                fmt_ci = lambda v: "–" if v is None else f"[{v[0]:+.1f}, {v[1]:+.1f}]"
                md.append(f"| {name} | {r['before_version']} → {r['after_version']} | {kind} | {x['before'][0]}/{x['before'][1]} | {x['after'][0]}/{x['after'][1]} | {fmt_pt(x['difference_points'])} | {fmt_ci(x['paired_cluster_bootstrap95_points'])} | {x['share_of_resamples_below_zero']} | {x['papers_up']} / {x['papers_down']} / {x['papers_unchanged']} | {x['items_gained']} / {x['items_lost']} |")
        md += ["", "### Per paper", "", "| set | planner | paper | exact | refusals |", "|---|---|---|---|---|"]
        for key, d in pp.items():
            s, v = key.split("|")
            for paper, x in sorted(d.items()):
                md.append(f"| {s} | {v} | {paper[:60]} | {x['plan'][0]}/{x['plan'][1]} | {x['refusal'][0]}/{x['refusal'][1]} |")
        md += ["", "### Strata", "", "| set | planner | stratum | exact | refusals |", "|---|---|---|---|---|"]
        for key, d in st.items():
            s, v, stratum = key.split("|")
            md.append(f"| {s} | {v} | {stratum} | {d['plan'][0]}/{d['plan'][1]} | {d['refusal'][0]}/{d['refusal'][1]} |")
        md.append("")
    # 8. run-to-run spread of the language-model planner
    run_models = json.loads(RUN_MODELS_PATH.read_text())["runs"] if RUN_MODELS_PATH.exists() else {}
    rep = {}
    for s in SETS:
        for v in LM:
            runs = [load(s, v, "first", r) for r in REPEATS]
            runs = [r for r in runs if r]
            if len(runs) < 2:
                continue
            items_s = {it["id"]: ("refusal" if it.get("expect_refusal") else "plan") for it in items[s]}
            per = [{"exact": sum(1 for i, r in x.items() if items_s[i] == "plan" and r["ok"]),
                    "n_plan": sum(1 for i in x if items_s[i] == "plan"),
                    "refusals": sum(1 for i, r in x.items() if items_s[i] == "refusal" and r["ok"]),
                    "n_refusal": sum(1 for i in x if items_s[i] == "refusal")} for x in runs]
            ids = [i for i in runs[0] if all(i in x for x in runs)]
            disagree = [i for i in ids if len({(bool(x[i].get("got_refusal")), tuple(sorted(x[i].get("planned") or []))) for x in runs}) > 1]
            flip = [i for i in ids if len({bool(x[i].get("got_refusal")) for x in runs}) > 1]
            rep[f"{s}|{v}"] = {"n_runs": len(runs), "runs": per,
                               "models": [run_models.get(f"{s}|{v}{r}", {}).get("model") for r in REPEATS[:len(runs)]],
                               "exact_range": [min(x["exact"] for x in per), max(x["exact"] for x in per)], "n_plan": per[0]["n_plan"],
                               "refusals_range": [min(x["refusals"] for x in per), max(x["refusals"] for x in per)], "n_refusal": per[0]["n_refusal"],
                               "requests_where_runs_differ": len(disagree), "n_requests": len(ids), "share_differ": round(len(disagree) / len(ids), 3) if ids else None,
                               "requests_where_the_decision_differs": len(flip), "items_differ": disagree}
    out["repeats"] = rep
    if rep:
        md += ["## Run-to-run spread of the language-model planner (first run scored; repeats measure spread)", "",
               "| set | prompt | runs (model per run) | exact per run | exact range | refusals correct per run | refusals range | requests where the runs differ | of which the decision (plan or refusal) differs |", "|---|---|---|---|---|---|---|---|---|"]
        for key, r in rep.items():
            s, v = key.split("|")
            md.append(f"| {s} | {v} | {r['n_runs']} ({', '.join(m or '?' for m in r['models'])}) | {', '.join(str(x['exact']) for x in r['runs'])} of {r['n_plan']} | {r['exact_range'][0]}–{r['exact_range'][1]} | "
                      f"{', '.join(str(x['refusals']) for x in r['runs'])} of {r['n_refusal']} | {r['refusals_range'][0]}–{r['refusals_range'][1]} | {r['requests_where_runs_differ']} of {r['n_requests']} ({round(100 * (r['share_differ'] or 0))}%) | {r['requests_where_the_decision_differs']} |")
    (ROOT / "results" / "heldout_transfer_tables.md").write_text("\n".join(md))
    (PB / "transfer_analysis.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    print("\n".join(md))


if __name__ == "__main__":
    main()
