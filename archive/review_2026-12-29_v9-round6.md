# Sixth blind review of the v9 manuscript (2026-12-29)

Packet: the numbered manuscript, the Supplementary Information, Figs. 1–5, Supplementary Figs. 3–6 and the cover letter at paper commit `808d04a` (evidence at software commit `1bb3a27`). Three reviewers, mutually blind, one immutable packet, the same three emphasis briefs as before (R1 the readership and the reader's path; R2 quantitative claims and their support; R3 reproducibility and clarity). Reports: `review_2026-12-29_v9-round6_R{1,2,3}.md`. Postures: R1 major revision (one blocking concern), R2 minor revision, R3 minor revision.

## Consensus strengths

- The numbers close on the packet's own words: all three re-derived the acceptance matrix (720 = 460 + 260; the nine refusal groups), the coverage counts under both enumerations (161 = 19 + 49 + 40 + 53; 14 + 30 + 117), the request sets (490; 171 and 319), the round trip (279 = 93 × 3; 92 with statistics), the ablation partitions (72 = 27 + 45; 8 + 13 + 6; 31 + 14; 54 + 14 + 4) and the probe counts (455 = 433 + 22; 38 = 16 + 20 + 2).
- Claims are scoped to their measurements, and the limits paragraph of the Discussion names what the reviewers would have raised (all three).
- Provenance is versioned: commits, hashes, seeds, pre-registrations, a blinding timeline derived by script (all three).

## The blocking concern, and what was done

| # | Report | Concern | What was done |
|---|---|---|---|
| B1 | R1-M1 | For an Article the journal asks for demonstrated significance to a broad readership; the manuscript concedes that none of its measurements is of a user's benefit and that it measures the platform against no existing tool. | Not measurable from the evidence held: a comparison against an existing menu platform or workflow environment on shared tasks is a task-based user study, and it stays an author decision (U-items). The framing was narrowed as the report's alternative asks: the Discussion's first sentence now claims the platform and "the measurements that state what it does and does not do", states that no measurement is of a user's benefit and none compares the platform with an existing tool, "two limits stated at the outset" (R1-m12); the cover letter's "what is new" claims process properties and a transferable evaluation protocol and says that a gain over existing tools is not measured; the abstract's last sentence stands ("no gain over a menu is measured"). The title is the authors' and is unchanged. |

## Other consensus items

| # | Reports | Item | Resolution |
|---|---|---|---|
| C1 | R1-m2, R1-m3, R2-m1, R2-m2, R3-M1 | The Supplementary index: the stated range stopped at S65 against tables cited as S66 and S67; S36 and S37 were absent; S39 and S40 were listed twice with titles that disagreed (every paper against two papers). | A real defect: the builder added the coverage tables twice, the round-5 four-paper versions and the round-4 two-paper versions, so the file held 67 table entries for 65 tables and the key-based numbering left gaps. The stale block was removed; the file then held 65 tables numbered without gaps, and this round's one new table (the second derivation of the matrix mappings, C11) makes 66, numbered without gaps, with the range read from the record. |
| C2 | R1-m7, R2-M5, R3-M4 (i) | The cross-host comparison covered 87 steps against 92 on one host, with no stated reason. | A defect in `scripts/round_trip_x86.py`: it skipped the five steps whose summary statistics are empty (three heatmaps, a diversity table, an ICC) and the one refused step, where the same-host comparison counts every step that completed on both runs and reads two empty statistics as equal. The script now applies the same-host rule: 92 steps compared, 73 identical to the last bit, 19 differing; the Methods state the rule. |
| C3 | R1-m1, R3-m15 | Fig. 3c's two defects were in the legend and the cover letter but not in the Results. | One sentence in the Results names them (a statistic that differed in its last digits from run to run; an execution-stream frame a browser rejects). |
| C4 | R1-m6, R3-m2 | The 13 acceptance sets described twice in the Methods. | The sentence added in round 5 removed. |
| C5 | R1-m5, R2-m10, R3-m1 | A sentence opening in lower case ("seven refusals…"). | Rewritten so that the spelled count opens no sentence. |
| C6 | R2-m7, R3-M2 | Two of the nine acceptance-matrix datasets (the upload-page examples) described nowhere; the Methods named six mapping families for nine datasets. | The Methods describe both examples (tables, shapes, metadata columns, from the record the second derivation read) and name the eight mapping families with the assignment of all nine datasets. |
| C7 | R2-m5, R3-m14 | Nine playbooks in the round trip, seven named in the Methods. | The Methods list all nine with their step counts, read from the round-trip record. |
| C8 | R1-M4, R3-M5, R2 (readability) | Density: the glossary mid-Results, sentences of four to six clauses, counts the reader must sum, a legend of nearly 600 words. | The vocabulary moved to a Methods section (Terms) that also fixes the planner names and both senses of "session"; the Results keep a short paragraph and define the planner evaluation's terms where that evaluation begins; "21 of 27" is stated in the Results (R1-m11); the Fig. 4 legend was cut to about 300 words, its definitions living in the Methods; the Methods' longest new sentence (the playbooks) is one list; the main text is 4,981 words. A full plain-language pass is not claimed. |

## Items of one report

| # | Report | Item | Resolution |
|---|---|---|---|
| C9 | R2-M1 | The own-data comparison's S1 verdict could not be checked from the panel, whose statement paraphrased the paper as "ulcerative colitis not lower". | The paraphrase was wrong and the verdict was generous. The paper's words are "IBD (CD in particular) weakly lower Gini–Simpson diversity (Wald P = 0.26 and 0.014 for UC and CD)"; the panel now quotes them, prints the two Mann–Whitney P values separately (CD 3.3 × 10⁻⁸, UC 0.06), and the rule fixed in advance (`PRESPECIFIED_COMPARISON.md`) is applied as written: the omnibus Kruskal–Wallis P (2.2 × 10⁻⁷) lies outside the 0.001 to 0.3 expected, so S1 is "agrees in direction only" (amber). The Results and Discussion now count one statement agreed on every count, one in direction only and two differing; the record carries the verdicts and a note of the change. |
| C10 | R2-M2, R2-m4 | "The planted-structure and reference tests address that module by module" promised coverage that 13 of 80 modules have; the mediation module read as a twelfth tested reimplementation. | The sentence names the 11 reimplementations that have the tests "and no other module"; the mediation module is placed inside the 11. |
| C11 | R2-M3 | The 460/260 split rests on parameter mappings written by the session that wrote the driver, with no independent derivation. | Measured: one isolated session, given only the metadata summaries of the nine datasets and the role definitions and blind to the driver, derived the eight roles again; 54 of 72 agree, the disagreements on the outcome column (7), the covariate list (4) and, in three datasets, on the grouping itself. The whole matrix was then run again under the second derivation, in the backend image of the release commit, the eight roles replaced for every dataset and the driver's module-specific parameters left as written: 720 cells, 637 with other parameters than the first run, 457 complete and 263 refused against 460 and 260, and 3 cells with another status, all the mediation module on three datasets for which the second derivation names no outcome column; a re-run with the first derivation in place changed none of the 720. A first attempt had placed the replacement after the driver's entry point and so re-ran the first derivation; that record is kept as the run-to-run control, and the script now fails when a dataset whose derivations differ shows unchanged parameters. The Results and Discussion carry the conditional ("under these mappings"; "under its one parameterization per cell"). Table S56. |
| C12 | R2-M4 | The transfer percentages were gross gains; the losses sat only in the figure. | The sentence gives gross and net: fixed 31, 20, 1 and 2 in gross while opening 12, 5, 0 and 1, the net 19, 15, 1 and 1. |
| C13 | R2-M5 (ii) | A Discussion sentence moved from the measured population to canvas-created and shared plans "on the same object". | Reworded: identity is measured only for playbook plans saved and loaded through the API in one session and cohort, and not for plans drawn on the canvas, shared between accounts or re-run on other data. |
| C14 | R2-m3 | "The bundled cohort is cross-sectional" against a Methods that calls it longitudinal. | The refusal's recorded reason is that the cohort merges body sites so pairing is ambiguous; the sentence says so. |
| C15 | R2-m6 | Cohen's κ announced for the refusal readings but not reported. | Printed (κ = 1.0). |
| C16 | R2-m8 | The false-hit rate pooled over schema pairs of very different sizes; pairs and per-class rates not reported. | The Results give the 56 ordered pairs of the 8 schemas (all that exist) and the false-hit rate by the probe's class (34 of 406, 0 of 15, 4 of 12). |
| C17 | R2-m9 | One of the four papers is a preprint, visible only in the reference list. | Said where the four papers are introduced. |
| C18 | R2-m11 | The ablation's parenthetical read as 79 − 2 − 7 = 70. | Rewritten from the 81 replay runs. |
| C19 | R2-m12, L1b | The abstract at the ceiling. | Rewritten within 150 words (counted two ways by the build): the matrix claim is a full sentence (R1-m10), the executor is identified at first use (R3-m3), the coverage count is attributed to model sessions (R3-m16), and the plans' capture date is in the abstract (R1-M3's alternative). |
| C20 | R1-M2 | No human anchor for the model-written labels and verdicts. | An author item (U5, U15), unchanged and stated where the verdicts are introduced and in the Discussion. |
| C21 | R1-M3 | The flagship route measured only in a superseded configuration. | Regenerating the plans needs the paid model (author item U13); the abstract now carries the configuration ("captured in November 2026") and the Methods state where the capture prompt lives and what is not recorded of it (R3-m13). |
| C22 | R3-M3 | "Shipped planner" names two planners in two documents. | The Terms section gives the mapping: the pre-registrations' shipped planner is this paper's last revision; the release planner is the file of the release commit. |
| C23 | R3-M4 (ii) | The ablation's 27 recorded steps against the replay's 26 of 81. | One sentence in the Results from the records: 25 recorded in both, 2 among the four steps the replay never reached, and the replay's one other recorded step a corrected run left out of the ablation. |
| C24 | R3-m4, R3-m5 | "Rule planner" and "natural-language planner" for one component; "session" in two senses. | Both fixed in the Terms section and at first use. |
| C25 | R3-m6 | "Reaches zero" for an interval that includes zero. | Rewritten in the Results and the Discussion. |
| C26 | R3-m7 | "Resolved by name and by role" against a panel that shows the plan resolved by name. | "all resolved, by name". |
| C27 | R3-m8 | "Everything a user owns isolated per account" read as unconditional. | "with accounts required unless the deployment disables them". |
| C28 | R3-m9 | The harness's 13 passes read as 13 full replays. | Twelve by a completed replay, one by a clarification. |
| C29 | R3-m10 | "Floating-point noise" for a relative difference of 2.5 × 10⁻³. | "more than round-off"; the mechanism is not asserted. |
| C30 | R3-m11 | The cover letter attributed the six defects to reading the refusals too. | Split to match the text. |
| C31 | R3-m12 | IBD and HMP2 unexpanded. | Expanded at first use. |
| C32 | R1-m4 | Fig. 4a's per-paper labels could not be reconciled at the packet's resolution. | Checked against the record: each label's last line is the paper's four verdict counts in the legend's order (Huang 2/3/2/12 of 19; IBD 2/4/2/41 of 49; Prediabetes 0/13/0/27 of 40; Obesity 10/5/1/37 of 53), which pool to the text's 14, 30 (25 differently and 5 in part) and 117. The reviewer read the small digits as three counts. Check C8 now reads these four label lines back from the vector file against the record. |
| C33 | R1-m8 | Fig. 5's legend used "blind" and "qualified" undefined. | One sentence in the legend. |
| C34 | R1-m9 | Fig. 2c's legend understated the readings. | The legend names the screen and the two blind sessions. |
| C35 | R3-m17 | The funding placeholder. | An author item (U1). |

## What this round found in the record

- The Supplementary Information carried two coverage tables twice (C1).
- The cross-host comparison had skipped the steps with empty statistics (C2).
- The own-data comparison's S1 statement misquoted the paper and its verdict was generous by the rule fixed in advance (C9).
- The acceptance matrix's parameter mappings were derived once only; a blind second derivation agrees on 54 of 72 roles, and the matrix run under it differs in 3 of 720 cells (C11).
- A first re-run meant to carry the second derivation carried the first (the replacement was placed after the driver's entry point); it is kept as the run-to-run control, 720 of 720 cells with the same status (C11).

## Not done

- A comparative measurement against an existing platform, a human audit of the model-written labels and verdicts, and the regeneration of the paper plans under the release model: each needs the authors (B1, C20, C21).
- A full plain-language pass of the Results and Methods (C8): the density was reduced where the reports pointed, not everywhere.
