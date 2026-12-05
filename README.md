# Meta2bAnalyst — manuscript and reproducibility materials

This repository contains the manuscript, figures, analysis summaries, and
reproducibility materials for the **Meta2bAnalyst** platform paper. The
software source is in
[HuangShiLab/Meta2bAnalyst](https://github.com/HuangShiLab/Meta2bAnalyst).

## Start here

- `PAPER_OUTPUTS.md`: map to the active manuscript, figures, evidence tables,
  and QA scripts.
- `manuscript/meta2banalyst_manuscript.md`: working draft of the paper.
- `results/`: evidence summaries from the paper2agent validation work
  (real-paper plan reproductions and reports).
- `figures/`: publication figures (numbered set will be frozen here with a
  manifest once the figure list stabilizes).
- `scripts/`: QA and regeneration scripts (manuscript claim checks, figure
  pipeline) as they are added.
- `archive/`: superseded drafts and intermediates (see `archive/README.md`
  policy, to be added when the first snapshot is frozen).

## Platform facts referenced by the manuscript

- 66 Agent modules registered (registry: `backend/app/agent/module_registry.py`
  in the software repo; frozen dump: `results/module_registry_dump.json`;
  categories: 23 individual-omics, 20 integration, 10 marker, 7
  visualization/report, 6 preprocessing).
- paper2agent: paper PDF/methods text → LLM plan over registered modules →
  user confirmation → real execution on uploaded data → figures, tables, PDF
  report. Unmatched analyses feed a feature-request intake loop.
- Planning-accuracy benchmark: 50 requests × expert reference module sets,
  three configurations — rule 46/46 F1 = 1.000; production 46/46 F1 = 1.000
  at zero LLM calls; single-model glm-4.7 35/46 F1 = 0.874 (refusals 2/4).
  Frozen evidence: `results/planner_benchmark/`; script:
  `scripts/planner_benchmark.py` in the software repo.
- CI regression pins plan reproductions for five papers (Huang 2021 mBio,
  Lloyd-Price 2019, Zhou 2019, Shibl 2025 — the manuscript's four-paper
  exercise — plus Zhang 2026, whose fixture feeds the bidirectional-
  mediation module and Figure 2) with real execution.
- Test baseline: 685 passed / 1 known environment failure (Redis LRU
  eviction, unrelated) / 1 skipped (as of rounds 6–13, 2026-12-05).

## Related work in the software repo

Methodology-agent working notes (round logs, requirement pool, method
coverage map, literature cards) live under `docs/` in
[HuangShiLab/Meta2bAnalyst](https://github.com/HuangShiLab/Meta2bAnalyst):
`docs/agent_state.md`, `docs/requirement_pool.md`, `docs/method_review.md`,
`docs/literature_pool/`, `docs/ai_handoff.md`. They are the source of truth
for module-level claims until frozen results are copied here.
