# PAPER_OUTPUTS — map to current manuscript assets

> Update this file whenever the active manuscript, figure set, or evidence
> tables change. Every table and figure is generated from files under
> `results/`; nothing in the manuscript packet is typed by hand except the
> text itself, and `scripts/check_claims.py` verifies the text's numbers.

## Active manuscript — v8 (2026-12-17)

Title: *Benchmark repair of an analysis planner transfers unevenly to unseen
studies: blind, run-once tests in a microbiome–metabolome platform.*

| Step | Script | Output |
|---|---|---|
| 1 cells, transfer matrix, pools | `scripts/heldout_transfer_analysis.py` | `results/planner_benchmark/transfer_analysis.json`, `results/heldout_transfer_tables.md` |
| 2 blinding timeline | `scripts/heldout_timeline.py` | `results/planner_benchmark/blinding_timeline.json`, `BLINDING_TIMELINE.md` (exit 1 if a cell's status fails its check) |
| 3 Table 1 | `scripts/make_table_heldout.py` | `results/table1_heldout.md` |
| 4 numbers quoted in the text | `scripts/paper_numbers.py` | `results/paper_numbers.json` |
| 5 manuscript | `scripts/build_manuscript.py` | `manuscript/meta2banalyst_manuscript_numbered.md` (numbered references, Table 1, end-to-end sentence, word limits) |

| 6 claims | `scripts/check_claims.py` | `results/claim_checks.json` (19 checks; exit 1 on a mismatch) |
| 7 figures | `figures/src/make_fig{1_protocol,2_transfer,3_lm_prompt,4_relabel,5_plans_entities}_v5.py` and `make_suppfig2_development_v1.py` (shared `v5_common.py`; Supplementary Figure 1 is a static asset) | `figures/submission/Fig{1..5}_*.{pdf,svg,png,tiff}`, `SupplementaryFig{1,2}_*` |
| 8 Supplementary Information | `scripts/build_supplementary.py` (calls `scripts/export_supplementary.py` for the development-benchmark and legacy tables) | `results/supplementary_tables.md`, `manuscript/SUPPLEMENTARY_INFORMATION.md` |
| 9 DOCX | `scripts/build_docx.py` (+ `style_manuscript_docx.py`) | `manuscript/meta2banalyst_manuscript.docx`, `SUPPLEMENTARY_INFORMATION.docx`, `SUPPLEMENTARY_TABLES.docx` |
| 10 package | `scripts/build_submission_package.py` (runs steps 1, 2, 3, 4, 5, 6, 7, 8, 9 first) | `submission_package/` (not versioned), `results/source_data/*.csv`, `results/submission_package_manifest.json` |

One command rebuilds and re-checks everything: `python3 scripts/build_submission_package.py`.

Previous versions of the manuscript are kept under `archive/`
(`meta2banalyst_manuscript_v3.3.md`, `_v4.md`, `_v5_setsA-E.md`) with the
review rounds that led to each (`archive/review_*.md`).

## Held-out planner evaluation (`results/planner_benchmark/`)

| File | Written by | Note |
|---|---|---|
| `heldout_{a..h}_items.json` | set A in the working session; sets B to H by isolated authoring sessions | request sets with verbatim provenance; validated by `scripts/validate_heldout_items.py` |
| `heldout_f_authoring_brief.md` | authors | the four prescribed searches of set F, committed before its authoring session started |
| `heldout_{c,d,e,f}_preregistration.md` | authors | each committed before the first run of its set (commits 20771a9, 98a7dbf, ad5e5b3, c8d5f0d) |
| `heldout_{A..H}_{tag}_{rule,production}.json` | `scripts/heldout_benchmark.py` inside containers holding each version's whole application tree (`m2b-c0` … `m2b-c4`); `scripts/heldout_run_set.py` drove set F | one run per set, version and mode; the G/H pre-registrations (`heldout_gh_preregistration.md`), the LM prompt inputs and the repeat runs of both prompts on G and H sit beside them |
| `heldout_{A..H}_{tag}_{aggregate,taxonomy}.json` | `scripts/planner_aggregate.py`, `scripts/heldout_taxonomy.py` | intervals; fixed failure classes |
| `flags/heldout_{A..H}_{tag}_flags.json` | `scripts/heldout_planner_flags.py` (in the container) | clarification kind per request |
| `heldout_{A..H}_{tag}_prodsim.json`, `llm_planner/production_simulation_summary.json` | `scripts/llm_planner_production_sim.py` | simulated production-like configuration |
| `llm_planner/prompt_v0.md`, `llm_planner/v0/set_{A..F,DEV}.input.json`, `set_*.plans.jsonl`, `INPUT_MANIFEST.json` | `scripts/llm_planner_pack.py`; one isolated planning session per set | the language-model planner arm |
| `heldout_{A..H}_llmv0_{rule,run,aggregate,taxonomy}.json` | `scripts/llm_planner_score.py` | scored with the runner's scoring function, unchanged |
| `reference_adjudication/RULE.md`, `set_{A..F}.input.json`, `r1/`, `r2/`, `rows_v2/`, `item_attributes.json`, `summary.json` | `scripts/reference_adjudication_pack.py`, `reference_adjudication_score.py`; two isolated labelling sessions per set | second labels and re-scoring; report `results/reference_adjudication_report.md` |
| `MEASUREMENT_ENVIRONMENT_CORRECTION.md`, `superseded_stale_registry/` | authors, before the corrected runs | the six cells first run with a stale registry |
| `BLINDING_TIMELINE.md`, `blinding_timeline.json` | `scripts/heldout_timeline.py` | derived from the commit histories of both repositories |
| `planner_iteration{2,3,4}_changelog.md`, `iteration{2,3,4}_patches/` | authors | mechanisms and the items that exposed them |
| `sources/{b,c,d,e,f}/` | authoring sessions | saved full texts the quotes were verified against |
| `../planner_registry_parity_{prefix,postfix,post2,post3,post4}.json` | `scripts/planner_parity.py` (software repo) | 204 probes per version |

Frozen planner versions are commits of the software repository (baseline
`5d5039b`, iterations 1 to 4 `e94dc99`, `313875b`, `4cc130d`, `d9a2199`);
only `backend/app/agent/planner.py` differs between them and the registry is
identical in all five.

## Paper-derived plans (`results/paper_plan_provenance/`)

| File | Written by |
|---|---|
| `{plan}@{dataset}.json`, `ibd_own_data_independent.json` | `scripts/paper_plan_provenance.py` (also in the software repo), `scripts/ibd_own_data_comparison.py`, `scripts/ibd_corrected_permanova.py` |
| `entities_table.{json,md}` | `scripts/paper_plan_entities.py` |
| `coverage/{paper}.jsonl`, `coverage_summary.json`, `COVERAGE_TABLE.md` | four isolated audits under `COVERAGE_AUDIT_RULE.md`; `scripts/paper_plan_coverage_summary.py` |
| `own_data_comparison.json`, `OWN_DATA_COMPARISON.md`, `PRESPECIFIED_COMPARISON.md` | as above |
| `../entity_cross_study_probes.json` | `scripts/entity_cross_study_probes.py` (software repo) under `ENTITY_CROSS_STUDY_PROBES_PREREGISTRATION.md` |

## Other frozen evidence (`results/`)

- `module_registry_dump.json` — the 66-module registry (categories 6/23/10/20/7).
- `table1_modules.md` — Supplementary Table S1 (`scripts/export_table1.py`).
- `planner_benchmark/items.json`, `rule_final.json`, `production_final.json`, `llm_only_glm47.json`, `heldout_DEV_llmv0_rule.json`, `aggregate.json`, `cost.json` — the 50-request development benchmark in four configurations.
- `null_calibration.json` — null simulations against the real service functions (`scripts/null_calibration.py`, in the backend container).
- `entity_resolution_eval.json` — perturbation probes within a study (`scripts/entity_resolution_eval.py`).
- `llm_usage_summary.json`, `llm_usage_plan_from_paper_records.json` — the platform's metering log.
- `test_suite_summary.json`, `sample_data_acceptance.json`, `e2e_summary.json`, `deployment_check/` — tests and acceptance on the shipped commit (2026-12-14).
- `zhang2026_mediation/` — Supplementary Figure 1; `fig3_validation_data.json` — earlier playbook and four-paper outcomes (Table S44).
- `items_for_authors.json` — what still needs the authors (`submission_package/ITEMS_FOR_AUTHORS.md`).

## Figures

- Figures 1 to 5: `figures/submission/Fig1_protocol`, `Fig2_transfer`, `Fig3_lm_prompt`, `Fig4_relabel`, `Fig5_plans_entities` (pdf, svg, png and tiff at 600 dpi), each with a source-data CSV per panel under `results/source_data/`.
- Supplementary Figures 1 and 2: `figures/submission/SupplementaryFig1_mediation`, `SupplementaryFig2_development_benchmark`. Supplementary Figure 2 comes from `figures/src/make_suppfig2_development_v1.py` (written in round 11 from the frozen development-benchmark evidence, through the same `v5_common.py` save path and collision guard); Supplementary Figure 1 is a static asset with no generator in the repository (written 2026-12-14; `git log -S` finds no script that ever wrote it).
- `figures/numbered/` holds the figures of the earlier manuscript versions and their manifest.

## Related sources of truth (software repository)

- Round logs: `docs/agent_state.md` (HuangShiLab/Meta2bAnalyst)
- Requirement pool and method coverage: `docs/requirement_pool.md`, `docs/method_review.md`
- Test fixtures for paper reproductions: `backend/tests/fixtures/paper_plans/`
