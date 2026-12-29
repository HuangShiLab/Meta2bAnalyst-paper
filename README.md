# Meta2bAnalyst — manuscript and reproducibility materials

Evidence repository for the manuscript (eight blind request sets, five frozen rule-planner versions, two frozen language-model prompts, the re-labelling, the paper-derived plan audits, the user-error probes, every table and figure generator, and the session ledger). It contains the manuscript, figures, analysis summaries, and
reproducibility materials for the **Meta2bAnalyst** platform paper. The
software source is in
[HuangShiLab/Meta2bAnalyst](https://github.com/HuangShiLab/Meta2bAnalyst).

## Start here

- `PAPER_OUTPUTS.md`: map to the active manuscript (v9), figures, evidence
  tables, and QA scripts.
- `manuscript/meta2banalyst_manuscript.md`: working draft of the paper
  (Nature Methods Article format); `manuscript/planner_evaluation_methods.md`
  holds the detailed protocols that Supplementary Methods 2–9, 12 and 13
  print.
- `results/`: frozen evidence — `v9/` the platform as shipped (registry dump
  at the commit, demo datasets, playbooks, access-control tests, the Workflow
  Builder round trip, determinism before and after the fixes, the
  acceptance matrix), the complete planner-benchmark package, null-calibration
  and entity-resolution evaluations, the second coverage audit, the second
  blind audit of every paper's coverage and its agreement with the first
  (`paper_plan_provenance/coverage_second/`), generated Table 1 and
  Supplementary Tables S1–S67, LLM usage extracts, mediation ground truth.
- `figures/`: publication figures (five main figures and six supplementary
  figures in pdf/svg/png/tiff, the sixth a screen capture of the plan-review
  interface, regenerated from the frozen JSONs by
  `figures/src/*.py`; `figures/numbered/` keeps the figures of earlier
  versions with their manifest).
- `scripts/`: regeneration and evaluation scripts (numbers, tables,
  supplementary information, manuscript build, claim checks, benchmark
  runner, null calibration, entity-resolution eval, the agreement of the
  second coverage audit and of the second audit of every paper, the
  ablation of the reconciling layer and its bridge to the live replay, the
  refusal-text readings, the engine-statement check, the registry count at a
  named commit, the x86 round trip).
- `archive/`: superseded drafts (`meta2banalyst_manuscript_v8.md` is the
  previous version), internal planning notes, and the frozen records of the
  automated review rounds.

## Platform facts referenced by the manuscript

- 80 Agent modules registered at software commit `d275bdf` (the registry file is unchanged since `1bb3a27`; registry:
  `backend/app/agent/module_registry.py` in the software repo; dump written
  by `scripts/dump_registry_v9.py` inside the backend image:
  `results/v9/module_registry_dump.json`; categories: 8 preprocessing,
  23 single-omics, 10 marker discovery, 31 integration, 8 visualization).
  Every number in the v9 manuscript is computed from files under
  `results/v9/`, each recording the commit it was taken from; the
  planner-evaluation sections read the registry of the frozen planner
  commits (`results/module_registry_dump.json`); the registry held 56 modules
  when the paper plans were captured (commit `fa14ef9` of 2026-11-06), 66 at
  the planner's freeze (`33ca322` of 2026-12-05) and 80 at the release
  (`results/v9/registry_counts.json`, imported and counted in the deployment
  image by `scripts/registry_count_at.py`).
- Four plan sources feed one executor layer: the natural-language planner,
  paper-to-plan (paper2agent in the code: paper Methods text → plan over
  registered modules with the quote per step → user confirmation → real
  execution), nine playbooks (four of them the eight-step multi-omics
  protocol), and the Workflow Builder (a canvas whose saved workflows are
  plans: save, list, load and re-run; `results/v9/workflow_builder_equivalence.json`
  records the round trip through the API path, three runs per playbook; the same record made on
  the workflow's x86 runner and compared with the arm64 one over every
  step that completed on both hosts is
  `results/v9/workflow_builder_equivalence_x86.json`; the round trip through the page's own
  controls on six plans drawn on the canvas, with two runs of each loaded plan per session, is
  `results/v9/workflow_builder_canvas_roundtrip.json`, written by `scripts/workflow_builder_canvas_roundtrip.py`).
  The preview's corrections and refusals were compared with the live replays of the five paper
  plans step by step (`results/paper_plan_provenance/PREVIEW_VS_RUN.json`, at `d275bdf`; the same
  the two agree on every step the replays reached except those that failed inside their modules),
  and the executor's retry was measured on planted failures through the live endpoints
  (`results/v9/retry_live.json`, `scripts/retry_live.py`; the tests that hold the retry's properties
  are in the software repository's `backend/tests`).
  Every plan the interface proposes is shown, before confirmation, with what
  the executor will change in it and which steps it will refuse on the session's
  data (`POST /agent/preview`; Supplementary Fig. 6); a paper plan also names
  the model and registry it was built with (`built_with`).
- What the reconciling layer changes in an analysis, measured on the frozen paper plans: every analysis step of the five replays run as written beside the reconciled run
  (`results/paper_plan_ablation.json`; the outcome of a run read as the live execution path reads a step; the table joins each listed step to what the live replay recorded), and the name-only baseline of the entity-resolution probes (Results).
  The design of the planner evaluation is one table and what was measured against what ships another.
- Acceptance matrix: every module on each of the nine datasets the platform
  offers from its pages, 720 cells, none crashed or timed out
  (`results/v9/sample_data_matrix.json`; per-cell records in the software
  repository under `docs/validation/sample_data_modules/`). Reading the
  refusal texts and the completed results found six defects, each fixed in
  the software with a test before this record was taken (the registry dump,
  the software facts and the matrix record all carry the same commit; the
  software repository's validation record of it is documentation commit
  `685af61`, after `2de7487` for `2d91b4e`; the two records are identical
  cell for cell except in recorded run times). Every refusal text was then read by
  two further blind sessions under one written rule and screened for the
  signatures of a software fault (`results/v9/matrix_refusal_reading.json`).
  The matrix's per-dataset column mappings were derived a second time by one
  blind session given only the metadata summaries (54 of 72 roles agree), and
  the whole matrix was then run again under that second derivation, in the
  backend image of `d275bdf` with the same driver
  (`results/v9/matrix_mapping_second/`, the 720 re-run cells under
  `sensitivity/`; `scripts/matrix_mapping_second.py`). Whether every commit that
- Two reimplementations held to their reference software: sparse CCA against
  PMA's `CCA` and the singular value decomposition at its unpenalised limit,
  Procrustes against `vegan::protest` under one permutation set
  (`results/v9/reference_equivalence/`; the tests are in the software
  repository's `backend/tests`).
- Completed cells read a second time by one blind session: the 74 completed cells
  of the Multi-omics dataset (`results/v9/matrix_completed_second_reading/`), then
  a stratified random sample of ten completed cells per dataset drawn under a
  pre-registration (`results/v9/matrix_completed_second_reading_sample/`).
- Which modules state in their result what computed it: every module run
  once more through the matrix driver in the backend image at the release
  commit and its whole result searched for an engine statement
  (`scripts/engine_statement_check.py`; `results/v9/engine_statement.json`).
- Planning-accuracy benchmark of the planner versions: 50 requests × expert
  reference module sets; eight blind request sets, five frozen rule-planner
  versions, two frozen language-model prompts; frozen evidence under
  `results/planner_benchmark/`. The planner file of the release commit, run
  once on every set after the evaluations in rule and production mode
  (`heldout_*_ship_*.json`, `heldout_ship_run.json`; Table S ship).
- The live replays of the frozen paper plans (the four plans on the bundled
  cohort, the IBD plan on the full HMP2/IBDMDB tables, and the two corrected
  PERMANOVA runs) were made on 2026-12-29 through the execution endpoint of a
  stack built from the release commit; `results/paper_plan_provenance/REPLAY_PROVENANCE.json`
  records the commit, the comparison of the container's code with it and the
  dates of the records. They were first run on 2026-12-14, before the modules
  that now refuse (UniFrac without a tree, functional prediction and KEGG
  enrichment without KOs) were made to; the records of that run are in the
  history of this file set (commit `cb36c9d`).
- CI regression pins plan reproductions for five papers (Huang 2021 mBio,
  Lloyd-Price 2019, Zhou 2019, Shibl 2025 — the manuscript's four-paper
  exercise — plus Zhang 2026, whose fixture feeds the bidirectional-mediation
  module and Supplementary Figure 1) with real execution.
- Test baseline on the shipped commit: `results/test_suite_summary.json`;
  browser end-to-end suite: `results/e2e_summary.json`; sample-data
  acceptance: `results/sample_data_acceptance.json` (all regenerated by
  `scripts/refresh_validation_records.py` from the logs of the commit).

## Related work in the software repo

Methodology-agent working notes (round logs, requirement pool, method
coverage map, literature cards) live under `docs/` in
[HuangShiLab/Meta2bAnalyst](https://github.com/HuangShiLab/Meta2bAnalyst):
`docs/agent_state.md`, `docs/requirement_pool.md`, `docs/method_review.md`,
`docs/literature_pool/`, `docs/ai_handoff.md`. They are the source of truth
for module-level claims until frozen results are copied here.
