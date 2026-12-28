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
  and entity-resolution evaluations, the second coverage audit and its
  agreement with the first, generated Table 1 and Supplementary Tables
  S1–S63, LLM usage extracts, mediation ground truth.
- `figures/`: publication figures (five main figures and six supplementary
  figures in pdf/svg/png/tiff, the sixth a screen capture of the plan-review
  interface, regenerated from the frozen JSONs by
  `figures/src/*.py`; `figures/numbered/` keeps the figures of earlier
  versions with their manifest).
- `scripts/`: regeneration and evaluation scripts (numbers, tables,
  supplementary information, manuscript build, claim checks, benchmark
  runner, null calibration, entity-resolution eval, the agreement of the
  second coverage audit).
- `archive/`: superseded drafts (`meta2banalyst_manuscript_v8.md` is the
  previous version), internal planning notes, and the frozen records of the
  automated review rounds.

## Platform facts referenced by the manuscript

- 80 Agent modules registered at software commit `2d91b4e` (registry:
  `backend/app/agent/module_registry.py` in the software repo; dump written
  by `scripts/dump_registry_v9.py` inside the backend image:
  `results/v9/module_registry_dump.json`; categories: 8 preprocessing,
  23 single-omics, 10 marker discovery, 31 integration, 8 visualization).
  Every number in the v9 manuscript is computed from files under
  `results/v9/`, each recording the commit it was taken from; the
  planner-evaluation sections read the 66-module registry of the frozen
  planner commits (`results/module_registry_dump.json`).
- Four plan sources feed one executor layer: the natural-language planner,
  paper-to-plan (paper2agent in the code: paper Methods text → plan over
  registered modules with the quote per step → user confirmation → real
  execution), nine playbooks (four of them the eight-step multi-omics
  protocol), and the Workflow Builder (a canvas whose saved workflows are
  plans: save, list, load and re-run; `results/v9/workflow_builder_equivalence.json`
  records the round trip, three runs per playbook).
  Every plan the interface proposes is shown, before confirmation, with what
  the executor will change in it and which steps it will refuse on the session's
  data (`POST /agent/preview`; Supplementary Fig. 6); a paper plan also names
  the model and registry it was built with (`built_with`).
- What the reconciling layer changes in an analysis, measured on the frozen paper plans: every analysis step of the five replays run as written beside the reconciled run
  (`results/paper_plan_ablation.json`; Table S62), and the name-only baseline of the entity-resolution probes (Results; Table S63).
  The design of the planner evaluation is one table (Table S60) and what was measured against what ships another (Table S61).
- Acceptance matrix: every module on each of the nine datasets the platform
  offers from its pages, 720 cells, none crashed or timed out
  (`results/v9/sample_data_matrix.json`; per-cell records in the software
  repository under `docs/validation/sample_data_modules/`). Reading the
  refusal texts and the completed results found six defects, each fixed in
  the software with a test before this record was taken (the registry dump,
  the software facts and the matrix record all carry the same commit; the
  software repository's validation record of it is documentation commit
  `2de7487`).
- Planning-accuracy benchmark of the planner versions: 50 requests × expert
  reference module sets; eight blind request sets, five frozen rule-planner
  versions, two frozen language-model prompts; frozen evidence under
  `results/planner_benchmark/`. The planner file of the release commit, run
  once on every set after the evaluations in rule and production mode
  (`heldout_*_ship_*.json`, `heldout_ship_run.json`; Table S ship).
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
