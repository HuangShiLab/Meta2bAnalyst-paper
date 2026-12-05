# PAPER_OUTPUTS — map to current manuscript assets

> Update this file whenever the active manuscript, figure set, or evidence
> tables change. Frozen snapshots get a tag (`paper-YYYY-MM-DD-<milestone>`)
> and a manifest with checksums.

## Active manuscript

- `manuscript/meta2banalyst_manuscript.md` — v3 working draft (two-pillar
  story: three acquisition paths + reliability engineering). 2026-12-05:
  one nature-reviewer round (three blind reports + synthesis) applied —
  see `archive/review_2026-12-05_nature-reviewer-round1.md`. Not yet
  snapshot-tagged.

## Evidence summaries (results/)

- `results/paper2agent_huang2021_report.md` — paper2agent reproduction of the
  Huang 2021 mBio sample-data paper (report from the live platform run).
- `results/paper2agent_generalization_report.md` — generalization test across
  additional landmark multi-omics papers.
- `results/llm_plan_raw.json` — raw LLM plan output captured during the
  Huang 2021 reproduction (provenance for plan claims).
- `results/zhang2026_mediation/` — source data for Figure 2: real output of
  the `bidirectional_mediation` service on the planted-chain dataset
  (mediation table, significant table, statistics, path coefficients;
  seed 42, n = 24, 500 bootstrap resamples).
- `results/module_registry_dump.json` — frozen dump of the 66-module registry
  (categories 6/23/10/20/7), re-dumped 2026-12-05 after updating the stale
  enterotype/maaslin3 descriptions in the software repo; input to
  `scripts/export_table1.py`.
- `results/module_service_map.json` — executor dispatch map (module →
  service file → implementation class) covering all 66 modules; backs
  Table 1's provenance column (8 R-bridge / 46 Python / 11 native /
  1 disclosed approximation).
- `results/null_calibration.json` — null-calibration simulations against the
  real service functions (frozen 2026-12-05): differential-prevalence type-I
  0.049 (5,996 null p-values), class-enrichment type-I 0.020 / global FDR
  0.017, envfit permutation nulls KS p = 0.117, IPTW 95% CI coverage
  0.955 (cross-sectional) / 0.958 (longitudinal clustered). Script:
  `scripts/null_calibration.py` (runs in the backend container).
- `results/entity_resolution_eval.json` — adversarial evaluation of the
  entity-resolution cascade over the collections' real metadata schemas
  (frozen 2026-12-05): 32 perturbed design-column probes, 31 correct,
  0 mis-resolution, 1 correct ambiguity refusal (`empo_` vs `empo_0..3`);
  decoy handling and the outcome-mode dtype guard 100% acceptable. Script:
  `scripts/entity_resolution_eval.py` (container, env-parameterized).
- `results/zhang2026_mediation/ground_truth.json` — generating model,
  seed, and planted coefficients (a = b = 1.2, indirect = 1.44) behind
  Figure 2, with recovered values for side-by-side check.
- `results/llm_usage_plan_from_paper_records.json` — per-record extract of
  the 11 plan_from_paper invocations (canonical 8,575-token run included).
- `results/llm_usage_summary.json` — anonymized per-scenario aggregate of the
  platform's metering log (180 calls; plan_from_paper mean 8,168 tokens over
  11 invocations; planner fallback 2,498/call; interpretation 800; polish
  460) — audit trail for Table 4 and the confirmation-time estimates.
- `results/planner_benchmark/` — complete, recomputable benchmark package:
  `items.json` (50 requests, reference module sets, session contexts),
  per-item outputs for three configurations (`rule_final.json` 46/46,
  `production_final.json` 46/46 F1 = 1.000 at zero LLM calls,
  `llm_only_glm47.json` 35/46 macro-F1 = 0.874 / micro-F1 = 0.748,
  refusals 4/4 / 4/4 / 2/4), `aggregate.json` (macro + micro + Wilson 95%
  intervals), `cost.json` (measured LLM cost per configuration; read by
  Fig 4 panel d).
- `results/table1_modules.md` / `results/table1_modules.tex` — generated
  Table 1 (66 modules, descriptions + required inputs + implementation
  provenance); regenerate with `python3 scripts/export_table1.py`, never
  hand-edit.
- `results/supplementary_tables.md` (frozen 2026-12-05) — Supplementary
  Tables S1-S9; regenerate with `python3 scripts/export_supplementary.py`.
- `results/test_suite_summary.json` (2026-12-05) — full-suite pytest record
  (687 total / 685 passed / 1 env failure / 1 skipped) with the reproduce
  command.
- `scripts/planner_benchmark.py` — benchmark dataset + runner (copied from
  the software repository 2026-12-05 for package symmetry).

## Figures

- `figures/numbered/fig1_paper2agent_architecture.{pdf,svg,tiff}` — paper2agent
  closed loop (a: paper → LLM plan over the module registry → user confirmation →
  execution → outputs, with the unmatched-analyses → feature-request feedback
  loop; b: registry coverage by category, n = 66, counts from
  `results/module_registry_dump.json`). QA: alignment gate PASS (regenerated
  2026-12-05).
- `figures/numbered/fig2_mediation_reproduction.{pdf,svg,tiff}` — Zhang 2026
  bidirectional-mediation module reproduction on a planted-chain dataset
  (a: recovered forward path with a/b/c′ and indirect effect; b: forest plot of
  all screened triplets × both directions, dual FDR+CI criterion visible).
  Source data: `results/zhang2026_mediation/`. QA: same battery, all PASS.
- `figures/numbered/fig3_validation.{pdf,svg,tiff}` — validation composite:
  (a) four-paper step outcomes with failure annotations (49/60 self-check);
  (b) five playbook executions; (c) playbook × dataset boundary matrix.
  Generated by `figures/src/make_fig3_validation.py` from
  `results/fig3_validation_data.json`; two visual-inspection passes clean
  (2026-12-05).
- `figures/numbered/fig4_planning_benchmark.{pdf,svg,tiff}` — planning-accuracy
  benchmark: (a) per-tier precision/recall/F1 for three planner configurations;
  (b) honest-refusal correctness 4/4, 4/4, 2/4; (c) single-model over-planning
  on benchmark item H01; (d) measured LLM cost (50 calls, 123,107 tokens vs
  zero); (e) summary numbers. Generated by `figures/src/make_fig4_benchmark.py`
  from `results/planner_benchmark/` (self-check prints overall F1 1.000 /
  1.000 / 0.874). Visually verified 2026-12-05.
- Source scripts: `figures/src/make_figures.py` (Figs 1–2),
  `figures/src/make_fig4_benchmark.py` (Fig 4), and
  `figures/src/audit_panel_alignment.py` (reconstructed alignment QA
  gate, schema matches the original artifacts); frozen hashes for all
  twelve figure files (four figures x svg/pdf/tiff):
  `figures/numbered/MANIFEST.tsv` (full SHA-256, regenerated 2026-12-05).

## QA scripts

- Not yet populated. Planned: `check_manuscript_claims.py` (numbers in the
  manuscript vs frozen evidence), figure assembly script.

## Related sources of truth (software repo)

- Round logs: `docs/agent_state.md` (HuangShiLab/Meta2bAnalyst)
- Requirement pool / method coverage: `docs/requirement_pool.md`,
  `docs/method_review.md`
- Test fixtures for paper reproductions:
  `backend/tests/fixtures/paper_plans/` (5 papers, real-execution CI)
