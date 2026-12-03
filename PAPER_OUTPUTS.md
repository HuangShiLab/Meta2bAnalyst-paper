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
- `results/zhang2026_mediation/` — source data for Figure 2: real output of
  the `bidirectional_mediation` service on the planted-chain dataset
  (mediation table, significant table, statistics, path coefficients;
  seed 42, n = 24, 500 bootstrap resamples).

## Figures

- `figures/numbered/fig1_paper2agent_architecture.{pdf,svg,tiff}` — paper2agent
  closed loop (a: paper → LLM plan over the module registry → user confirmation →
  execution → outputs, with the unmatched-analyses → feature-request feedback
  loop; b: registry coverage by category, n = 61). QA: alignment gate PASS,
  collision audit PASS, glyph floor PASS.
- `figures/numbered/fig2_mediation_reproduction.{pdf,svg,tiff}` — Zhang 2026
  bidirectional-mediation module reproduction on a planted-chain dataset
  (a: recovered forward path with a/b/c′ and indirect effect; b: forest plot of
  all screened triplets × both directions, dual FDR+CI criterion visible).
  Source data: `results/zhang2026_mediation/`. QA: same battery, all PASS.
- Source script: `figures/src/make_figures.py`; frozen hashes:
  `figures/numbered/MANIFEST.tsv`.

## QA scripts

- Not yet populated. Planned: `check_manuscript_claims.py` (numbers in the
  manuscript vs frozen evidence), figure assembly script.

## Related sources of truth (software repo)

- Round logs: `docs/agent_state.md` (HuangShiLab/Meta2bAnalyst)
- Requirement pool / method coverage: `docs/requirement_pool.md`,
  `docs/method_review.md`
- Test fixtures for paper reproductions:
  `backend/tests/fixtures/paper_plans/` (5 papers, real-execution CI)
