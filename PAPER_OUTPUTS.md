# PAPER_OUTPUTS — map to current manuscript assets

> Update this file whenever the active manuscript, figure set, or evidence
> tables change. Frozen snapshots get a tag (`paper-YYYY-MM-DD-<milestone>`)
> and a manifest with checksums.

## Active manuscript

- `manuscript/meta2banalyst_manuscript.md` — working draft (seeded from the
  software repo `manuscript/` directory, 2026-12-03). Not yet snapshot-tagged.

## Evidence summaries (results/)

- `results/paper2agent_huang2021_report.md` — paper2agent reproduction of the
  Huang 2021 mBio sample-data paper (report from the live platform run).
- `results/paper2agent_generalization_report.md` — generalization test across
  additional landmark multi-omics papers.
- `results/llm_plan_raw.json` — raw LLM plan output captured during the
  Huang 2021 reproduction (provenance for plan claims).

## Figures

- Not yet populated. Planned: platform architecture figure, paper2agent
  workflow figure, module coverage map, Zhang 2026 mediation reproduction
  panel (Sankey), test/CI evidence summary.

## QA scripts

- Not yet populated. Planned: `check_manuscript_claims.py` (numbers in the
  manuscript vs frozen evidence), figure assembly script.

## Related sources of truth (software repo)

- Round logs: `docs/agent_state.md` (HuangShiLab/Meta2bAnalyst)
- Requirement pool / method coverage: `docs/requirement_pool.md`,
  `docs/method_review.md`
- Test fixtures for paper reproductions:
  `backend/tests/fixtures/paper_plans/` (5 papers, real-execution CI)
