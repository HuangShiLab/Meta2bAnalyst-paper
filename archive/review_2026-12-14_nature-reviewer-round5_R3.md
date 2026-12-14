Reviewer 3

- **Overall assessment**

  The manuscript takes one evaluation discipline (freeze and hash each planner version, write the next request set in isolation, commit it before the first run, fix the decision rule, run once) and applies it to five versions of the rule-based planner of Meta2bAnalyst. Each of four repairs raised refusal accuracy by 21 to 40 points on the set that inspired it. On sets blind to both versions the repairs fixed 28%, 21%, 4% and 0% of the open refusal failures, and together they took the planner from 20 to 28 of 51 supported requests planned exactly and from 64 to 83 of 110 refused on the two sets blind to every version. Re-labelling every request under one written rule left the ordering unchanged. An untuned language model with the same catalogue planned 48 of 51. Three short sections then audit the platform itself and report results that go against the authors' earlier claims.

  I checked the quoted numbers against the frozen files and re-tabulated the per-item tables of sets E and F. Every count that I checked in the abstract, Results, Table 1 and Table 2 agrees with the frozen evidence. This holds for the pooled results (20/51 and 64/110 to 28/51 and 83/110), the transfer counts (23 of 82, 13 of 61, 2 of 52, 0 of 27), the re-labelling agreement (366 of 381, 45 changed, 18 unresolved, 63 disputed), the probes (38 of 433, 14 of 22) and the coverage audit (14, 30 and 117 of 161). The discrepancies I found are few and specific (R3-m1, R3-m2, R3-m3, R3-m9, R3-m10, R3-m11). The limits are reported more fully than in most benchmark papers, and the two label sets, the pre-specified correction rule and the commit-derived timeline make the record checkable.

  My concerns are about what the record can carry, not about whether the counts are right. The central result is established for one rule-based planner while the paper is framed as being about analysis agents (R3-M1). The numbers that head the abstract are not the pre-specified endpoint (R3-M2). The abstract and title describe a cleaner record than the one the authors themselves report (R3-M3). The reference answers carry uncertainty flags that the main text never counts, and no domain expert has checked them (R3-M4). The language-model comparison, which supplies the abstract's last sentence, rests on one model run once and is scored against labels written by the same model family (R3-M5). The text is hard to follow for a reader outside the platform (R3-M6). The platform audits use denominators that the reader cannot calibrate (R3-M7).

  Supported by the packet. The in-distribution gains, the blind transfer counts, the pooled estimates on sets E and F, the status of every cell in the blinding timeline, the reproduction of 19 cells after the environment correction, and the ordering of the repairs under both label sets.

  Weak. The generality of the lesson beyond a rule planner; the validity of the reference answers, which exist in two versions produced by language-model sessions only; the language-model arm; the calibration of the three platform audits.

  Not assessable from the packet. Whether any person has reviewed the sets, the reference answers or the text (items U2 and U5 in results/items_for_authors.json). The commit histories themselves, which I take from results/planner_benchmark/BLINDING_TIMELINE.md and blinding_timeline.json. The change logs that trace each repair to named items. The check script behind results/claim_checks.json, of which only its output is in the packet. The run-to-run variance of the language-model planner. The public repositories named in the data availability statement.

  No grounded concern at blocking level. The title claim, read as a descriptive statement about this planner, stands on the pre-specified endpoint under two label sets. None of the deferred items blocks that claim. Two of them bear on claims the abstract and Discussion make now. U4 (a second model) and U5 (domain-expert labelling) are needed before the language-model result can be stated without qualification, and U3 (the shipped configuration measured with its own fallback prompt) is needed before any statement about the platform as users run it. U2 (author review and approval) is a condition of submission rather than a scientific objection, and it matters here more than usual because no person reviewed a set, a reference answer or an iteration before its run.

  Format. The abstract is 150 words (at the limit). The main text from Introduction to Discussion is about 4,700 words (within 5,000). There are six display items (at the limit) and 30 references. Methods follow the main text and contain a statement of language-model use. The funding statement is a placeholder.

  Assessment boundary. This report is based on the packet only. I did not run code, did not open the software repository, and judged the figures from the supplied renders (100 dpi rasters) and the text layers of the vector versions.

- **Who would be interested in the results, and why**

  People who build or evaluate language-model agents for data analysis, because the paper shows concretely what a score on a repaired benchmark does and does not predict about the next set of real requests, and gives a cheap procedure for producing the missing number. People who design tool planners, because the paper reports that an untuned model with a one-line catalogue and the session context planned 48 of 51 supported requests where the repaired rule planner planned 28 of 51, and because that result sets the agenda for deciding whether a rule layer is worth maintaining. People who build paper-to-workflow systems, because the replay shows that a plan taken from a Methods section can execute to completion while analysing a different variable from the one the paper used. Microbiome and metabolomics researchers who want to reuse published analyses, and readers concerned with how agent benchmarks and pre-registrations should be conducted when the benchmark, the labels and the manuscript are all drafted with language models.

- **Major strengths**

  - The record can be checked rather than trusted. Planner versions are hashed, the blinding status of every cell is derived by script from two commit histories, the two imperfect cells are marked and excluded from the primary reading, and the decision to re-run six cells was written down before the re-run with the first files kept.
  - The reference answers are treated as an instrument with error. Every request was labelled again under one written rule by two sessions blind to the first labels and to every planner, the disputed requests are listed, and every frozen run was re-scored. The ordering survived.
  - The planner is deterministic, so the measurement has no run-to-run variance and each gain and loss can be traced to a named request. This is what makes the paper's comparison cleaner than most agent evaluations.
  - The authors report results against their own earlier claims, with counts. The paper-to-plan route, the cross-study behaviour of the entity resolver and the validation status of the module library are stated as limits, not buried.
  - The protocol is cheap (the four iterations were written and frozen within about two and a half hours) and can be adopted by other groups without new infrastructure.

- **Major Concerns**

  - **Concern ID** R3-M1 [novelty-significance]
    - **Severity** Major
    - **Blocking** No
    - **Axis** novelty-significance (primary); interdisciplinary readership (secondary)
    - **Claim pointer** Title, "Benchmark repair of an analysis planner transfers unevenly to unseen studies"; Introduction, "The paper's advance is that protocol and what it showed"; Abstract, "Analysis agents are judged on benchmarks they were repaired on."
    - **Evidence pointer** Abstract and Methods, "Planner and planner versions" (a rule planner that routes a request over a vocabulary taken from the registry); Discussion, first paragraph ("The protocol is ordinary practice from predictive modelling"); Limits ("One rule planner of one catalogue was repaired; the language-model planner is one model with one generic prompt"); Introduction, sentences citing refs. 1 to 5; Table 1 (the language-model planner is blind on every set and was never repaired).
    - **Concern** The manuscript's own account makes two things clear. The protocol is not new, and imperfect transfer under distribution shift is what the cited work leads a reader to expect. What is new is a careful, time-stamped demonstration on one deterministic rule-based planner, with a quantitative description (28%, 21%, 4%, 0%) that is specific to that planner and to four repairs written in one session. The Introduction frames the problem as one of analysis agents and cites benchmarks of language-model agents, but the language-model planner of this paper was run once without any repair. Repair transfer for the class of agent that the cited literature concerns is therefore not measured. For a rule system a repair is a rule added by the session that later chooses the search topics, and the transfer of such a rule to new papers is a narrower phenomenon than the transfer of a prompt or fine-tuning repair in a model.
    - **Why it matters** The broad readership case rests on the generality of the lesson. The title's indefinite "an analysis planner" and the abstract's first sentence promise more than one rule planner of one catalogue can carry, and the Discussion does not say what the lesson is for an agent whose repair is not a rule.
    - **Resolution test** Either add an arm in which the language-model planner is repaired on one set and run once on sets blind to that repair (the protocol is already in place), or narrow the title, abstract and Introduction to rule-based planners and state that repair transfer in language-model agents is an open question that the protocol could answer. In either case, cite the practice that the Discussion calls ordinary, so that a reader can see what is inherited and what is contributed.

  - **Concern ID** R3-M2 [experimental-design]
    - **Severity** Major
    - **Blocking** No
    - **Axis** experimental-design (primary); claim-moderation (secondary)
    - **Claim pointer** Abstract, "On sets blind to both versions the four repairs fixed 28%, 21%, 4% and 0% of the refusal failures that were open"; Results, "The decision rules fixed before each set's first run give the same reading in fewer words."
    - **Evidence pointer** results/planner_benchmark/heldout_c_preregistration.md, heldout_d_preregistration.md, heldout_e_preregistration.md and heldout_f_preregistration.md, sections "Pre-specified reading" and "Pre-specified readings" (the endpoints are refusals correct and exact module sets, the criterion is "transferred without loss", and the phrase "open failures" occurs in none of the four files); results/paper_numbers.json, transfer_first (strictly blind pools of 82, 61, 52 and 27 open failures on sets C to F, D to F, D to F and E to F, of which 23, 13, 2 and 0 were fixed); Results, paragraph on the decision rules (iteration 2 on set C and iteration 3 on set D met the rule, iteration 4 on set E failed it, the pooled repairs on set F met it); Table S9c.
    - **Concern** The numbers that head the abstract are not the pre-specified endpoint. They are a derived quantity fixed after the runs. Each has a different denominator and a different collection of studies, so the sequence is not a like-for-like comparison and cannot be read as a trend. The pre-specified readings differ in appearance. Three of the four blind transfer tests met their rule (iteration 2 on set C, iteration 3 on set D, the pooled repairs on set F) and one failed (iteration 4 on set E), because the rule counts a net gain of one refusal as a transfer. The manuscript reports both readings but leads with the post hoc sequence and calls the two the same. The abstract also says "blind to both versions" while quoting the strictly blind values (with the two qualified cells the first two repairs read 27% and 20%).
    - **Why it matters** The paper's message is that decision rules should be fixed before the run. A reader who then finds the headline metric outside the pre-registrations has reason to discount the discipline being demonstrated. The qualitative conclusion does not depend on it (on the pre-specified endpoint, refusals correct on the strictly blind sets, the repairs gained and lost 23 and 10, 13 and 4, 2 and 0, and 0 and 0), but the reader should be shown that directly.
    - **Resolution test** Report the pre-specified readings first and label the open-failure fraction as post hoc. Put the four repairs on one common basis (each version against the baseline on sets E and F, where exact planning reads 20, 19, 25, 28 and 28 of 51 in Table S9c) and remove wording that invites a trend reading.

  - **Concern ID** R3-M3 [claim-moderation]
    - **Severity** Major
    - **Blocking** No
    - **Axis** claim-moderation (primary); writing-clarity (secondary)
    - **Claim pointer** Abstract, "ran each once on request sets built in isolation from the Methods sections of 28 papers (381 requests) and committed before the first run"; title, "blind, run-once tests"; Abstract, last sentence ("A language model with the same catalogue, untuned and run once, planned 48 of 51").
    - **Evidence pointer** Results, first section, third paragraph ("The record has limits"); results/planner_benchmark/BLINDING_TIMELINE.md (the items of set A and its first run are the same commit 0bb14be; the hash of iteration 1 is first recorded in commit 7903c73 at the same time as its first run on set B); results/planner_benchmark/MEASUREMENT_ENVIRONMENT_CORRECTION.md (six cells re-run, two of them changed on one request); results/planner_benchmark/heldout_a_items.json, _meta (two requests anchored on method names whose provenance is a 2025 field review); Methods, "Use of large language models and cost metering"; Methods, "Evaluation protocol and the blinding record" ("no person reviewed a set, a reference answer or an iteration before its run"); results/items_for_authors.json, U2 and U4.
    - **Concern** The abstract and title describe an idealised record. Set A (23 requests) was written in the planner author's working session, and two of its requests do not come from a Methods section. Six cells were run twice, after a correction, and two of them changed. For set A and for iteration 1 on set B the commit that holds the item file or the hash also holds the run, so "committed before the first run" is not evidenced for them. The Results state all of this, which is to the authors' credit, but a reader of the abstract alone is told none of it. The abstract also leaves out two facts needed to read every number in it. The sets, the reference answers, the repairs and the re-labelling were produced by language-model agent sessions of one family, and the language model of the last sentence is one model run once per set, scored against reference answers written by the same model family.
    - **Why it matters** The abstract is the part of a paper that is read most and carried furthest. For a paper whose subject is how benchmark scores mislead, an abstract that is cleaner than the record weakens its own point, and an unqualified single-run language-model result placed last is the sentence most likely to be repeated.
    - **Resolution test** Rewrite the abstract so that each statement carries its qualification in a few words (five of six sets built in isolation; one run per cell after a pre-specified correction of six cells; labels and repairs written by language-model sessions; the language-model result from one model and one run). Either qualify "blind, run-once" in the title or define the exceptions in the abstract.

  - **Concern ID** R3-M4 [experimental-design]
    - **Severity** Major
    - **Blocking** No
    - **Axis** experimental-design (primary); data-resource-quality (secondary)
    - **Claim pointer** Results, "The two sessions agreed on 366 of 381 decisions"; Discussion, "the ordering was unchanged"; Methods, "Reference re-labelling" (each session wrote "a debatable flag").
    - **Evidence pointer** Table S14 (Debatable column 13, 39, 10, 22, 15 and 34 for sets A to F; kappa between a session and the first labels 0.465 and 0.416 on sets A and B); results/planner_benchmark/reference_adjudication/summary.json (n_debatable by set; by my count 97 of the 139 first-label supported requests and 31 of the 51 on sets E and F carry the flag from at least one session); results/planner_benchmark/reference_adjudication/RULE.md ("An item is debatable when the rule leaves room for a different decision"); Tables S19 and S20; results/items_for_authors.json, U5.
    - **Concern** The reference answers are the instrument, and the manuscript does not say how often the instrument's own operators marked a reading as uncertain. 133 of 381 requests (35%) are flagged debatable, including 70% of the supported requests whose exact match carries the secondary endpoint and 61% of the 51 supported requests on the sets blind to every version. The main text defines the flag but never counts it. The sensitivity analysis removes only the 63 disputed requests (those on which the sessions differ, or on which the agreed label differs from the first), not the debatable requests on which the sessions agree. Agreement between the re-labelling and the first labels is moderate at best on sets A and B. All labels of both kinds were written by language-model sessions, and labelling by domain experts is listed as still to be supplied (U5). I re-tabulated Tables S19 and S20 with the flags. On the 20 supported requests of sets E and F that neither session flagged, the baseline, the shipped planner and the language model planned 9, 14 and 20 exactly, and refused 56, 74 and 90 of 92. The ordering therefore does not depend on the flagged requests. That result favours the authors, and the reader cannot see it.
    - **Why it matters** A third of the instrument's readings are uncertain by the judgement of its own operators, and the counts most quoted (20 to 28 of 51, and 48 of 51) are computed mostly over such requests. The primary endpoint is on firmer ground (36 of the 242 refusal requests are flagged), and the manuscript should let the reader see the difference. Reporting the flags, and the sensitivity to them, is what separates a robust ordering from an artefact of conventions shared by one model family.
    - **Resolution test** Report the debatable counts in the main text, by set and by label type. Add the analysis without debatable requests to Fig. 3b and Table S7. Have microbiome and metabolomics researchers who are not language-model sessions label at least the disputed and debatable requests of sets E and F, and report agreement with the agreed labels (U5). If that cannot be done before submission, say so in the abstract and in the Limits.

  - **Concern ID** R3-M5 [experimental-design]
    - **Severity** Major
    - **Blocking** No
    - **Axis** experimental-design (primary); claim-moderation (secondary)
    - **Claim pointer** Abstract, last sentence; Discussion, "A planner of another kind did not need repair"; Discussion, "The rule-first planner is its weakest component, and the simulated shipped configuration stays near it."
    - **Evidence pointer** Results, "Two limits qualify this comparison"; Methods, "Language-model planner" (agent sessions of GLM-5.4 with file tools, one run per set, one session restarted, tokens not metered per request, 103,000 to 360,000 tokens per set); Methods, "Production-like configuration, simulated" (the platform's fallback prompt was not run on these sets); Limits ("its variance is unknown"; "The shipped configuration with its own fallback prompt was not measured"); Table 1, set B (language model 23 of 40 under the first labels, shipped rule planner 33 of 40); Table S29 (about 2,500 tokens per fallback call); results/items_for_authors.json, U3 and U4.
    - **Concern** One model, one prompt, one run per set and no estimate of variance support the sentence that closes the abstract and the claim that a planner of another kind "did not need repair". The model was never repaired, so whether repair would help it is untested. It is scored against reference answers written by sessions of the same model family from the same catalogue text. It also differs from the rule planner in more than kind, since it ran as an agent session with file tools, at several thousand tokens per request against about 2,500 per call for the platform's one-call fallback. The configuration that users of the platform run was not measured on the blind sets (U3), and no second model was run (U4). The text gives the sets E and F result and the six-set total but not the single-set results for A to D, where the model planned 14 of 18, 23 of 40, 10 of 12 and 16 of 18.
    - **Why it matters** This comparison has the most immediate practical meaning for a methods readership, since it bears on whether a rule planner should be built at all, and it is the least supported part of the paper. If part of the advantage is convention shared between the labeller and the planner, the practical conclusion changes.
    - **Resolution test** Repeat the language-model arm with at least one other model family and with repeated runs, and have the reference answers checked by a different model family or by domain experts (U4, U5). Run the shipped configuration with its own fallback prompt on sets E and F (U3). Until then, qualify the abstract, replace "did not need repair" with what was observed, and give the per-set results in the text.

  - **Concern ID** R3-M6 [writing-clarity]
    - **Severity** Major
    - **Blocking** No
    - **Axis** writing-clarity (primary); interdisciplinary readership (secondary)
    - **Claim pointer** The Results section as a whole, in particular the terms "refusal accuracy", "supported request", "planned exactly", "plain clarification", "default pipeline", "scaffolding steps" and "over-plans".
    - **Evidence pointer** Abstract and Introduction (first uses of refusal, exact planning and supported request, none defined); Results, sections "Repair raised the score on its own set" and "What the rule planner gets wrong" (clarification, default pipeline, scaffolding, over-plan, routed request and plain clarification first used without definition; the scoring definitions are in Methods, "Analysis", and SM1); Results, first section, third paragraph (eight sentences, each a separate qualification); main text (the model is not named, and "GLM" occurs only in the Methods); Table 2 (not cited anywhere in the text); Fig. 1b (the same cells as Table 1); Fig. 3c and Fig. 4d (not cited in the text); Results, "Modules and their validation status" (45 of 66 modules not compared with reference software); word counts (Results about 3,300 of about 4,700 words; the three platform sections about 880 words).
    - **Concern** A reader who did not build the platform cannot tell from the main text what was scored. "Planned exactly" means that the planned set of catalogue modules equals a reference set. It does not mean that the analysis is correct, and 45 of the 66 modules have not been compared with reference software. "Refusal" means that the planner returns a request for clarification, and 242 of the 381 requests are to be refused because most Methods text lies before a feature table, so the primary endpoint is largely a test of declining upstream work. Neither is explained before the numbers begin. The text then asks the reader to track six sets, five versions, three planners, two label sets, three cell statuses, four plan replays and eight schemas, with several numbers to a sentence. The platform audits interrupt the protocol study and use different methods. Two of the six display items (Fig. 1b and Table 1) show the same matrix, and a third (Table 2) is never called out.
    - **Why it matters** Readability is the condition on which an interdisciplinary lesson can be received. As written, the paper can be checked item by item by its authors but not read for its message by a methods reader who works on other kinds of data. The ambiguity of "exact" in particular changes what a reader takes the language-model result to mean.
    - **Resolution test** Add one early paragraph stating what a planner is asked to do, what plan, refuse and exact mean, what fraction of requests are refusals and why, and that exact is agreement with a reference answer rather than a correct analysis. Define each operational term at first use and name the model in the main text. Consolidate the display items (merge Fig. 1b into Table 1, cite or absorb Table 2, merge Fig. 2c with Fig. 2e). Move the per-request decomposition of sets E and F and the detail of the three platform audits to the Supplement, keeping one paragraph of consequences in the main text, and bring the debatable counts and the per-set language-model results into the main text.

  - **Concern ID** R3-M7 [claim-moderation]
    - **Severity** Major
    - **Blocking** No
    - **Axis** claim-moderation (primary); experimental-design (secondary)
    - **Claim pointer** Introduction, "an audit found that 14 of 161 analyses in the four Methods sections were planned with the paper's parameters"; Results, "Executed is not reconstructed"; Table 2, rows "Paper-to-plan" and "Entity resolution".
    - **Evidence pointer** results/paper_plan_provenance/coverage_summary.json (per paper 2 of 19, 2 of 49, 0 of 40 and 10 of 53 planned with the paper's parameters; for the Lloyd-Price paper the first 23 of the 49 analyses are described in the audit's own notes as read-level or spectra-level processing, annotation, assembly, variant calling or profiling, or as data types the platform does not accept, and 41 are "not planned"); results/planner_benchmark/reference_adjudication/RULE.md, part (c) (work before an abundance table is always a refusal); Results, same section (plans generated by a hosted model `moonshot-v1-8k`, no record for the fourth plan; four isolated audit sessions); Methods, "Paper-derived plans" (the bundled cohort is from one of the authors' publications, and that publication is one of the four audited papers); Table S25 (4 of the 16 identical-name false hits are `race` to `race` and `Position` to `Position`); results/items_for_authors.json, U9 and U11.
    - **Concern** The platform numbers that recur in the Introduction, Results, Discussion and cover letter are stated with denominators that the reader cannot calibrate. "14 of 161" pools analyses that the platform's own contract excludes (everything before an abundance table) with analysis-level work, and it averages four papers whose results differ widely (10 of 53 for one paper, 0 of 40 for another). The plans audited were generated by a different model from every later platform call, and the audits were made by language-model sessions under a rule fixed in advance, with no human reconstruction of a Methods section for comparison (U11). One of the four papers is an author's own publication whose data are bundled with the platform (U9). In the probe result, 4 of the 16 identical-name false hits are same-named columns that may well be true counterparts but fall outside the three equivalence classes fixed in advance; the text accounts for the other 12 and is silent on these.
    - **Why it matters** These audits are offered as the honest limits of the platform, which is welcome. A limit stated with a denominator that includes work the platform never claimed to do neither informs a reader who wants to reuse published analyses nor tells the authors what to repair next. The proportionality of a limit is part of its accuracy.
    - **Resolution test** Split the 161 analyses into work before an abundance table and analysis-level work, using the same rule as for the request sets, and report coverage for the analysis-level analyses that name methods catalogue modules could carry. State the generating model as a limit of the audit. Add a single human reconstruction of one Methods section (U11), or say that the audit has no human comparator. Disclose the cohort and paper provenance in the Results (U9), and say what the four remaining identical-name hits are.

- **Minor Comments**

  - **Concern ID** R3-m1 [figures-and-tables]
    - **Severity** Minor
    - **Axis** figures-and-tables
    - **Affected element** Fig. 3b
    - **Evidence pointer** figures/submission/Fig3_relabel.png (and the vector version), panel b; Table S7; figures/src/make_fig3_relabel_v5.py, lines 25 to 27 and 69 to 88
    - **Issue** The row labels of panel b are in the reverse order of the rows. The row labelled "agreed labels, without the disputed requests" carries 20/51, 19/51, 25/51, 28/51 and 48/51, and 64/110 to 98/110, which are the first-label totals for all requests of sets E and F. The row labelled "first labels" carries 15/42 to 41/42 and 62/104 to 97/104, which are the values without the disputed requests. Per Table S7 the agreed-label values without disputed requests are 24/42 and 81/104 for the shipped planner and 41/42 and 97/104 for the language model. The text is right; the figure is not, and the text and the figure disagree.
    - **Required correction** Relabel the four rows (first labels; labels agreed by both sessions; first labels without the disputed requests; agreed labels without the disputed requests) or reverse the row order, regenerate, and check each cell against Table S7.

  - **Concern ID** R3-m2 [figures-and-tables]
    - **Severity** Minor
    - **Axis** figures-and-tables
    - **Affected element** Fig. 4a, first bar
    - **Evidence pointer** figures/submission/Fig4_plans_entities.png, panel a (the bar for "The cohort's own paper (Huang 2021), 11 steps" totals 3); results/paper_plan_provenance/entities_table.json (10 named values for that run, 7 of them in the alias, colour-variable and first-formula-term tiers); figures/src/make_fig4_plans_entities_v5.py, lines 28 to 32 (no tier for those three kinds)
    - **Issue** The legend states that "attached by name" includes alias, colour variable and first formula term, but those values are not drawn. The bar shows 3 of the 10 values the plan names, which understates how much the executor rewrote the paper's own plan.
    - **Required correction** Map the three omitted tiers into the "attached by name" category, or add them, so that the bar totals 10.

  - **Concern ID** R3-m3 [reproducibility]
    - **Severity** Minor
    - **Axis** reproducibility
    - **Affected element** Methods, "Use of large language models and cost metering"; cover letter, paragraph beginning "We think the work will interest readers"
    - **Evidence pointer** Manuscript ("167 report-polishing calls"); results/llm_usage_summary.json (`write_paper_polish`, 107 calls); Table S29 (107); results/claim_checks.json (36 checks, each a list of strings that occur in the text; this count is not among them)
    - **Issue** The number of report-polishing calls in the text does not match the frozen summary or the Supplementary Table. The cover letter states that every number in the paper is recomputed from frozen evidence; the packet shows 36 string checks, and this number shows that at least one quoted figure is outside them.
    - **Required correction** Correct the count, and limit the cover-letter statement to the numbers that are checked.

  - **Concern ID** R3-m4 [figures-and-tables]
    - **Severity** Minor
    - **Axis** figures-and-tables
    - **Affected element** All four main figures
    - **Evidence pointer** figures/submission (PNG and TIFF files 730 to 861 pixels wide at 6.5 inches, 100 dpi); figures/submission/Fig1_protocol.svg (x-axis label of panel a reads "Local time (UTC+8), 14 %B %Y", with an unformatted placeholder); figures/src/make_fig2_transfer_v5.py (annotations at 5.2 pt)
    - **Issue** The supplied figures cannot be read at their smallest text. The grey counts under the points of Fig. 2c and 2e, the table in Fig. 4c and the bar labels in Fig. 3c are illegible in the supplied renders, and one axis label carries a formatting placeholder.
    - **Required correction** Supply vector figures or rasters of at least 600 dpi, set no text below about 7 pt, and fix the axis label.

  - **Concern ID** R3-m5 [writing-clarity]
    - **Severity** Minor
    - **Axis** writing-clarity
    - **Affected element** Callouts of display items and Supplementary items; the "Supplementary information" statement
    - **Evidence pointer** Manuscript text (Table 2 is not cited; Fig. 3c and Fig. 4d are not cited; Supplementary Tables S3, S5, S9, S10, S11, S15 to S20 and S28 to S34 and both Supplementary Figures are not cited by number from the main text; the Results refer to "the per-paper table" without a number); the statement that the Supplementary Information contains Supplementary Methods and Supplementary Tables S1 to S34 omits the two Supplementary Figures
    - **Issue** Several items that carry evidence a reader needs (the transfer matrix, the like-for-like pools, the per-paper view and every per-request table) are not signposted, and two display items duplicate each other while a third is never called out.
    - **Required correction** Cite every display item and every Supplementary item at first use, name the per-paper table, merge Fig. 1b into Table 1, and mention the Supplementary Figures in the statement.

  - **Concern ID** R3-m6 [figures-and-tables]
    - **Severity** Minor
    - **Axis** figures-and-tables
    - **Affected element** Figure legends
    - **Evidence pointer** Legends of Fig. 2, Fig. 3 and Fig. 4
    - **Issue** The legends are not self-contained. That of Fig. 2 uses "blind", "strictly blind" and "qualified cells" without definition and gives no sample size or number of papers. Fig. 4d has two sub-panels under one letter. Fig. 4c is a table set as a figure at about 5 pt and duplicates Table S24.
    - **Required correction** Define the terms in the legends and give the counts of requests and papers for each panel. Letter the sub-panels of Fig. 4d, and consider moving panel c to the Supplement.

  - **Concern ID** R3-m7 [claim-moderation]
    - **Severity** Minor
    - **Axis** claim-moderation
    - **Affected element** Discussion, fourth paragraph
    - **Evidence pointer** results/paper_plan_provenance/own_data_comparison.json and Table S24 (the second statement failed on an unresolved subject column; the third and fourth differ in model or construct); Methods, "System architecture" (the web interface shows a plan "with every correction the executor will make, and executes only on confirmation"; the one-call endpoint plans and executes in one request)
    - **Issue** "The entity resolver's role-synonym tier is the mechanism behind both" is not supported for the own-data disagreements, which the authors attribute to the statistical model and the construct. The phrase "silently analyses another variable" sits uneasily with the statement that the web interface shows every correction before confirmation.
    - **Required correction** Restrict the mechanism claim to the cross-study substitutions, and state where corrections are shown to the user and where they are not.

  - **Concern ID** R3-m8 [writing-clarity]
    - **Severity** Minor
    - **Axis** writing-clarity
    - **Affected element** Results, "Executed is not reconstructed", sentence beginning "Two agree with the platform's result"
    - **Evidence pointer** results/paper_plan_provenance/own_data_comparison.json, S2 (the plan as generated returned an error; the corrected run gives R2 of 0.0116 and P of 0.419); Table S24; Fig. 4c ("agrees on effect size")
    - **Issue** The sentence counts the 1% of Bray-Curtis variation as a result of the platform. The platform's step failed, the value comes from a corrected run with the participant column named by hand, and its P value of 0.42 does not reproduce the significance the paper reports.
    - **Required correction** Say in the Results that the plan's step failed and that the agreement is with the corrected run, on effect size only.

  - **Concern ID** R3-m9 [writing-clarity]
    - **Severity** Minor
    - **Axis** writing-clarity
    - **Affected element** Methods, "Evaluation protocol and the blinding record", sentence on the baseline hash
    - **Evidence pointer** results/planner_benchmark/BLINDING_TIMELINE.md (the baseline hash was first recorded in the paper repository on 2026-12-14 at 09:17:45, ten days after the content date of 2026-12-04 and the day after set A was measured)
    - **Issue** The sentence "its hash was recorded at 09:17 the next day" is ambiguous and, read against the content date, wrong. In a paper about timelines the dates should be exact.
    - **Required correction** Give the date.

  - **Concern ID** R3-m10 [writing-clarity]
    - **Severity** Minor
    - **Axis** writing-clarity
    - **Affected element** Abstract and Results, count of source papers; Table 1 and Table S5, row of source papers
    - **Evidence pointer** Abstract ("28 papers"); Results ("28 research papers"); Table 1 and Table S5 (7 sources for set A, which sum to 29); results/paper_numbers.json (sets.total.papers, 29); Methods ("six studies and a field review"); results/planner_benchmark/heldout_a_items.json, _meta (two method-anchored requests with a field review as provenance)
    - **Issue** The count is reconcilable (28 research papers and one field review) but the reader has to reconstruct it, and two requests of set A are not derived from a Methods section.
    - **Required correction** State "28 research papers and one field review" and note the two anchored requests.

  - **Concern ID** R3-m11 [data-resource-quality]
    - **Severity** Minor
    - **Axis** data-resource-quality
    - **Affected element** Table S31; Table S34
    - **Evidence pointer** Table S31 (49 executed, 7 failed, 4 cascade-skipped) against Table S21 and the Results (50 of 60 completed, 6 step errors, 4 not reached); Table S34 (figures for MetaboT, a system that the reference list does not cite); Supplementary Methods (neither table is referenced)
    - **Issue** One Supplementary table reports an earlier run and conflicts with the replayed record; another quotes numbers from an uncited source.
    - **Required correction** Remove or date the stale table, and cite the source of the comparison figures or remove them.

  - **Concern ID** R3-m12 [writing-clarity]
    - **Severity** Minor
    - **Axis** writing-clarity
    - **Affected element** Introduction, third paragraph; Results, "Executed is not reconstructed", first paragraph; Methods, "Tests, regression and acceptance"
    - **Evidence pointer** Manuscript ("Two checks did not support claims we had made for it"; "We had reported that plans from four papers executed 49 of 60 steps"; two consecutive sentences in the Methods repeat the browser-level result); results/items_for_authors.json, U12 (no preprint exists)
    - **Issue** The earlier claims are not located, so a reader cannot tell whether a published statement is being corrected. One result is stated twice in successive sentences.
    - **Required correction** Say where the earlier claims were made, and delete the duplicate sentence.

  - **Concern ID** R3-m13 [writing-clarity]
    - **Severity** Minor
    - **Axis** writing-clarity
    - **Affected element** Cover letter; Declarations
    - **Evidence pointer** Cover letter ("six request sets built in isolation"; a suggested reviewer justified by Biomni, which the manuscript does not cite; "all authors have approved its submission"); manuscript (Funding placeholder); results/items_for_authors.json, U1, U2, U6, U7 and U8
    - **Issue** The cover letter repeats the abstract's statement that all six sets were built in isolation. It asserts author approval while U2 lists author review as outstanding, names a system that the manuscript does not discuss, and the funding statement and the citations for the 2bRAD tools are missing.
    - **Required correction** Align the cover letter with the record, complete the funding statement and the citations, and submit only a text that both authors have read and approved.

- **Technical failings that need to be addressed before the case is established**

  None at Blocking level. The title claim, read as a descriptive statement about this planner, is supported by the pre-specified endpoint under two label sets. R3-M2 and R3-M4 come closest to bearing on it, because a paper about measurement hygiene should not headline a post hoc metric or leave the uncertainty of its instrument uncounted, and both can be closed by re-reporting from the frozen files plus one labelling exercise (U5). The language-model claim in the abstract and the Discussion needs R3-M5 (U3, U4) or moderation. R3-M1, R3-M3, R3-M6 and R3-M7 are matters of scope, accuracy and proportion that need revision rather than new measurement. R3-m1, R3-m2 and R3-m3 are factual errors in two figures and one Methods count, and should be corrected in any version.

- **Assessment against Nature-style criteria**

  - Originality. The protocol is presented, correctly, as borrowed. What is original is the combination of a hashed and commit-derived blinding record for an analysis planner, a complete re-labelling under one written rule, and a per-request account of what each repair carried. The negative platform observations (plans from Methods sections executing on another variable; role-synonym attachments across studies) are original and useful. The quantitative transfer result is original for this planner and is not shown to be general.
  - Scientific importance. The work is of clear importance to the platform's users and of real use to anyone who evaluates planners and agents, because it supplies a procedure and a concrete warning. The results with the widest potential reach (an untuned model with a catalogue and the session context planning far better than a repaired rule planner; executed plans analysing a different variable) rest on one run of one model and on four papers.
  - Interdisciplinary readership. The potential readership is wide, from agent benchmarking to workflow systems to researchers who want to reuse published analyses. The present text assumes familiarity with the platform and with microbiome methods, and the abstract does not explain what a refusal or an exact plan is.
  - Technical soundness. The core counts are reproducible from the frozen files, which I confirmed for the numbers listed above. The weaknesses are in the provenance and uncertainty of the reference answers, the post hoc headline metric, the single-run language-model arm, the uncalibrated platform audits, and the errors noted in R3-m1 to R3-m3.
  - Readability for non-specialists. Weak. The operational vocabulary is not introduced, the density of numbers is high, the platform audits interrupt the main argument, and the figures do not carry the argument without the text.

- **Recommendation posture**

  The record deserves to be published in some form, and the candour of the report is exemplary. As a broad-interest methods paper the case is underdeveloped rather than disproved. I would be supportive of a substantially revised manuscript in which the title, abstract and Introduction state the scope that was measured; the pre-specified readings are reported first and the post hoc metric is labelled; the debatable flags and the sensitivity to them are reported and the reference answers are checked by domain experts; the language-model comparison is either strengthened or moderated to a single-run observation; and the platform audits are given calibrated denominators while the main text is restructured for readers outside the platform. Whether the result then carries the weight expected of a Nature Methods Article is a judgement I leave to the editors. On the present text I cannot say that it does.
