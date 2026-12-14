# Plan-coverage audit: rule fixed before the audits

Written 2026-12-14 before any audit session started.

For each of the four papers whose plan is frozen in
`backend/tests/fixtures/paper_plans/`, one isolated session reads the paper's
text, the frozen plan and the module catalogue, nothing else, and lists every
distinct statistical or bioinformatic analysis in the Methods section (raw-read
and raw-spectra processing, quality control, annotation, normalisation and
statistical analysis included; wet-lab work, sample collection, ethics and data
deposition excluded). Each analysis is marked by one of

- `planned, same` — a plan step carries out this analysis with the parameters
  the Methods state;
- `planned, different` — a plan step carries out the analysis but with another
  model, another grouping variable, another distance, another correction or
  fewer factors than the Methods state;
- `planned, partial` — a plan step covers part of the analysis;
- `not planned` — no plan step carries it out.

Plan steps that correspond to no analysis of the Methods are listed separately
as `unmatched steps`. Scaffolding steps (validation, report) are not counted.

From the lists the authors compute, per paper: analyses in the Methods; planned
(same); planned with a difference; not planned; and steps without an analysis.
No list is edited after it is written. A session does not see the plan's
execution, the platform's results or any other audit.
