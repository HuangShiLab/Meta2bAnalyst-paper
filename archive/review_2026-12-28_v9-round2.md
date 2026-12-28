# Cross-review synthesis, v9 round 2 (2026-12-28)

Three mutually blind reviewer reports (`review_2026-12-28_v9-round2_R1.md`, `_R2.md`, `_R3.md`), each written
from the same packet as round 1 (numbered manuscript, SI, five figures and Supplementary Figs. 3 to 5, cover
letter; this round the packet was the build at commit 2c27487) with a different emphasis brief, in isolated
contexts; compared only after all three were frozen. Consensus is labelled only where at least two reports
raised the same underlying concern independently. Postures: R1 major revision (one blocking concern, R1-M1),
R2 major revision (one blocking concern, R2-M4), R3 minor revision (four blocking concerns, R3-M1 to R3-M4).

## Consensus strengths

Arithmetic that reconciles across text and figures wherever the packet allows it (all three recomputed the
720, 161, 490, 455, 83 and 187 totals and the per-set decompositions); claims scoped at the point of use
("nothing fails silently, not that a completed analysis is right"; "Executed is therefore not reconstructed");
the pre-specified evaluation protocol (hashed versions, sets committed before first runs, decision rules fixed in
advance, commit-derived blinding, the rule-governed environment correction, the second labelling with kappa);
negative results kept with mechanisms (14 of 161; 29, 25, 2 and 5 percent; 38 false hits and 14 misses); the
defects the measurements found and the fixes tested (round trip, matrix, isolation); complete disclosure of
language-model authorship.

## Consensus blocking concerns

| Key | Reports | Concern | What this revision does |
|---|---|---|---|
| C1 | R2-M4, R3-M3, R1-m6 | Supplementary Methods 13 carries literal template markers where the two null-uniformity KS statistics and n values should be; the Discussion cites numbers absent from the packet; the cover letter's "every number is substituted on every build" is contradicted for that file | The SI builder escaped the placeholders in its f-string; the fix is in the builder, a new claim check (S4) refuses any unfilled placeholder in the built manuscript, SI or cover letter, and the fill pass also exits on `{N:`; the values are present after the build and Table S40 carries the same values |
| C2 | R3-M2, R1-m4, R2-m3 (R2-M1, R3-M2 on the criteria) | "46 corrections in 26 of 81 steps" uses a denominator no reader can assemble (the four plans hold 60 steps); the coverage verdicts (14, 30, 117) trace to a rule file outside the packet whose criteria are never stated; the audit rests on one session per paper with no agreement measured | The 81 steps are defined in one clause (60 replay steps, 19 steps of the IBD plan on its own cohort, 2 corrected PERMANOVA runs), verified from the replay record; the rule's four verdicts are summarized in Methods and SM10; a second isolated session re-audited two of the four papers blind to the first audit and the agreement is reported; the limitation is extended to the coverage audit |
| C3 | R3-M4, R1-m5 | "The bundled HMP2/IBDMDB tables" (932 taxa x 1,638 samples) cannot be the shipped demo cut (578 species, one sample per participant); the input of Fig. 4c is not identifiable and not separately available | Methods name the own-data tables by path and dimension and distinguish them from the demo cut; Data availability names both |

## Other consensus major concerns

| Key | Reports | Concern | Resolution in this revision |
|---|---|---|---|
| C4 | R1-M2, R2-M2 | The Abstract and Discussion attribute bit-for-bit round trip to the visual builder, to sharing and to cross-data re-running; the measurement covers playbook plans, the API save and load path, one session, one cohort, one image | Abstract says "through the Workflow Builder's API ... (one session, cohort and image)"; the Discussion sentence is scoped to what was measured and says which uses rest on the browser suite only |
| C5 | R3-M1, R2-m8, R2-m10 | "24 and 66 for the shipped planner" contradicts, in R3's reading, Supplementary Fig. 4c's 29 of 32 for the rule planner; the shipped planner's basis (which source, which registry) is unstated; the second-label cells 21 and 66 appear in no figure | The text is right and the figure was misread because its two labels overlapped: the record gives the language model 29 of 32 and 73 of 77, the shipped planner (iteration 4) 24 of 32 and 66 of 77 under the first labels and 21 of 27 and 66 of 81 under the second; Supplementary Fig. 4c's labels are re-placed so each value sits by its own bar, the sentence states the basis (iteration 4's frozen source on the 66-module catalogue it was frozen with) and points to the table that carries both label sets |
| C6 | R1-m1, R2-m1, R3-m1 | The Abstract counts 149 words by whitespace and about 152 with dash-joined pairs separated, at or over the 150-word ceiling | Rewritten without dashes to 148 words by both counts, carrying the scopes C4, the vintage of the paper-to-plan measurement and the narrowed significance claim |
| C7 | R2-m2, R3-m2 | "Over 92 steps" is the statistics-compared count while Fig. 3b sums to 93 steps run; the compared statistics are not enumerated | Text gives both totals and says what enters the exact comparison |
| C8 | R1-m8, R1-m15, R2-m4 | Fig. 4b labels rows with step counts beside entity bars; the legend's five categories do not map onto the Methods' correction kinds; the two blues are hard to separate | Caption states the step-count basis and the tier-to-kind mapping; row labels say "entities"; the two blues are re-separated; a sentence maps tier to kind in the Results |
| C9 | R2-m7, R3-m9 | The denominators of 29, 25, 2 and 5 percent are absent from the packet | Text prints "31 of 106, 21 of 87, 2 of 64 and 2 of 39" from the record and defines "open when they were written" |
| C10 | R1-m7, R2-m12, R3-m3, R3-m10 | SM16 listed after SM17; duplicated passages in SM2, SM3, SM6 and SM9 | SM16 before SM17 in the builder; the duplicated protocol sentence in SM3 and the repeated sentence in SM2 are removed; SM6 and SM9 read again for the repeated descriptions |
| C11 | R1-m10, R2-m15 | "Tested on every commit" is asserted, not evidenced | Weakened to what the packet shows: the record at the shipped commit, the source-level tests in the suite, and the hosted workflow that runs the suite on every push to main |
| C12 | R2-m16, R3-m8 | Only three of the six matrix defects are named; the three additional unseeded draws have no pointer | A Supplementary Table lists all six defects with the commit that fixed each; the Results sentence points to it; the three unseeded draws are listed in the sentence and in the determinism record |
| C13 | R1-m12, R3-m11 | The cover letter says refusals "name the missing input" while some name a condition | Cover letter uses the Methods wording |
| C14 | R1-m9, R3-m12 | MCP is not expanded in the Fig. 1 legend; panel a states only the login-token mode | Legend expands MCP; panel a and legend state both token modes |
| C15 | R1-M5, R2-M5, R2-M1 | Every headline planner number and the coverage counts rest on verdicts written by model sessions; the re-labelling spans a change of model version that the main text does not carry into the interpretation; the coverage audit has no agreement measurement | Methods state the model behind each labelling session per set and mark the cells that span the version change; the limitation sentence covers labels and coverage verdicts together; a second coverage audit is reported (C2); a human audit of a subsample remains an author item |

## Where emphasis differs

R1 alone raised the absence of an outcome-level demonstration (R1-M1, blocking in its posture; addressed by
narrowing the Abstract and Discussion significance claims to the measured process properties and saying in the
Abstract that a gain over a menu is not measured), the vintage of the paper-to-plan measurement (R1-M3; the
Abstract now says "from an earlier model"), the simulated production configuration (R1-M4; stated in the
Discussion limits), the builder's positioning against workflow environments and the thin characterization of
QIIME 2 (R1-M6; two sentences in the Results on what the saved object carries, a fairer characterization in the
Introduction, a pointer to the platform table), the orphaned panel Fig. 5e (R1-m2; a Results sentence now cites
it), the truncation of 14.5 to 14 (R1-m3; a one-decimal signed format), Fig. 3c's visible point count (R1-m14;
the fourth pre-fix difference lies under the zero marker, stated in the legend) and the Biomni framing in the
cover letter (R1-m13; Biomni is named where it is cited). R2 alone raised the matrix's design facts (R2-M3;
one parameterization per cell, who read the refusal texts, the panel-driven split, all now stated), the unnamed
skipped tests and the unrecorded host of the adonis2 equivalence (R2-M6; both tests named, R 4.4.2 and vegan
2.7.8 in the backend image on the arm64 host), the per-paper coverage counts (R2-m5), the 36-papers count
(R2-m6; 36 research papers and one review), the "unrelated column" semantics under a three-class ground truth
(R2-m13), the unquantified run-to-run spread (R2-m14), the two unnamed exemptions (R2-m9) and the orphaned
SM14 (R2-m17). R3 alone raised the two meanings of "repair" (R3-M5; the planner's iterations are now
"revisions" in the main text, Table 1 and Fig. 5, and "repair" is kept for the executor's retry), the
abbreviations (R3-m5; expanded at first use and a glossary table), the undefined "session" and "plain
clarification" (R3-m6), the two similarly named acceptance procedures (R3-m7), the undated bootstrap seeds
(R3-m13), the universal reading of "author blind" (R3-m14) and the unnamed model behind Fig. 4c's Wald test
(R3-m15).

## Minor revision checklist

Fig. 5e cited; 14.5 and 17.1 printed with one decimal; the 36 papers reconciled; "unrelated" defined; run-to-run
spread quantified; SM14 cited; exemptions named; abbreviations expanded; "author in isolation" with the
exceptions named; Fig. 4c's Wald test named in Methods; SM9 seeds recorded; SM2 and SM3 deduplicated; SM16
before SM17; cover letter wording aligned; Fig. 1 legend expanded; Fig. 4a per-paper counts pointed to their
table.

## Author items (not for the agent to fill)

Funding and the other declarations (R1-m16, R2-m11, R3-m4; item U1); a human audit of a sample of reference
labels and coverage verdicts (R1-M5, R2-M1; items U5 and U15); the expert audit would also anchor the
coverage denominator; regenerating the paper plans under the shipped model needs paid model calls and is
the authors' decision (R1-M3; item U10).
