"""Generate Supplementary Tables for the manuscript from frozen evidence.

Reads only the frozen JSONs under results/ and writes
results/supplementary_tables.md (markdown). Never hand-edit the output.

Run from the repository root:  python3 scripts/export_supplementary.py
"""
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "results"
OUT = []


def widths(headers, rows, lo=3, hi=48):
    """Relative column widths for a pandoc pipe table: dash counts follow the
    typical cell length of each column, so wide text columns stay wide."""
    out = []
    for j in range(len(headers)):
        lens = sorted(len(str(r[j])) for r in rows) or [0]
        typical = lens[int(0.8 * (len(lens) - 1))]
        out.append(max(lo, min(hi, max(6, typical // 3))))
    return out


def load(rel):
    return json.loads((R / rel).read_text())


def table(headers, rows):
    OUT.append("| " + " | ".join(headers) + " |")
    OUT.append("|" + "|".join("-" * n for n in widths(headers, rows)) + "|")
    for r in rows:
        OUT.append("| " + " | ".join(str(x) for x in r) + " |")
    OUT.append("")


# ── S1: benchmark items ────────────────────────────────────────────────
items = load("planner_benchmark/items.json")["items"]
OUT.append("## Table S1. Planning-accuracy benchmark items (n = 50)\n")
table(["ID", "Lang", "Tier", "Query", "Reference modules / expected",
       "Session"],
      [[i["id"], i["language"], i["tier"],
        i["query"][:80] + ("…" if len(i["query"]) > 80 else ""),
        "refusal (no plan)" if i["expect_refusal"]
        else ", ".join(i["reference"]),
        "; ".join(f"{k}={v}" for k, v in (i["session"] or {}).items())]
       for i in items])

# ── S2: per-item outcomes ─────────────────────────────────────────────
OUT.append("## Table S2. Per-item outcomes by configuration\n")
rows = []
modes = {m: load(f"planner_benchmark/{m}.json")
         for m in ("rule_final", "production_final", "llm_only_glm47")}
for iid in [i["id"] for i in items]:
    cells = [iid]
    for m, recs in modes.items():
        r = next((x for x in recs if x["item_id"] == iid), None)
        if r is None:
            cells += ["—", "—"]
        elif r["kind"] == "refusal":
            cells += ["refusal " + ("✓" if r["ok"] else "✗"), ""]
        else:
            mark = "=" if r.get("ok") else "≠"
            detail = ""
            if r.get("extra"):
                detail += f"+{','.join(r['extra'])}"
            if r.get("missing"):
                detail += f"-{','.join(r['missing'])}"
            cells += [mark, detail]
    rows.append(cells)
table(["Item", "rule", "diff", "production", "diff", "llm-only", "diff"], rows)

# ── S3: aggregates ─────────────────────────────────────────────────────
agg = load("planner_benchmark/aggregate.json")
OUT.append("## Table S3. Aggregates with uncertainty\n")
rows = []
for m, a in agg.items():
    lo, hi = a["exact_rate_wilson95"]
    rows.append([m, a["n_module_items"], f"{a['exact_items']}/{a['n_module_items']}",
                 f"{lo:.3f}–{hi:.3f}",
                 a["macro"]["precision"], a["macro"]["recall"], a["macro"]["f1"],
                 a["micro"]["precision"], a["micro"]["recall"], a["micro"]["f1"],
                 f"{a['refusals_correct']}/{a['refusals_total']}"])
table(["Mode", "n", "exact", "exact 95% CI", "macro P", "macro R",
       "macro F1", "micro P", "micro R", "micro F1", "refusals"], rows)

# ── S4: null calibration ───────────────────────────────────────────────
cal = load("null_calibration.json")
OUT.append("## Table S4. Null-calibration simulations\n")
rows = []
for mod, c in cal.items():
    if mod == "causal_effect":
        rows.append(["causal_effect (cross-sectional WLS/HC1)",
                     f"400 reps, planted ATE = {c['planted_ate']}, "
                     "confounded exposure, correct PS",
                     f"coverage {c['cross_sectional_WLS_HC1']['coverage']}",
                     f"bias {c['cross_sectional_WLS_HC1']['bias']}"])
        rows.append(["causal_effect (longitudinal clustered)",
                     f"400 reps, planted ATE = {c['planted_ate']}, "
                     "40 subjects x 3 times",
                     f"coverage {c['longitudinal_clustered']['coverage']}",
                     f"bias {c['longitudinal_clustered']['bias']}"])
    elif isinstance(c, dict) and "typeI_alpha0.05" in c:
        ks = c.get("ks_uniformity") or {}
        rows.append([mod, c["design"],
                     f"type-I {c['typeI_alpha0.05']}"
                     + (f", any-sig {c['per_run_any_significant']}"
                        if "per_run_any_significant" in c else
                        f", global FDR {c.get('global_false_discovery_rate')}"
                        if "global_false_discovery_rate" in c else ""),
                     f"KS D={ks.get('D')} p={ks.get('p')}"])
table(["Module", "Design", "Result", "Uniformity"], rows)

# ── S5: entity resolution ──────────────────────────────────────────────
ev = load("entity_resolution_eval.json")
OUT.append("## Table S5. Adversarial entity-resolution evaluation\n")
rows = []
for ds, d in ev["per_dataset"].items():
    if "error" in d:
        rows.append([ds, d["n_cols"], "excluded", d["error"], "", ""])
        continue
    ok = sum(1 for x in d["rows"] if x["ok"])
    bad = "; ".join(f"{x['kind']}({x['value']})->{x['resolved']}"
                    for x in d["rows"] if not x["ok"]) or "—"
    rows.append([ds, d["n_columns"], d["target"], f"{ok}/{len(d['rows'])}",
                 bad])
table(["Dataset", "n columns", "Target", "Correct", "Non-resolutions"],
      rows)
OUT.append(f"Overall: {ev['n_probes']} probes, accuracy "
           f"{ev['accuracy']}, mis-resolution rate "
           f"{ev['mis_resolution_rate']}, decoy-acceptable "
           f"{ev['decoy_acceptable_rate']}, outcome-guard "
           f"{ev['outcome_guard_ok_rate']}.\n")

# ── S6: registry cross-tab ─────────────────────────────────────────────
dump = load("module_registry_dump.json")
smap = load("module_service_map.json")
OUT.append("## Table S6. Module registry: category × implementation class\n")
ct = Counter()
for name, m in dump["modules"].items():
    cls = smap.get(name, {}).get("class", "NATIVE")
    label = {"R": "R bridge", "PY": "Python", "NATIVE": "Native",
             "APPROX": "Approximation"}.get(cls, cls)
    ct[(m["category"], label)] += 1
cats = ["preprocessing", "individual_omics", "marker", "integration",
        "visualization"]
classes = ["R bridge", "Python", "Native", "Approximation"]
rows = [[c] + [ct.get((c, k), 0) for k in classes]
        + [sum(ct.get((c, k), 0) for k in classes)] for c in cats]
rows.append(["total"] + [sum(ct.get((c, k), 0) for c in cats)
                         for k in classes] + [sum(ct.values())])
table(["Category"] + classes + ["total"], rows)

# ── S7: LLM usage ──────────────────────────────────────────────────────
usage = load("llm_usage_summary.json")
OUT.append("## Table S7. Measured LLM usage by scenario (platform log)\n")
rows = [[k, v["calls"], v["total_tokens"], v["mean_tokens_per_call"],
         v["n_users"], ", ".join(v["models"])]
        for k, v in usage["scenarios"].items()]
table(["Scenario", "Calls", "Tokens", "Mean/call", "Users", "Models"], rows)

# ── S8: mediation ground truth ─────────────────────────────────────────
gt = load("zhang2026_mediation/ground_truth.json")
OUT.append("## Table S8. Planted-chain mediation: ground truth vs recovery\n")
p = gt["planted_coefficients"]
r = gt["recovered"]
table(["Quantity", "Planted (seed 42, n = 24)", "Recovered",
       "Bootstrap 95% CI"],
      [["a", p["a"], r["a"], "—"],
       ["b", p["b"], r["b"], "—"],
       ["indirect a×b", p["indirect_ab"], r["indirect_ab"],
        f"{r['ci95'][0]:.3f}–{r['ci95'][1]:.3f}"]])

# ── S9: validation outcomes ────────────────────────────────────────────
f3 = load("fig3_validation_data.json")
OUT.append("## Table S9. Four-paper and playbook outcomes\n")
table(["Paper", "Executed", "Failed", "Cascade-skipped", "Cause"],
      [[x["label"], x["executed"], x["failed"], x["skipped"],
        x["cause"] or "—"] for x in f3["papers"]])
table(["Playbook", "Dataset", "Steps"],
      [[x["name"], x["dataset"], f"{x['steps']}/{x['steps']}"]
       for x in f3["playbooks"]])

(ROOT / "results" / "supplementary_tables.md").write_text(
    "# Supplementary Tables (generated)\n\n"
    "> Generated by `scripts/export_supplementary.py` from frozen evidence; "
    "do not hand-edit.\n\n" + "\n".join(OUT))
print("supplementary tables written:",
      len(OUT), "lines ->", ROOT / "results/supplementary_tables.md")
