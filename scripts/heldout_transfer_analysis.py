"""Transfer matrix, like-for-like pools, per-paper view and intervals for the
held-out evaluation.

Reads the frozen rows of every planner (five rule-planner versions and the
language-model planner) under the first labels and, where they exist, under the
version-2 labels (scripts/reference_adjudication_score.py). No planner is run.

What it writes (results/heldout_transfer_tables.md and
results/planner_benchmark/transfer_analysis.json):

1. every cell with Wilson intervals, macro precision and recall, and the
   decomposition of the plan items: exact; reference planned with extra
   modules; part of the reference planned; refused; planned without the
   reference;
2. the blinding status of every cell;
3. the transfer matrix: for each rule-planner iteration, its gain in items on the
   set it was derived from and on every set blind to both the earlier and the
   later version, with the items gained and lost, and the outcome under the
   rule pre-registered for that set;
4. like-for-like pools (sets blind to both versions compared) with a cluster
   bootstrap over papers;
5. the per-paper view of every cell;
6. analysis-level against upstream requests (upstream: both labelling sessions
   placed the request before an abundance table).

Usage:  python3 scripts/heldout_transfer_analysis.py
"""
from __future__ import annotations

import json
import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PB = ROOT / "results" / "planner_benchmark"
RA = PB / "reference_adjudication"
SETS = ["A", "B", "C", "D", "E", "F"]
SETS = [s for s in SETS if (PB / f"heldout_{s.lower()}_items.json").exists()]
TAGS = {"A": {"base": "prefix", "it1": "postfix", "it2": "post2", "it3": "post3", "it4": "post4"},
        "B": {"base": "prefix", "it1": "postfix", "it2": "post2", "it3": "post3", "it4": "post4"},
        "C": {"base": "base", "it1": "prefix", "it2": "postfix", "it3": "post3", "it4": "post4"},
        "D": {"base": "base", "it1": "it1", "it2": "it2", "it3": "it3", "it4": "post4"},
        "E": {"base": "base", "it1": "it1", "it2": "it2", "it3": "it3", "it4": "it4"},
        "F": {"base": "base", "it1": "it1", "it2": "it2", "it3": "it3", "it4": "it4"}}
PLANNERS = ["base", "it1", "it2", "it3", "it4", "llmv0"]
RULE = ["base", "it1", "it2", "it3", "it4"]
PREV = {"it1": "base", "it2": "it1", "it3": "it2", "it4": "it3"}
SOURCE = {"it1": "A", "it2": "B", "it3": "C", "it4": "D"}
#: the first set on which each version was run after it was frozen; a set is
#: blind to a version when the version was frozen before that set's first run
FIRST_RUN = {"A": "base", "B": "base", "C": "base", "D": "base", "E": "base", "F": "base"}
INHERITED_IN_DISTRIBUTION = {"A": {"it1", "it2", "it3", "it4"}, "B": {"it2", "it3", "it4"},
                             "C": {"it3", "it4"}, "D": {"it4"}, "E": set(), "F": set()}
#: set C was partly exposed while iteration 2 was being finished (its pre-registration)
PARTLY_EXPOSED = {("C", "it2")}
#: iteration 1 was derived from set A alone, but its hash is first evidenced in
#: the commit that also holds its first run on set B (10:02), after set B had
#: been committed (09:52) and measured on the baseline (09:56); the record
#: cannot show that the file was fixed before set B was seen
#: (results/planner_benchmark/BLINDING_TIMELINE.md)
LATE_FREEZE = {("B", "it1")}
PREREGISTERED = {("C", "it2"): (12,), ("D", "it3"): (18,), ("E", "it4"): (15,)}
SEED = 20261214


def wilson(k: int, n: int, z: float = 1.959964) -> list:
    if n == 0:
        return [None, None]
    p = k / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return [round(max(0.0, centre - half), 3), round(min(1.0, centre + half), 3)]


def status(s: str, v: str) -> str:
    if v == "llmv0":
        return "blind"
    if s == SOURCE.get(v):
        return "repair source"
    if v in INHERITED_IN_DISTRIBUTION.get(s, set()):
        return "in-distribution"
    if (s, v) in PARTLY_EXPOSED:
        return "blind, partly exposed"
    if (s, v) in LATE_FREEZE:
        return "blind, freeze recorded with the run"
    return "blind"


def load(s: str, v: str, labels: str) -> dict:
    if labels == "first":
        path = PB / f"heldout_{s}_{TAGS[s].get(v, v)}_rule.json"
    else:
        path = RA / "rows_v2" / f"{s}_{v}.json"
    if not path.exists():
        return {}
    return {r["item_id"]: r for r in json.loads(path.read_text())}


def blind_to_both(s: str, a: str, b: str) -> bool:
    return status(s, a).startswith("blind") and status(s, b).startswith("blind")


def main() -> None:
    items = {s: json.loads((PB / f"heldout_{s.lower()}_items.json").read_text())["items"] for s in SETS}
    attrs = json.loads((RA / "item_attributes.json").read_text()) if (RA / "item_attributes.json").exists() else {}
    out = {"cells": {}, "status": {}, "transfer": {}, "pools": {}, "per_paper": {}, "strata": {}}
    md = ["# Held-out evaluation: transfer matrix, like-for-like pools, per-paper view and intervals", ""]
    for labels in ("first", "v2"):
        rows = {(s, v): load(s, v, labels) for s in SETS for v in PLANNERS}
        lab = {}
        for s in SETS:
            if labels == "first":
                lab[s] = {it["id"]: ("refusal" if it.get("expect_refusal") else "plan", it.get("ref") or []) for it in items[s]}
            elif s in attrs:
                lab[s] = {i: (a["v2"]["decision"], a["v2"]["modules"]) for i, a in attrs[s].items() if a["v2"]}
            else:
                lab[s] = {}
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
        out["status"] = {f"{s}|{v}": status(s, v) for s in SETS for v in PLANNERS}
        # 2. transfer matrix
        transfer = {}
        for k in ("it1", "it2", "it3", "it4"):
            if k not in TAGS[SETS[0]]:
                continue
            p = PREV[k]
            entry = {"from": p, "to": k, "repair_source": SOURCE[k], "sets": {}}
            for s in SETS:
                if not rows.get((s, p)) or not rows.get((s, k)):
                    continue
                ids = [i for i in lab[s] if i in rows[(s, p)] and i in rows[(s, k)]]
                ref = [i for i in ids if lab[s][i][0] == "refusal"]
                pl = [i for i in ids if lab[s][i][0] == "plan"]
                rg = [i for i in ref if rows[(s, k)][i]["ok"] and not rows[(s, p)][i]["ok"]]
                rl = [i for i in ref if rows[(s, p)][i]["ok"] and not rows[(s, k)][i]["ok"]]
                eg = [i for i in pl if rows[(s, k)][i]["ok"] and not rows[(s, p)][i]["ok"]]
                el = [i for i in pl if rows[(s, p)][i]["ok"] and not rows[(s, k)][i]["ok"]]
                st = status(s, k)
                d = {"status": st, "n_refusal": len(ref), "n_plan": len(pl),
                     "refusals_before": sum(1 for i in ref if rows[(s, p)][i]["ok"]), "refusals_after": sum(1 for i in ref if rows[(s, k)][i]["ok"]),
                     "exact_before": sum(1 for i in pl if rows[(s, p)][i]["ok"]), "exact_after": sum(1 for i in pl if rows[(s, k)][i]["ok"]),
                     "refusal_gained": rg, "refusal_lost": rl, "exact_gained": eg, "exact_lost": el,
                     "open_refusal_failures_before": sum(1 for i in ref if not rows[(s, p)][i]["ok"])}
                d["refusal_delta"] = len(rg) - len(rl)
                d["refusal_points"] = round(100 * d["refusal_delta"] / len(ref), 1) if ref else None
                d["exact_delta"] = len(eg) - len(el)
                if (s, k) in PREREGISTERED:
                    d["preregistered"] = ("transferred without loss" if (d["refusal_delta"] > 0 and d["exact_delta"] >= -1) else "failure to transfer")
                entry["sets"][s] = d
            blind = [s for s in entry["sets"] if entry["sets"][s]["status"].startswith("blind")]
            entry["blind_pool"] = {
                "sets": blind,
                "refusal_delta": sum(entry["sets"][s]["refusal_delta"] for s in blind),
                "n_refusal": sum(entry["sets"][s]["n_refusal"] for s in blind),
                "refusal_gained": sum(len(entry["sets"][s]["refusal_gained"]) for s in blind),
                "refusal_lost": sum(len(entry["sets"][s]["refusal_lost"]) for s in blind),
                "exact_delta": sum(entry["sets"][s]["exact_delta"] for s in blind),
                "n_plan": sum(entry["sets"][s]["n_plan"] for s in blind)}
            src = entry["sets"].get(SOURCE[k]) if SOURCE[k] in SETS else None
            entry["source"] = {x: src[x] for x in ("refusal_delta", "n_refusal", "refusal_points", "exact_delta", "n_plan")} if src else None
            strict = [s for s in blind if entry["sets"][s]["status"] == "blind"]
            entry["strict_blind_pool"] = {
                "sets": strict,
                "refusal_delta": sum(entry["sets"][s]["refusal_delta"] for s in strict),
                "n_refusal": sum(entry["sets"][s]["n_refusal"] for s in strict),
                "refusal_gained": sum(len(entry["sets"][s]["refusal_gained"]) for s in strict),
                "refusal_lost": sum(len(entry["sets"][s]["refusal_lost"]) for s in strict),
                "exact_delta": sum(entry["sets"][s]["exact_delta"] for s in strict),
                "n_plan": sum(entry["sets"][s]["n_plan"] for s in strict),
                "open_refusal_failures_before": sum(entry["sets"][s]["open_refusal_failures_before"] for s in strict),
                "open_fixed": sum(len(entry["sets"][s]["refusal_gained"]) for s in strict)}
            entry["blind_pool"]["open_refusal_failures_before"] = sum(entry["sets"][s]["open_refusal_failures_before"] for s in blind)
            entry["blind_pool"]["open_fixed"] = entry["blind_pool"]["refusal_gained"]
            transfer[k] = entry
        out["transfer"][labels] = transfer
        # 3. like-for-like pools with a cluster bootstrap over papers
        paper_of = {s: {it["id"]: (it.get("paper") or (it.get("provenance") or {}).get("source") or "single") for it in items[s]} for s in SETS}
        def pool(versions, sets, name):
            res = {}
            for v in versions:
                per_paper = {}
                for s in sets:
                    for i, labv in lab[s].items():
                        row = rows.get((s, v), {}).get(i)
                        if row is None:
                            continue
                        pp = per_paper.setdefault(f"{s}:{paper_of[s][i]}", {"plan": [0, 0], "refusal": [0, 0]})
                        kind = "refusal" if labv[0] == "refusal" else "plan"
                        pp[kind][1] += 1
                        pp[kind][0] += row["ok"]
                res[v] = {kind: {"k": sum(x[kind][0] for x in per_paper.values()), "n": sum(x[kind][1] for x in per_paper.values())} for kind in ("plan", "refusal")}
                res[v]["n_papers"] = len(per_paper)
                rng = random.Random(SEED)
                keys = list(per_paper)
                boots = {"plan": [], "refusal": []}
                for _ in range(4000):
                    pick = [rng.choice(keys) for _ in keys]
                    for kind in ("plan", "refusal"):
                        k_ = sum(per_paper[q][kind][0] for q in pick); n_ = sum(per_paper[q][kind][1] for q in pick)
                        if n_:
                            boots[kind].append(k_ / n_)
                for kind in ("plan", "refusal"):
                    b = sorted(boots[kind])
                    res[v][kind]["cluster_bootstrap95"] = [round(b[int(0.025 * len(b))], 3), round(b[int(0.975 * len(b)) - 1], 3)] if b else None
                    res[v][kind]["wilson"] = wilson(res[v][kind]["k"], res[v][kind]["n"])
            out["pools"][f"{labels}|{name}"] = {"sets": sets, "versions": res}
        for v in RULE + ["llmv0"]:
            wide = [s for s in SETS if status(s, v).startswith("blind")]
            pool([v], wide, f"blind to {v}")
            strict = [s for s in SETS if status(s, v) == "blind"]
            if strict != wide:
                pool([v], strict, f"strictly blind to {v}")
        # the sets blind to every rule-planner version, with the planners that never saw them
        every = [s for s in SETS if all(status(s, v) == "blind" for v in RULE)]
        if every:
            pool(["base", "it4", "llmv0"], every, "blind to every version")
        for a, b in (("base", "it1"), ("base", "it2"), ("base", "it3"), ("base", "it4"), ("base", "llmv0"), ("it3", "it4"), ("it3", "llmv0")):
            sets = [s for s in SETS if blind_to_both(s, a, b)]
            if sets:
                pool([a, b], sets, f"{a} vs {b}, both blind")
            strict = [s for s in SETS if status(s, a) == "blind" and status(s, b) == "blind"]
            if strict and strict != sets:
                pool([a, b], strict, f"{a} vs {b}, both strictly blind")
        # 4. per-paper view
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
        # 5. analysis-level against upstream
        st = {}
        for (s, v), r in rows.items():
            for stratum in ("analysis-level", "upstream"):
                d = {"plan": [0, 0], "refusal": [0, 0]}
                for i, row in r.items():
                    if i not in lab[s]:
                        continue
                    up = attrs.get(s, {}).get(i, {}).get("upstream")
                    if (stratum == "upstream") != bool(up):
                        continue
                    kind = "refusal" if lab[s][i][0] == "refusal" else "plan"
                    d[kind][1] += 1
                    d[kind][0] += row["ok"]
                st[f"{s}|{v}|{stratum}"] = d
        out["strata"][labels] = st
        # ---- markdown
        md += [f"## Labels: {labels}", "", "### Cells (exact of plan items; refusals correct; Wilson 95%; decomposition of the plan items)", "",
               "| set | planner | status | plan items | exact | Wilson | refusals | Wilson | reference inside plan | extra only | part | refused | without | macro P | macro R |",
               "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for s in SETS:
            for v in PLANNERS:
                c = cells.get(f"{s}|{v}")
                if not c:
                    continue
                d = c["decomposition"]
                md.append(f"| {s} | {v} | {c['status']} | {c['n_plan']} | {c['exact']} | {c['exact_wilson']} | {c['refusals']}/{c['n_refusal']} | {c['refusal_wilson']} | {c['reference_inside_plan']} | {d['extra only']} | {d['part of reference']} | {d['refused']} | {d['without reference']} | {c['macro_precision']} | {c['macro_recall']} |")
        md += ["", "### Transfer matrix (items; gained and lost)", "",
               "| iteration | set | status | refusals before → after | gained | lost | points | exact before → after | gained | lost | open refusal failures before | pre-registered reading |",
               "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for k, e in transfer.items():
            for s, d in e["sets"].items():
                md.append(f"| {k} | {s} | {d['status']} | {d['refusals_before']} → {d['refusals_after']} of {d['n_refusal']} | {len(d['refusal_gained'])} | {len(d['refusal_lost'])} | {d['refusal_points']} | {d['exact_before']} → {d['exact_after']} of {d['n_plan']} | {len(d['exact_gained'])} | {len(d['exact_lost'])} | {d['open_refusal_failures_before']} | {d.get('preregistered', '')} |")
            b = e["blind_pool"]; so = e["source"]
            if so:
                md.append(f"| {k} | **pool of every blind status ({', '.join(b['sets'])})** | blind | — | +{b['refusal_gained']} / −{b['refusal_lost']} | | | Δ exact {b['exact_delta']:+d} of {b['n_plan']} | | | {b['open_refusal_failures_before']} | |")
                sb = e["strict_blind_pool"]
                if sb["sets"] != b["sets"]:
                    md.append(f"| {k} | **strictly blind pool ({', '.join(sb['sets'])})** | blind | — | +{sb['refusal_gained']} / −{sb['refusal_lost']} | | | Δ exact {sb['exact_delta']:+d} of {sb['n_plan']} | | | {sb['open_refusal_failures_before']} | |")
                md.append(f"| {k} | **repair source {e['repair_source']}** | in-distribution | {so['refusals_before'] if 'refusals_before' in so else ''} | Δ {so['refusal_delta']:+d} of {so['n_refusal']} | | {so['refusal_points']} | Δ exact {so['exact_delta']:+d} of {so['n_plan']} | | | | |")
        md += ["", "### Like-for-like pools (sets blind to both versions; cluster bootstrap over papers in brackets)", "", "| pool | planner | sets | papers | exact | [bootstrap] | refusals | [bootstrap] |", "|---|---|---|---|---|---|---|---|"]
        for name, p in out["pools"].items():
            if not name.startswith(labels + "|"):
                continue
            for v, r in p["versions"].items():
                md.append(f"| {name.split('|')[1]} | {v} | {', '.join(p['sets'])} | {r['n_papers']} | {r['plan']['k']}/{r['plan']['n']} | {r['plan']['cluster_bootstrap95']} | {r['refusal']['k']}/{r['refusal']['n']} | {r['refusal']['cluster_bootstrap95']} |")
        md += ["", "### Per paper", "", "| set | planner | paper | exact | refusals |", "|---|---|---|---|---|"]
        for key, d in pp.items():
            s, v = key.split("|")
            for paper, x in sorted(d.items()):
                md.append(f"| {s} | {v} | {paper[:60]} | {x['plan'][0]}/{x['plan'][1]} | {x['refusal'][0]}/{x['refusal'][1]} |")
        md += ["", "### Analysis-level against upstream requests", "", "| set | planner | stratum | exact | refusals |", "|---|---|---|---|---|"]
        for key, d in st.items():
            s, v, stratum = key.split("|")
            md.append(f"| {s} | {v} | {stratum} | {d['plan'][0]}/{d['plan'][1]} | {d['refusal'][0]}/{d['refusal'][1]} |")
        md.append("")
    (ROOT / "results" / "heldout_transfer_tables.md").write_text("\n".join(md))
    (PB / "transfer_analysis.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    print("\n".join(md))


if __name__ == "__main__":
    main()
