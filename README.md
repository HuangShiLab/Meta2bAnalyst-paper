# Meta2bAnalyst — manuscript and reproducibility materials

Evidence repository for the manuscript (eight blind request sets, five frozen rule-planner versions, two frozen language-model prompts, the re-labelling, the paper-derived plan audits, the user-error probes, every table and figure generator, and the session ledger). It contains the manuscript, figures, analysis summaries, and
reproducibility materials for the **Meta2bAnalyst** platform paper. The
software source is in
[HuangShiLab/Meta2bAnalyst](https://github.com/HuangShiLab/Meta2bAnalyst).

## Start here

- `PAPER_OUTPUTS.md`: map to the active manuscript, figures, evidence tables,
  and QA scripts.
- `manuscript/meta2banalyst_manuscript.md`: working draft of the paper.
- `results/`: frozen evidence — paper2agent reports, the complete
  planner-benchmark package, null-calibration and entity-resolution
  evaluations, registry dumps, generated Table 1 and Supplementary
  Tables S1–S48, LLM usage extracts, mediation ground truth.
- `figures/`: publication figures (five numbered figures in svg/pdf/tiff,
  full SHA-256 manifest in `figures/numbered/MANIFEST.tsv`; regenerated
  from the frozen JSONs by `figures/src/*.py`).
- `scripts/`: regeneration and evaluation scripts (Table 1, supplementary
  tables, benchmark runner, null calibration, entity-resolution eval).
- `archive/`: superseded drafts, internal planning notes, and the frozen
  records of the three automated review rounds.

## Platform facts referenced by the manuscript

- 66 Agent modules registered (registry: `backend/app/agent/module_registry.py`
  in the software repo; frozen dump: `results/module_registry_dump.json`;
  categories: 23 individual-omics, 20 integration, 10 marker, 7
  visualization/report, 6 preprocessing). Every number in this repository
  describes that evaluated registry, frozen in the dump; the software
  repository has continued to develop since (a multi-omics protocol round in
  December 2026 raised it to 80 modules) and those later modules are not part
  of the manuscript's benchmarks.
- paper2agent: paper PDF/methods text → LLM plan over registered modules →
  user confirmation → real execution on uploaded data → figures, tables, PDF
  report. Unmatched analyses feed a feature-request intake loop.
- Planning-accuracy benchmark: 50 requests × expert reference module sets,
  four configurations — rule 46/46 F1 = 1.000; production 46/46 F1 = 1.000
  at zero LLM calls; single-model glm-4.7 35/46 F1 = 0.874 (refusals 2/4);
  language-model planner with the session context 45/46 exact, 4/4 refusals.
  Frozen evidence: `results/planner_benchmark/`; script:
  `scripts/planner_benchmark.py` in the software repo.
- CI regression pins plan reproductions for five papers (Huang 2021 mBio,
  Lloyd-Price 2019, Zhou 2019, Shibl 2025 — the manuscript's four-paper
  exercise — plus Zhang 2026, whose fixture feeds the bidirectional-
  mediation module and Supplementary Figure 1) with real execution.
- Test baseline: 993 passed / 1 skipped on the shipped commit
  (planner test files: 357 tests; results/test_suite_summary.json).

## Related work in the software repo

Methodology-agent working notes (round logs, requirement pool, method
coverage map, literature cards) live under `docs/` in
[HuangShiLab/Meta2bAnalyst](https://github.com/HuangShiLab/Meta2bAnalyst):
`docs/agent_state.md`, `docs/requirement_pool.md`, `docs/method_review.md`,
`docs/literature_pool/`, `docs/ai_handoff.md`. They are the source of truth
for module-level claims until frozen results are copied here.
