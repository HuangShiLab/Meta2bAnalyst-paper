"""Build the development-versus-held-out comparison table from frozen
aggregates. Nothing is typed by hand: every cell is read from an aggregate
written by scripts/planner_aggregate.py (or the frozen development aggregate).

Outputs
  results/planner_benchmark/heldout_comparison.json   machine-readable
  results/heldout_comparison_table.md                 markdown table for the manuscript
  results/heldout_items_supplementary.md              per-item listing with provenance (Supplementary Table)

Usage:
  python3 scripts/heldout_report.py
A set is included only when both its pre-fix and post-fix aggregates exist.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PB = ROOT / "results" / "planner_benchmark"
RES = ROOT / "results"


def load(p: Path):
    return json.loads(p.read_text()) if p.exists() else None


def cell(a: dict) -> dict:
    return {
        "exact": f"{a['exact_items']}/{a['n_module_items']}",
        "exact_wilson95": "–".join(str(v) for v in a["exact_rate_wilson95"]),
        "macro_f1": f"{a['macro']['f1']:.3f}",
        "micro_f1": f"{a['micro']['f1']:.3f}",
        "micro_precision": f"{a['micro']['precision']:.3f}",
        "micro_recall": f"{a['micro']['recall']:.3f}",
        "refusals": f"{a['refusals_correct']}/{a['refusals_total']}",
    }


def main() -> None:
    dev = load(PB / "aggregate.json")
    par_pre = load(RES / "planner_registry_parity_prefix.json")
    par_post = load(RES / "planner_registry_parity_postfix.json")

    rows = []
    rows.append({
        "set": "Development benchmark",
        "role": "development (planner tuned on it)",
        "items": "46 module / 4 refusal",
        "pre_fix": None, "after_fix": cell(dev["rule_final"]),
        "single_model": cell(dev["llm_only_glm47"]),
    })
    for tag, items_file in (("A", "heldout_a_items.json"), ("B", "heldout_b_items.json")):
        pre = load(PB / f"heldout_{tag}_prefix_aggregate.json")
        post = load(PB / f"heldout_{tag}_postfix_aggregate.json")
        items = load(PB / items_file)
        if not (pre and post and items):
            continue
        n_mod = sum(1 for i in items["items"] if not i.get("expect_refusal"))
        n_ref = sum(1 for i in items["items"] if i.get("expect_refusal"))
        langs = {}
        for i in items["items"]:
            langs[i.get("lang", i.get("language", "?"))] = langs.get(i.get("lang"), 0) + 1
        papers = items.get("papers")
        rows.append({
            "set": f"Held-out set {tag}",
            "role": ("generalization estimate before the fix; in-distribution after it"
                     if tag == "A" else
                     "authored blind to set A; pre-fix = replication, after fix = estimate for the shipped planner"),
            "items": f"{n_mod} module / {n_ref} refusal",
            "languages": langs,
            "sources": (len(papers) if isinstance(papers, list) else items.get("_meta", "")[:0]),
            "pre_fix": cell(pre), "after_fix": cell(post),
            "single_model": "not run (provider balance exhausted)",
        })
    parity = None
    if par_pre:
        def pcell(a):
            f = a["by_family"]
            sil = sum(1 for r in a["rows"] if not r["pass"] and r["planned"])
            fails = sum(1 for r in a["rows"] if not r["pass"])
            zh = [r for r in a["rows"] if r["family"] == "canonical" and r["lang"] == "zh"]
            en = [r for r in a["rows"] if r["family"] == "canonical" and r["lang"] == "en"]
            return {"all": f"{a['n_pass']}/{a['n_probes']}",
                    "canonical_en": f"{sum(1 for r in en if r['pass'])}/{len(en)}",
                    "canonical_zh": f"{sum(1 for r in zh if r['pass'])}/{len(zh)}",
                    "description": f"{f['description']['pass']}/{f['description']['n']}",
                    "unrequested_plans_among_failed": f"{sil}/{fails}"}
        parity = {"pre_fix": pcell(par_pre), "after_fix": pcell(par_post) if par_post else None}

    out = {"rows": rows, "planner_registry_parity": parity}
    (PB / "heldout_comparison.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))

    md = ["| Set | Items | Exact before fix (95% CI) | Macro-F1 before | Refusals before | "
          "Exact after fix (95% CI) | Macro-F1 after | Refusals after | Single model (macro-F1) |",
          "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        pre, post = r["pre_fix"], r["after_fix"]
        md.append("| {} | {} | {} | {} | {} | {} | {} | {} | {} |".format(
            r["set"] if pre else r["set"] + "*",
            r["items"],
            f"{pre['exact']} ({pre['exact_wilson95']})" if pre else "not applicable",
            pre["macro_f1"] if pre else "not applicable",
            pre["refusals"] if pre else "not applicable",
            f"{post['exact']} ({post['exact_wilson95']})",
            post["macro_f1"], post["refusals"],
            r["single_model"]["macro_f1"] if isinstance(r["single_model"], dict) else r["single_model"]))
    if parity:
        md += ["", "| Planner–registry parity probes | All probes | Module names, English | "
               "Module names, Chinese | Registry-description terms | Unrequested plans among failed probes |",
               "|---|---|---|---|---|---|"]
        for label, key in (("Before fix", "pre_fix"), ("After fix", "after_fix")):
            c = parity.get(key)
            if c:
                md.append(f"| {label} | {c['all']} | {c['canonical_en']} | {c['canonical_zh']} | "
                          f"{c['description']} | {c['unrequested_plans_among_failed']} |")
    md += ["", "*The development benchmark has no pre-fix column: it is the set the planner was tuned on."]
    (RES / "heldout_comparison_table.md").write_text("\n".join(md) + "\n")

    # ── Supplementary: per-item listing with provenance ─────────────────
    sup = ["# Held-out items with provenance", ""]
    for tag, items_file in (("A", "heldout_a_items.json"), ("B", "heldout_b_items.json")):
        items = load(PB / items_file)
        if not items:
            continue
        sup += [f"## Held-out set {tag}", "", items.get("_meta", ""), ""]
        papers = items.get("papers")
        if isinstance(papers, list):
            sup += ["| Source | Design |", "|---|---|"]
            sup += [f"| {p.get('citation', '')} ({p.get('url', '')}) | {p.get('design', '')} |"
                    for p in papers]
            sup.append("")
        sup += ["| ID | Tier | Lang. | Session | Request | Reference | Outcome before fix | Outcome after fix | Source sentence |",
                "|---|---|---|---|---|---|---|---|---|"]
        rows_pre = {r["item_id"]: r for r in (load(PB / f"heldout_{tag}_prefix_rule.json") or [])}
        rows_post = {r["item_id"]: r for r in (load(PB / f"heldout_{tag}_postfix_rule.json") or [])}

        def outcome(r):
            if not r:
                return "–"
            if r.get("kind") == "refusal":
                return "refused" if r.get("got_refusal") else "planned " + ", ".join(r.get("planned") or [])
            if r.get("ok"):
                return "exact"
            return ("asked for clarification" if r.get("got_refusal")
                    else "planned " + ", ".join(r.get("planned") or ["nothing"]))

        for it in items["items"]:
            ctx = ", ".join(Path(f).name for f in it["ctx"]["files"]) or "no data"
            sup.append("| {} | {} | {} | {} | {} | {} | {} | {} | {} |".format(
                it["id"], it.get("tier", ""), it.get("lang", it.get("language", "")), ctx,
                it["query"].replace("|", "/"),
                ", ".join(it["ref"]) if it.get("ref") else "must be refused",
                outcome(rows_pre.get(it["id"])), outcome(rows_post.get(it["id"])),
                (it.get("provenance") or {}).get("quote", "").replace("|", "/")))
        sup.append("")
    (RES / "heldout_items_supplementary.md").write_text("\n".join(sup) + "\n")
    print("wrote heldout_comparison.json, heldout_comparison_table.md, heldout_items_supplementary.md")
    print("sets:", [r["set"] for r in rows], "| parity after fix:", bool(parity and parity.get("after_fix")))


if __name__ == "__main__":
    main()
