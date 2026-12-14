Reviewer 1

- **Overall assessment**

The manuscript reports a blind, run-once evaluation of four successive repairs to the deterministic rule planner of a microbiome-metabolome analysis platform, a second labelling of every reference answer under one written rule, a comparison with an untuned language-model planner, and negative results for the paper-to-plan route and the entity resolver. The record is unusually open, and most of it holds when checked against the frozen files.

What I checked. From `results/paper_numbers.json`, `results/planner_benchmark/transfer_analysis.json`, the frozen run files and the re-labelling rows I recomputed every planner cell, the per-iteration gains and losses, the cumulative counts on the sets blind to every version, the per-paper changes, the re-labelling counts, the failure classes and the item-level overlaps between the two planners. They match the text, apart from the small discrepancies listed under Minor Comments. The pre-registered readings for sets C, D and E and the five set F readings were applied as written, including the negative verdict for repair 4 on set E, which holds both before and after the correction of the measurement environment. Format. The abstract is 150 words by my count, the main text about 4,650 words, there are 6 display items and 30 references, Methods follow the Discussion, and a statement of language-model use is present.

What is supported. On sets E and F, blind to every version, the shipped planner refuses more unsupported requests than the baseline (64 to 83 of 110) and plans more supported requests exactly (20 to 28 of 51, nine gained and one lost). The pooled ordering of the five versions and of the language-model planner is the same under the first labels and under the labels agreed by two sessions, and the language-model planner is at or above the shipped planner in every one of the eight papers on both endpoints. On the sets they were written from, the same repairs gained 21 to 40 points.

What is weak. (i) The conclusion is framed for analysis agents, but no agent was repaired. (ii) Both sets that carry the headline were specified on the planner author's side (set E's topics by the planner author, set F's searches by an author the packet does not name, in a brief written after all earlier results), and the text's account of set F is not supported by the packet. (iii) The lead sequence (28%, 21%, 4%, 0%) is a post hoc, gross measure on four different paper pools, and the verdicts that were pre-specified for repairs 2 and 3 were positive. (iv) The two headline gains are stated as a pair but differ in how consistently they appear across the eight papers, and no paired paper-level analysis is given. (v) The reference key, the request sets, the planner repairs and the language-model arm all come from one model family, and the written rule was completed after every rule-planner result on sets A to E existed, by an author the packet does not name. (vi) The language-model comparison rests on one run per set, a prompt written after the rule planner's failures were known, and a development-set contrast in which model version and session context change together.

Not assessable from the supplied material. The token totals of the planning sessions, the time taken to write each iteration, the independence of the authoring and planning sessions (asserted, with no tool logs in the packet), the live-platform statements (test suite, browser suite) and the reference list were not checked or cannot be checked from the packet.

No Major Concern is marked Blocking Yes. The ordering of versions and the direction of each reported difference reproduce from the packet under both label sets, so the narrow descriptive case stands. The breadth of the conclusion is the subject of R1-M1.

Note on this review. It was written by an instance of the same model family (GLM-5.4) that the manuscript reports as the author of the request sets, the planner repairs, both label sets, the language-model arm and the text. It was produced without access to any other review, but it is not independent of the system's builder and is subject to the limit raised under R1-M5.

- **Who would be interested in the results, and why**

Researchers who build or evaluate language-model agents for data analysis, because the paper shows concretely how a freeze, blind authoring, pre-specified readings and a run-once rule can be recorded for a planner, and how far a score on a repair set overstates performance on new studies. Microbiome and metabolomics researchers who hope to reuse published analyses through a platform, because the paper-to-plan and entity-resolution results show that an executed plan can analyse a variable other than the paper's. Builders of analysis platforms, because one short statement of the contract given to an untuned language model did more on these sets than four rounds of rule repair. Readers of the agent-benchmark literature cited in the Introduction, who will find a documented case of a held-out set turning into a training set.

- **Major strengths**

The blinding status of each cell is derived by script from two commit histories and checked against explicit time rules (Table S8, `BLINDING_TIMELINE.md`), not narrated from memory.

The two cells whose record is incomplete are marked in Table 1, explained in the Results, and left out of the primary per-iteration pools, and a pool that includes them is also given.

A measurement error (a stale module registry in six cells) was corrected under a rule written before the re-runs, with item-for-item reproduction of the other 19 cells, and the first files were kept (`MEASUREMENT_ENVIRONMENT_CORRECTION.md`).

The pre-registered readings were applied as written, and the unfavourable one (repair 4 on set E) is reported.

The reference answers were treated as an instrument. They were labelled again under one written rule by two sessions blind to the first labels and to planner outputs, every run was re-scored, the counts that changed are given by set, and the disputed requests are listed item by item.

The evidence is frozen and reproducible. Every number I checked could be recomputed from the packet, and the per-item tables (S15 to S20) let a reader see each planner's output.

Negative results about the authors' own platform are reported with the same care as the others, and the Limits paragraph names most of the weaknesses a reviewer would raise.

- **Major Concerns**

R1-M1 [claim-moderation]
**Severity** Major
**Blocking** No
**Claim pointer** The abstract opens with "Analysis agents are judged on benchmarks they were repaired on", and the Introduction and cover letter present the work as a measurement of what happens to agents after benchmark repair.
**Evidence pointer** Methods, "Planner and planner versions" (the repaired object routes requests over registry vocabulary with study-type templates, and the repairs are keyword tables and guards); Results, "What the rule planner gets wrong" (the language-model planner "was not tuned, repaired or run more than once per set", so it was never repaired); Discussion, Limits ("One rule planner of one catalogue was repaired"); `paper_numbers.json`, strata_first (on sets E and F, 12 of the 19 net refusal gains are on requests placed before an abundance table); `planner_iteration4_changelog.md` (most mechanisms of repair 4 are set D vocabulary, such as the binding of DMI, the ITS1 rule and the phrase for calculating power).
**Concern** The only system repaired is a deterministic rule component of one platform. The one language-model planner in the paper was not repaired, so the paper does not test whether repair of an agent transfers. For the system that was repaired, the outcome is close to what its design predicts. Item-level keyword patches cannot reach unseen wording, the single general guard (refuse work before an abundance table) carries because most Methods sentences are upstream, and the vocabulary-specific mechanisms written from set D do not carry. Four repairs, all written within hours on one day, with repair type, position in the sequence and test-set composition changing together, describe the history of one system rather than a property of benchmark repair.
**Why it matters** The paper's advance is "the protocol and what it showed". The protocol is ordinary practice from predictive modelling, as the authors say. Its value for a broad methods readership therefore rests on what it showed, and what it showed is about a component the authors themselves call the platform's weakest.
**Resolution test** Either narrow the title, abstract, cover letter and Discussion to the object studied and state plainly that repair of a language-model planner was not tested, or add at least one repair cycle for the language-model planner (for example a prompt or tool change written from one set, pre-registered and run once on a set blind to it) and report its transfer under the same protocol.

R1-M2 [experimental-design]
**Severity** Major
**Blocking** No
**Claim pointer** Results, first section, that set F was added "to remove the last choice the planner's author had made in building a test", the topics, with four searches "prescribed in writing before the authoring session started"; Discussion, Limits, "Sets A to E were built on topics the planner's author chose".
**Evidence pointer** `heldout_f_authoring_brief.md` (four explicit query strings, each with a layer requirement and a date window, written into the brief, which also states that "nobody chooses the topics"); `heldout_f_preregistration.md` ("nobody chose the topics"); `BLINDING_TIMELINE.md` (brief committed 13:51:37, after the first run on set E at 12:04:10); `MEASUREMENT_ENVIRONMENT_CORRECTION.md` (corrected runs 13:24 to 13:27); file times under `llm_planner/v0` (plans for sets A to E written between 13:17 and 13:46); `heldout_e_preregistration.md` (the four set E topics were chosen by the planner author before iteration 4, so that the set would contain metabolome-only and two-omics papers); `paper_numbers.json`, cumulative (of the nine exact plans gained on E and F, seven are on F; of the 22 refusals gained, nine are on F); `heldout_f_preregistration.md` (F is the first set with a majority of two-omics sessions, 77 of 91, and it has 36 supported requests of 91 against 15 of 70 in set E).
**Concern** The packet does not say who wrote the four set F searches. The only party the brief addresses is the one who receives the authoring report and must stay blind to items, which the manuscript elsewhere identifies as the planner author. Whoever wrote them did so after every rule-planner result on sets A to E, after the environment correction and after the language-model planner's plans for sets A to E were on disk. What set F removed is the authoring session's discretion over which paper to take. It did not remove the choice of what to test, and the four queries select host-associated microbiome and metabolomics studies, the centre of the platform's scope. The same point holds in weaker form for set E, whose layer composition the planner author knew before iteration 4 was written. The manuscript, the brief and the pre-registration state the opposite of what the record shows, and the Limits sentence implies that set F's topics were not the planner author's.
**Why it matters** A blind test set whose distribution is chosen by the developer of the system under test measures transfer to the studies the developer chose to test. That is legitimate if it is stated. It is not a set that removes the developer's choice, and it limits how far the pooled estimate (20 to 28 of 51, 64 to 83 of 110) can be carried to unseen studies in general.
**Resolution test** State who wrote the four searches, when, and with which results in view; correct the manuscript, the brief and the pre-registration, or justify the claim; give sets E and F separately wherever the pooled numbers appear in the abstract and Discussion; and, if a set without a developer's choice is wanted, add one whose queries are written by a party blind to all results or drawn from a fixed external list.

R1-M3 [statistical-rigor]
**Severity** Major
**Blocking** No
**Claim pointer** Abstract, Introduction, Results and Discussion, "the four repairs fixed 28%, 21%, 4% and 0% of the refusal failures that were open"; Results, "The decision rules fixed before each set's first run give the same reading in fewer words"; Discussion, "The first two repairs carried about a quarter of the way they went in-distribution".
**Evidence pointer** `paper_numbers.json`, transfer_first (strictly blind pools, gained 23, 13, 2 and 0; lost 10, 4, 0 and 0; open failures 82, 61, 52 and 27; on the repair sets the losses are 0, 0, 0 and 0); Table S9a (the pre-registered readings are "transferred without loss" for repair 2 on set C and for repair 3 on set D, and "failure to transfer" for repair 4 on set E); the four pre-registration files (only per-set readings are pre-specified, and none contains a pooled per-iteration fraction); Methods, Analysis (the strictly blind pools "are the primary reading"); Table S9c and Fig. 3b (on E and F together the versions read 20, 19, 25, 28 and 28 of 51 exact and 64, 75, 82, 83 and 83 of 110 refused); Table S9a, set C row for repair 2 (15 to 16 of 23, on the qualified cell, the gained item being one that repair 1 had lost).
**Concern** Three things are mixed in the lead sequence. First, the percentages are gross. On the same strictly blind sets repair 1 broke 10 refusals and repair 2 broke 4, whereas on the repair sets no repair broke any. Netted, the fractions are about 16% and 15%, so the first two repairs carried between a sixth and a fifth of their in-distribution effect, not about a quarter. Second, each repair is scored on a different pool of papers (C to F, D to F, D to F, E to F) against a denominator that is the residual left by earlier repairs. On the one pool blind to every version, repair 1 lowered exact planning by one request (20 to 19) while delivering 11 of the 19 net refusal gains, and repair 2 delivered six of the eight net gains in exact planning. Third, the pooled fractions were not pre-specified. The readings that were pre-specified declared two of the three per-repair tests successful, each on a gain of one refusal (16 of 23; 35 of 58), and one of them is read on the cell the authors qualify as partly exposed. That is not the same reading in fewer words.
**Why it matters** The sequence 28, 21, 4, 0 is the lead result and the evidence that transfer declines from repair to repair. A reader of the abstract cannot see that it is a post hoc, gross measure on shifting pools, or that the rule fixed in advance judged repairs 2 and 3 as transfers.
**Resolution test** Report the pre-specified verdicts beside the fractions in the abstract or the Results; give net and gross counts together; label the pooled fractions as post hoc; bring the common-pool trajectory of Table S9c into the main text; and say that the set C verdict rests on the qualified cell.

R1-M4 [statistical-rigor]
**Severity** Major
**Blocking** No
**Claim pointer** Abstract, "Together they raised the planner from 20 to 28 of 51 supported requests planned exactly, and from 64 to 83 of 110 refused"; Results, "no difference of one or two requests should be read on its own"; Methods, Analysis, "no test between versions is reported".
**Evidence pointer** `paper_numbers.json`, pools "first|blind to every version" (exact planning, baseline 20 of 51 with a cluster-bootstrap interval of 28 to 50%, shipped 28 of 51 with 33 to 68%; refusals, 64 of 110 with 53 to 63%, 83 of 110 with 67 to 83%); `paper_numbers.json`, cumulative (nine exact plans gained and one lost; 22 refusals gained and three lost; on set E two gained and one lost); `transfer_analysis.json`, per_paper, and Table S11 (shipped minus baseline by paper, refusals +3, +3, +2, +4, +3, 0, +1 and +3, so up in seven papers and down in none; exact planning +1, 0, -1, +1, +2, 0, +3 and +2, so up in five papers, down in one and unchanged in two).
**Concern** The two gains are stated as a pair, but they do not have the same support. The refusal gain appears in almost every paper and the two marginal intervals do not overlap. The supported-request gain is nine requests against one, spread over five of eight papers, with one paper worse, and its marginal intervals overlap over most of their range. No paired, paper-level summary of either change is given, and the intervals shown are marginal percentile intervals from resampling eight papers, which cannot say whether a difference exists.
**Why it matters** The abstract invites the reader to weigh both gains equally, in a paper whose point is that scores should be read with their uncertainty. The per-paper pattern is already in the supplement and favours the refusal gain.
**Resolution test** Add a paired paper-level analysis of both endpoints on sets E and F (per-paper changes, a paired cluster bootstrap of the difference, or a sign test), show it in Fig. 2c or Table S11, and state in the abstract that the refusal gain is consistent across papers while the supported-request gain is small and uneven.

R1-M5 [experimental-design]
**Severity** Major
**Blocking** No
**Claim pointer** Abstract, "Labelling every request again under one written rule left this ordering unchanged"; Results, "Reference answers are the instrument".
**Evidence pointer** `reference_adjudication/RULE.md` (parts (a) to (d) written before set D; parts (e) to (h) "written now"; part (a) refuses every named method that is not a catalogue module); file times (`RULE.md` 13:43:37; language-model plans for sets C, E, A and D written 13:17 to 13:21; every rule-planner result on sets A to E earlier, including the corrected runs of 13:24 to 13:27, and the set F runs at about 15:00 later); `planner_iteration3_changelog.md` ("From set D on, the reference rule states this explicitly", written after the planner's refusal of LEfSe was treated as designed behaviour); `reference_adjudication/summary.json` (133 of 381 requests flagged debatable by at least one labelling session; agreement of a labelling session with the first labels, kappa 0.42 for set B and 0.47 for set A); Table S7 and Fig. 3b (the scores under first labels without disputed requests and under agreed labels without disputed requests are identical in all 36 cells); Methods, "Use of large language models" (every session, including both labelling sessions, ran on GLM-5.4); `paper_numbers.json`, cells_v2 and pools "v2|blind to every version" (language-model planner 46 of 47 and 97 of 108 on E and F, 86 of 92 and 234 of 271 over six sets), which the text does not quote.
**Concern** The re-labelling is presented as a check on the instrument. It is a consistency check within one model family under a rule whose author was not blind. The sessions that applied the rule were blind to the first labels and to planner outputs. The packet does not identify the author of the rule, and the only session the record describes as doing this work is the planner author's, which wrote the refusal guards. Parts (e) to (h) were completed after every rule-planner result on sets A to E and after the language-model planner's plans for four sets were on disk, and nothing in the packet shows that whoever wrote them was blind to those results. Part (a) states the contract that repairs 1 and 3 installed, which the authors' own change log says was written into the reference rule to match the planner. By the labellers' own flags the rule leaves room for a different decision in 133 of 381 requests, and the main text does not give that count. The analysis without the disputed requests cannot show anything about the second labels, because a request that is not disputed keeps its first label by definition. The second-label results for the language-model planner, which reading 4 of the set F pre-registration required, are missing from the text.
**Why it matters** Every score in the paper is agreement with a key. If the key is what one model family takes to be the natural module set, the ordering of the rule-planner versions remains informative, but the absolute level of the language-model planner (48 of 51) is close to the agreement of that model with itself, and the abstract claims more independence than the design has.
**Resolution test** Have the reference labels written, or a stratified sample of them audited, by a second model family and by domain experts who are not language-model sessions, and report where the keys differ; state in the main text when and by whom each part of the rule was written; report the debatable counts; drop one of the two identical rows or say why they coincide; give the language-model planner's second-label counts in the text. The packet's own list (`results/items_for_authors.json`, U4 and U5) already names the second model and the expert labelling, and they should be treated as required.

R1-M6 [experimental-design]
**Severity** Major
**Blocking** No
**Claim pointer** Abstract, "A language model with the same catalogue, untuned and run once, planned 48 of 51"; Results, "Two limits qualify this comparison" and "The rule-first architecture keeps the shipped planner near the rule planner's level"; Discussion, "with it, the model planned 45 of 46".
**Evidence pointer** `llm_planner/prompt_v0.md` (written 13:12:17, after the rule planner had been run on sets A to E and before set F existed; it asks for modules only for analyses that catalogue modules carry out and the session's data allow, to "name those modules and no others", and for a clarification otherwise); Methods, "Language-model planner" (one run per set, by an agent session with tools for reading and writing files); Discussion, Limits ("its variance is unknown"); `llm_planner/v0` (plans for sets B and F written in two parts; no brief or tool log for the planning sessions in the packet); Table S4 and Methods, "Development benchmark" (context-blind GLM-4.7, 35 of 46 and 2 of 4, against GLM-5.4 with session context, 45 of 46 and 4 of 4); Table S12 and `paper_numbers.json`, prodsim (the simulated shipped configuration on E and F gives 32 of 51 exact and 80 of 110 refusals, against 28 and 83 in rule mode); `results/items_for_authors.json`, U3 (the shipped configuration was not measured).
**Concern** Five points qualify the comparison, not two. (1) "Untuned" means not iterated. The prompt is short, but it states the refusal contract and the rule against extra modules in the words of the reference rules, and its file was written after the rule planner's failure classes were on record; the packet does not name its author. That is a realistic deployment condition and a fair comparison, but it is not a naive baseline. (2) One run per set, by a session that reads the whole set at once, gives no variance and no per-request independence, and the blindness of this arm rests on instructions that are not in the evidence, unlike the set F authoring brief. (3) The development-set contrast that reverses the platform's design rationale changes the model and the session context together, and the two missing cells were not run. (4) The statement about the rule-first architecture comes from substituting the language-model planner's output on plain clarifications; the platform's own fallback prompt was never run on these sets, and the simulated configuration is better on exact planning and worse on refusals than rule mode. (5) The planner was not repaired, so the comparison says nothing about repair of a language-model planner (see R1-M1).
**Why it matters** The comparison is the paper's most striking number and the basis of its practical recommendation. As designed it supports one statement, that an untuned language model needed no item-level repair on these sets.
**Resolution test** Describe the provenance of the prompt; run the language-model planner several times independently, or per request through the API, and report the spread; add the two missing development-set cells or attribute the difference to model and context jointly; include the planning sessions' brief and tool log in the evidence; and measure the shipped configuration, or refer to it as a simulation in every sentence.

- **Minor Comments**

R1-m1 [writing-clarity]
**Severity** Minor
**Affected element** Abstract, first two sentences; Results, first section, "381 requests from 28 research papers"; Table 1, row "Source papers".
**Evidence pointer** Results and Methods (set A "was derived in the working session from six studies and a field review"; "no decision rule was fixed for set A"); `paper_numbers.json`, sets.total.papers, which is 29; Tables S5, S10 and S11, which count 29 sources.
**Issue** The abstract says the request sets were "built in isolation". Set A (23 requests from seven sources) was not, and one of its sources is a field review, so the supplement counts 29 papers where the text counts 28.
**Required correction** Reword the abstract so that set A is not covered by "built in isolation", and reconcile the count of papers with the paper-level bootstrap.

R1-m2 [reproducibility]
**Severity** Minor
**Affected element** Methods, "Request sets" (each session "ran prescribed searches in a fixed order and took the first open-access primary research article" with at least five analysis steps).
**Evidence pointer** The `_meta` field of `heldout_b_items.json` (a four-step threshold; searches 2 and 6 rephrased), of `heldout_c_items.json` (search 3 rephrased; four searches repeated after rate limits) and of `heldout_d_items.json` (search 3 rephrased; a review skipped; the fifth search not run).
**Issue** The description fits sets E and F, not sets B to D, and a reworded search is a choice made by the authoring session after seeing a result list. The briefs given to the sessions that authored sets B to E are not in the packet; only the set F brief is.
**Required correction** Describe the procedure set by set, list the deviations in the Supplementary Methods, and add the authoring briefs of sets B to E to the evidence or state that none was committed.

R1-m3 [figures-and-tables]
**Severity** Minor
**Affected element** Results, "What the rule planner gets wrong", the sentence on set F.
**Evidence pointer** Table S6, set F, iteration 4 (exact 23, extra modules only 5, part of the reference 1, refused 5, without the reference 2).
**Issue** The sentence accounts for 35 of the 36 supported requests; the one planned as part of the reference is not mentioned.
**Required correction** Add the missing category.

R1-m4 [figures-and-tables]
**Severity** Minor
**Affected element** Fig. 3b, third and fourth rows; Table S7, last two columns.
**Evidence pointer** `reference_adjudication/summary.json`, runs (the score under first labels without disputed requests equals the score under agreed labels without disputed requests in all 144 records); Methods, "Reference re-labelling" (a request is disputed when the sessions differ or the agreed label is not the first label).
**Issue** The two rows are identical by construction, so the fourth row adds nothing and the third cannot serve as a check on the second labels.
**Required correction** Say so in the legend, or replace one row by an analysis that can differ.

R1-m5 [figures-and-tables]
**Severity** Minor
**Affected element** Fig. 2b, annotation under the panel; Fig. 1a, axis title.
**Evidence pointer** `Fig2_transfer.png`, as read from the image (the annotation gives the percentage as (23 minus 10)/82 and (13 minus 4)/61, with the exact-planning terms beside them, which is a net quantity); `Fig2_transfer.svg`, text layer ("Open refusal failures fixed: 23 of 82 (28%), 13 of 61 (21%), 2 of 52 (4%), 0 of 27 (0%)"); `Fig1_protocol.svg` (axis title "Local time (UTC+8), 14 %B %Y", with an unformatted date placeholder).
**Issue** The two renderings of Figure 2 carry different annotations, the net definition in the submitted image does not match the gross percentages in the text (see R1-M3), and the Figure 1 axis title is not formatted.
**Required correction** Regenerate both figures from one source and make the annotation agree with the text.

R1-m6 [reproducibility]
**Severity** Minor
**Affected element** Results, first section ("Five versions of the rule planner were frozen (SHA-256 of the planner source ...)"); Table S8; Table 1, note.
**Evidence pointer** `BLINDING_TIMELINE.md` (for repairs 1 to 4 the hash is first recorded in a paper-repository commit and the source enters the software repository 7 to 43 minutes later, in each case after the version had first been run on a set; the hashes of repairs 2 and 3 are first recorded in commits 20771a9 and ff15395, which are the commits that bring sets C and D into the repository; the script passes a cell when the freeze is recorded no later than the set's commitment, which includes the same commit); `heldout_d_preregistration.md` (the source of repair 3 was last modified at 11:05:26, before the set D file at 11:11:40), which supports the cell but appears neither in Table S8 nor in the text.
**Issue** The set D cell for repair 3 is unqualified and sits in the strictly blind pool, although its freeze is recorded in the same commit as the set's items, which is the pattern that led the authors to qualify set B for repair 1. Treating it as qualified would change repair 3's reading from 2 of 52 to 1 of 28 and exact planning from +3 of 69 to +3 of 51, so no conclusion moves, but the criterion is not applied consistently and the supporting evidence is not shown.
**Required correction** State in the main text that for the four repairs the freeze is evidenced by a hash in a commit message and that the source was committed later; add the source time to Table S8; and say why the same-commit cases for sets C and D are treated differently from set B.

R1-m7 [writing-clarity]
**Severity** Minor
**Affected element** Methods, "Evaluation protocol and the blinding record" ("its hash was recorded at 09:17 the next day").
**Evidence pointer** `BLINDING_TIMELINE.md` (content 2026-12-04 10:22:44; hash 2026-12-14 09:17:45).
**Issue** "The next day" is the day after set A was authored, ten days after the content date.
**Required correction** Give the date.

R1-m8 [claim-moderation]
**Severity** Minor
**Affected element** Results ("Each iteration was written by an agent session in 18 to 45 minutes"); Discussion ("written and frozen within two and a half hours"); Methods, "Language-model planner" ("between 103,000 and 360,000 tokens").
**Evidence pointer** `BLINDING_TIMELINE.md` (end times of the repairs only); `llm_planner/v0` (no token record); location of the token totals not provided.
**Issue** The record holds no start time for the writing of a repair and no token count for the planning sessions. Not assessable from the supplied material.
**Required correction** Give the source of each figure or remove it.

R1-m9 [claim-moderation]
**Severity** Minor
**Affected element** Results, first section; Methods ("its readings were fixed and committed before its first run").
**Evidence pointer** `heldout_e_preregistration.md` (items and answers first read by the planner author at 11:51, after the freeze and before the run at 12:04); `heldout_f_preregistration.md` (read at 14:53; pre-registration committed at 14:59).
**Issue** For sets E and F the decision rules were committed after the planner author had read every item and reference answer, though before any planner ran on the set. This is proper for a frozen deterministic planner, but the text does not say it, and the cover letter's phrase about the reading fixed before each of the last four sets was run can be read as before the set existed.
**Required correction** State the order of events in the main text.

R1-m10 [writing-clarity]
**Severity** Minor
**Affected element** Results, per-set and pooled scores.
**Evidence pointer** Frozen item files `heldout_a_items.json` to `heldout_f_items.json` (language field) with the matching rule runs. Under the first labels over the six sets, the baseline plans 39 of 76 English requests and 24 of 63 Chinese requests exactly; the shipped planner plans 55 of 76 and 48 of 63.
**Issue** Language alternates within each paper, so pooled scores are balanced, but the baseline was weaker in Chinese and the repairs closed that gap. The text does not report results by language, although vocabulary coverage is the stated mechanism of the repairs.
**Required correction** Add a table by language to the supplement and one sentence to the Results.

R1-m11 [reproducibility]
**Severity** Minor
**Affected element** Results and Methods on set A.
**Evidence pointer** `heldout_a_items.json`, `_meta` ("round 15, 2026-12-13").
**Issue** The manuscript presents set A as the first held-out measurement of the baseline, and the file's own header refers to a fifteenth round. What the earlier rounds were, and whether they shaped the planner, the registry or the conventions of the request sets, is not stated. AUTHOR_INPUT_NEEDED.
**Required correction** Describe the earlier rounds and confirm that the baseline's content, dated 2026-12-04, was not changed in response to any of them.

R1-m12 [ethical-governance]
**Severity** Minor
**Affected element** Declarations (funding; data and code availability); cover letter (approval by all authors); Methods ("no person reviewed a set, a reference answer or an iteration before its run").
**Evidence pointer** `results/items_for_authors.json` (U1, funding statement to be completed; U2, author review and approval still needed; U3, production configuration not measured; U7, repository and image upload pending).
**Issue** The cover letter asserts approvals and the availability statement names public repositories, while the packet's own list records these items as outstanding, and the funding line is a placeholder.
**Required correction** Complete the author review and the funding statement before submission, and make the availability statements true at the time of submission.

R1-m13 [writing-clarity]
**Severity** Minor
**Affected element** Abstract, Results and the note to Table 1.
**Evidence pointer** First uses of "routed", "scaffolding", "plain clarification", "qualified", "strictly blind", "disputed" and "unresolved".
**Issue** Most of these terms are defined only in the Methods or the Supplementary Methods, after the reader has met them in the Results. The abstract is a sequence of counts and percentages and gives no statement of why the result matters outside the field.
**Required correction** Define each term at first use, and add one sentence to the abstract or the Introduction that states the consequence for benchmark practice in plain words.

- **Technical failings that need to be addressed before the case is established**

No Major Concern is marked Blocking Yes, and I found no integrity problem in the record. The narrow case, that repair of this rule planner gained 21 to 40 points on its own set and far less on the sets blind to every version, is established from the supplied evidence. The broader case is not yet established. R1-M1 decides its breadth and must be resolved by narrowing the claims or by repairing an agent. Before the pooled numbers are used as an estimate, R1-M2 (who specified sets E and F, and with what knowledge) and R1-M4 (a paired paper-level analysis) need resolution. Before the language-model comparison is used as a recommendation, R1-M5 and R1-M6 need a second model family for the key and the language-model arm, repeated runs, and a measured shipped configuration. R1-M3 changes how the lead result should be reported, not its direction.

- **Assessment against Nature-style criteria**

Originality. The protocol is standard practice from predictive modelling, and the manuscript says so. What is new is the auditable form (a blinding timeline derived from commit histories, a second labelling under one rule, a pre-specified correction of a measurement error) and the quantified contrast between repair-set and blind-set scores for a planner. The finding itself, that keyword patches do not carry and a general guard does, will surprise few readers who have maintained rule-based systems. The contrast with an untuned language model is the more arresting result and is also the less well controlled.

Scientific importance. For builders of analysis platforms the message is concrete and useful, namely that one short statement of the contract given to a language model outperformed four repair rounds, and that paper-derived plans execute while analysing another variable. For the evaluation of agents in general the evidence is a single case, produced in one day on one system, with the four repairs confounded in type, order and test set. On the present material I do not find the case for outstanding and far-reaching importance made. That is a judgement I offer cautiously, since the editors hold it.

Interdisciplinary readership. The question, whether a score on a benchmark survives repair on that benchmark, is of wide interest, and a reader outside microbiology can follow the protocol. The evidence is specific to one platform and one catalogue, and the sections on paper-derived plans and entity resolution will mainly reach bioinformatics platform builders.

Technical soundness. The numbers reproduce, the blinding record is explicit, the qualified cells are handled as the authors promise, and the correction of the environment is a model of how to handle such an error. The weaknesses are inferential rather than computational (R1-M1 to R1-M6).

Readability for nonspecialists. This is the weakest axis. The abstract is a list of counts. The Results use "routed", "scaffolding", "plain clarification", "qualified" and "strictly blind" before defining them, and nearly every sentence carries numerators and denominators. The note to Table 1 needs several readings. A reader who is not already invested in agent benchmarks will not see from the first page why the result matters.

- **Recommendation posture**

Promising, with an unusually honest record, but the broad case remains underdeveloped. I would be supportive of the protocol and of the narrow descriptive result if R1-M1 to R1-M6 are resolved, by analysis and claim moderation where that suffices and by a second model family, repeated runs and a measured shipped configuration where it does not. The general statement about analysis agents in the abstract and the cover letter is, as the manuscript stands, not established from the provided evidence.
