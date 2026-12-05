# Supplementary Information — Meta2bAnalyst

> 工作稿（投稿前按期刊模板转排）。所有表格由
> `scripts/export_supplementary.py` 从冻结证据生成（`results/
> supplementary_tables.md`），不手写。

## Supplementary Methods

**SM1. Planning-accuracy benchmark scoring.** Per item, the planned module
set P is compared against the reference set R after removing the BENIGN
auto-injected scaffolds (data_validator, normalization, imputation,
report_generator) from both sides: recall = |P∩R|/|R|, precision =
|P∩R|/|P|, F1 = harmonic mean. Cross-item aggregates are arithmetic
means (macro) and pooled counts (micro); exact-item rates carry Wilson
95% intervals. Refusal items are scored separately (correct = a
clarification, no plan). The 50 items with reference sets and session
contexts are shipped as `results/planner_benchmark/items.json`; per-item
raw outputs as `rule_final.json`, `production_final.json`,
`llm_only_glm47.json`; aggregates as `aggregate.json`.

**SM2. Null-calibration simulations.** Designs and seeds in
`scripts/null_calibration.py` (run inside the backend container; roots
configurable via `BACKEND_ROOT` and `PAPER_RESULTS`): (A) 200 replicates
× 30 features, equal prevalence across two 20-sample groups,
`n_draws = 4000`; (B) 1,000 draws of 12 significant features from 60
across 6 balanced classes via the annotation override; (C) 300 random
tables × 2 random numeric metadata variables, 199 permutations; (D) 400
replicates each of cross-sectional (n = 120) and longitudinal-clustered
(40 subjects × 3) planted-ATE designs.

**SM3. Adversarial entity-resolution evaluation.**
`scripts/entity_resolution_eval.py` (same environment): for each
collection's ground-truth design column, perturbations of seven kinds
(exact, upper-case, separator swap, two generic decorations, truncation
typo, deletion typo) are resolved in group mode (numeric_columns=None);
near-duplicate decoy columns are planted; outcome-mode probes require
fuzzy hits on numeric columns only. Per-dataset detail in Table S5.

**SM4. Runnable environment.** All service-level scripts execute in the
platform's backend container (Docker Compose stack, `/app`). Figure and
table generators (`figures/src/*.py`, `scripts/export_table1.py`,
`scripts/export_supplementary.py`) run on any Python ≥ 3.9 with
matplotlib/numpy/pandas against the frozen JSONs.

**SM5. Frozen-evidence inventory.** `PAPER_OUTPUTS.md` maps every
results file to its generator and freeze date; `figures/numbered/
MANIFEST.tsv` carries full SHA-256 digests of all figure files.

## Supplementary Tables

Tables S1–S9 in `results/supplementary_tables.md`:
S1 benchmark items · S2 per-item outcomes × 3 configurations ·
S3 aggregates with Wilson intervals · S4 null calibration ·
S5 entity-resolution evaluation · S6 registry category × implementation
class · S7 measured LLM usage by scenario · S8 mediation ground truth
vs recovery · S9 four-paper and playbook outcomes.

## Supplementary Figures

- Fig. S1 (planned): plan-confirmation cost card and administrator
  usage page of the billing UI (screenshots to be captured from the
  running stack at submission packaging).
