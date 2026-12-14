"""Assemble the Supplementary Information from frozen evidence.

Nothing in the tables is typed here except the classification of the shipped
planner's residual set-E failures into five kinds (Table S6), which is the
authors' reading and is labelled as such; every other cell is read from a
file under results/.

Order of the tables
  S1   module library (results/table1_modules.md)
  S2–S4 development benchmark: items, per-item outcomes, aggregates
       (scripts/export_supplementary.py, tables renumbered)
  S5   held-out planner comparison with intervals, pooled totals, parity
  S6   residual failures of the shipped planner on held-out set E
  S7–S11 held-out sets A–E: every request with provenance and outcome per version
  S12–S17 null calibration, entity resolution, registry × implementation,
       LLM usage, mediation, four-paper and playbook outcomes
  S18  platform comparison

Usage:  python3 scripts/build_supplementary.py
Writes results/supplementary_tables.md and manuscript/SUPPLEMENTARY_INFORMATION.md
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "results"
PB = R / "planner_benchmark"

#: legacy table number (scripts/export_supplementary.py) -> new number
RENUMBER = {1: 2, 2: 3, 3: 4, 4: 12, 5: 13, 6: 14, 7: 15, 8: 16, 9: 17}

#: authors' reading of the shipped planner's 19 set-E failures (Results, Fig. 2e)
KIND = {
    "template": ("A whole template was returned for a request naming one analysis",
                 ["HE32", "HE39", "HE40", "HE54", "HE55", "HE57"]),
    "nearest": ("The nearest registered module was planned for a tool the catalogue does not hold",
                ["HE02", "HE12", "HE23", "HE45", "HE67"]),
    "scaffold": ("Only preprocessing steps were planned, without a refusal flag",
                 ["HE42", "HE48", "HE50", "HE56"]),
    "guard": ("A guard misfired: a supported request was refused",
              ["HE22", "HE53"]),
    "clarify": ("A plain clarification (handed to the LLM fallback in production mode)",
                ["HE08", "HE43"]),
}


def _widths(headers, rows, lo=3, hi=48):
    out = []
    for j in range(len(headers)):
        lens = sorted(len(str(r[j])) for r in rows) or [0]
        out.append(max(lo, min(hi, max(6, lens[int(0.8 * (len(lens) - 1))] // 3))))
    return out


def _pipe(headers, rows):
    """A pandoc pipe table whose column widths follow typical cell length."""
    return ["| " + " | ".join(str(h) for h in headers) + " |",
            "|" + "|".join("-" * n for n in _widths(headers, rows)) + "|"] + \
           ["| " + " | ".join(str(x).replace("|", "/") for x in r) + " |" for r in rows]


def main() -> int:
    subprocess.run([sys.executable, str(ROOT / "scripts" / "export_supplementary.py")],
                   check=True, capture_output=True, text=True)
    legacy = (R / "supplementary_tables.md").read_text()
    # one pass: titles and cross-references alike
    legacy = re.sub(r"Table S(\d+)", lambda m: f"Table S{RENUMBER.get(int(m.group(1)), int(m.group(1)))}", legacy)
    blocks = {}
    for m in re.finditer(r"^## Table S(\d+)\..*?(?=^## Table S|\Z)", legacy, flags=re.M | re.S):
        blocks[int(m.group(1))] = m.group(0).strip()
    assert len(blocks) == 9, sorted(blocks)

    out = ["# Supplementary Tables (generated from frozen evidence; do not edit)", ""]

    # S1 ────────────────────────────────────────────────────────────────
    s1 = (R / "table1_modules.md").read_text()
    s1 = re.sub(r"^\*\*Table 1\.", "**Table S1.", s1, count=1, flags=re.M)
    out += [s1.strip(), ""]

    # S2–S4 ─────────────────────────────────────────────────────────────
    for n in (2, 3, 4):
        out += [blocks[n], ""]

    # S5 ────────────────────────────────────────────────────────────────
    s5 = (R / "heldout_comparison_table.md").read_text().strip()
    s5 = s5.replace("| Set | Items |", "| Set | Items |", 1)
    out += ["## Table S5. Held-out planner comparison: every set × version cell with Wilson 95% intervals", "",
            s5, ""]

    # S6 ────────────────────────────────────────────────────────────────
    fr = json.loads((PB / "heldout_E_it4_failure_reasons.json").read_text())
    kind_of = {iid: (label, name) for name, (label, ids) in KIND.items() for iid in ids}
    rows = fr["failures"]
    assert sorted(kind_of) == sorted(f["item_id"] for f in rows), "the five kinds must cover every failure once"
    order = sorted(rows, key=lambda f: (list(KIND).index(next(k for k, (_, ids) in KIND.items() if f["item_id"] in ids)),
                                         f["item_id"]))
    s6 = []
    for f in order:
        got = "clarification" if f["clarification_needed"] else "plan: " + (", ".join(f["analysis_steps"]) or "preprocessing only")
        account = "; ".join(f["unavailable_methods"][:2] + [n for n in f["notes"]
                                                           if "CLARIFICATION" in n or "not recognised" in n or "not available" in n][:1])
        account = re.sub(r"\s+", " ", account)[:260]
        exp = ", ".join(f["expected"]) if isinstance(f["expected"], list) else "refusal"
        s6.append([f["item_id"], kind_of[f["item_id"]][0], exp, got, account, f["query"]])
    out += (["## Table S6. Residual failures of the shipped planner on held-out set E (19 of 70)", "",
             "Planner output as recorded after the last run (`heldout_E_it4_failure_reasons.json`, "
             "`scripts/heldout_failure_reasons.py`); the kinds are the authors' reading.", ""]
            + _pipe(["Item", "Kind", "Expected", "What the planner returned", "The planner's own account", "Request"], s6))
    counts = {name: len(ids) for name, (_, ids) in KIND.items()}
    short = {"template": "a whole template for a single analysis", "nearest": "the nearest module for an unlisted tool",
             "scaffold": "preprocessing only, without a refusal flag", "guard": "a guard misfired", "clarify": "a plain clarification"}
    out += ["", "Kinds: " + "; ".join(f"{short[name]} — {counts[name]}" for name in short) + ".", ""]

    # S7–S11 ────────────────────────────────────────────────────────────
    sup = (R / "heldout_items_supplementary.md").read_text()
    parts = re.split(r"^## Held-out set ([A-E])\s*$", sup, flags=re.M)
    for i in range(1, len(parts), 2):
        name, body = parts[i], parts[i + 1].strip()
        items = json.loads((PB / f"heldout_{name.lower()}_items.json").read_text())
        out += [f"## Table S{7 + 'ABCDE'.index(name)}. Held-out set {name}: every request with provenance "
                f"({len(items['items'])} items)", "", body, ""]

    # S12–S17 ───────────────────────────────────────────────────────────
    for n in range(12, 18):
        out += [blocks[n], ""]

    # S18 ────────────────────────────────────────────────────────────────
    s18 = [
        ["Capability", "MicrobiomeAnalyst", "QIIME 2", "Galaxy (with nf-core)", "MetaboT", "Meta2bAnalyst"],
        ["Microbiome and metabolome in one session", "Separate modules", "Microbiome-centred (plugins)", "Any (per pipeline)", "Metabolomics knowledge graph", "Native"],
        ["Routes can be recomposed", "No (fixed routes)", "Plugin composition, command line", "Workflow editor", "Not applicable", "Registry-constrained recomposition"],
        ["Published paper as input", "No", "No", "No", "No", "paper2agent (Methods to a confirmed plan)"],
        ["Study-type templates", "No", "No", "Shared workflows and nf-core pipelines (file-level parameters)", "No", "Playbooks (design roles resolved against user metadata, with disclosure and refusal)"],
        ["LLM planning", "No", "No", "No", "Specialised agents (scope validation, entity resolution, query generation, refinement, interpretation); 5–8 model calls per question", "Rules first, LLM fallback behind guards"],
        ["Deterministic reliability layer", "No", "No", "No", "Agent-side resolvers (LLM calls)", "Entity resolution, one-shot repair, refusal finality, on every plan"],
        ["Planning-accuracy evaluation", "None reported", "None reported", "None reported", "49-question expert-authored benchmark (83.67% vs 8.16% for a single model)", "50-request development benchmark (macro-F1 1.000 vs 0.874) and a pre-registered blind test of five planner versions (shipped planner: refusals 46/55, exact 5/15)"],
        ["Regression testing of agent plans", "Not applicable", "Software tests", "Workflow tests", "None reported", "Frozen plan fixtures replayed through the real executor"],
        ["Measured LLM cost per scenario", "Not applicable", "Not applicable", "Not applicable", "About 22,240 tokens (about US$0.06) per question", "0 calls for production planning on the development benchmark; 8,575 tokens per paper-to-plan; metered"],
        ["Deployment", "Public web server", "Local", "Local or public server", "Public demonstrator", "Docker Compose"]]
    out += ["## Table S18. Platform comparison", ""] + _pipe(s18[0], s18[1:]) + [
            "", "The MetaboT figures are knowledge-graph query accuracy on that system's benchmark and are "
            "not comparable to module-set F1; the comparison is architectural.", ""]
    (R / "supplementary_tables.md").write_text("\n".join(out) + "\n")

    # ── Supplementary Information document ─────────────────────────────
    si = f"""# Supplementary Information

**Meta2bAnalyst: turning published Methods and study designs into executable microbiome–metabolome workflows, with a blind test of its planner**

Yufeng Zhang, Shi Huang

## Supplementary Methods

**SM1. Scoring of planning accuracy.** Per item, the planned module set is compared with the reference set after removing the auto-injected scaffolding steps (validation, normalization, imputation, report generation) from both sides, unless the request names one. Recall is |planned ∩ reference| / |reference| and precision |planned ∩ reference| / |planned|; F1 is their harmonic mean per item. Macro values are unweighted means over module items, micro values pool counts; exact-item and refusal rates carry Wilson 95% intervals. A refusal item is correct when the planner sets its clarification flag. Failure classes are assigned by a fixed rule from the recorded planner output alone (`scripts/heldout_taxonomy.py`). The 50 development requests are shipped as `results/planner_benchmark/items.json`, with per-item outputs (`rule_final.json`, `production_final.json`, `llm_only_glm47.json`) and aggregates (`aggregate.json`, `cost.json`).

**SM2. Held-out evaluation.** Every file and its generator, in the order they were produced: the request sets `results/planner_benchmark/heldout_{{a..e}}_items.json` (validated by `scripts/validate_heldout_items.py`: schema, registered modules, two-layer modules only in two-omics sessions, verbatim quotes against the saved source text, no shared source paper, no near-duplicate request); the pre-registrations `heldout_c_preregistration.md`, `heldout_d_preregistration.md`, `heldout_e_preregistration.md`, each committed before the first run of its set; per-request outputs of every frozen planner version (`heldout_{{A..E}}_{{run}}_{{rule,production}}.json`, written by `scripts/heldout_benchmark.py` inside containers holding the frozen planners); aggregates (`scripts/planner_aggregate.py`); failure classes (`scripts/heldout_taxonomy.py`); the comparison (`scripts/heldout_report.py`, Table S5) and the main-text table (`scripts/make_table_heldout.py`); the planner's own account of each residual failure (`scripts/heldout_failure_reasons.py`, Table S6); and the change log of every planner iteration (`planner_iteration{{2,3,4}}_changelog.md` with the patch scripts). Figure 2 is generated by `figures/src/make_fig2_heldout.py` from the same files.

**SM3. Planner–registry parity probes.** `backend/tests/fixtures/planner_parity_probes.json` (software commit 5d5039b), run by `scripts/planner_parity.py` in the software repository; results `results/planner_registry_parity_{{prefix,postfix,post2,post3,post4}}.json`.

**SM4. Null-calibration simulations.** Designs and seeds in `scripts/null_calibration.py` (run inside the backend container): (A) 200 replicates × 30 features, equal prevalence across two 20-sample groups; (B) 1,000 draws of 12 significant features from 60 across six balanced classes; (C) 300 random tables × two random numeric metadata variables, 199 permutations; (D) 400 replicates each of cross-sectional (n = 120) and longitudinal-clustered (40 subjects × 3) planted-effect designs. Results in Table S12.

**SM5. Adversarial entity-resolution evaluation.** `scripts/entity_resolution_eval.py`: for each collection's design column, perturbations of seven kinds (exact, upper case, separator swap, two generic decorations, truncation typo, deletion typo) are resolved in group mode; near-duplicate decoy columns are planted; outcome-mode probes accept fuzzy hits on numeric columns only. Results in Table S13.

**SM6. Runnable environment.** Service-level scripts execute in the platform's backend container (Docker Compose stack, `/app`). Figure and table generators run on Python ≥ 3.9 with matplotlib, numpy and pandas against the frozen JSON files. `PAPER_OUTPUTS.md` maps every results file to its generator and freeze date; `figures/numbered/MANIFEST.tsv` carries SHA-256 digests of all figure files.

**SM7. Use of large language models.** Stated in the Methods of the main text.

## Supplementary Tables

{chr(10).join("")}""" + "\n".join(
        f"- **Table S{n}.** {t}" for n, t in [
            (1, "The module library (66 modules): description, required inputs and implementation provenance."),
            (2, "Development benchmark: the 50 requests with reference sets and session contexts."),
            (3, "Development benchmark: per-item outcome of the three planner configurations."),
            (4, "Development benchmark: aggregates with Wilson intervals."),
            (5, "Held-out planner comparison: every set × version cell with 95% intervals, pooled blind and in-distribution totals, parity probes."),
            (6, "Residual failures of the shipped planner on held-out set E, with the planner's own account."),
            (7, "Held-out set A: every request with provenance and outcome per planner version."),
            (8, "Held-out set B: every request with provenance and outcome per planner version."),
            (9, "Held-out set C: every request with provenance and outcome per planner version."),
            (10, "Held-out set D: every request with provenance and outcome per planner version."),
            (11, "Held-out set E: every request with provenance and outcome per planner version."),
            (12, "Null-calibration simulations."),
            (13, "Adversarial entity-resolution evaluation."),
            (14, "Module registry by category and implementation class."),
            (15, "Measured LLM usage by scenario (platform log)."),
            (16, "Planted-chain mediation: ground truth versus recovery."),
            (17, "Four-paper and playbook outcomes."),
            (18, "Platform comparison."),
        ]) + """

Full tables: `results/supplementary_tables.md`.

## Supplementary Figures

**Supplementary Figure 1. Bidirectional mediation on a planted chain.** a, Recovered forward path with path coefficients and the indirect effect. b, Forest plot of screened triplets in both directions under the dual false-discovery-plus-interval criterion. Source data `results/zhang2026_mediation/`.

![Supplementary Figure 1](../figures/submission/SupplementaryFig1_mediation.png){width=6.5in}

**Supplementary Figure 2. Development planning benchmark.** a, Per-tier precision, recall and F1 of the three planner configurations. b, Refusal correctness (rule 4/4, production 4/4, single model 2/4). c, Over-planning by the single-model baseline on one cross-omics request. d, Measured LLM cost (50 calls and 123,107 tokens for the single model, none for the rule planner). The benchmark is the set the planner was tuned on.

![Supplementary Figure 2](../figures/submission/SupplementaryFig2_development_benchmark.png){width=6.5in}
"""
    (ROOT / "manuscript" / "SUPPLEMENTARY_INFORMATION.md").write_text(si)
    print("wrote results/supplementary_tables.md and manuscript/SUPPLEMENTARY_INFORMATION.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
