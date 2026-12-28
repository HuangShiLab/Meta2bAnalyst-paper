# Fourth blind review of the v9 manuscript (2026-12-29)

Packet: the numbered manuscript, the Supplementary Information, Figs. 1–5, Supplementary Figs. 3–6 and the cover letter at paper commit `f938532` (evidence at software commit `2d91b4e`). Three reviewers, mutually blind, one immutable packet, fixed emphasis briefs (R1 the readership and the reader's path; R2 quantitative claims and their support; R3 reproducibility and clarity). Reports: `review_2026-12-29_v9-round4_R{1,2,3}.md`. Postures: R1 major revision, R2 minor revision, R3 major revision.

## Consensus strengths

- Claims are scoped where it matters and the negative results are in the abstract (all three).
- The planner-evaluation protocol is auditable: frozen and hashed versions, sets committed before first runs, a blinding timeline derived by script from commit histories, pre-registered decision rules, seeded paper-level bootstraps (all three).
- Numbers reconcile across text, figures and table titles: R2 and R3 each re-derived dozens of counts and found no inconsistency.
- Defects found by the measurements are reported as findings with the fixing tests (all three).
- Supplementary Fig. 6, the interface capture, is "an excellent piece of evidence presentation" (R2) and documents a real state (R1).

## Consensus blocking concerns

| # | Reports | Concern | What this round did |
|---|---|---|---|
| B1 | R2-M5, R3-m6 | "Two modules departed, in opposite directions" is contradicted by the quoted rates (4.9% and 2.0%, both below 0.05). | Confirmed as an error of the text, not of the record. The shape of both null distributions was measured (`scripts/null_calibration_shape.py`, same seeds as the calibration record): differential prevalence is calibrated at every cut (1.2% below 0.01, 4.9% below 0.05, 10.4% below 0.10, 25.4% below 0.25, 51.3% below 0.50) but is a spike train (no null probability between 0.8 and 0.9; 16% between 0.7 and 0.8), which is what D = 0.10 reports; metabolite class enrichment under-calls at every cut (2.0% below 0.05 and below 0.10; 11% below 0.25; 37% below 0.50) because with 60 features in six classes its P takes six values, the smallest 0.0026. Neither module over-calls. Text and Discussion corrected; check C5 forbids the phrase. |
| B2 | R1-M1 | No outcome-level measurement shows the reliability layer changing what happens to an analysis. | Two measurements added from records and runs the paper already distributes. (i) Name-only baseline for the entity-resolution probes: exact-name matching alone gives 16 false hits in 433 probes, 8 right hits and 14 misses in 22; the role-synonym tier adds 20 false hits and recovers no counterpart (36; 8; 14); normalization adds two more (38; 8; 14). (ii) Ablation of the reconciling layer on the frozen paper plans: every analysis step of the five replays executed with its parameters as written, beside the reconciled run; the counts of steps that then fail, and of steps that complete with a result different from the reconciled run, are reported (Results; `scripts/paper_plan_ablation.py`; Table S62). Of 72 analysis steps, 44 carry no record (33 identical either way, 11 refused in both); of the 28 with a record, 13 complete as written with a different result, 8 are refused as written and 7 give the same result. The ablation also showed that 5 of the 46 recorded "corrections" of the replays are records of the data layer a step ran on, which the plan had named; the text now separates them from the 41 parameter changes. The limit "a gain over a menu is not measured" stands. |
| B3 | R1-M2 | The headline ratios rest on ground truths written by model sessions, with enumeration variance the paper itself shows. | A person audit is an author item (U5, U15) and cannot be done here. What the text can do it now does: the abstract and Table 1 say the analyses were enumerated by a model session; the Results give the ratio as a range under the observed enumeration variance (14 of 151 to 161); the second-label numbers are quoted beside the first in the Results and Table 1; the full transition counts are stated. |

## Other consensus major concerns

| # | Reports | Concern | Resolution |
|---|---|---|---|
| C1 | R1-M2, R2-M1, R2-M3, R2-M4, R3-M1 | Model-written labels and verdicts quoted as exact counts in the abstract and Table 1. | "14 of 161 analyses enumerated from four Methods sections by a model session" in the abstract; Table 1 says "model-audited"; both label sets in Table 1 and the Results; the range in the Results. |
| C2 | R2-M2, R3-M2 | The builder's identity property phrased as a general guarantee (heading "a saved plan is the plan"; Discussion "the result is the plan's") while it was measured for playbook plans on the API path in one setting. | Heading and every property sentence carry the measured scope; canvas and sharing flows are said to rest on completion tests. |
| C3 | R3-M3 (R2-M4) | "Within the language model's own run-to-run spread" and "comparably" asserted without a test. | Replaced by the paired paper-level bootstrap already on record (last revision against the language-model planner on the two blind sets: exact planning +15.6 points, −5.0 to +36.6; refusals +9.1, +1.6 to +14.8) and by the per-set counts side by side (Supplementary Fig. 4 legend and SM9). SM9's "no test between versions is reported" corrected. |
| C4 | R1-M4, R1-m11, R2-m10, R3-M4 | Terms with split referents (shipped planner; repair; revision versus iteration in figures) and the planner vocabulary defined where needed rather than in one place. | One name per concept across main text, Supplementary Methods, figures and Table 1: release planner (the file of the release commit), last iteration (the pre-registrations' "shipped planner", bridged by a note in SM3), revision (planner; the figures no longer say iteration), retry (the executor's single parameter retry). A vocabulary paragraph at the start of the planner Results; a design table (Table S60). |
| C5 | R1-m6, R1-m7, R2-m1, R3-M5, R3-m19 | Abstract at the 150-word ceiling; main text at 4,480 words; sentences carrying several numeric bases. | Abstract reworded and trimmed to leave margin; an editing pass over the Results splits the densest sentences and moves enumerations to tables; the planner section loses words to the vocabulary paragraph. |
| C6 | R1-m2, R2-M1, R3-m1 | The abstract's "its cause recorded" promises more than a recorded error text read once by a model. | Abstract: "an error text recorded". Results and Fig. 2 legend: the text is the module's own statement; its grouping into reasons is one session's reading; the eight refusals that are properties of the shipped reference input or of the offline containers are named. |
| C7 | R1-m5, R3-m7 | The Results sentence says the MCP tool "records the corrections"; the Methods say it bypasses the executor. | Verified in the code: `run_analysis` calls the single-analysis endpoint outside the executor, which neither resolves by role nor records corrections. Results corrected; the Discussion limits name the MCP path as outside the layer. |
| C8 | R1-m1, R3-m3 | "(Supplementary Figs. 1 and 2)" cited for the development benchmark; Supplementary Fig. 1 is the mediation figure. | Supplementary Fig. 2 alone for the benchmark; Supplementary Fig. 1 cited at its subject. |
| C9 | R1-m8, R2-m11, R3-m20 | Funding statement is a placeholder. | Author item U1; not fillable by the workflow. |

## Items raised by one report

| # | Report | Item | Resolution |
|---|---|---|---|
| C10 | R1-M3 | Three measured configurations differ from what ships (plans from a retired model over 66 modules; production mode simulated; release planner run after the evaluations). | Regenerating the plans and running the fallback prompt need the paid model (author item U13) and are not done. The three gaps are now in one place, a Supplementary table of measured against shipped configurations (Table S61), and the Discussion points to it. |
| C11 | R1-m3 | Fig. 4d, e legend never defines counterpart, false hit and miss. | Definitions added to the legend. |
| C12 | R1-m4 | Fig. 5e legend lacks the label set, denominators and percentage convention. | Added. |
| C13 | R1-m9 | Suggested reviewers' attributions not verifiable from the packet; the cover letter describes the allow-list check in more detail than SM16. | Attributions checked against Crossref records; the allow-list check documented in SM16. |
| C14 | R1-m10 | Fig. 3b's content discussed without a panel letter. | (Fig. 3b) cited at its sentence. |
| C15 | R1-m12 | The Results open with a signpost about the text's own ordering. | Replaced by a substantive orientation. |
| C16 | R1-m13 | Title suggestion. | Kept: the title names the four plan sources the paper is about, as the authors asked. |
| C17 | R2-M6 | No name-only baseline for the entity probes; misses not decomposed; no per-class rates; practical consequences of the 38 false hits unverified. | Baseline added (B2); misses all return nothing (no wrong column); per-class rates stated; Table S63 lists every false hit with the column returned and the method. |
| C18 | R2-m2 | Replay numbers cite no table. | Tables S34, S35 cited. |
| C19 | R2-m3 | "55 of 490 labels changed" without the transitions. | 42 plan to refusal, 5 refusal to plan, 8 a plan with a different module set; 19 left unresolved (15 first labelled a plan, 4 a refusal). |
| C20 | R2-m4 | The 11 metered plan-from-paper calls unexplained relative to the audited plans. | Stated: every audited plan was frozen before metering began. |
| C21 | R2-m9 | The saved Shibl plan's date (2026-11-12) against "generated on 2026-11-06". | A factual error found: the Shibl plan was frozen on 2026-11-12 and its generating model was not recorded; the text said all four plans came from moonshot-v1-8k on 2026-11-06. Corrected in Results, Methods and the Supplementary Fig. 6 legend (the saved plan is the audited fixture: same 17 steps, same parameters). |
| C22 | R2-m6, R2-m8 | Eight protocol steps against 44 module steps unexplained; Fig. 5c "up/down" units unstated. | One sentence in the Fig. 3 legend; "papers" in the annotation. |
| C23 | R2-m7, R3-m17 | Table 1 planner row lacks the second labels and the simulation caveat. | Both added. |
| C24 | R2-m5 | Fig. 4b row reads "18 entities" against segments summing to 16. | Checked: the figure reads 16; the row label and the end label agree. A misreading at the packet's resolution; no change. |
| C25 | R3-m2 | Abstract joins execution and coverage. | Separated. |
| C26 | R3-m4, R3-m15 | Second-audit match rule and the matrix parameterizations not stated. | Stated with pointers to the scripts. |
| C27 | R3-m5 | "13 sample-data sets" arithmetic. | Stated. |
| C28 | R3-m8 | Cover letter's repair sentence lacks the scope. | Added. |
| C29 | R3-m9 | Datasets travel under several names. | One prose name per dataset. |
| C30 | R3-m10, R3-m13, R3-m14, R3-m16, R3-m18 | "Engine" with two meanings; "contract"; "plain clarification" undefined at first use; "colour variable" absent from the tier list; "3 of 3 cases" reads as a pass rate. | Executor for the platform-level sense; contract reworded; plain clarification defined at first use; the tier list aligned; "all three negative tests were refused". |
| C31 | R3-m12 | Local browser suite (74) and hosted run (60) differ in size. | One clause. |
| C32 | R3-m11 | "Groups samples between subjects"; "declined". | Reworded. |

## What this round found in the record

- The text, not the software, carried the two errors: the software's calibration notes already state the right directions (conservative), and the Methods already described the MCP path correctly.
- The Shibl plan's provenance: the saved-plan record says "frozen on 2026-11-12 with the fourth paper2agent regression (the generating model was not recorded)"; the manuscript had generalised the other three plans' provenance to all four.
