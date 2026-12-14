Reviewer 2

- **Overall assessment**

  The manuscript reports two things at once. First, an evaluation protocol for an analysis planner (freeze and hash the version, author the next request set in isolation, commit it before the first run, state the decision rule, run once) and what it showed for the rule-based planner of Meta2bAnalyst. Four repairs raised refusal accuracy by 21 to 40 points on the sets that inspired them. On the two sets blind to every version the four together moved the planner from 20 to 28 of 51 supported requests planned exactly and from 64 to 83 of 110 refused, and gained one supported request on one of the two sets. Second, an audit of the platform's other components, which reports that the paper-to-plan route plans 14 of 161 analyses with the paper's parameters and that the entity resolver attached a grouping variable to an unrelated column in 38 of 433 cross-study probes. The reporting is unusually open and the frozen evidence is unusually complete.

  My main reservations concern what the evidence can carry. The instrument that defines a correct plan was written by model sessions of the same family as the language-model planner, and it equates a catalogue module with the published method. The freezes that make the pre-registered sets blind rest for three of four repairs on hashes written by the planner's author. The configuration that users actually run was never measured. The paper-to-plan evidence comes from plans made by a model the platform no longer uses, and its coverage denominator counts work the platform cannot plan by design. None of this removes the descriptive result; each point narrows it.

  Consistency audit. I recomputed every number in the abstract, Introduction, Results, Discussion, Table 1, Table 2 and the four figure legends that has a source in the frozen files (`results/paper_numbers.json`, `transfer_analysis.json`, `blinding_timeline.json`, the six request sets, `results/paper_plan_provenance/`, `results/entity_cross_study_probes.json` and the Supplementary Tables), and I opened each figure. All 36 cells of Table 1 agree with `paper_numbers.json` and with Fig. 1b. The transfer counts and fractions, the pooled gains and bootstrap intervals, the re-labelling counts (366, 363, 333, 336, 45, 18, 63), the second-label cells in Fig. 3b and Table S7, the production simulation, the failure classes, the upstream strata, the module classes (8, 45, 11, 2), the eleven UniFrac items, the label conflicts quoted for LEfSe, StrainPhlAn, Venn and rarefying, the probe counts (455, 433, 38, 20, 16, 2, 22, 14, 8), the replay counts (50 of 60 steps, 79 replayed steps, 0 repairs, 38 values) and the coverage totals (161, 14, 30, 117) all agree with the frozen files. The disagreements I found are listed in the Minor Comments; twelve of them (R2-m1, R2-m2, R2-m6 to R2-m11, R2-m13, R2-m16, R2-m17, R2-m21) are places where the text, a table, a figure or a frozen file disagree. Each is localized, but together they mean the Supplementary Information and the Methods need one reconciling pass.

  Formal limits are met. The abstract has 150 words by whitespace count (152 if hyphenated compounds are split). The main text from Introduction to Discussion has 4,598 words. There are 6 display items (4 figures and 2 tables) and 30 references. Methods follow the Discussion. A statement of language-model use is present in the Methods.

  Supported by the material. The in-distribution gains; the pooled gain on sets E and F; the survival of the ordering under the second labels; the variable substitution on a foreign cohort; the 20 role-synonym false hits; the 0 of 79 repair record.

  Weak. The status of the per-repair sequence 28, 21, 4, 0 (R2-M4); the evidence that sets D and E were blind to the repairs pre-registered on them (R2-M3); the meaning of "exact" (R2-M5); the applicability of the paper-to-plan results to the shipped route (R2-M1); the claim of one mechanism behind two different failures (R2-M2); every number labelled "shipped" (R2-M6).

  Not assessable from the packet. Whether the two repositories and the Docker image are public (`results/items_for_authors.json`, U7, records the upload as not yet performed); what the human authors verified (U2 records author approval of the text as outstanding); the token counts of the language-model sessions (103,000 to 360,000); the content of the shipped fallback prompt; the meaning of the column `Group` in the saliva and urine schemas; the 23 and 16 fixture tests.

- **Who would be interested in the results, and why**

  Three groups. People who build or evaluate agents that plan data analyses, because the paper shows concretely how a score on a repair set overstates performance on the next papers, and gives a procedure for measuring the gap that costs little. Authors of benchmarks for scientific agents, because the reference-answer problem (45 of 381 labels changed under one written rule, with κ near 0.4 between the second labels and the first for sets A and B) is a caution for any benchmark written without a fixed rule. Microbiome and metabolomics researchers who want to reuse published workflows, because the paper-to-plan and entity-resolution results show what happens when a plan written in a paper's vocabulary meets another study's metadata, and the open platform (66 modules, test suite, fixtures, acceptance harness) is a reusable starting point. The interest of the third group depends on the resource being usable as described, which is why the module validation status (R2-M5) and the unmeasured shipped configuration (R2-M6) matter to them directly.

- **Major strengths**

  - The evidence chain is script-generated and complete. Every planner number I traced resolved to a frozen file, and the per-item tables (S15 to S20) let any reader recompute every cell.
  - Qualifications are reported rather than smoothed over. Two cells are marked qualified and left out of the primary reading, the registry mismatch was corrected under a rule written before the re-run with the first files kept, and the Limits paragraph is specific.
  - Four sets had decision rules fixed before their first run, and set F removed the planner author's choice of topics.
  - The reference re-labelling was done under one written rule by two sessions blind to the first labels and to all planner output, and every reading was repeated without the 63 disputed requests.
  - The authors report results against their own earlier claims (coverage, entity resolution, the motivation for the rule-first design). This is rare and is the most useful part of the paper for other groups.
  - Set F is well evidenced as blind. All five planner contents were in the software repository (the last at 12:13:42) before the authoring brief was committed (13:51:37).

- **Major Concerns**

  - **R2-M1 [data-resource-quality]**
    - **Severity** Major
    - **Blocking** No
    - **Claim pointer** The paper-to-plan route is presented as a measured capability of the platform (Results, "Executed is not reconstructed"; Table 2, row "Paper-to-plan", "published analyses become executable workflows"; Table S34, "Published paper as input"), and the coverage audit ("14 of 161 analyses ... were planned with the paper's parameters") is its quantitative summary.
    - **Evidence pointer** Results, "Executed is not reconstructed", paragraphs 1 to 3; Methods, "Paper-derived plans"; Methods, "Use of large language models and cost metering"; `results/paper_plan_provenance/` (the five replay files, `COVERAGE_TABLE.md`, `COVERAGE_AUDIT_RULE.md`); `results/supplementary_tables.md` Tables S23, S29 and S32; `results/planner_benchmark/reference_adjudication/RULE.md`, rule (c).
    - **Concern** Three things make the evidence narrower than the framing. First, the four plans were captured on one day (2026-11-06) from a hosted model the platform no longer calls. The current model has made 11 plan-from-paper calls since 2026-12-01 (Table S29) and none of those plans was audited. The fixture notes record that the parameters "intentionally use the paper's vocabulary ... to exercise the executor normalization layer", so the replay tests the executor on deliberately foreign vocabulary rather than the output a user of the route would receive. The only end-to-end browser test of the route fails (Table S32, HTTP 429). Second, the denominator of 161 counts read processing, assembly, annotation, proteomics, genomics and viromics; the first 23 of the 49 analyses of the IBD paper are of this kind (Table S23). A platform that takes feature tables cannot plan them, and the authors' own rule (c) makes them refusals in the benchmark. Ten of the 14 "planned, same" verdicts come from one paper (Shibl 2025), whose plan is also the one without a record of its generating model. "14 of 161" is therefore not a recall for the route in any stated scope. Third, Methods and Results disagree on whether the generating model is recorded for every plan (R2-m13).
    - **Why it matters** The route is the platform's distinctive feature and a headline negative result. As presented, a reader cannot tell whether the current route behaves like the audited plans, nor what fraction of analyses within the platform's scope it covers.
    - **Resolution test** Generate plans for the same four papers with the model and prompt the platform uses now and audit them beside the frozen ones. Report coverage over analyses downstream of a feature table and within microbiome and metabolome data, separately from the 161. State in the Methods how the four fixtures' parameters were produced and that they were kept in the paper's vocabulary on purpose. Re-run the end-to-end test.

  - **R2-M2 [mechanism-evidence]**
    - **Severity** Major
    - **Blocking** No
    - **Claim pointer** Discussion, paragraph 4 ("The entity resolver's role-synonym tier is the mechanism behind both; it attaches any grouping role to any grouping column"), and the summary "attached a grouping variable to an unrelated column in 38 and missed a true counterpart under another name in 14 of 22".
    - **Evidence pointer** `results/entity_cross_study_probes.json` and `paper_numbers.json` (`other.probes`); `results/paper_plan_provenance/entities_table.json`; Table S24 and `own_data_comparison.json`; Fig. 4d and its printed caption; Table S25.
    - **Concern** The single-mechanism claim is not supported for the own-data comparison. On the paper's own cohort the IBD plan resolved 12 of 16 entities exactly, the other four were two unresolved `subject` values and two defaulted reference levels, and none was attached by role synonym. The two disagreements with the paper arise from the statistical model of one module (no random effect) and the construct of another (Shannon entropy of intensities), which the resolver does not touch. Nor does the resolver explain the coverage shortfall, which is a property of plan generation. The probe numbers also depend on design choices the text does not surface. 168 of the 455 probes are the 24 technical columns of `emp_release1` against seven targets, and all 168 return nothing, so the false-hit rate is 8.8% over all probes and 14.3% over the 265 probes from the other seven schemas. Sixteen of the 38 false hits are identical-name matches (`race` to `race`, `Position` to `Position`, `Group` between schemas) that count as false only because equivalence was fixed in advance to three classes, and all 8 right hits are identical-name matches between schemas that share a spelling. The 14 misses come from two naming pairs (`Gender` against `sex`, 12 probes; `diagnosis` against `ibd`, 2 probes). What the probes establish cleanly is that the role-synonym tier attached a time, visit or group variable to the diagnosis or group column of another study 20 times, and that the resolver bridges no naming convention other than identical spelling.
    - **Why it matters** The Discussion turns this mechanism into a design recommendation. The recommendation is sound for the role-synonym tier; attributing the own-data disagreement and the coverage result to the same cause is not, and the pooled 8.8% will be quoted without its denominator.
    - **Resolution test** Restate the mechanism claim for the cross-study substitution only. Report the false-hit rate with and without the `emp_release1` columns. Separate identical-name from role-synonym hits in the text, as Fig. 4d already does. Say how many probes with a counterpart come from each naming pair.

  - **R2-M3 [reproducibility]**
    - **Severity** Major
    - **Blocking** No
    - **Claim pointer** Abstract ("request sets ... committed before the first run"); Results ("A set is blind for a version when the version's source is evidenced, by commit, no later than the set's commitment"); Results, "The record has limits" (two cells qualified, "the readings below use strictly blind cells").
    - **Evidence pointer** `results/planner_benchmark/blinding_timeline.json` and `BLINDING_TIMELINE.md` (version table); `heldout_c_preregistration.md`, `heldout_d_preregistration.md`, `heldout_e_preregistration.md` (which commit holds which hash); `heldout_a_items.json` (`_meta`).
    - **Concern** For iterations 2, 3 and 4 the freeze time is a hash that the planner's author wrote into the paper repository, and the first software-repository commit of the same content is later than the first run of the set on which that repair was pre-registered. Iteration 2's content entered the software repository at 10:56:16, after the first run on set C (10:54:51); its hash is recorded at 10:46:36 in commit 20771a9, the commit that also holds set C's items and pre-registration. Iteration 3's content entered at 11:18:54, two seconds before the run commit on set D (11:18:56); its hash is in ff15395, the commit holding set D's items. Iteration 4's content entered at 12:13:42, nine minutes after the first run on set E (12:04:10). Commit times are set by the committer, and nothing in the packet timestamps either repository from outside. The manuscript prints the times but does not say that the software commits follow the runs, and it qualifies only iteration 1 on set B and iteration 2 on set C. Set F is not affected. Separately, the header of the set-A file calls it "round 15" of a benchmark, whereas the manuscript describes one 50-request development benchmark before set A.
    - **Why it matters** The blind status of the set each repair was pre-registered on is what separates this study from an ordinary report on a repair set. If a reader has to take the author's own hash on trust for three of the four repairs, "blind, run-once" in the title claims more than the record shows.
    - **Resolution test** Add the software-repository commit time of each version to Table S8 beside its freeze time and say which repository evidences each freeze. Make both histories publicly reachable, or provide another independent timestamp, so that the commit order can be checked. Explain "round 15" and whether earlier rounds involved held-out sets that shaped the baseline.

  - **R2-M4 [statistical-rigor]**
    - **Severity** Major
    - **Blocking** No
    - **Claim pointer** Abstract ("On sets blind to both versions the four repairs fixed 28%, 21%, 4% and 0% of the refusal failures that were open"); Results ("the same iterations did far less, and less with each repair"); Results ("The decision rules fixed before each set's first run give the same reading").
    - **Evidence pointer** `results/paper_numbers.json` (`transfer_first`, pools `strict_blind_pool` and `source`; `cumulative`, "pooled E+F"); the four pre-registrations under `results/planner_benchmark/`; Tables S9a and S9c.
    - **Concern** The sequence that carries the abstract has four properties the text does not state. It was not pre-specified; the registered endpoints were whether refusals correct rose and whether at most one routed request was lost. It counts refusals gained and not refusals lost; net, the repairs fixed 13 of 82 (16%), 9 of 61 (15%), 2 of 52 (4%) and 0 of 27. It is computed on a different pool for each repair (sets C to F, then D to F, D to F, then E and F), so later repairs are scored on fewer papers and on the failures earlier repairs had left. And it is normalized by the failures open in the blind pool rather than by what the repair removed; the first, item-level repair fixed 2 refusal failures in-distribution and 23 on blind sets. On the only sets common to all versions the cumulative record is 20, 19, 25, 28, 28 supported requests planned exactly and 64, 75, 82, 83, 83 refused (Table S9c), so the first repair lowered exact planning there and the fourth changed nothing. Under the rules fixed in advance, two of the three repairs tested individually "transferred without loss" and one failed, each pass resting on a gain of one refusal, and one of the two passes was earned on the cell the authors mark as partly exposed. "The same reading" overstates the agreement.
    - **Why it matters** The sequence 28, 21, 4, 0 is the finding as most readers will quote it. On common sets the picture is that most of the refusal gain came from the first two repairs and all of the exact-planning gain from the second and third, which is a different and more useful statement.
    - **Resolution test** Lead with the pooled result on sets E and F. Give net and gross counts per repair on those sets. Place the pre-registered verdicts beside the fractions and label the fractions as post hoc. Moderate "less with each repair" or support it on common sets.

  - **R2-M5 [experimental-design]**
    - **Severity** Major
    - **Blocking** No
    - **Claim pointer** "Exact planning" as the secondary endpoint; Results, "Modules and their validation status" ("Eleven plan items in sets A, B, D and F take the UniFrac module as reference"; "None of the 45 Python implementations has been compared with its reference software"); Abstract ("A language model with the same catalogue, untuned and run once, planned 48 of 51").
    - **Evidence pointer** Table S1; `heldout_{a,b,d,f}_items.json` (11 items whose `ref` includes `unifrac`); Table S15 (HO-H3); `reference_adjudication/RULE.md`, rule (a); Table S14; Table S26 and `results/null_calibration.json`; `results/planner_benchmark/llm_planner/v0/` (file times); `results/items_for_authors.json`, U5.
    - **Concern** A request scores as planned exactly when the planner returns the catalogue module that the reference names. For eleven items that module computes UniFrac-formula distances on a simulated dendrogram because no phylogeny can be entered, so an exact plan cannot reproduce the paper's analysis (HB65, for example, asks for weighted and unweighted UniFrac distances from rarefied ASVs with a QIIME 2 pipeline). The same holds for the modules described as "-style" re-implementations and for the second disclosed approximation. No reference answer was checked by a domain researcher. Both the first labels and the second labels were written by sessions of the model family that also served as the language-model planner, and the language-model runs on sets A to E (file times 13:17 to 13:46) were made after all four repairs and all runs on those sets were complete, with a prompt that states the refusal contract the repairs had installed. The authors disclose the shared family; they do not disclose the sequence. On validation status, null simulations exist for four modules, two of them fail the uniformity check (KS D 0.1036 and 0.2765, p 0.0), and the rate of 0.095 is given without the level it should be compared with (per-feature type-I is 0.0492).
    - **Why it matters** Every score in the paper, including the comparison in the abstract, is measured with this instrument, and the platform is offered as a resource whose parts are described as unvalidated. A reader needs to know how much of "exact" means "reproduces the method".
    - **Resolution test** Report how many reference answers in each set rest on an approximation or a "-style" module, and recompute the headline scores with those items excluded or scored as refusals. Have at least sets E and F labelled by domain experts who are not model sessions and report the agreement. State the order in which the language-model arm was run. Discuss the two failed uniformity checks and give the nominal level for the 0.095 rate.

  - **R2-M6 [experimental-design]**
    - **Severity** Major
    - **Blocking** No
    - **Claim pointer** Table 1 and Table 2 label the fourth iteration "(shipped)"; Results ("The rule-first architecture keeps the shipped planner near the rule planner's level"); Discussion ("the simulated shipped configuration stays near it").
    - **Evidence pointer** `results/paper_numbers.json` (`prodsim`, cells E_it4 and F_it4; `cells_first`, E|it4 and F|it4); Methods, "Production-like configuration, simulated"; Methods, "Evaluation protocol and the blinding record"; Table S12; `results/items_for_authors.json`, U3.
    - **Concern** Every planner number in the paper comes from rule mode or from production mode with the model disabled. The configuration a user runs, which calls a model on plain clarifications, was not run on any request set. The simulation that stands in for it substitutes the output of the standalone language-model planner, whose prompt differs from the fallback's. In that simulation the fallback adds two exact plans on each of sets E and F and loses one and two correct refusals (set E, 7 of 15 and 45 of 55 against 5 of 15 and 46 of 55; set F, 25 of 36 and 35 of 55 against 23 of 36 and 37 of 55), so on the primary endpoint of the pre-registrations the direction is negative, and "near the rule planner's level" is the friendliest description available. The rows are nonetheless labelled "shipped".
    - **Why it matters** The paper closes by calling the rule-first planner the platform's weakest component. Whether the shipped hybrid is better or worse than its rule part is the practical question for a user, and the packet does not answer it.
    - **Resolution test** Run the shipped configuration, with its own fallback prompt, once on sets E and F or on a new blind set, and report it in Table 1. Until then label the rule-mode rows "rule mode" and say in the abstract and in the Limits that the shipped hybrid is unmeasured.

- **Minor Comments**

  - **R2-m1 [writing-clarity]**
    - **Severity** Minor
    - **Axis** writing-clarity
    - **Affected element** Methods, "Use of large language models and cost metering" ("167 report-polishing calls").
    - **Evidence pointer** Table S29 (`write_paper_polish`, 107 calls); `results/llm_usage_summary.json` (180 records in total).
    - **Issue** The text count matches neither the table nor the log summary.
    - **Required correction** Change 167 to 107.

  - **R2-m2 [writing-clarity]**
    - **Severity** Minor
    - **Axis** writing-clarity
    - **Affected element** Paper counts (Abstract and Results, "28 papers"; Results, "four to six per set"; Discussion and Methods, "four to seven").
    - **Evidence pointer** Table 1 ("Source papers" 7, 6, 4, 4, 4, 4); Table S10 (29 papers); `results/paper_numbers.json` (`sets.total.papers` 29); Table S11 (the seventh source of set A is "2025 field review (PMC12010094)").
    - **Issue** The text says 28, the tables and the frozen file say 29, and the per-set range is given in two ways.
    - **Required correction** Say 28 research papers and one field review (29 sources), and use one range.

  - **R2-m3 [claim-moderation]**
    - **Severity** Minor
    - **Axis** claim-moderation
    - **Affected element** Abstract ("request sets built in isolation from the Methods sections of 28 papers"); cover letter ("six request sets built in isolation"); Results, first paragraph of the first Results section (alternating language, verbatim quotes).
    - **Evidence pointer** Methods, "Request sets" ("Set A (23 items) was derived in the working session from six studies and a field review"; "the source texts of set A were no longer available"); `results/paper_numbers.json` (`sets.per_set.A.lang`, 16 English and 7 Chinese); Tables S11 and S15 (set-A items show "Paper" None although Table S11 assigns seven sources).
    - **Issue** Set A was not authored in isolation, does not alternate language and has no verifiable quotes, yet the abstract and the cover letter describe all six sets as isolated and Methods-derived.
    - **Required correction** Qualify the abstract sentence (five of the six sets), correct the cover letter, and give set A's provenance in Table S15.

  - **R2-m4 [claim-moderation]**
    - **Severity** Minor
    - **Axis** claim-moderation
    - **Affected element** Abstract ("ran each once").
    - **Evidence pointer** Methods, "Correction of the measurement environment"; `results/planner_benchmark/MEASUREMENT_ENVIRONMENT_CORRECTION.md`; Table S33.
    - **Issue** Six cells were run twice, in two environments, and the re-run lowered exact planning for iterations 2 and 3 on set E from 6 to 5 of 15 after the first results had been seen.
    - **Required correction** Say that six cells were re-measured once under a corrected environment.

  - **R2-m5 [reproducibility]**
    - **Severity** Minor
    - **Axis** reproducibility
    - **Affected element** Methods, "Language-model planner" ("One run per set"); `heldout_f_preregistration.md` ("one planning session with prompt v0").
    - **Evidence pointer** `results/planner_benchmark/llm_planner/v0/` (`set_B.plans.part1.jsonl` and `part2`, HB01 to HB43 and HB44 to HB86; `set_F.plans.part1.jsonl` and `part2`, HF01 to HF46 and HF47 to HF91).
    - **Issue** The outputs for sets B and F were written in two halves and concatenated. The Methods explain one restart for set B and nothing for set F, and the set-F pre-registration names one session. Whether the two halves came from one session or two is not assessable from the packet.
    - **Required correction** State how many sessions wrote each set.

  - **R2-m6 [figures-and-tables]**
    - **Severity** Minor
    - **Axis** figures-and-tables
    - **Affected element** Results ("On the bundled cohort 50 of 60 steps completed") against Table S31.
    - **Evidence pointer** Table S21 and the four `@huang2021_261.json` replay files (Zhou plan 10 complete, 3 failed); Table S31 (Zhou 9 executed, 4 failed; 49 of 60 in total).
    - **Issue** The Supplementary Table gives the earlier count that the text says was superseded, without saying so.
    - **Required correction** Update Table S31 or label it as the first report.

  - **R2-m7 [data-resource-quality]**
    - **Severity** Minor
    - **Axis** data-resource-quality
    - **Affected element** Results ("11 plan steps correspond to no analysis"); Fig. 4b; `COVERAGE_TABLE.md`.
    - **Evidence pointer** Table S23 (plan step named for each analysis); `results/paper_plan_provenance/coverage/*.jsonl` (`unmatched_steps` of 3, 6, 0 and 2).
    - **Issue** Sixteen analysis steps are linked to no analysis in Table S23. For the IBD plan, steps 3, 10, 12 and 17, and for the prediabetes plan, step 7, are neither linked nor listed as unmatched, so the audit's bookkeeping does not balance (7 linked plus 6 listed against 17 steps; 8 plus 2 against 11).
    - **Required correction** Reconcile the lists and restate the count.

  - **R2-m8 [figures-and-tables]**
    - **Severity** Minor
    - **Axis** figures-and-tables
    - **Affected element** Table S25.
    - **Evidence pointer** `results/entity_cross_study_probes.json` (38 false hits, 16 by exact name); Table S25 (37 rows, 15 by exact name).
    - **Issue** The row `urine_multisite` `Position` to `saliva_multisite` `Position` is missing although the header promises every false hit.
    - **Required correction** Add the row.

  - **R2-m9 [figures-and-tables]**
    - **Severity** Minor
    - **Axis** figures-and-tables
    - **Affected element** Fig. 4a, row "The cohort's own paper (Huang 2021), 11 steps", and the Fig. 4 legend.
    - **Evidence pointer** Table S22 and `entities_table.json` (ten entities for this run; one role synonym, two name-normalized, seven in other tiers, none defaulted); Fig. 4a labels "2" and "3"; Fig. 4 legend (mentions only the IBD plan on its own cohort).
    - **Issue** The figure row cannot be reconciled with the table, the row counts 11 steps where the table counts 9 analysis steps, and the legend does not describe the row.
    - **Required correction** Redraw the row from `entities_table.json` and extend the legend.

  - **R2-m10 [claim-moderation]**
    - **Severity** Minor
    - **Axis** claim-moderation
    - **Affected element** Results, paragraph 2 of "Executed is not reconstructed" (the cohort's own plan "resolved the paper's vocabulary by name and by role").
    - **Evidence pointer** Tables S21 and S22 (`group_column` "timepoint" to "bleeding", tier `color_by`, in steps 2 and 3; three reference levels filled from defaults).
    - **Issue** On the paper's own cohort the grouping variable of two ordinations was replaced and three reference levels were defaulted, which the sentence omits.
    - **Required correction** State it; otherwise the own-data comparison reads as "right variable, wrong model".

  - **R2-m11 [claim-moderation]**
    - **Severity** Minor
    - **Axis** claim-moderation
    - **Affected element** Results ("Two agree with the platform's result ... and the diagnosis explains about 1% of Bray-Curtis variation").
    - **Evidence pointer** Table S24, statement S2 (plan step `step_error`; corrected run R squared 0.012, P 0.42); Fig. 4c ("the plan's PERMANOVA step failed").
    - **Issue** For statement S2 the plan as generated returned nothing; the effect size comes from a run with one parameter set by hand, and that run is not significant.
    - **Required correction** Reword to say that the corrected run agrees on effect size.

  - **R2-m12 [mechanism-evidence]**
    - **Severity** Minor
    - **Axis** mechanism-evidence
    - **Affected element** Results and Discussion (810 significant taxa).
    - **Evidence pointer** Table S24, statement S3; `own_data_comparison.json` (MaAsLin3-style module 810; the plan's volcano step 0; independent Kruskal-Wallis on CLR profiles 904 of 932).
    - **Issue** Two modules of the platform give 810 and 0 significant species on the same comparison and the independent computation gives 904; the text reports only the first.
    - **Required correction** Report the volcano result and explain the discrepancy, or state that it is unexplained.

  - **R2-m13 [writing-clarity]**
    - **Severity** Minor
    - **Axis** writing-clarity
    - **Affected element** Methods, "Paper-derived plans" ("with the generating model recorded in each fixture") and "Use of large language models" (all four plans generated by `moonshot-v1-8k`).
    - **Evidence pointer** Results, paragraph 3 of "Executed is not reconstructed" ("the fourth carries no record of its generating model"); `shibl2025_oral_obesity@huang2021_261.json` (`fixture_note` null).
    - **Issue** Methods and Results disagree.
    - **Required correction** Say that three plans record the model and one does not.

  - **R2-m14 [reproducibility]**
    - **Severity** Minor
    - **Axis** reproducibility
    - **Affected element** Results, first paragraph ("Each iteration was written by an agent session in 18 to 45 minutes").
    - **Evidence pointer** `blinding_timeline.json` (freeze times 09:17:45, 10:02:02, 10:46:36, 11:12:06 and 11:39:38, which give intervals of 45, 44, 26 and 28 minutes; first runs of the repair-source sets at 09:56:13, 10:54:51 and 11:18:56, which give 50, 17 and 21 minutes to the next freeze). The location of the quoted durations is missing from the packet.
    - **Issue** No frozen file carries these durations and the timeline does not yield them.
    - **Required correction** Give the source or the intervals.

  - **R2-m15 [figures-and-tables]**
    - **Severity** Minor
    - **Axis** figures-and-tables
    - **Affected element** Fig. 1a, horizontal axis title.
    - **Evidence pointer** `figures/submission/Fig1_protocol.svg` ("Local time (UTC+8), 14 %B %Y; events before that day sit at the left edge with their date"); the PNG shows the unformatted month and year.
    - **Issue** A date template was not formatted.
    - **Required correction** Format the date.

  - **R2-m16 [figures-and-tables]**
    - **Severity** Minor
    - **Axis** figures-and-tables
    - **Affected element** Fig. 2 legend (panel b, "hatched bars give the two qualified cells"; panel d category list) and the callouts in the main text.
    - **Evidence pointer** `figures/submission/Fig2_transfer.svg` (panel b labels are the strictly blind values 23, 10, 13 and 4; the qualified-inclusive values 28, 14 and 14 appear only in the text; panel d draws a grey "part of the reference" segment on set F); the manuscript body (no callout of Fig. 4d, Fig. 3c or Table 2; Tables S9 to S20, S23 to S25 and S27 to S34 and both Supplementary Figures are never cited).
    - **Issue** The hatching is described as giving the qualified cells but marks the strict values; one drawn category is absent from the legend; a main table and many supplementary items are never pointed to.
    - **Required correction** Fix the legend and add callouts.

  - **R2-m17 [writing-clarity]**
    - **Severity** Minor
    - **Axis** writing-clarity
    - **Affected element** Results, first paragraph of the first Results section ("Sets B to F were authored by isolated agent sessions that received only the module catalogue and the papers"); Methods, "Request sets" ("at least five analysis steps").
    - **Evidence pointer** `heldout_e_preregistration.md` (rules (a) to (d) given before authoring); `heldout_f_preregistration.md` (brief and RULE.md given); `heldout_b_items.json` (`_meta`, "at least four analysis steps").
    - **Issue** The inputs described in the Results omit the written rules, and the step minimum differs for set B.
    - **Required correction** Correct both sentences.

  - **R2-m18 [reproducibility]**
    - **Severity** Minor
    - **Axis** reproducibility
    - **Affected element** Methods, "Development benchmark and parity probes" (one 50-request benchmark before set A).
    - **Evidence pointer** `heldout_a_items.json` (`_meta`, "Held-out planning-accuracy benchmark (round 15, 2026-12-13)").
    - **Issue** The header implies fourteen earlier rounds that the manuscript does not describe. Whether they included held-out sets that shaped the baseline is not assessable from the packet (AUTHOR_INPUT_NEEDED).
    - **Required correction** Describe the earlier rounds or correct the header.

  - **R2-m19 [reproducibility]**
    - **Severity** Minor
    - **Axis** reproducibility
    - **Affected element** Cover letter ("every number in the paper is recomputed from frozen evidence by scripts ... one of them re-checks 36 groups of quoted figures against their source files").
    - **Evidence pointer** `results/claim_checks.json` (36 entries, each a list of literal strings marked ok, with no computed value on record; "28 papers" passes while `paper_numbers.json` records 29).
    - **Issue** The check establishes that the strings occur in the text, not that they equal the computed values, and it did not catch R2-m1, R2-m2 or R2-m7.
    - **Required correction** Compare against computed values and extend the coverage, or describe the check accurately.

  - **R2-m20 [ethical-governance]**
    - **Severity** Minor
    - **Axis** ethical-governance
    - **Affected element** Cover letter ("all authors have approved its submission"; suggested reviewers, "the authors have no recent collaboration with them"); Declarations, Funding.
    - **Evidence pointer** `results/items_for_authors.json` (U1 funding statement; U2 "both authors read and approve the text"; U8 confirmation of the reviewer list and of the absence of recent collaboration).
    - **Issue** The packet's own list records author approval, the funding statement and the reviewer confirmations as outstanding, while the cover letter asserts two of them. The manuscript also states that every set, label, repair and audit was produced by model sessions and that no person reviewed any of them before its run, without saying what the human authors verified afterwards.
    - **Required correction** Complete U1, U2 and U8 before submission, and add a sentence on what the authors checked.

  - **R2-m21 [writing-clarity]**
    - **Severity** Minor
    - **Axis** writing-clarity
    - **Affected element** Table S34 ("six blind, pre-registered request sets"; the comparator "MetaboT"); Table S1 ("Gao 2026 RCT", "Gao 2026 protocol", "Zhang 2026"); Methods, "System architecture" (2bRAD-M, Strain2bScan, Tag2bMap).
    - **Evidence pointer** Methods, "Evaluation protocol and the blinding record" (decision rule fixed for sets C to F, none for set A, set A not isolated); the reference list (30 entries, none for these sources); `results/items_for_authors.json`, U6.
    - **Issue** The registration status is overstated and four sources are named without citations.
    - **Required correction** Correct the cell and add citations, or state that none can be given.

  - **R2-m22 [claim-moderation]**
    - **Severity** Minor
    - **Axis** claim-moderation
    - **Affected element** Discussion, paragraph 4 ("it silently analyses another variable").
    - **Evidence pointer** Methods, "System architecture" ("the web interface shows a plan, with every correction the executor will make, and executes only on confirmation; a one-call analysis endpoint plans and executes in one request"); Methods, "Paper-derived plans" (the replay went through the execution endpoint).
    - **Issue** The replay used the path that does not show corrections. Whether the interface displays a `color_by` or `column_synonym` substitution in a form a user would recognize as a different variable was not assessed.
    - **Required correction** Specify the path and, if possible, show how the interface presents one such correction.

  - **R2-m23 [writing-clarity]**
    - **Severity** Minor
    - **Axis** writing-clarity
    - **Affected element** Methods, "Tests, regression and acceptance".
    - **Evidence pointer** The same paragraph states the browser-level result (60 of 61, HTTP 429) in two consecutive sentences.
    - **Issue** Duplication.
    - **Required correction** Delete one sentence.

- **Technical failings that need to be addressed before the case is established**

  No Major Concern is marked Blocking Yes. In my reading the descriptive case survives its weaknesses. The repairs raised in-distribution scores by construction of the record, and on sets E and F, of which set F is well evidenced as blind, the pooled gain and the unevenness across sets are present under both label sets.

  Two concerns come closest to the case and would become blocking if the editors hold the blind claim to its title. R2-M3 (for three of the four repairs the freeze that makes the pre-registered set blind is evidenced only by a hash the author wrote, with the software commit of the same content at or after the first run) and R2-M4 (the per-repair sequence in the abstract is a post hoc, gross measure on pools that change from repair to repair, while the pre-registered rules passed two of three repairs). R2-M5 sets the meaning of every score and should be resolved at least by sensitivity analysis and expert labels for sets E and F. R2-M1, R2-M2 and R2-M6 concern the platform claims rather than the transfer result; they require narrowing or one further measurement each.

- **Assessment against Nature-style criteria**

  Originality. The protocol is standard practice from predictive modelling, as the authors say; its application to a planner that can be hashed and re-run deterministically, with isolated authoring and a script-derived blinding record, is a tidy piece of methodology rather than a new idea. The expected outcome (a repair overfits its repair set) is confirmed. The more original content is the platform, which combines a rule-first planner, a paper-to-plan route, playbooks and one reliability layer, and the candour with which the paper reports that three of these do not do what was claimed for them.

  Scientific importance. For the field, moderate. The quantification of the gap (21 to 40 points in-distribution against 16 and 17 points pooled on blind sets, and one supported request on one of the two blind sets) is a useful number for anyone who reports a repaired planner, and the reference-answer result is a warning that applies broadly. The evidence rests on one planner, one catalogue, four repairs and eight papers blind to every version, with paper-level intervals that overlap for exact planning (sets E and F, baseline 27.9 to 50% against shipped 33.3 to 68.2%). The paper says so. What is not established is that the platform is a resource others can rely on; 45 implementations are unverified, the shipped configuration is unmeasured, and the two components that distinguish it from existing platforms (Table S34) are the two the audit found weakest.

  Interdisciplinary readership. Readers who build analysis agents and design benchmarks will take the protocol and the caveats from the abstract and the first half of the Results. The platform sections will interest microbiome and metabolomics researchers mainly as cautions. The two halves are loosely coupled; the transfer result needs the platform only as an instrument, and the platform audit needs the transfer result not at all.

  Technical soundness. The arithmetic is sound and reproducible to an unusual degree; every planner number I checked agrees with the frozen files and with the figures. The weak points are the instrument (R2-M5), the evidence for blinding of three repairs (R2-M3), the construction of the headline sequence (R2-M4), the unmeasured shipped configuration (R2-M6) and the scope of the paper-to-plan evidence (R2-M1, R2-M2). The Minor Comments list twelve places where the text, a table, a figure and a frozen file disagree; none changes a conclusion, but they should all be fixed.

  Readability for nonspecialists. The abstract has about forty numerals in 150 words and no sentence that states in plain words what a reader should do differently. Terms such as "plain clarification", "routed", "qualified cell", "tier" and "role synonym" are used before they are defined, the four footnote symbols of Table 1 need the legend at hand, and the Results paragraphs carry up to a dozen counts each. A schematic of the protocol exists (Fig. 1) and helps; a short paragraph early in the Results stating the two numbers a reader should remember would help more.

- **Recommendation posture**

  The manuscript is honest, well documented and easy to check, and I was able to confirm nearly every number it quotes. On the other hand the case as a Nature Methods Article is not yet established from the provided evidence, for three reasons that can be addressed. The transfer finding is solid but modest in scope and its headline sequence is a post hoc measure (R2-M4). The blind status of three repairs rests on the author's own record and should be made checkable (R2-M3). The platform is presented as a resource while its modules are unvalidated, its shipped planner is unmeasured and its most distinctive route is evidenced by plans from a model it no longer uses (R2-M1, R2-M5, R2-M6). I would be supportive if these were resolved by measurement and by narrowing the claims, with the Minor Comments corrected in the same revision. Whether the result then carries the breadth of interest the journal looks for is a judgement I leave to the editors.
