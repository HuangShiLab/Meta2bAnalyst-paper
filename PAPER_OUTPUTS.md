# PAPER_OUTPUTS — map to current manuscript assets

> Update this file whenever the active manuscript, figure set, or evidence
> tables change. Every table and figure is generated from files under
> `results/`; nothing in the manuscript packet is typed by hand except the
> text itself, and `scripts/check_claims.py` verifies the text's numbers.

## Active manuscript — v9 (2026-12-29)

Title: *Meta2bAnalyst: executable microbiome–metabolome workflows from
sentences, papers, protocols and a visual builder, through one reliability
layer.* Format: Nature Methods Article (abstract ≤150 words unreferenced;
main text 3,000 words as a guideline, 5,000 with editorial discretion; up to
six display items; Introduction without a heading; detailed protocols of the
planner evaluation in Supplementary Methods 1–9 and 12–13, and of the platform's tests in Supplementary Method 17). Release commit (the one the Data availability names): `77251b4`.
The chain of the eighth round: `c122600`, `b042eae`, `af2b053` (every record of the round's first pass was taken at `af2b053`), `2fa30d0` (import guards
in two test files and an unused import removed from one end-to-end specification), `d275bdf` (the one-shot endpoint's planning context, the executor's default
grouping, the enterotype explained variance: the replays, the preview against the run, the retry, the canvas round trip, the engine statement, the registry dump
and the matrix's enterotype cells were taken again there), `5932738` (the direct pathway endpoint's refusal instead of a 500, and the endpoint check's verdict:
the endpoint record was taken again there), `25d5d41` (the data source selector and the account page read the session list to its end, where one page of a hundred
had left a later dataset unselectable; the acceptance harness removes its sessions; the browser suite, the acceptance harness and the Workflow Builder round trip
were taken again there), `77251b4` (an unused variable removed from the new browser specification, which the frontend job's strict lint had refused; the backend, the
frontend sources and the acceptance harness are those of `25d5d41`; the validation records are those of this commit), `f69979c` (the software repository's validation
records and README lines, and its hosted end-to-end workflow running the My Data paging check; no source of the platform changes). The 720-cell matrix itself is the record of `af2b053` with the nine
enterotype cells of `d275bdf` merged (`results/v9/sample_data_matrix.json`, `_meta.title_note`); the second-derivation sensitivity run and its replicate were
taken at `d275bdf` (`results/v9/matrix_mapping_second/agreement.json`, `_meta.software`). Every file under `results/v9/` records the commit it was taken from
in `_meta.software_commit`; the records of the rounds before the eighth name `1bb3a27`, the commit that preceded their fixes.

| Step | Script | Output |
|---|---|---|
| 0 registry at the commit | `scripts/dump_registry_v9.py` (in the backend image, tree of the commit mounted read-only) | `results/v9/module_registry_dump.json` |
| 0 software facts | `scripts/v9_software_facts.py --software <tree of the commit> --commit <sha>` | `results/v9/demos.json`, `playbooks.json`, `access_control.json`, `planted_tests.json`, `fixture_tests.json` |
| 0 round trip | `scripts/workflow_builder_equivalence.py` (software repository) against a stack built from the commit, no model key | `results/v9/workflow_builder_equivalence.json` (copied with `_meta`) |
| 0 round trip on x86 | the workflow's `round-trip-x86` job (GitHub Actions) runs the same script; `scripts/round_trip_x86.py --x86 <downloaded artifact> --run <id> --job <id>` compares it with the arm64 record | `results/v9/workflow_builder_equivalence_x86.json` |
| 0 registry at named commits | `scripts/registry_count_at.py` (in the backend image; imports the registry file of each named commit) | `results/v9/registry_counts.json` |
| 0 mappings derived again | `scripts/matrix_mapping_summaries.py` (the metadata summaries, no mapping in them), one blind session (brief in `results/v9/matrix_mapping_second/BRIEF.md`), then `scripts/matrix_mapping_second.py` (agreement role by role; the whole matrix re-run under the second derivation, 720 cells) | `results/v9/matrix_mapping_second/agreement.json` |
| 0 completed cells read again | one isolated session under `results/v9/matrix_completed_second_reading/BRIEF.md` (the 74 completed cells of the Multi-omics dataset and a written rule; blind to the first reading) | `results/v9/matrix_completed_second_reading/reading.json`, `ADJUDICATION.md` (the three flags examined; the counts are read by `scripts/paper_numbers.py`) |
| 0 completed cells read again, a stratified sample | `scripts/matrix_completed_second_sample.py --record <results.jsonl of the release commit's matrix>` (ten completed cells per dataset, seed 20261229, drawn under `results/v9/matrix_completed_second_reading_sample/PREREGISTRATION.md`); one isolated session under the same brief with the population changed | `results/v9/matrix_completed_second_reading_sample/cells.json`, `sample.json`, `reading.json`, `ADJUDICATION.md` |
| 0 preview against the run | `scripts/paper_plan_preview_vs_run.py` (every step of the five replays: the corrections and refusal the preview foresees against the corrections and outcome of the live replay; on the no-key stack at the commit) | `results/paper_plan_provenance/PREVIEW_VS_RUN.json` |
| 0 retry on planted failures | `scripts/retry_live.py` (nine single-step plans carrying the failures the retry's rule name, through `POST /agent/preview` and `POST /agent/execute` on the no-key stack; the retried result against the run of the repaired plan) | `results/v9/retry_live.json`; the tests that hold the retry's properties: `results/v9/reference_equivalence/` |
| 0 canvas round trip | `scripts/workflow_builder_canvas_roundtrip.py` (drives `frontend/e2e/workflow_builder_canvas_roundtrip.spec.ts` of the software snapshot with its record on: six plans drawn on the canvas, saved and loaded through the page's controls, one edit, two runs per session) | `results/v9/workflow_builder_canvas_roundtrip.json` |
| 0 reference-equivalence tests | `python -m pytest tests/test_sparse_cca_pma.py tests/test_sparse_cca_reference.py tests/test_procrustes_vegan.py` in a throwaway container with PMA installed and the commit's trees mounted; the demo's sparse CCA before and after the rewrite | `results/v9/reference_equivalence/` (`pytest_*.txt`, `pma_install_*.log`, `sparse_cca_demo_before_after.json`, `README.md`) |
| 0 refusal texts read again | `scripts/matrix_refusal_reading.py` (two isolated sessions read every refusal text under one written rule; the script scores their readings and screens the texts for fault signatures) | `results/v9/matrix_refusal_reading.json` (readings in `results/v9/matrix_refusal_reading/`) |
| 0 engine statement | `scripts/engine_statement_check.py` (in the backend image with the commit mounted read-only: every module run once more through the matrix driver; its result searched for an engine statement) | `results/v9/engine_statement.json` |
| 0 determinism, before and after | `scripts/v9_determinism_before_after.py --software <software repo> --before 37bf4ad --after <sha>` | `results/v9/determinism_before_after.json` |
| 0 acceptance matrix | `scripts/sample_data_module_matrix.py report` (software repo) → `docs/validation/sample_data_modules/matrix.json`; then `scripts/v9_matrix_record.py --software <software repo> --commit <sha>` | `results/v9/sample_data_matrix.json` |
| 1 cells, transfer matrix, pools | `scripts/heldout_transfer_analysis.py` | `results/planner_benchmark/transfer_analysis.json`, `results/heldout_transfer_tables.md` |
| 2 blinding timeline | `scripts/heldout_timeline.py` | `results/planner_benchmark/blinding_timeline.json`, `BLINDING_TIMELINE.md` (exit 1 if a cell's status fails its check) |
| 3 Table 1 | `scripts/make_table_plan_sources.py` (the planner-versions table of the previous version is Supplementary Table `versions_x_sets`) | `results/table1_plan_sources.md` |
| 3b null shape | `scripts/null_calibration_shape.py` (designs A and B of the null calibration with the same seeds; the shares below 0.01, 0.05, 0.10, 0.25 and 0.50, the deciles and the point masses of the two null distributions that depart) | `results/null_calibration_shape.json` |
| 3c ablation of the reconciling layer (its join to the live replay is `ablation.bridge`) | `scripts/paper_plan_ablation.py` (every analysis step of the five replays of the paper plans run twice in the backend container: reconciled, and as written with the executor's normalisation skipped; the outcome of a run read as the live execution path reads a step) | `results/paper_plan_ablation.json`; the join of its steps to the live replay's outcomes is `ablation.bridge` in `paper_numbers.json` |
| 3d second audit of every paper | `scripts/coverage_second_audit.py` (matches the two audits' analyses by quote and compares verdicts; the threshold-and-fragment grid and the bounds of both enumerations) | `results/paper_plan_provenance/coverage_second/agreement.json` |
| 4 numbers quoted in the text | `scripts/paper_numbers.py` | `results/paper_numbers.json` (the `v9` block reads the files under `results/v9/`; `planner_drift` is `git diff --numstat` of the planner file between the last evaluated iteration's commit and the shipped commit) |
| 5 Supplementary Information | `scripts/build_supplementary.py` (Supplementary Methods 2–9, 12 and 13 take their text from `manuscript/planner_evaluation_methods.md`) | `results/supplementary_tables.md`, `results/si_table_numbers.json`, `manuscript/SUPPLEMENTARY_INFORMATION.md` |
| 6 manuscript | `scripts/build_manuscript.py` (fills the number placeholders of the manuscript and then those of the Supplementary Information; drops the Introduction heading) | `manuscript/meta2banalyst_manuscript_numbered.md`, `results/number_placeholders.json`, `results/si_number_placeholders.json` |
| 7 claims | `scripts/check_claims.py` | `results/claim_checks.json` (47 checks: placeholders and their freshness, every Supplementary Table cited outside the list of titles, the journal limits with the abstract counted two ways, every figure, table and panel cited, the planner's iterations named revisions in the Results and Table 1, the cover letter's numbers and scopes C1–C2, every embedded figure among those the package builder ships C4, the two null departures not said to go in opposite directions C5, no sentence giving the MCP tool the executor's corrections C6, every mention of an iteration saying it is a revision C7, the numerals printed in the shipped figures read back from the SVG against the records C8, the abstract naming the interface C9, both enumerations wherever the first is quoted C10, the Discussion carrying the second labels C11, the shipped figures saying retry and Revision, not repair and Iteration C12, typed numerals against an allow-list with reasons, no commit hash or work-record vocabulary in the manuscript text C14, the figure coverage audit C15; exit 1 on a mismatch) |
| 8 figures | `figures/src/make_fig1_architecture_v9.py`, `make_fig2_library_matrix_v9.py`, `make_fig3_builder_v9.py`, `make_fig4_plans_entities_v9.py`, `make_fig5_blind_evaluation_v9.py`, `make_suppfig2_development_v1.py`, `make_suppfig3_timeline_v9.py`, `make_suppfig4_language_model_v9.py`, `make_suppfig5_relabel_v9.py` (which draws through `make_fig4_relabel_v5.py`; shared `v5_common.py`; Supplementary Figure 1 is a static asset; Supplementary Figure 6 is a Playwright capture of the Agent page on the no-key stack, `figures/src/suppfig6_capture.spec.ts`, cropped to the card by `figures/src/crop_suppfig6.py`) | `figures/submission/` (pdf, svg, png, tiff) |
| 9 DOCX | `scripts/build_docx.py` (+ `style_manuscript_docx.py`) | `manuscript/meta2banalyst_manuscript.docx`, `SUPPLEMENTARY_INFORMATION.docx`, `SUPPLEMENTARY_TABLES.docx` |
| 10 package | `scripts/build_submission_package.py` (runs steps 1–9 first; assembles the vector figures as PDF and 600-dpi TIFF, the interface capture as PNG and TIFF at the capture's resolution; reads the package back and stops if a figure is missing) | `submission_package/` (not versioned), `results/source_data/*.csv`, `results/submission_package_manifest.json` |

One command rebuilds and re-checks everything: `python3 scripts/build_submission_package.py`.
Steps 0 are run by hand when the software changes; their outputs are committed
with the `_meta.software_commit` they were taken from.

Previous versions of the manuscript are kept under `archive/`
(`meta2banalyst_manuscript_v8.md` is the version before this one; earlier ones
and the review rounds that led to each are `archive/review_*.md` and
`archive/storyline_decision_r17.md` for the decision behind v9).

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
| `{plan}@{dataset}.json`, `ibd_own_data_independent.json` | `scripts/paper_plan_provenance.py` (also in the software repo; run on 2026-12-29 against a stack built from `af2b053`), `scripts/ibd_corrected_permanova.py` (software repo), `scripts/ibd_own_data_comparison.py`; `scripts/replay_provenance.py` writes `REPLAY_PROVENANCE.json` (the container's code against the commit) |
| `own_data_comparison.json` | the papers' words, the independent computations and the readings (S1's reading and verdict revised after the sixth review, with a note in the file); the platform's outputs are copied from the replay records by `scripts/ibd_own_data_platform.py` |
| `entities_table.{json,md}` | `scripts/paper_plan_entities.py` |
| `coverage/{paper}.jsonl`, `coverage_summary.json`, `COVERAGE_TABLE.md` | four isolated audits under `COVERAGE_AUDIT_RULE.md`; `scripts/paper_plan_coverage_summary.py` |
| `coverage_second/{paper}.jsonl`, `BRIEF_*.md`, `agreement.json` | four isolated sessions blind to the first audit, under the same rule and inputs (Lloyd-Price 2019 and Shibl 2025 on 2026-12-28; Huang 2021 and Zhou 2019 on 2026-12-29); `scripts/coverage_second_audit.py` matches the lists by quote and compares verdicts |
| `own_data_comparison.json`, `OWN_DATA_COMPARISON.md`, `PRESPECIFIED_COMPARISON.md` | as above |
| `../entity_cross_study_probes.json` | `scripts/entity_cross_study_probes.py` (software repo) under `ENTITY_CROSS_STUDY_PROBES_PREREGISTRATION.md` |

## Other frozen evidence (`results/`)

- `module_registry_dump.json` — the 66-module registry of the planner-evaluation commits (categories 6/23/10/20/7); the v9 text reads the registry of the shipped commit from `v9/module_registry_dump.json` (80 modules).
- `v9/` — the platform as shipped: `module_registry_dump.json`, `demos.json`, `playbooks.json`, `access_control.json`, `workflow_builder_equivalence.json`, `workflow_builder_equivalence_x86.json`, `determinism_before_after.json`, `sample_data_matrix.json`, `registry_counts.json`, `matrix_refusal_reading.json`, `engine_statement.json`, `retry_live.json`, `workflow_builder_canvas_roundtrip.json`, `figure_coverage_audit.json` (each with `_meta` naming the commit or the rule), the directories `reference_equivalence/`, `matrix_completed_second_reading/`, `matrix_completed_second_reading_sample/`, and the directory `matrix_mapping_second/` (`BRIEF.md`, `metadata_summaries.json`, `mappings_blind.json`, `agreement.json`, `sensitivity/results.jsonl` (the re-run under the second derivation), `sensitivity/replicate/results.jsonl` (the run-to-run control with the driver's own mappings in place)).
- `table1_modules.md` — Supplementary Table S1 (`scripts/export_table1.py`).
- `planner_benchmark/items.json`, `rule_final.json`, `production_final.json`, `llm_only_glm47.json`, `heldout_DEV_llmv0_rule.json`, `aggregate.json`, `cost.json` — the 50-request development benchmark in four configurations.
- `null_calibration.json` — null simulations against the real service functions (`scripts/null_calibration.py`, in the backend container).
- `entity_resolution_eval.json` — perturbation probes within a study (`scripts/entity_resolution_eval.py`).
- `llm_usage_summary.json`, `llm_usage_plan_from_paper_records.json` — the platform's metering log.
- `test_suite_summary.json`, `sample_data_acceptance.json`, `e2e_summary.json`, `deployment_check/` — tests and acceptance on the release commit `77251b4` (2026-12-29).
- `zhang2026_mediation/` — Supplementary Figure 1; `fig3_validation_data.json` — earlier playbook and four-paper outcomes (Table S44).
- `items_for_authors.json` — what still needs the authors (`submission_package/ITEMS_FOR_AUTHORS.md`).

## Figures

- Figures 1 to 5: `figures/submission/Fig1_architecture`, `Fig2_library_matrix`, `Fig3_builder`, `Fig4_plans_entities`, `Fig5_blind_evaluation` (pdf, svg, png and tiff at 600 dpi), each with source-data CSVs per panel under `results/source_data/` (`Fig1b_Fig2a_*`, `Fig2b_*`, `Fig2c_*`, `Fig3b_*`, `Fig3c_*`, `Fig4*`, `Fig5*`).
- Supplementary Figures 1 to 5: `figures/submission/SupplementaryFig1_mediation` (static asset), `SupplementaryFig2_development_benchmark` (`make_suppfig2_development_v1.py`), `SupplementaryFig3_timeline`, `SupplementaryFig4_language_model`, `SupplementaryFig5_relabel` (the timeline, language-model and re-labelling panels of the previous version's Figures 1a, 3 and 4, drawn by the same generators under new names). Source data: `SuppFig3_*`, `SuppFig4*`, `SuppFig5*`.
- `figures/numbered/` holds the figures of the earlier manuscript versions and their manifest; the v8 main figures (`Fig1_protocol`, `Fig2_transfer`, `Fig3_lm_prompt`, `Fig4_relabel`, `Fig5_plans_entities`) are regenerated by their `_v5.py` generators when needed.

## Related sources of truth (software repository)

- Round logs: `docs/agent_state.md` (HuangShiLab/Meta2bAnalyst)
- Requirement pool and method coverage: `docs/requirement_pool.md`, `docs/method_review.md`
- Test fixtures for paper reproductions: `backend/tests/fixtures/paper_plans/`
