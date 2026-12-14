# Mock peer review, round 4 — synthesis

Target: Nature Methods (Article). Manuscript v4 (paper-repo commit 563ab5a), packet `/tmp/review_packet_v4`.

## 1. Procedure and freeze record

| Reviewer | Emphasis brief | Report | Frozen (sha256 prefix) |
|---|---|---|---|
| R1 | originality and claim calibration | `review_2026-12-14_nature-reviewer-round4_R1.md` | 13:11 HKT, `bdd9472d` |
| R2 | technical soundness of the software and of its validation | `review_2026-12-14_nature-reviewer-round4_R2.md` | 13:43 HKT, `0cbf7450` |
| R3 | significance, novelty and readership | `review_2026-12-14_nature-reviewer-round4_R3.md` | 13:08 HKT, `09fb117e` |

The three reports were written in isolated contexts, none saw another, and none
was edited after it was saved. R2's first session stopped before writing; it
was relaunched with the same brief, and only the relaunched report exists.
This synthesis was written after the three files were frozen (hashes recorded at
13:44 HKT; R2 re-checked unchanged at 13:52). Consensus is stated only where at
least two reviewers raise a concern independently. Every factual claim a
reviewer made about the data was checked against the files before it was
accepted (section 4).

**Totals.** 23 Major concerns (5 marked blocking: R1-M1; R2-M1; R2-M2; R3-M1;
R3-M2) and 38 Minor comments. Round 3 ended with Major 3 / Minor 6; the count
rose because the blind test was moved into the main text and because the
reviewers were given the per-item tables, which let them recompute every cell.

## 2. Where the three reviewers agree (consensus)

**K1. The manuscript is two papers, and the weaker one carries the title.**
R1 (overall; M8), R2 (overall; M1; M2), R3 (M1; M2). The platform's headline
claims (published Methods become executable workflows; one reliability layer
holds the parts together) are not established at the level a methods paper
needs, while the blind evaluation is called "a model of how a rule-based
planner should be judged" (R2) and "worth publishing" (R1). All three say the
evaluation protocol and its result, not the platform, should be stated as the
advance. → **Framing is changed** (section 5, action 1).

**K2. The reference answers are the measuring instrument and they are not
validated.** R1-M1 (blocking), R2-M4, R3-M5. Written rules existed only before
set D; the same named method is a plan item in one set and a refusal item in
another; labels were written by model sessions of the same class as the
planner; no agreement statistic. → Re-labelling of all 290 items under one
written rule by sessions blind to the first label; agreement; re-scoring under
both label sets and with disputed items removed (action 2).

**K3. The transfer claim is not stated as the tables read.** R1-M2, R2-M3,
R3-M5. R1 and R2 show that iterations 1 and 2 did carry to blind sets (about a
quarter to two thirds of their in-distribution refusal gain; 6 refusal items
each on set E) while R3 stresses that the lesson is drawn from one planner and
single-set draws; all three reject "did not transfer, four times running", the
pooled rows that compare different collections of papers, and points on
denominators of 5 to 58. → Full transfer matrix in items, like-for-like pools,
one definition of transfer, the pre-registered rule quoted verbatim, and a
further blind set (actions 3, 4).

**K4. The configuration measured is not the configuration shipped.** R1-M5,
R2-M5, R3-M3. Every blind number is for the rule planner with the language-model
fallback disabled; the abstract calls it "the shipped planner"; the rule/production
agreement follows by construction. → Renamed everywhere; production-like
configuration simulated and labelled as a simulation; real run user-gated
(action 5).

**K5. No language-model comparator reached the blind sets, and the development
comparison is confounded.** R1-M6, R2-M5, R3-M3. The only comparator was
context-blind, run once, on items the rules were repaired on. → Language-model
planner with the same catalogue and session context, run once on every set and
on the development set; lesson restricted to what was measured (action 5).

**K6. Executed is not reconstructed.** R1-M8, R2-M1 (blocking), R3-M2. The
49 of 60 counts completed steps of a generated plan, with no parameter
provenance, no plan coverage against the paper's Methods, three of four plans on
unrelated data, and no run of a plan on its paper's own data although the
platform holds HMP2/IBDMDB. → Per-step table, plan-coverage audit, execution of
one plan on its own data with pre-specified published statistics, abstract
narrowed (action 6).

**K7. The reliability layer is thin and drawn inconsistently.** R1-M9, R2-M2
(blocking), R3-M8. 32 spelling probes and no negative probe; repair and refusal
finality unmeasured; playbook roles filled by surrogate columns; Fig. 1c routes
playbooks around the layer. → Cross-study probes with negative controls,
repair and finality counts, guard-by-source table, figure corrected (action 7).

**K8. The blinding record is not what the cover letter says.** R1-M4, R2-m10,
R3-M5, R2-M4(7). Set A was authored in the working session and overlaps the
platform's curated collections; set B has no pre-registration; set C was partly
exposed during iteration 2; the cover letter says four pre-registered sets.
→ Dated timeline, per-cell blinding marks, cover letter corrected (action 8).

**K9. Novelty against existing work is asserted.** R3-M4, R1 (originality),
R2-m15. Paper2Agent (arXiv 2509.06917) shares a name with the platform's
feature; MicrobiomeAnalyst 2.0 and current QIIME 2 are uncited; Table S18 is a
self-authored matrix. → Cited and distinguished; feature called paper-to-plan in
the text; Table S18 restricted to architectural properties with a source per
cell (action 9).

**K10. Named-method modules are not validated against reference software.**
R2-M6, R3-M2, R1-M8. 45 of 66 modules are Python implementations of named
methods; UniFrac runs on a simulated dendrogram yet is scored as a correct
reference; "validated parts" is unsupported. → Wording replaced, validation
status table for all 66 modules, items referencing approximation-class modules
counted and shown separately (action 10).

**K11. Uncertainty is reported at the wrong level and incompletely.** R1-M3,
R2-m3, R2-m4, R3 (Fig. 2). Items are clustered in papers; no intervals for
refusal cells or for differences; no per-paper view; macro precision and recall
missing for the blind cells. → Per-paper table, cluster bootstrap, Wilson
intervals for every cell and difference (action 3).

**K12. The test requests are not user requests and the exact count hides
over-planning.** R1-M7, R2-m3, R3-M6, R3-m5. Methods paraphrases, 187 of 290 to
be refused, 32 of 66 modules ever referenced; on set E the reference module was
planned in 10 of 15 supported requests while 5 were exact. → Decomposition
(exact / reference planned with extra modules / part of the reference / refused
/ planned without the reference), analysis-level against upstream requests,
narrowed wording (action 3).

**K13. One failure taxonomy.** R1-m1, R2-m2, R3-m1. Five kinds in the text and
Table S6, six in Fig. 2e, with items that fit neither. → One rule-based
classification in figure, table and text (action 11).

**K14. Figure faults.** R1-m2, R1-m4, R2-m1, R3-m4, R3-m8: Fig. 2d axis from
40; Fig. 2a,b omit set A without saying so; shade-only encoding; Fig. 2d/2f
are development results under a blind title; Fig. 3 shows counts only, clipped
axis label, overlapping rows. → Redrawn (action 11).

**K15. Small inconsistencies** (R1-m3, R1-m4, R1-m6, R1-m10, R1-m11; R2-m5,
R2-m6, R2-m8, R2-m9, R2-m11; R3-m7, R3-m9, R3-m10): sessions sum to 285 of
290; parity probes cover 65 of 66 modules; rows "planned" with no modules;
Supplementary Fig. 2 tier names; funding placeholder; "language alternates" is
false for set A; data-availability pointers; a preprint cited as a published
study; token figures; perturbation counts.

## 3. Concerns raised by one reviewer and accepted

- R1-M4(c)(d), R2-M4(8): exposure of set C during iteration 2 and the time
  spent per iteration — answered by the timeline (action 8).
- R1-M9 / R2-M2(d): the acceptance harness counts any clarification as a pass.
  Checked: the rule is scripted (`scripts/sample_data_acceptance.py`: a plan
  with `clarification_needed` passes); 9 of the 10 passes were executed plans
  and 1 was a clarification. To be stated (action 7).
- R2-M5(5): 57 fallback calls in Table S15 against "no call". Checked: all 57
  were made on 2026-12-03 by development runs of the production mode; the final
  production run (2026-12-05) made no call (every item under 0.01 s). To be
  described (action 5).
- R2-m12: platform commit for every execution result, six latent defects, lock
  file. Partly possible without the user (commit table, defect table); the
  image archive stays user-gated (Zenodo).
- R2-m13: the interpretation engine is mentioned once and never evaluated; the
  planner is called deterministic, which holds for rule mode only.
- R3-M7: the new-modules section reports less than its tables hold (KS
  uniformity, one dataset for mediation). Moved to the Supplementary Information
  with the missing numbers.
- R3-m12: MetaboT is described as an evaluation; it is a capability report.

## 4. Factual claims checked against the files

| Claim | Result |
|---|---|
| Sessions 168 + 98 + 19 = 285, five requests without data (HB14, HB38, HB50, HB51, HC25) | Confirmed |
| Set A has 16 English and 7 Chinese requests | Confirmed |
| LEfSe: refusal in development (M04), HB16, HC14, HD35; plan item (aldex2) in HC11 | Confirmed |
| StrainPhlAn: strain_analyzer in HB20; refusal in HD42. Venn: upset in HB81; refusal in HD29 | Confirmed |
| Rarefying: rarefaction in HO-M2 and HD12; normalization in HB73, HD26, HE06 | Confirmed |
| HC20 references mantel_test, which requires two layers, in a one-layer session | Confirmed (registry: microbiome and metabolome required); disclosed in the set-E pre-registration |
| HB20 references strain_analyzer in a session without a Strain2bScan table | Partly: the registry requires "microbiome" only; the description says "from Strain2bScan output" |
| HE08 contradicts the set-E rule | Not established: the aldex2 entry names Welch's t-test as an option, which is the exception in rule (a). HE43 (Bonferroni) is debatable |
| Table S7 marks 10 of 18 exact for the baseline on set A | Not confirmed: the table marks HO-L2 exact, as the per-request file does (11 of 18) |
| Table S18: 8,575 tokens per paper-to-plan | One plan generation used 8,575 tokens; the mean of 11 calls is 8,168. Wording to be corrected |
| The bundled cohort is from a paper of one of the authors | Confirmed: mBio 2021, PMC8092283, first author Huang S. To be disclosed |
| The set-E summary reached the author before iteration 4 | The four search topics were chosen before iteration 4; the set was authored after iteration 4 was frozen (11:39 against 11:52 HKT) |
| Rule and production rows agree by construction | Confirmed: with the endpoint disabled the production wrapper returns the rule output |

**Found by the authors during this round, not by the reviewers.** Six held-out
cells had been run against a module registry older than the frozen commits
(56 against 66 modules). Corrected under a rule fixed before the re-run
(`results/planner_benchmark/MEASUREMENT_ENVIRONMENT_CORRECTION.md`): 19 cells
reproduce item for item; E _ iteration 2 and E _ iteration 3 change on one item
(exact 6 → 5 of 15). The language-model arm (prompt v0, one run per set, no
repair) scored exact 77 of 103 and refusals 178 of 187 on the five sets, against
45.6% and 56.7% for the baseline rule planner and, on the only set blind to
every version, 14 of 15 and 52 of 55 against 5 of 15 and 46 of 55.

## 5. Actions for optimization round 4

Autonomous (done or in progress in this round):

1. Reframe: the advance is the blind, run-once protocol and what it showed;
   the platform is the instrument and a resource. New title, abstract and
   Introduction; Results reordered; Discussion rewritten from the tables.
2. Reference answers re-labelled under one written rule (committed before
   labelling) by two independent sessions per set; agreement with the first
   labels and between sessions; every cell re-scored under both label sets and
   with disputed items removed.
3. Transfer matrix (each iteration on every set blind to both versions, in
   items and points, gained and lost items listed); like-for-like pools;
   per-paper table; cluster bootstrap over papers; Wilson intervals for all
   cells and differences; pre-registered rules quoted and each outcome
   classified under them; decomposition of non-exact plans; analysis-level
   against upstream requests.
4. A further blind set (F), authored after iteration 4 with no repair in
   between, from four searches fixed in advance and ordered by date; all five
   frozen versions and the language-model planner run once.
5. Language-model planner on every set and on the development set;
   production-like configuration simulated and labelled as a simulation;
   "rule planner, fallback disabled" used consistently; 57 calls described.
6. paper2agent: per-step table with parameter provenance and repair events;
   plan coverage against each paper's Methods; one plan executed on its own
   data with pre-specified published statistics; cohort provenance disclosed;
   abstract narrowed to what was measured.
7. Reliability layer: cross-study entity-resolution probes with negative
   controls (probe list fixed before the run); repair and refusal-finality
   counts in the 60 steps and the playbook runs; guard-by-source table;
   acceptance pass rule stated; Fig. 1c corrected.
8. Dated timeline of authoring, delivery, freeze and first run; per-cell
   blinding marks in Table 1; cover letter corrected to three pre-registered
   sets.
9. Paper2Agent (arXiv 2509.06917), MicrobiomeAnalyst 2.0, QIIME 2, 2bRAD,
   Tag2bMap, Strain2bScan, Kapoor et al. and Zhu et al. cited; feature called
   paper-to-plan; Table S18 architectural only.
10. Validation-status table for 66 modules; "validated parts" removed; items
    whose reference is an approximation-class module counted separately.
11. Figures redrawn (2a–f, 3, 1c, Supplementary Fig. 2); one failure taxonomy.
12. All Minor items of K15 and the accepted single-reviewer items.

User-gated (reported once, in the round report): production planner with the
fallback enabled on the blind sets (provider balance); second-model
replication of the language-model arm and of the labelling (model key);
independent domain-expert relabelling; human baseline for paper2agent; Zenodo
archive; funding statement; author review.

## 6. Outcome of the round

Major 23 (5 blocking), Minor 38. Not converged. Optimization round 4 starts
from this synthesis; review round 5 follows on the rebuilt packet.
