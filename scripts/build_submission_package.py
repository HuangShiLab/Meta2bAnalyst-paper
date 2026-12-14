"""Export figure source data and assemble the submission package.

Source data (CSV, one file per figure panel) are written to
results/source_data/ from the same frozen files the figures are drawn from.

The package is assembled in submission_package/ (not versioned; rebuilt on
demand) with compressed TIFFs, and a manifest with SHA-256 digests is written
to results/submission_package_manifest.json.

Usage:  python3 scripts/build_submission_package.py
"""
from __future__ import annotations

import csv
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "results"
PB = R / "planner_benchmark"
FIG = ROOT / "figures"
PKG = ROOT / "submission_package"
SD = R / "source_data"
VERSIONS = [("base", "Baseline"), ("it1", "Iteration 1"), ("it2", "Iteration 2"), ("it3", "Iteration 3"), ("it4", "Iteration 4")]


def load(p: Path):
    return json.loads(p.read_text())


def write_csv(name: str, header, rows) -> None:
    with open(SD / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def source_data() -> None:
    SD.mkdir(exist_ok=True)
    d = load(PB / "heldout_comparison.json")
    rows = []
    for r in d["rows"][1:]:
        s = r["set"][-1]
        for k, label in VERSIONS:
            c = r["cells"].get(k)
            if c:
                a = load(PB / f"heldout_{s}_{c['run']}_aggregate.json")
                rows.append([s, label, c["relation"], a["n_module_items"], a["exact_items"], *a["exact_rate_wilson95"],
                             a["refusals_total"], a["refusals_correct"], *a["refusal_rate_wilson95"], round(a["macro"]["f1"], 4)])
    write_csv("Fig2ab_heldout_sets.csv",
              ["set", "planner_version", "relation", "n_to_plan", "exact", "exact_wilson_low", "exact_wilson_high",
               "n_to_refuse", "refusals_correct", "refusal_wilson_low", "refusal_wilson_high", "macro_f1"], rows)
    write_csv("Fig2c_gains.csv", ["iteration", "repair_source", "refusals_before", "refusals_after", "gain_points_on_repair_source",
                                  "next_blind_set", "refusals_before_blind", "refusals_after_blind", "gain_points_on_next_blind"],
              [[label, g["repair_source"], g["on_repair_source"]["before"], g["on_repair_source"]["after"], g["on_repair_source"]["gain_points"],
                g.get("next_blind_set"), g.get("on_next_blind_set", {}).get("before"), g.get("on_next_blind_set", {}).get("after"),
                g.get("on_next_blind_set", {}).get("gain_points")] for k, label in VERSIONS[1:] for g in [d["gains"][k]]])
    rows = []
    for k, label in VERSIONS:
        p = d["planner_registry_parity"][k]
        rows.append([label, p["all"].split("/")[0], p["canonical_en"].split("/")[0], p["canonical_zh"].split("/")[0],
                     p["description"].split("/")[0], *p["unrequested_plans_among_failed"].split("/")])
    write_csv("Fig2d_parity_probes.csv", ["planner_version", "all_probes_passed_of_204", "module_name_english_of_65",
                                          "module_name_chinese_of_65", "description_terms_of_74",
                                          "unrequested_plans", "failed_probes"], rows)
    tax = load(PB / "heldout_E_it4_taxonomy.json")
    write_csv("Fig2e_residual_failures_setE.csv", ["failure_class", "items"],
              [[k, v] for k, v in sorted(tax["class_counts"].items(), key=lambda kv: -kv[1])])
    dev = load(PB / "aggregate.json")
    write_csv("Fig2f_development_benchmark.csv", ["configuration", "macro_f1", "exact", "n_module_items", "refusals_correct", "n_refusal_items", "llm_calls"],
              [[name, round(dev[key]["macro"]["f1"], 4), dev[key]["exact_items"], dev[key]["n_module_items"],
                dev[key]["refusals_correct"], dev[key]["refusals_total"], calls]
               for name, key, calls in (("Rule planner", "rule_final", 0), ("Context-blind single model", "llm_only_glm47", 50))])
    f3 = load(R / "fig3_validation_data.json")
    write_csv("Fig3a_paper_steps.csv", ["paper", "executed", "failed", "cascade_skipped"],
              [[p["label"], p["executed"], p["failed"], p["skipped"]] for p in f3["papers"]])
    write_csv("Fig3b_playbooks.csv", ["playbook", "dataset", "steps", "executed"],
              [[p["name"], p["dataset"], p["steps"], p["executed"]] for p in f3["playbooks"]])
    reg = load(R / "module_registry_dump.json")
    from collections import Counter
    write_csv("Fig1b_registry_categories.csv", ["category", "modules"], sorted(Counter(m["category"] for m in reg["modules"].values()).items()))
    print("source data ->", sorted(p.name for p in SD.iterdir()))


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def package() -> None:
    subprocess.run([sys.executable, str(ROOT / "scripts" / "build_manuscript.py")], check=True)
    subprocess.run([sys.executable, str(ROOT / "scripts" / "build_supplementary.py")], check=True, capture_output=True)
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
    names = {"Fig1_architecture.pdf": "Fig1", "Fig2_planner_evaluation.pdf": "Fig2", "Fig3_validation.pdf": "Fig3",
             "SupplementaryFig1_mediation.pdf": "Supplementary_Figure_1",
             "SupplementaryFig2_development_benchmark.pdf": "Supplementary_Figure_2"}
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        for src, name in names.items():
            shutil.copy(sub / src, PKG / "figures" / f"{name}.pdf")
            # TIFF at 600 dpi from the vector file, LZW-compressed
            subprocess.run(["pdftoppm", "-png", "-r", "600", str(sub / src), f"{tmp}/{name}"], check=True)
            png = Path(f"{tmp}/{name}-1.png")
            im = Image.open(png)
            im.save(PKG / "figures" / f"{name}.tiff", compression="tiff_lzw", dpi=(600, 600))
            print(f"   {name}: {im.size[0]}x{im.size[1]} px")
    shutil.copy(R / "table1_heldout.md", PKG / "tables" / "Table1_heldout.md")
    shutil.copy(R / "supplementary_tables.md", PKG / "tables" / "supplementary_tables.md")
    for f in sorted(SD.glob("*.csv")):
        shutil.copy(f, PKG / "source_data" / f.name)
    gated = [c for c in load(R / "claim_evidence_matrix.json")["claims"] if c["status"] == "user_gated"]
    lines = ["# Items that need the authors before submission", "",
             "Everything below requires a resource, a confirmation or an external action that the automated workflow cannot supply. "
             "The manuscript states each one honestly in the meantime.", ""]
    for c in gated:
        lines.append(f"- **{c['id']} — {c['claim']}.** Where: {c['location']}. What is needed: {c['evidence']}.")
    lines += ["", "Also to confirm:", "",
              "- The list of suggested reviewers in the cover letter (no recent collaboration; e-mail addresses).",
              "- The competing-interests and author-contribution statements.",
              "- That no figure or table needs renumbering after the journal's format check."]
    (PKG / "ITEMS_FOR_AUTHORS.md").write_text("\n".join(lines) + "\n")
    (PKG / "README.md").write_text(
        "# Submission package: Meta2bAnalyst (Nature Methods, Article)\n\n"
        "Built " + subprocess.run(["date", "+%Y-%m-%d %H:%M"], capture_output=True, text=True).stdout.strip() + " by scripts/build_submission_package.py.\n\n"
        "- text/manuscript.docx — main text with figures after the legends and tables at the end\n"
        "- text/supplementary_information.docx — Supplementary Methods and Figs. 1–2\n"
        "- text/supplementary_tables.docx — Tables S1–S18 (landscape)\n"
        "- text/cover_letter.docx\n"
        "- figures/ — Figs. 1–3 and Supplementary Figs. 1–2 as PDF (vector) and TIFF (≥ 450 dpi)\n"
        "- source_data/ — one CSV per figure panel\n"
        "- ITEMS_FOR_AUTHORS.md — what still needs the authors\n")
    manifest = {str(p.relative_to(PKG)): {"sha256": sha(p), "bytes": p.stat().st_size}
                for p in sorted(PKG.rglob("*")) if p.is_file()}
    (R / "submission_package_manifest.json").write_text(json.dumps(manifest, indent=1))
    print(f"package -> {PKG} ({len(manifest)} files, {sum(v['bytes'] for v in manifest.values()) // 1_000_000} MB)")


if __name__ == "__main__":
    source_data()
    package()
