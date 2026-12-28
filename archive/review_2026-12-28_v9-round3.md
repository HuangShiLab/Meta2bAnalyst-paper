# Cross-review synthesis, v9 round 3 (2026-12-29)

Three mutually blind reviewer reports (`review_2026-12-28_v9-round3_R1.md`, `_R2.md`, `_R3.md`), each written
from the same packet as rounds 1 and 2 (numbered manuscript, SI, five figures and Supplementary Figs. 3 to 5,
cover letter; the packet was the build at commit 959a092) under the same emphasis briefs as round 2 (R1 the
readership and the reader's path, R2 quantitative claims, R3 reproducibility and clarity), in isolated contexts;
compared only after all three were frozen. Consensus is labelled only where at least two reports raised the
same underlying concern independently. Postures: R1 major revision (two blocking concerns, R1-M1 and R1-M3),
R2 major revision (three blocking concerns, R2-M1 to R2-M3), R3 minor revision (no blocking concern; two majors,
R3-M1 and R3-M2, and twenty minors).

## Consensus strengths

Arithmetic that reconciles across text, figures and tables wherever the packet allows it (all three recomputed
the 720, 161, 490, 455, 93 and 82 totals; R3 and R1 reconstructed the 40, 35, 30 and 21 points of Fig. 5a from
the panel's own counts); the evaluation protocol and its records (hashed versions, pre-registration, blinding
derived by script, the seeded bootstrap, the ledger); claims scoped where they are made; the disclosure of
language-model authorship; the convergence of the review loop (no new measurement was asked for that the record
does not already hold, except where a person or a paid resource is needed).

## Consensus blocking concerns

| Key | Reports | Concern | What this revision does |
|---|---|---|---|
| C1 | R2-M1 (blocking), R3-m15, R3-m16 | Fig. 4a's two bars per paper could not be reconciled with the printed totals: at print resolution the green segments read as about 36 against 14, a fourth class had no legend entry, and the small orange segments of Fig. 4b read as red | Fig. 4a redrawn as one stacked bar per paper in the four classes, segments of four or more labelled inside, the total above each bar, the four counts repeated as the last line of each label in the legend's order, the pooled counts printed once at the top, the legend given a two-line reading rule; all counts come from `coverage_level_classification.json` through the same record the text reads (`paper_numbers.coverage`). Fig. 4e's title now carries the pooled counts (8 right hits, 14 misses of 22) so that five rows cannot be read as six. Verified against Table S35: 2/3/2/12, 2/4/2/41, 0/13/0/27 and 10/5/1/37 sum to 14, 30 and 117. |
| C2 | R2-M2 (blocking), R1-m3 | Fig. 5a printed the count before each revision without its denominator; the third iteration's 7 (of 12, planned exactly) was read as 7 of 23 refusals, a gain of 70 points against the text's 30 | Both counts of Fig. 5a carry their denominators; the plan count sits one label lower than the refusal count so that two counts at nearly the same height never run into one another. The text's 40, 35, 30 and 21 reconstruct from the panel (3/5 to 5/5, 25/46 to 41/46, 16/23 to 23/23, 35/58 to 47/58). |
| C3 | R2-M3 (blocking), R1-M5, R1-M1 | Two justifying measurements were made on superseded configurations: the paper-to-plan plans came from an earlier model under a 66-module registry, and the planner file of the release commit "was not run on any set" | The planner file of the release commit (`planner.py` at 2d91b4e, SHA-256 d63b13a9, identical to a4de855's and 2936e75's) was run once on every set in rule and in production mode, in a container without network or key, after the evaluations: 127 of 171 supported requests planned exactly and 265 of 319 refusals correct, against 127 and 266 for the last revision, differing on one refusal request of set F and on none of the two sets blind to every version; production mode agreed with rule mode on every request (Table S ship; `heldout_ship_run.json` records the run). The paper-to-plan plans were not regenerated (paid model calls; item U13 stands); the interface now states with every paper plan which model read the paper, on which date and over which registry (software commit 2936e75, `built_with`), and the text says what is and is not measured. The simulated production configuration is reported in Results with its size (37 of 381 requests handed to the model; 103 to 107 of 139 exact, 200 to 196 of 242 refusals correct), as R1-M1's resolution test asked. |
| C4 | R1-M3 (blocking), R2-M6 | Two of the four null-simulated modules depart from their nominal error rates; the paper said so only in the Discussion and SM13, and the fourth module's outcome was not stated | Reported in Results with the numbers (differential prevalence 4.9% below 0.05, calibrated at that level, but KS D 0.1036 over 5,996 probabilities; metabolite class enrichment 2.0%, conservative, KS D 0.2765 over 895; envfit uniform, D 0.0483, p 0.1173; causal-effect intervals covering in 95.5% and 95.75% of replicates with a bias of 0.10 on an effect of 1.5) and with the fix: since a4de855 both modules carry a calibration note in their statistics that the analysis page shows, a registry constraint and a method-database caution, pinned by four tests. SM13 states the exclusion rule (a feature absent from every sample has no prevalence to compare; four feature-replicate pairs of 6,000) and the coverage study. |

## Other consensus major concerns

| Key | Reports | Concern | Resolution in this revision |
|---|---|---|---|
| C5 | R1-M4, R2-M5, R3-m5 | "Completed or refused with a reason" is a quality claim; the measurement establishes that an error was caught, and the quality of the text is one session's reading; the Methods gave two rules | Abstract: "completed or refused with its cause recorded … failures are announced, not analyses validated". Methods give one rule (the driver classes a caught error as refused whatever its text; whether the text names a condition is a separate reading by one session), the Results say that no second reader checked that judgement, the matrix table's header and note say the same. |
| C6 | R1-M2, R2-M4 | Every judgement-bearing label was written by model sessions of one family; "no person audited" is stated in Methods but the Results read as if the labels were ground truth | Results and Discussion say the reference answers and the coverage verdicts were written by model sessions and audited by no person; the rule planner is "the component the evidence supports least". Items U4, U5 and U15 stand. |
| C7 | R1-M6, R3-M2 (major) | The reader's path: no roadmap until the Discussion; sentences of forty to sixty words; "agent session" and "supported request" undefined; one word, "session", for two things | A roadmap sentence opens the Results; the fidelity sentence is three sentences; the paper-derived paragraph is three; "agent session" is defined at its first use in Results and "supported" and "refusal request" where the sets are introduced; KO, KEGG, ANI, 2bRAD, CLR and FDR expanded at first use or in the legend, 2bRAD added to the abbreviations table. |
| C8 | R3-M1 (major), R1-m2, R3-m4 | The round trip's scope was stated five ways ("one session, cohort and image"; "one session and on one cohort"); the title says reliability layer and the text executor layer | One scope everywhere: abstract, Table 1, Fig. 3 legend, Discussion and cover letter say "one session, cohort, image and host"; the executor layer is introduced as "the reliability layer of the title". |
| C9 | R2-M7, R3-m17 | The language-model comparison is quoted without its noise; "weakest component" is stronger than the design supports; panel c of Supplementary Fig. 4 uncited | The two-set differences are placed inside the language model's own run-to-run spread (0 to 6 requests of 42 to 91), "no test between versions is reported" is said where the comparison is made, Supplementary Fig. 4a to c cited. |
| C10 | R1-m6, R3-m20 | The cover letter claims two plan sources as new; the Discussion concedes that workflow environments already save, list, share and rerun | The letter claims what the saved object carries and the measurements, not the capability. |

## Items raised by one report

| Key | Report | Concern | Resolution |
|---|---|---|---|
| C11 | R1-m4, R3-m15 | Fig. 4b's tiers are defined by the Methods' correction kinds; the text's "38 values" against the legend's entities; the examples did not map onto tiers | Fig. 4b's legend carries a plain-language title; the legend gives one plain-language outcome per tier; the text says "38 metadata entities" from the record (`entities.three_plans`: 15, 1, 2, 20) and names the tier of each quoted example, which belong to the Huang plan, not the IBD plan (R2-m5). |
| C12 | R2-m4, R3-m11 | S2's independent computation used 800 of 1,638 samples with no stated rule; the corrected run's design was unstated; the same R² with P 0.001 against 0.42 | Methods: a seeded random subset of 800 (seed 20261214, for speed), 999 free permutations, returning the smallest attainable P; the corrected run uses all 1,638 samples with 999 permutations stratified by participant; the two P values answer different questions at the same R². |
| C13 | R2-m8 | "Of their 102 analyses 82 matched" attributes the first audit's count to both audits | Results: "of the 102 analyses the first audit listed for them (the second listed 91)". |
| C14 | R2-m1 | The Results' refusal examples did not match Fig. 2c's groups | Examples are the figure's own groups with their counts: a second omics layer (173 of 260), a metadata column the dataset lacks (44). |
| C15 | R3-m14 | Fig. 2c's note placed a KO reference table and UniFrac's tree in one group while Methods describe two modules | Legend corrected from the record: "not available: reference input not shipped" is the functional-prediction module on seven datasets (hand-written KO reference); "needs a reference server" is the pathway module's single cell; UniFrac's tree is in "needs a table type not uploaded". |
| C16 | R3-m12 | SM12 dated the registry's last change to 5 December against a 4 December baseline | Verified in the software history: module count 66 since 2026-12-04 (73d5fd4); the file's last change 2026-12-05 (33ca322, descriptions); all five version commits of 2026-12-14 carry one registry blob (708ebd13). SM12 says so. |
| C17 | R2-m9 | The baseline is "frozen 04 Dec 10:22" while its hash was "recorded at 09:17 the next day" | The sentence was wrong: the hash was first recorded at 09:17 on 2026-12-14, ten days after the content; content and record are two kinds of evidence and the freeze time is the content's. |
| C18 | R3-m13 | Per-set paper counts for sets G and H missing | SM2: four papers each, from the record. |
| C19 | R3-m6 | A cross-reference to a Methods section that does not exist | Points to Supplementary Methods 6. |
| C20 | R3-m7 | Two definitions of "shipped planner" | One: the planner file of the release commit, stated once in Methods and referenced from SM3 and the pre-registrations' term. |
| C21 | R3-m8 | The gingival cuts, the multi-site dataset and the round-trip cohort had to be inferred | Methods enumerate them. The enumeration exposed an error: the text said "four cuts of a longitudinal gingival study"; the seven demo datasets are three cuts of that study, one saliva-and-urine dataset of a second study of the group, and three public cuts. Corrected in Results, Methods and Data availability. |
| C22 | R3-m9 | The per-cell parameters could not be reproduced from the paper | Methods name the script's per-dataset mappings and the per-cell record; Table S matrix_params lists the dataset-level parameters of every dataset, read from the records. |
| C23 | R3-m10 | No rule says how an identifier column is recognized | Methods state the rule (`ID_LIKE` and the first column). |
| C24 | R3-m18 | "319 of 490" did not match Supplementary Fig. 5a's 317 | The label set is named: 319 under the first labels of the item files, 352 under the agreed second labels (`relabel.v2_refusals`); Supplementary Fig. 5a counts the items both labelling sessions scored. |
| C25 | R1-m8 | Set A's source texts are unavailable, stated only in Methods | Stated in the Results and in the limits. |
| C26 | R1-m9 | "72 of 73 flows passed" reads as a failure | "72 passed, 1 skipped for lack of a language-model key … and none failed"; the count per stack is computed from the logs (the browser suite now has 74 flows, 73 passed). |
| C27 | R1-m7 | Supplementary Figs. 1 and 2 uncited | Cited where the development benchmark is introduced. |
| C28 | R2-m2, R2-m3, R2-m7, R2-m10 | 93 steps run (279 executions); one of 13 harness passes is a clarification; call and test counts without table pointers; Table S23's title repeats itself | All done as asked. |
| C30 | R1-m1, R3-m19 | The funding statement is a placeholder | Author item U1; not fillable by the workflow. |
| C29 | R1-m5 | No panel shows the web interface, the paper's pivotal design claim being that every correction is shown before anything runs | Supplementary Fig. 6 is a capture of the Agent page with a saved paper plan on the bundled cohort, taken after the two interface additions this round made necessary (below). |

## What this round found in the software

Three defects that no reviewer could see, fixed and tested at 2936e75 and 2d91b4e:

- the evidence chain's browser suite waited ten minutes for a response to a click that never sent a request
  (the click landed on a button the page was about to re-render); `runModule` now waits for the request and
  clicks again, and only then waits for the response within the module's budget;
- a paper plan's card showed its date but not the model that read the paper or the registry it was read over;
  `plan-from-paper` returns `built_with` for fresh and saved plans and the card shows it before confirmation (2936e75);
- the manuscript said that every plan is shown with its corrections before anything runs, but the interface showed
  column resolutions for playbooks only: the executor's corrections for natural-language and paper plans were
  written into the event stream (`param_corrections`) and never displayed. Capturing the interface for R1-m5 made
  this visible. `POST /agent/preview` now runs each step through execution's data wiring, parameter normalisation
  and missing-table check and stops before the first module; the card shows what the executor will change and which
  steps it will refuse on the session's data before confirmation, and the corrections and repairs made while running
  above the results (2d91b4e; 5 backend tests, 1 browser test). The manuscript's claims stand as written; the Methods
  describe the preview.

The chain script itself had two faults, found while re-running it: it waited on the previous chain's matrix
containers (so the merged matrix of a4de855 was read before the run had finished; that run is not used) and
mounted the examples where the endpoint check does not look for them. Both fixed in the chain script; the 2936e75 chain was stopped when the preview endpoint superseded that commit,
and the 2d91b4e chain's matrix is the one merged into the record.

One omission in the paper repository itself, found when the package was rebuilt for this record: its builder listed the
vector figures only, so `figures/` carried Supplementary Figs. 1–5 while the package's README promised 1–6 — the new
interface capture was not shipped. The builder now keeps its figure lists as module constants (vector figures; captures
shipped as taken), reads the assembled package back and stops when a figure is missing, and check C4 compares every figure
the built texts embed with those lists (it reads the lists, not the package, because the builder runs the checks before it
assembles). The evidence the manuscript quotes is at 2d91b4e throughout: 1845 backend tests passed and 2 skipped; 73 of 74
browser flows passed (the skip needs a language-model key); 13 of 13 sample-data acceptance checks; the 720-cell matrix
identical cell for cell to the record of 2026-12-28 (status and refusal text; elapsed times and the calibration note differ);
the Workflow Builder round trip identical for all nine playbooks.
