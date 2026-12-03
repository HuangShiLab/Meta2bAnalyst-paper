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

- 59 Agent modules registered (registry: `backend/app/agent/module_registry.py`
  in the software repo), spanning preprocessing, individual-omics statistics,
  multi-omics integration, networks/mediation, and reporting.
- paper2agent: paper PDF/methods text → LLM plan over registered modules →
  user confirmation → real execution on uploaded data → figures, tables, PDF
  report. Unmatched analyses feed a feature-request intake loop.
- CI regression pins plan reproductions for five papers (Huang 2021 mBio,
  Lloyd-Price 2019, Zhou 2019, Shibl 2025, Zhang 2026) with real execution.
- Test baseline at seeding: 573 passed / 1 known environment failure
  (Redis LRU eviction, unrelated) / 1 skipped.

## Related work in the software repo

Methodology-agent working notes (round logs, requirement pool, method
coverage map, literature cards) live under `docs/` in
[HuangShiLab/Meta2bAnalyst](https://github.com/HuangShiLab/Meta2bAnalyst):
`docs/agent_state.md`, `docs/requirement_pool.md`, `docs/method_review.md`,
`docs/literature_pool/`, `docs/ai_handoff.md`. They are the source of truth
for module-level claims until frozen results are copied here.
