# Seventh blind review of the v9 manuscript (2026-12-29)

Packet: the numbered manuscript, the Supplementary Information, Figs. 1–5, Supplementary Figs. 3–6 and the cover letter at paper commit `bc27f6f` (evidence at software commit `1bb3a27`). Three reviewers, mutually blind, one immutable packet, the same three emphasis briefs as before (R1 the readership and the reader's path; R2 quantitative claims and their support; R3 reproducibility and clarity). Reports: `review_2026-12-29_v9-round7_R{1,2,3}.md`. Postures: R1 major revision (three blocking concerns, two of them the two that need the authors), R2 minor revision, R3 minor revision.

## Consensus strengths

- The arithmetic closes for all three: 720 = 460 + 260; the nine refusal groups summing to 260; 161 = 14 + 30 + 117 with the four per-paper bars of Fig. 4a; 455 = 433 + 22 over 56 ordered pairs; 279 = 93 × 3; 490 = 171 + 319 over the eight sets; the per-set numerals of Fig. 5 recomputing the quoted point estimates.
- The scoping of every claim to its measurement, the limits stated where the reader first meets the claim, and the absence of any claim of benefit (all three).
- Provenance: commits, hashes, seeds, pre-registrations, a blinding timeline derived by script, the second blind derivation of the matrix mappings with its control re-run (all three).

## The blocking concerns, and what was done

| # | Report | Concern | What was done |
|---|---|---|---|
| B1 | R1-M1 | No comparative or task-based measurement; the significance case rests on architecture and protocol. | Not measurable from the evidence held; a comparison against an existing platform on shared tasks stays an author decision (U-items). The narrowing the report offers is now argued in the Discussion instead of being left to inference: the paragraph that states what the paper claims says why process properties are what a reader can act on before any benefit is measured (each measurement found defects, since fixed and pinned by tests; the protocol is distributed for other platforms), and that the case rests on measurements a group can repeat on its own stack, which the authors say rather than claim a comparison they have not made. The title is the authors' and is unchanged; two alternatives that carry the contribution are proposed below. |
| B2 | R1-M2, R3-M1, R2-M1, R2-M4 | No person audited any label, verdict or reading; every headline count is relative to an instrument written by model sessions. | An author item (U5, U15), unchanged and stated where the verdicts and labels are introduced. What the record allows was added: the two κ ranges are quoted (the second sessions with each other 0.84 to 1.00, with the first labels 0.42 to 0.93; Supplementary Methods 8), the coverage bound is printed wherever the point counts appear (abstract, Table 1, Results, cover letter), and the release planner's level is given under both label sets and with and without set A. |
| B3 | R1-M3 | The abstract's "every correction and refusal before anything runs" is broader than the Methods' own account of the retry. | The abstract, the cover letter and Fig. 1b now say what is demonstrated: the interface shows the corrections and refusals the executor foresees before anything runs; the retry is recorded when it happens. |

## Other consensus items

| # | Reports | Item | Resolution |
|---|---|---|---|
| C1 | R1-M4, R3-m14, R2-m7 | Density: sentences of nested counts, methods-level detail in the Results, the Results far above the 3,000-word guideline. | The Results fell from 3,727 to 3,607 words (main text 4,981): the null-simulation numbers moved to Supplementary Methods 13, the two-host detail to the Methods, the probes paragraph to the Discussion's limits; the four sentences the reports named were rewritten (the coverage bound, the executor's records, the engine statement, the abstract's second sentence, now two). A full plain-language pass is not claimed. |
| C2 | R1-m4, R3-m6 | Fig. 1b draws every path through the review; two do not pass it. | Two dashed arrows in panel b (the one-call endpoint, the layer without the review; the MCP execution tool, one analysis with no plan and no layer) and a legend sentence. |
| C3 | R2-M3, R3-m7 | The identity result attributed to the builder as such. | The abstract, the section heading and Table 1 say playbook plans saved and reloaded through the API. |
| C4 | R2-m1, R3-m4 | "All resolved, by name" against a panel showing nine by name and one by role synonym. | "Nine by name and one by role synonym", read from the record. |
| C5 | R2-m2, R3-m2 | 72 − 54 = 18 disagreements, 14 enumerated. | The grouping roles are counted (7), and the sentence accounts for the 18. |
| C6 | R2-M2, R3-m5 | The abstract's matrix sentence dropped the one-parameterization scope; its retry clause read as retrying any failure. | "One parameterization each" and "on a missing column or level" in the abstract; the cover letter likewise. |

## Items of one report

| # | Report | Item | Resolution |
|---|---|---|---|
| C7 | R2-M5 | Whether the fixing commits are in the release commit whose matrix record is distributed; the gaps table did not cover the matrix. | `scripts/fix_ancestry.py` asks the software repository's history: the four fixing commits (6affa33, 595620f, 49aa028, 2c27487) are ancestors of 1bb3a27. The defects table carries the column "In the release commit", the gaps table a row for the matrix (measured as shipped, no gap), and the Methods say that the defects were read from the record that preceded the fixes and that the release record was read again with no new defect found. |
| C8 | R2-M2 | The completed cells were read once by the session that ran the matrix; a second reader on one dataset was suggested as a calibration. | Done. One isolated session, given the 74 completed cells of the Multi-omics dataset with their parameters and data descriptions and a rule fixed in advance, blind to the first reading, judged each cell: 29 summaries carried no numbers to judge, and of the 45 it judged it flagged 3, none a defect on examination (a multi-term model's marginal R² read as a single-term one; per-factor variance shares read as additive where the library's factors are not orthogonal; a summary module run without upstream results, because each cell runs alone). What the reading shows about the record is now stated in the Results, the Methods and the Discussion: the per-cell summaries carry numbers for 241 of the 460 completed cells and only the result's keys for the other 219, and the stratified PERMANOVA cell ran without strata, the mappings naming no strata column. The brief, the input, the reading unedited and the adjudication are distributed (`results/v9/matrix_completed_second_reading/`). |
| C9 | R2-M4 | First-label levels appearing alone; set A inside pooled counts. | The release planner is scored under the second labels by the re-labelling script (88 of 119 and 266 of 352 against the last revision's 88 and 267; without set A 79 of 110 and 261 of 341); the simulated production configuration is also given without set A (358 requests: +4 of 121 and −4 of 237). |
| C10 | R2-m3, R3-m10 | "Without set A, the counts are …" named no planner; the parenthetical "(first labels: 127 and 266)" had no denominators. | Rewritten: both planners, both label sets, every denominator. |
| C11 | R2-m5 | "288 lines added and 8 removed" cited no record. | The Methods name the computation (`git diff --numstat` of the file between the two commits, `scripts/paper_numbers.py`). |
| C12 | R2-m6 | Counts quoted without a table behind them; 24 tables cited nowhere outside the list of titles. | A new table for the refusal readings (Table S57); pointers added in the Supplementary Methods and the Methods for every table; a new check (C13) fails the build when a table is cited nowhere outside the list of titles. |
| C13 | R2-m8 | Fig. 4c's size agreement is read across two designs. | A legend clause says so. |
| C14 | R2-m9 | The κ rows of Supplementary Fig. 5c never quoted. | Quoted in Supplementary Methods 8. |
| C15 | R2-m10 | Fig. 4d's legend did not restate the false-hit definition or the one-role scope. | Carried into the legend. |
| C16 | R3-M2 | "Blind to both" and "strictly blind" used as if different pools; the denominators 106, 79, 40 and 39 not reconstructible. | Supplementary Methods 9 lists the members of each pool with each member's open refusal failures (C 8, D 28, E 21, F 25, G 11, H 13; and so on); the Terms and the Fig. 5 legend give one definition and say the pre-registrations' "strictly blind" is this paper's "blind". |
| C17 | R3-M3, R2-m4 | The engine statement closed only under a non-obvious reading of its denominators. | Rewritten with the denominators in completing-module terms and the subtotals stated to sum. |
| C18 | R3-m1 | "Shipped planner" attached to opposite referents in the Terms and SM3; the probes' planner unnamed. | SM3 rewritten; the user-error probes went to the last revision at software commit d9a2199, stated in SM6 and the Results. |
| C19 | R3-m3 | Reference 15 cited for "public landmark studies". | References 16 to 18. |
| C20 | R3-m8 | The playbook stopping rule imported into the paper-plan route. | Scoped to playbooks. |
| C21 | R3-m9 | "Fixed before the run" against a Methods that says "not changed after the first run". | "Unchanged after the first run". |
| C22 | R3-m11 | The layer-records clause ambiguous; the 54 not reconstructible. | The clause rephrased; the IBD plan's own-cohort count (14 of 19) stated. |
| C23 | R3-m12 | "Every set committed before its first run" against set A's single timestamp. | The record shows set A's items and its first results in one commit (0bb14be, 2026-12-13 23:52:32); the text says so and scopes the claim to every set after the first. |
| C24 | R3-m13 | ANOSIM, sparse CCA, ICC, PCA, FDR and q values never expanded; KO expanded after use. | Expanded at first use; the KO expansion moved before its use; FDR expanded in Fig. 4c. |
| C25 | R1-m1 | The title. | The authors'. Two alternatives that carry the contribution: "Meta2bAnalyst: one reconciling layer turns sentences, papers, protocols and sketches into executable microbiome–metabolome workflows"; "Executable microbiome–metabolome plans from sentences, papers, protocols and a visual builder, measured". |
| C26 | R1-m2 | The abstract at the ceiling. | Rewritten within 150 words with five scope qualifiers added; no headroom was gained, since every word saved went to a qualifier a report asked for. |
| C27 | R1-m3 | "Session" in two senses. | The Fig. 1 legend and the Terms carry the distinction; renaming the user's workspace in the software is an author decision. |
| C28 | R1-m5 | A one-sentence subsection. | Folded into the opening subsection. |
| C29 | R1-m6 | Table 1's Result cells read like compressed Results. | One headline clause per cell, the qualifiers left to the Results. |
| C30 | R1-m7 | A dozen limits in one block. | Three paragraphs by component (planner and labels; paper-to-plan route; library, matrix, datasets and the guarantee). |
| C31 | R1-m8 | The post hoc user-error probes entered no limit. | Moved into the planner paragraph of the limits, with their counts. |
| C32 | R3-m15 | The funding placeholder. | An author item (U1). |

## What this round found in the record

- The first set's items and its first results were committed together, so the commit-before-run order is on record for the second set on only (C23).
- Twenty-four Supplementary tables were cited nowhere outside the list of titles (C12); the check now fails the build in that case.
- The user-error probes went to the last revision of the rule planner, not to the release planner (C18).
- The per-cell record carries numbers for 241 of the 460 completed cells only; the stratified PERMANOVA cell of the matrix ran without strata (C8).

## Not done

- A comparative or task-based measurement, a human audit of the model-written labels, verdicts and readings, the regeneration of the paper plans under the release model, and the funding statement: each needs the authors (B1, B2, C32).
- A full plain-language pass of the Results and Methods (C1): the density was reduced where the reports pointed, not everywhere.
