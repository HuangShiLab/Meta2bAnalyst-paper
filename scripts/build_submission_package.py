"""Export figure source data and assemble the submission package.

Source data (CSV, one file per figure panel) are written to
results/source_data/ from the same frozen files the figures are drawn from.

The package is assembled in submission_package/ (not versioned; rebuilt on
demand) with TIFFs, and a manifest with SHA-256 digests is written to
results/submission_package_manifest.json.

Usage:  python3 scripts/build_submission_package.py
"""
from __future__ import annotations

import csv
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "results"
PB = R / "planner_benchmark"
PP = R / "paper_plan_provenance"
RA = PB / "reference_adjudication"
FIG = ROOT / "figures"
PKG = ROOT / "submission_package"
SD = R / "source_data"
PLANNERS = ["base", "it1", "it2", "it3", "it4", "llmv0", "llmv1"]
# the figures the package ships: vector figures (PDF, rendered to a 600-dpi TIFF) and, apart, screen captures shipped as taken.
# scripts/check_claims.py reads both lists against the figures the built texts embed (the capture of Supplementary Fig. 6 was
# absent from the package of 2026-12-29, when only the vector figures were listed).
VECTOR_FIGURES = {"Fig1_architecture.pdf": "Fig1", "Fig2_library_matrix.pdf": "Fig2", "Fig3_builder.pdf": "Fig3", "Fig4_plans_entities.pdf": "Fig4",
                  "Fig5_blind_evaluation.pdf": "Fig5",
                  "SupplementaryFig1_mediation.pdf": "Supplementary_Figure_1", "SupplementaryFig2_development_benchmark.pdf": "Supplementary_Figure_2",
                  "SupplementaryFig3_timeline.pdf": "Supplementary_Figure_3", "SupplementaryFig4_language_model.pdf": "Supplementary_Figure_4",
                  "SupplementaryFig5_relabel.pdf": "Supplementary_Figure_5"}
CAPTURES = {"SupplementaryFig6_plan_card": "Supplementary_Figure_6"}     # stem under figures/submission -> name in the package (png and tiff)


def load(p: Path):
    return json.loads(p.read_text())


def write_csv(name: str, header, rows) -> None:
    with open(SD / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def source_data() -> None:
    SD.mkdir(exist_ok=True)
    for old in SD.glob("*.csv"):
        old.unlink()
    t = load(PB / "transfer_analysis.json")
    t_cells = t["cells"]["first"]
    tl = load(PB / "blinding_timeline.json")
    ra = load(RA / "summary.json")
    sets = sorted({k.split("|")[0] for k in t["cells"]["first"]})

    # v9 Supplementary Figure 3 (timeline) was v8 Figure 1a
    reg = load(R / "v9" / "module_registry_dump.json")
    write_csv("Fig1b_Fig2a_registry_fidelity.csv", ["category", "fidelity", "n_modules"],
              [[cat, fid, n] for (cat, fid), n in sorted(Counter((m["category"], m["fidelity"]) for m in reg["modules"].values()).items())])
    # v9 Figure 2: the acceptance matrix
    mx9 = load(R / "v9" / "sample_data_matrix.json")
    write_csv("Fig2b_matrix_by_dataset.csv", ["dataset", "cells", "complete", "refused", "crash", "skipped"],
              [[d, x["cells"], x["complete"], x["refused"], x["crash"], x["skipped"]] for d, x in mx9["by_dataset"].items()])
    write_csv("Fig2c_refusal_conditions.csv", ["condition", "cells"], mx9["all_reasons"])
    # v9 Figure 3: the round trip and the engine against itself
    eq9 = load(R / "v9" / "workflow_builder_equivalence.json")
    write_csv("Fig3b_round_trips.csv", ["playbook", "dataset", "steps", "statistics_compared", "plan_identical_after_round_trip", "layout_identical_after_round_trip",
                                        "outcomes_identical_engine_repeat", "outcomes_identical_round_trip", "statistics_identical_engine_repeat", "statistics_identical_round_trip",
                                        "statistics_max_relative_difference", "seconds_run_a", "seconds_run_b", "seconds_reloaded", "refused_steps"],
              [[r["playbook"], r["dataset"], r["n_steps"], r["engine_repeat"]["statistics_compared_steps"], r["plan_identical_after_round_trip"], r["layout_identical_after_round_trip"],
                r["engine_repeat"]["same_steps_and_outcomes"], r["round_trip"]["same_steps_and_outcomes"], r["engine_repeat"]["statistics_identical"],
                r["round_trip"]["statistics_identical"], max(r["engine_repeat"]["max_relative_difference"], r["round_trip"]["max_relative_difference"]),
                r["direct_a_seconds"], r["direct_b_seconds"], r["reloaded_seconds"],
                " ".join(sorted(k for k, v in r["direct_steps"].items() if v["outcome"] != "step_complete"))] for r in eq9["round_trips"]])
    write_csv("Fig3b_refusals.csv", ["case", "status", "expected", "detail"], [[r["case"], r["status"], r["expected"], r["detail"]] for r in eq9["refusals"]])
    cv9 = load(R / "v9" / "workflow_builder_canvas_roundtrip.json")
    write_csv("Fig3c_canvas_roundtrip.csv", ["plan", "session", "steps", "complete", "statistics_compared", "statistics_identical", "outcomes_equal",
                                              "stream_equal_without_timing_and_key_order", "plan_equal_after_load", "layout_equal_after_load",
                                              "server_keeps_posted", "edit_carried_exactly", "steps_refused"],
              [[p_["plan"], sess, v["n_steps"], v["n_complete"], sum(1 for x in v["steps"] if "summary_identical" in x),
                sum(1 for x in v["steps"] if x.get("summary_identical")), v["outcomes_equal"], v.get("stream_identical_without_timing"),
                p_["identity"]["plan_equal"], p_["identity"]["layout_equal"], p_.get("stored_equals_posted"),
                p_["edit"]["expected_plan_equals"] and p_["edit"]["expected_layout_equals"],
                " ".join(sorted(x["id"] for x in v["steps"] if x.get("outcome_1") != "step_complete"))]
               for p_ in cv9["plans"] for sess, v in p_["runs"]["per_session"].items()])
    write_csv("SuppFig3_timeline.csv", ["kind", "name", "event", "local_time"],
              [["version", v, "frozen at", tl["frozen_at"][v]] for v in tl["versions"]] +
              [["version", v, "content first in the software repository", e["content_first_in_software"]["time"]]
         for v, e in tl["versions"].items() if e.get("content_first_in_software")] +
              [["version", v, "hash first recorded in the paper repository", e["hash_first_recorded_in_paper"]["time"]]
         for v, e in tl["versions"].items() if e.get("hash_first_recorded_in_paper")] +
              [["set", s, k.replace("_", " "), e["time"]] for s in sets for k, e in tl["sets"][s].items()] +
              [["set", s, "a run of any version first recorded", e["time"]] for s, e in tl["first_run_of_any_version"].items()])
    write_csv("SuppFig3_cells.csv", ["set", "planner", "status", "exact", "n_to_plan", "refusals_correct", "n_to_refuse"],
              [[s, v, t["status"][f"{s}|{v}"], c["exact"], c["n_plan"], c["refusals"], c["n_refusal"]] for s in sets for v in PLANNERS
               for c in [t["cells"]["first"].get(f"{s}|{v}")] if c])

    # v9 Figure 5 (v8 Figure 2)
    tr = t["transfer"]["first"]
    write_csv("Fig5a_repair_source.csv", ["iteration", "set", "refusals_before", "refusals_after", "n_to_refuse", "exact_before", "exact_after", "n_to_plan", "open_refusal_failures_before", "fixed"],
              [[k, e["repair_source"], d["refusals_before"], d["refusals_after"], d["n_refusal"], d["exact_before"], d["exact_after"], d["n_plan"],
                d["open_refusal_failures_before"], len(d["refusal_gained"])] for k, e in tr.items() for d in [e["sets"][e["repair_source"]]]])
    write_csv("Fig5b_blind_sets.csv", ["iteration", "pool", "sets", "refusal_gained", "refusal_lost", "exact_gained", "exact_lost", "n_to_plan", "open_refusal_failures_before", "fixed"],
              [[k, name, " ".join(e[name]["sets"]), e[name]["refusal_gained"], e[name]["refusal_lost"],
                sum(len(e["sets"][s]["exact_gained"]) for s in e[name]["sets"]), sum(len(e["sets"][s]["exact_lost"]) for s in e[name]["sets"]),
                e[name]["n_plan"], e[name]["open_refusal_failures_before"], e[name]["open_fixed"]]
               for k, e in tr.items() for name in ("strict_blind_pool", "blind_pool") if e[name]["sets"]])
    write_csv("Fig5c_pools.csv", ["pool", "planner", "sets", "papers", "exact", "n_to_plan", "exact_bootstrap_low", "exact_bootstrap_high", "refusals_correct", "n_to_refuse",
                                  "refusal_bootstrap_low", "refusal_bootstrap_high"],
              [[name, v, " ".join(p["sets"]), r["n_papers"], r["plan"]["k"], r["plan"]["n"], *r["plan"]["cluster_bootstrap95"],
                r["refusal"]["k"], r["refusal"]["n"], *r["refusal"]["cluster_bootstrap95"]]
               for name, p in t["pools"].items() if name.startswith("first|") for v, r in p["versions"].items()])
    blind_all = [s for s in sets if all(t["status"].get(f"{s}|{v}") == "blind" for v in PLANNERS[:5])]
    write_csv("Fig5e_decomposition.csv", ["set", "planner", "exact", "extra_only", "part_of_reference", "refused", "without_reference"],
              [[s, v, *[t["cells"]["first"][f"{s}|{v}"]["decomposition"][k] for k in ("exact", "extra only", "part of reference", "refused", "without reference")]]
               for s in blind_all for v in ("base", "it4")])      # the eight rows panel e draws

    write_csv("Fig5d_paired.csv", ["pool", "before", "after", "endpoint", "k_before", "n_before", "k_after", "n_after", "difference_points", "ci_low", "ci_high", "share_resamples_le_zero", "papers_up", "papers_down", "papers_unchanged", "items_gained", "items_lost"],
              [[key.split("|")[1], r["before_version"], r["after_version"], kind, x["before"][0], x["before"][1], x["after"][0], x["after"][1], x["difference_points"], *x["paired_cluster_bootstrap95_points"],
                x["share_of_resamples_below_zero"], x["papers_up"], x["papers_down"], x["papers_unchanged"], x["items_gained"], x["items_lost"]]
               for key, r in t.get("paired", {}).items() if key.startswith("first|") for kind in ("plan", "refusal") for x in [r[kind]]])
    write_csv("SuppFig4d_repeats.csv", ["set", "prompt", "run", "exact", "n_plan", "refusals", "n_refusal", "requests_where_runs_differ", "n_requests"],
              [[key.split("|")[0], key.split("|")[1], i + 1, x["exact"], r["n_plan"], x["refusals"], r["n_refusal"], r["requests_where_runs_differ"], r["n_requests"]]
               for key, r in t.get("repeats", {}).items() for i, x in enumerate(r["runs"])])
    write_csv("SuppFig3_cells_status.csv", ["set", "planner", "status", "partly_exposed", "version_frozen", "frozen_evidenced_in", "items_committed", "run_committed"],
              [[c["set"], c["version"], c["status"], c["partly_exposed"], c["version_frozen"], c["frozen_evidenced_in"], c["items_committed"], c["this_version_first_run_committed"]] for c in tl["cells"]])

    # v9 Supplementary Figures 3 and 5 (v8 Figures 1 and 4)
    write_csv("SuppFig5a_labels.csv", ["set", "requests", "plan_first", "refusal_first", "plan_second", "refusal_second", "unresolved"],
              [[s, x["n_items"], x["first_labels"]["plan"], x["first_labels"]["refusal"], x["v2_labels"]["plan"], x["v2_labels"]["refusal"], x["n_unresolved"]] for s, x in ra["sets"].items()])
    db = load(PB / "transfer_analysis.json").get("debatable", {})
    if db:
        write_csv("SuppFig5b_debatable.csv", ["set", "plan_flagged", "plan_total", "refusal_flagged", "refusal_total"],
                  [[s, d.get("plan_flagged"), d.get("plan_total"), d.get("refusal_flagged"), d.get("refusal_total")] for s, d in sorted(db.items())])
    def _variant_rows(labels, variant, label, ss, planners):
        out = []
        for v in planners:
            cells_v = [t["variants"].get(labels, {}).get(f"{s}|{v}", {}).get(variant) for s in ss]
            if not all(cells_v):
                continue
            out.append([" ".join(ss), v, label,
                        sum(c["plan"][0] for c in cells_v), sum(c["plan"][1] for c in cells_v),
                        sum(c["refusal"][0] for c in cells_v), sum(c["refusal"][1] for c in cells_v)])
        return out
    lm_blind_sets = [s for s in blind_all if t["status"].get(f"{s}|llmv0") == "blind" and t["status"].get(f"{s}|llmv1") == "blind"]

    def _runs_rows(ss, planners):
        return [[" ".join(ss), v, k, sum(ra["runs"][f"{s}_{v}|{k}"]["exact"] for s in ss), sum(ra["runs"][f"{s}_{v}|{k}"]["n_exact"] for s in ss),
                 sum(ra["runs"][f"{s}_{v}|{k}"]["refusals"] for s in ss), sum(ra["runs"][f"{s}_{v}|{k}"]["n_refusals"] for s in ss)]
                for v in planners for k in ("first", "v2", "first_minus_disputed", "v2_minus_disputed") if all(f"{s}_{v}|{k}" in ra["runs"] for s in ss)]

    # the rule rows cover the panel's E–H block; the language-model rows its G,H block
    write_csv("SuppFig5d_rescoring.csv", ["sets", "planner", "variant", "exact", "n_exact", "refusals", "n_refusals"],
              _runs_rows(blind_all, [v for v in PLANNERS if not v.startswith("llm")]) +
              _runs_rows(lm_blind_sets, [v for v in PLANNERS if v.startswith("llm")]) +
              _variant_rows("first", "not_debatable", "first_minus_debatable", blind_all, [v for v in PLANNERS if not v.startswith("llm")])
              + _variant_rows("v2", "not_debatable", "v2_minus_debatable", blind_all, [v for v in PLANNERS if not v.startswith("llm")])
              + _variant_rows("first", "not_debatable", "first_minus_debatable", lm_blind_sets, [v for v in PLANNERS if v.startswith("llm")])
              + _variant_rows("v2", "not_debatable", "v2_minus_debatable", lm_blind_sets, [v for v in PLANNERS if v.startswith("llm")]))

    # panel/CSV consistency (round-8 R3-M4): the rows a panel draws must be the rows its source data holds
    fig2e_rows = [r for r in (SD / "Fig5e_decomposition.csv").read_text().splitlines()[1:] if r]
    assert len(fig2e_rows) == 2 * len(blind_all) and {r.split(",")[1] for r in fig2e_rows} == {"base", "it4"}, fig2e_rows
    fig4d_variants = {r.split(",")[2] for r in (SD / "SuppFig5d_rescoring.csv").read_text().splitlines()[1:] if r}
    assert {"first_minus_debatable", "v2_minus_debatable"} <= fig4d_variants, fig4d_variants
    write_csv("SuppFig5c_agreement.csv", ["set", "requests", "decision_r1_r2", "full_r1_r2", "decision_r1_first", "decision_r2_first", "full_r1_first", "full_r2_first",
                                      "kappa_decision_r1_r2", "kappa_decision_r1_first", "changed_from_first", "unresolved", "debatable", "disputed",
                                      "changed_plan_to_refusal", "changed_refusal_to_plan", "changed_modules_only"],
              [[s, x["n_items"], *[x["agreement"][k] for k in ("decision_r1_r2", "full_r1_r2", "decision_r1_first", "decision_r2_first", "full_r1_first", "full_r2_first",
                                                               "kappa_decision_r1_r2", "kappa_decision_r1_first")],
                x["n_changed_from_first"], x["n_unresolved"], x["n_debatable"], x["n_disputed"],
                sum(1 for r in x["items"] if r["changed_from_first"] and (r["original"]["decision"], r["v2"]["decision"]) == ("plan", "refusal")),
                sum(1 for r in x["items"] if r["changed_from_first"] and (r["original"]["decision"], r["v2"]["decision"]) == ("refusal", "plan")),
                sum(1 for r in x["items"] if r["changed_from_first"] and r["original"]["decision"] == r["v2"]["decision"])] for s, x in ra["sets"].items()])

    # v9 Figure 4 (v8 Figure 5)
    ent = load(PP / "entities_table.json")["rows"]
    write_csv("Fig4b_entities.csv", ["run", "tier", "values"],
              [[run, tier, n] for (run, tier), n in sorted(Counter((r["run"], r["tier"]) for r in ent).items())])
    cov = load(PP / "coverage_summary.json")["papers"]
    write_csv("Fig4a_coverage.csv", ["paper", "analysis_steps_in_plan", "analyses_in_methods", "planned_same", "planned_different_or_partial", "not_planned", "plan_steps_without_analysis"],
              [[p["paper"], p["plan_steps_analysis"], p["analyses_in_methods"], p["planned_same"], p["planned_different_or_partial"], p["not_planned"], len(p["unmatched_steps"])] for p in cov])
    own = load(PP / "own_data_comparison.json")
    write_csv("Fig4c_own_data.csv", ["statement", "in_the_paper", "reading", "platform_and_independent_values"],
              [[k, v["paper"], v["reading"], json.dumps({q: v[q] for q in v if q not in ("paper", "reading")}, ensure_ascii=False)] for k, v in own.items() if k.startswith("S")])
    pro = load(R / "entity_cross_study_probes.json")["probes"]
    write_csv("Fig4d_probes.csv", ["verdict", "source_schema", "column", "class", "target_schema", "returned", "tier"],
              [[x["verdict"], x["source"], x["column"], x["class"] or "", x["target"], x["hit"] or "", x["method"] or ""] for x in pro])
    # Supplementary Figure 2 and v9 Supplementary Figure 4 (v8 Figure 3)
    dev = load(PB / "aggregate.json")
    write_csv("SuppFig4a_lm_source.csv", ["set", "prompt", "run", "exact", "n_plan", "refusals", "n_refusal"],
              [[s, p_, "first", c["exact"], c["n_plan"], c["refusals"], c["n_refusal"]]
               for s in sorted({k.split("|")[0] for k in t_cells}) for p_ in ("llmv0", "llmv1")
               for c in [t_cells.get(f"{s}|{p_}")] if c])
    tr1 = t.get("transfer", {}).get("first", {}).get("llmv1")
    if tr1:
        write_csv("SuppFig4b_lm_blind.csv", ["set", "refusal_gained", "refusal_lost", "exact_gained", "exact_lost", "n_to_refuse", "n_to_plan"],
                  [[s, len(d["refusal_gained"]), len(d["refusal_lost"]), len(d["exact_gained"]), len(d["exact_lost"]), d["n_refusal"], d["n_plan"]]
                   for s, d in sorted(tr1["sets"].items())])
    common = t.get("pools", {}).get("first|blind to every rule-planner version and to every prompt")
    if common:
        write_csv("SuppFig4c_lm_common.csv", ["planner", "exact", "n_plan", "exact_bootstrap_low", "exact_bootstrap_high", "refusals", "n_refusal", "refusal_bootstrap_low", "refusal_bootstrap_high"],
                  [[v, r["plan"]["k"], r["plan"]["n"], r["plan"]["cluster_bootstrap95"][0], r["plan"]["cluster_bootstrap95"][1],
                    r["refusal"]["k"], r["refusal"]["n"], r["refusal"]["cluster_bootstrap95"][0], r["refusal"]["cluster_bootstrap95"][1]]
                   for v, r in common["versions"].items()])
    write_csv("SuppFig2_development_benchmark.csv", ["configuration", "macro_f1", "exact", "n_module_items", "refusals_correct", "n_refusal_items", "llm_calls"],
              [[name, round(dev[key]["macro"]["f1"], 4), dev[key]["exact_items"], dev[key]["n_module_items"], dev[key]["refusals_correct"], dev[key]["refusals_total"], calls]
               for name, key, calls in (("Rule planner", "rule_final", 0), ("Production (0 model calls; equals the rule rows by construction)", "rule_final", 0), ("Context-blind single model", "llm_only_glm47", 50))])
    print("source data ->", sorted(p.name for p in SD.iterdir()))


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def package() -> None:
    for script in ("agent_sessions.py",            # first: Table S47 must be built from the current ledger
                   "heldout_timeline.py", "heldout_transfer_analysis.py", "make_table_heldout.py", "make_table_plan_sources.py",
                   "build_supplementary.py", "heldout_validate_all.py", "paper_numbers.py", "build_manuscript.py"):
        subprocess.run([sys.executable, str(ROOT / "scripts" / script)], check=True, capture_output=True)
    subprocess.run([sys.executable, str(ROOT / "scripts" / "check_claims.py")], check=True)
    for fig in ("make_fig1_architecture_v9.py", "make_fig2_library_matrix_v9.py", "make_fig3_builder_v9.py", "make_fig4_plans_entities_v9.py",
                "make_fig5_blind_evaluation_v9.py", "make_suppfig2_development_v1.py", "make_suppfig3_timeline_v9.py",
                "make_suppfig4_language_model_v9.py", "make_suppfig5_relabel_v9.py"):
        subprocess.run([sys.executable, str(FIG / "src" / fig)], check=True, capture_output=True, cwd=str(FIG / "src"))
    subprocess.run([sys.executable, str(ROOT / "scripts" / "build_docx.py")], check=True)
    if PKG.exists():
        shutil.rmtree(PKG)
    for sub in ("text", "figures", "tables", "source_data"):
        (PKG / sub).mkdir(parents=True)
    M = ROOT / "manuscript"
    shutil.copy(M / "COVER_LETTER.md", PKG / "text" / "cover_letter.md")
    shutil.copy(M / "meta2banalyst_manuscript_numbered.md", PKG / "text" / "manuscript.md")
    shutil.copy(M / "meta2banalyst_manuscript.docx", PKG / "text" / "manuscript.docx")
    shutil.copy(M / "SUPPLEMENTARY_INFORMATION.md", PKG / "text" / "supplementary_information.md")
    shutil.copy(M / "SUPPLEMENTARY_INFORMATION.docx", PKG / "text" / "supplementary_information.docx")
    shutil.copy(M / "SUPPLEMENTARY_TABLES.docx", PKG / "text" / "supplementary_tables.docx")
    raw = PKG / "text" / "_cover_raw.docx"
    subprocess.run(["pandoc", str(M / "COVER_LETTER.md"), "-o", str(raw)], check=True)
    subprocess.run([sys.executable, str(ROOT / "scripts" / "style_manuscript_docx.py"), str(raw), str(PKG / "text" / "cover_letter.docx")],
                   check=True, capture_output=True)
    raw.unlink()
    sub = FIG / "submission"
    names = VECTOR_FIGURES
    with tempfile.TemporaryDirectory() as tmp:
        for src, name in names.items():
            shutil.copy(sub / src, PKG / "figures" / f"{name}.pdf")
            subprocess.run(["pdftoppm", "-png", "-r", "600", str(sub / src), f"{tmp}/{name}"], check=True)
            im = Image.open(Path(f"{tmp}/{name}-1.png"))
            im.save(PKG / "figures" / f"{name}.tiff", compression="tiff_lzw", dpi=(600, 600))
            print(f"   {name}: {im.size[0]}x{im.size[1]} px")
    # the captures are screen captures of the interface, not vector figures: their own PNG and TIFF are shipped as taken
    # (figures/src/suppfig6_capture.spec.ts; 300 dpi, the browser's device scale)
    for stem, name in CAPTURES.items():
        for ext in ("png", "tiff"):
            shutil.copy(sub / f"{stem}.{ext}", PKG / "figures" / f"{name}.{ext}")
            print(f"   {name} ({ext}): {Image.open(sub / f'{stem}.{ext}').size}")
    shutil.copy(R / "table1_plan_sources.md", PKG / "tables" / "Table1_plan_sources.md")
    shutil.copy(R / "supplementary_tables.md", PKG / "tables" / "supplementary_tables.md")
    for f in sorted(SD.glob("*.csv")):
        shutil.copy(f, PKG / "source_data" / f.name)
    items = load(R / "items_for_authors.json")
    lines = ["# Items that need the authors before submission", "",
             "Everything below requires a resource, a confirmation or an external action that the automated workflow cannot supply. "
             "The manuscript states each one honestly in the meantime.", ""]
    for c in items:
        lines.append(f"- **{c['id']} — {c['title']}.** Where: {c['where']}. What is needed: {c['needed']}.")
    (PKG / "ITEMS_FOR_AUTHORS.md").write_text("\n".join(lines) + "\n")
    (PKG / "README.md").write_text(
        "# Submission package: Meta2bAnalyst (Nature Methods, Article)\n\n"
        "Built " + subprocess.run(["date", "+%Y-%m-%d %H:%M"], capture_output=True, text=True).stdout.strip() + " by scripts/build_submission_package.py.\n\n"
        "- text/manuscript.docx — main text with figures after the legends and tables at the end\n"
        "- text/supplementary_information.docx — Supplementary Methods, Figs. 1–6\n"
        f"- text/supplementary_tables.docx — Tables S1–S{len(load(R / 'si_table_numbers.json'))} (landscape)\n"
        "- text/cover_letter.docx\n"
        "- figures/ — Figs. 1–5 and Supplementary Figs. 1–5 as PDF (vector) and TIFF (600 dpi); "
        "Supplementary Fig. 6, a screen capture of the interface, as PNG and TIFF at the capture's 300 dpi\n"
        "- source_data/ — one CSV per figure panel\n"
        "- ITEMS_FOR_AUTHORS.md — what still needs the authors\n")
    # the assembled package is read back: every figure the lists name is present in every form it is shipped in
    absent = [f"{name}.{ext}" for name in VECTOR_FIGURES.values() for ext in ("pdf", "tiff") if not (PKG / "figures" / f"{name}.{ext}").exists()]
    absent += [f"{name}.{ext}" for name in CAPTURES.values() for ext in ("png", "tiff") if not (PKG / "figures" / f"{name}.{ext}").exists()]
    if absent:
        sys.exit("figures missing from the assembled package: " + ", ".join(absent))
    manifest = {str(p.relative_to(PKG)): {"sha256": sha(p), "bytes": p.stat().st_size}
                for p in sorted(PKG.rglob("*")) if p.is_file()}
    (R / "submission_package_manifest.json").write_text(json.dumps(manifest, indent=1))
    print(f"package -> {PKG} ({len(manifest)} files, {sum(v['bytes'] for v in manifest.values()) // 1_000_000} MB)")


if __name__ == "__main__":
    source_data()
    package()
