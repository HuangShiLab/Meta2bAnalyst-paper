# Cross-review synthesis, v9 round 1 (2026-12-28)

Three mutually blind reviewer reports (`review_2026-12-28_v9-round1_R1.md`, `_R2.md`, `_R3.md`), each written
from the same packet (numbered manuscript, SI, five figures and Supplementary Figs. 3 to 5, cover letter) with a
different emphasis brief, in isolated contexts; compared only after all three were frozen. Consensus is labelled
only where at least two reports raised the same underlying concern independently.

## Consensus strengths

Measurement discipline (frozen and hashed versions, pre-registration, commit-derived blinding, re-labelling,
defects found by the measurements and reported); negative results kept and mechanised (paper-derived plans,
uneven repair transfer); provenance per module and per result; candour about the library's fidelity record.

## Consensus blocking concerns

| Key | Reports | Concern | What this revision does |
|---|---|---|---|
| C1 | R1-M1, R3-M1 (R2-m3, R2-m4, R1-m2 related) | The acceptance matrix's dataset set is stated differently in Abstract, Results, Methods, Fig. 2b, Table S50 and the cover letter; Fig. 2b shows six rows while the text names nine datasets; "bundled dataset" means 6, 8 or 10 datasets by paragraph | The matrix is re-run in full at the final commit (nine datasets, 720 cells); Fig. 2b redrawn with nine rows; one enumeration in every place; a Methods sentence defines the matrix set (9), the harness set (10) and the probe set (8 schemas); cover letter rebuilt from the same build |

## Other consensus major concerns

| Key | Reports | Concern | Resolution in this revision |
|---|---|---|---|
| C2 | R1-M2 (R3 and R2 partly) | The matrix shows fail-loud behaviour only; false completions, refusal quality and statistical correctness are outside it, and the Abstract uses it without that qualification | The Abstract and Results sentence state what the matrix does not show; the MetaCardis false completion the reviewers inferred from the Methods (distance modules running on shifted log values) is real and is fixed in software (validator names the table's scale); the Discussion names what was found by reading every refusal text |
| C3 | R1-M3 (R3-M2 adjacent) | "Shown before it runs" is a property of the web interface; the one-call endpoint, the MCP tool and the paper's own replays execute without confirmation, and the manuscript does not scope the claim | Methods state each access path and what is recorded on the unattended ones; the Abstract and Results claim is scoped to the interface |
| C4 | R1-M4 | The repair policy (what counts as a repair, what is never repaired, what happens after the one repair fails) is undefined and unmeasured | Results and Methods define the policy from the executor (two repairable parameter classes, group and outcome columns never repaired, one attempt, then the step stops with its cause); the five paper-plan replays are counted: 81 steps, 46 corrections before execution, no post-failure repair |
| C5 | R1-M5 | The planted-structure tests behind the fidelity tier are not documented; the three behaviour-only exemptions have no stated rationale | A Supplementary Methods section lists each planted test (structure, size, pass condition); the rationale for sparse CCA, SPIEC-EASI and Procrustes is stated |
| C6 | R1-M6 | The MetaCardis refusal example contradicts the dataset engineering (the cut is min-shifted, so no distance module refuses on it) | The example was wrong: the distance modules completed on MetaCardis. Software now warns on the table's scale; the example is replaced by refusals that the matrix records verbatim |
| C7 | R1-M7, R2-M3, R3-M5 | The language-model parity claim rests on one run per cell under labels written by the same model family; no independent human check of any label is reported | The claim is stated with its intervals under both label sets and weakened to "comparable on these sets under these labels"; the single-family limitation is stated where the claim is made; a human audit is an author item |
| C8 | R1-M8, R2-M4, R2-m9 | No task-based comparison against an incumbent platform or a human analyst; fixed pipelines (nf-core) already encode standard designs | The framing is narrowed to the measured properties in Abstract, Introduction and Discussion; the pipeline sentence acknowledges fixed pipelines |
| C9 | R2-M1, R3-M4 | The Discussion says the paper-to-plan route addresses the reproducibility gap; the Abstract omits its measured coverage | Discussion says the route makes the gap measurable, not closed; the Abstract carries the coverage number |
| C10 | R2-M5, R1-m5 | Held-out requests are paraphrases of Methods sentences, two thirds of which must be refused; the Abstract and Results do not say so; the user-error probes have no counts | Qualifier carried into Abstract and Results; probe counts and a table pointer added |
| C11 | R2-M6 | The iteration-1 regression on the blind sets appears only in figures | One Results sentence states it, from the recorded numbers |
| C12 | R2-m2, R3-m8, R1-m1 | The "Limits." run-in is a subheading in a Discussion that allows none | Folded into prose |
| C13 | R3-M3 | The determinism claim has no environment boundary | Methods state the boundary (same image, same host architecture); cross-host identity is untested and said to be |
| C14 | R3-M6, R1-m12, R2-m12 | Compressed prose, terms defined late, preamble repeats the Abstract | Editing pass: terms defined at first use, the Introduction rewritten to motivate rather than repeat, long sentences split; the main text stays within the guideline |

## Where emphasis differs

R1 alone raised the repair policy (C4), the planted-test documentation (C5) and the MetaCardis contradiction (C6);
R2 alone raised the deposed generator and superseded registry behind the paper-plan audit (R2-M2, addressed by
stating the dependency in Methods; the plans cannot be regenerated here because that needs paid model calls),
the simulated production configuration (R2-m6) and the weak status of set A (R2-m7), both now stated in the text.
R3 alone raised the round-trip population (R3-M2: nine playbook plans through the API on one cohort; the canvas,
cross-session and cross-version paths unmeasured), the figure economy (Fig. 1b duplicates Fig. 2a) and the
language-model polishing path (R3-m11: now guarded in software and described in Methods). R3 rated the work
closest to the bar; R1 rated it furthest; the difference tracks their briefs, not the evidence.

## Minor revision checklist

Fig. 1a clipped annotation; Fig. 1b removed (duplicate of Fig. 2a); Fig. 3c integer axis; Fig. 4d row labels
explained; Fig. 4a category named as in Results; Fig. 2c "disclosed as not available" explained; Fig. 3 legend
"stand at the floor" reworded; Supplementary Figs. 3 and 5a decluttered; S1 marked as the evaluation-era registry;
vegan cited; the provider and versions of the models that carried the work identified; Paper2Agent characterised
as its own report; Biomni cited and positioned; the two null-calibrated modules named; playbook fixture tests
named and counted from the file; the stray "Null calibration" heading at the head of the SI removed; 2026
references checked for volume and pages.

## Author items (not for the agent to fill)

Human review of a sample of reference labels and coverage verdicts (R2-M3, R3-M5); a citable image snapshot at
submission rather than at acceptance (R1-m11); funding and the other declarations.
