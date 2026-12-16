# Reviewer 2 report, round 6 (methods and statistics)

- **Manuscript** `manuscript/meta2banalyst_manuscript_numbered.md` (built 2026-12-16)
- **Role** Reviewer 2 of 3, assigned methods and statistics
- **Evidence consulted** `results/paper_numbers.json`, `results/planner_benchmark/transfer_analysis.json`, `results/planner_benchmark/blinding_timeline.json`, `results/planner_benchmark/heldout_gh_preregistration.md`, `results/planner_benchmark/llm_planner/RUN_MODELS.json`, `V1_RUNS_NOTE.md`, `REPEAT_RUNS_NOTE.md`, `results/session_ledger.json`, `results/claim_checks.json`, `results/literal_numerals.json` with `results/literal_numerals_allowlist.json`, `manuscript/SUPPLEMENTARY_INFORMATION.md`, and the paper repository commit log
- **Date** 2026-12-16

## Summary

The statistical design is more defensible than most benchmark papers I review, and most of it reproduces exactly from the frozen evidence. I re-derived every cell of Table 1 against `transfer_analysis.json` and found all 56 cells correct, including the blind or qualified or in-distribution marks. The pre-registered readings R1, R2 and R3 on sets G and H match the registered rules applied verbatim, including the honest "failure to transfer" verdicts (iteration 4 on set E; prompt v1 on set H). The headline pooled comparison is exactly reproducible; the four sets blind to every rule-planner version (E, F, G, H; 16 papers) give 40 to 52 of 83 exact and 117 to 149 of 187 refused, paired differences of 14.5 points (CI 4.4 to 23.3) and 17.1 points (CI 11.3 to 24.3), 8 papers up and 2 down in exact planning, 13 up and 0 down in refusals, and 0 of 4,000 bootstrap resamples at or below zero for refusals, all as printed. The model-version change is clean inside every comparison the conclusions rest on; I checked `RUN_MODELS.json` and the session ledger, and all repeat triples, the v1-against-v0 comparison on set F, and all G and H sessions are same-model. The production simulation, entity-resolution probes, coverage audit, replay counts, own-data comparison, and the relabelling agreement statistics (474 of 490, kappa 0.839 to 1.0, 55 changed, 19 unresolved, 74 disputed) all match the JSON. Separating determinism from sampling variance, refusing to report tests between versions, and giving paper-level cluster intervals with an explicit warning not to rank versions are all sound choices.

The manuscript fails, however, at the reporting layer of exactly the discipline it advocates. The study was extended from six request sets to eight on 2026-12-16, and a family of sentences kept six-set numerators or six-set pool descriptions next to eight-set denominators substituted by the build. Some printed fractions are arithmetically impossible as written ("of 47 upstream requests ... the shipped planner refuses 78"; "63 of 171 ... 38 to 53%", whose point estimate 36.8% lies below its own interval), some match no value in the frozen evidence at all ("28 of 104", "14 of 69"), and the abstract, introduction, results and discussion give two different sets of values for the same four transfer percentages without saying why. The blinding rule itself is applied consistently where it matters, but the prose describing the exception cells contradicts the table it cites, and one pre-registered verdict (R2) flips from pass to fail under the second labels, a result present in the frozen JSON and absent from the paper. None of this destroys the underlying measurements, which are recoverable from the frozen files; all of it must be fixed before the paper can claim to be its own protocol's demonstration.

## Major concerns

**R2-M1. Systematic six-set versus eight-set pool confusion through the abstract, introduction, results and relabelling section**

- **Severity** Major, blocking
- **Location** Abstract ("on the two sets blind to every version the four repairs ... took the planner from 40 to 52 of 83 ... and from 117 to 149 of 187"); Introduction, paragraph 3 (same numbers, then "planned 48 of 51 ... on those two sets"); Results, "Repair raised the score on its own set" ("Sets E and F are blind to every version ... Pooled over the two sets, the repairs took the planner from 40 to 52 of 83"); Results, "A freeze-blind-author..." paragraph 2 ("In all, the six sets hold 490 requests from 36 research papers: 171 to plan and 319 to refuse"); Results, "Comparisons pooled over different collections..." ("On sets A to F, blind to the baseline, the baseline planned 63 of 171 supported requests exactly (cluster bootstrap over papers, 38 to 53%) and refused 136 of 319 (52 to 61%). On sets E and F, blind to the shipped planner, it planned 52 of 83 and refused 149 of 187"); Results, "A language model..." ("On the six held-out sets it planned 111 of 171 exactly and refused 224 of 319"); Results, "Reference answers are the instrument" ("On sets E and F the shipped rule planner plans 47 of 74 ... against 52 of 83 and 149 of 187 under the first" and "from 37 to 47 of 74 and from 116 to 148 of 189 on sets E and F")
- **Evidence pointer** `results/paper_numbers.json` keys `sets` (8 sets, 490 items, 171 plan, 319 refusal, 36 research papers), `every` (pool E, F, G, H; 83 plan, 187 refusal; base 40/117, it4 52/149), `every_lm` and `lm_blind_all` (G, H pools), `relabel.v2_every` (n_plan 74, n_refusal 189 over E, F, G, H), `strata` (upstream 81, analysis-level 106 over the four sets; base 57, it4 78 upstream; base 60, it4 71 analysis-level); `transfer_analysis.json` pool `first|blind to base` (sets A to H; base 83 of 171, cluster bootstrap 40.9 to 56.6; 189 of 319, 54.4 to 64.2)
- **Concern** The numbers 83, 171, 187, 319, 74, 189, 52, 149, 47, 148, 78, 57, 71 and 60 are four-set (E, F, G, H) or eight-set values, while the describing nouns around them ("the two sets", "the six sets", "sets A to F", "sets E and F", "of 47 upstream requests") are the pre-G/H pools. Table 1 sums A to F to 119 supported and 242 refused, so "63 of 171" and "136 of 319" pair an A-to-F numerator with an A-to-H denominator, and 63/171 is 36.8%, below the quoted interval 38 to 53%. The upstream sentence is impossible as printed (78 refusals cannot come from 47 requests). The introduction is internally contradictory within two sentences, since "those two sets" cannot simultaneously have 83 supported requests (for 40 to 52 of 83) and 51 (for 48 of 51).
- **Why it matters** These are the paper's headline numbers and the abstract is affected. A reader cannot determine which pool any of them refers to, and the failure mode is the one the paper exists to warn about.
- **Resolution** Regenerate every pool-dependent sentence from the eight-set JSON, or consistently restore the six-set readings, and add a build-time check that each typed numeral's allowlist reason still matches a current JSON value. The current checks N1 and P4 passed while these sentences were wrong; the allowlist reasons themselves are stale (the entry for 28 reads "research papers behind the six sets" while `sets.research_papers` is 36, and the entry for 104 reads "qualified-pool open failures (transfer_analysis.json)" while 104 appears nowhere in that file).

**R2-M2. The Discussion sentence on the untuned language model mixes the G/H pool and the E/F pool in one comparison**

- **Severity** Major
- **Location** Discussion, paragraph beginning "Three further results shape how the second number should be read": "an untuned language model planned 29 of 32 supported requests exactly on the sets blind to every version and to every prompt, against 20 for the baseline and 28 for the shipped planner, and refused 98 of 110 against 64 and 83; over all six sets it planned 111 of 171 against 63 and refused 224 of 319 against 136"
- **Evidence pointer** `results/paper_numbers.json` keys `lm_blind_all` (llmv0 29 of 32 exact, 73 of 77 refusals on G, H), `every_lm` (base 20 of 32 and 53 of 77; it4 24 of 32 and 66 of 77), `paired.lm_base_llmv0`, `paired.lm_it4_llmv0`; E/F values from `cells` (base 64 of 110, it4 83 of 110, llmv0 98 of 110 refusals; base 20, it4 28, llmv0 48 of 51 exact)
- **Concern** "The sets blind to every version and to every prompt" are G and H (the paper's own rule; Table 1 marks prompts not blind on A to F). On G and H the shipped rule planner planned 24 of 32, not 28, and the refusal counts are 73 of 77 against 53 (baseline) and 66 (shipped rule), not 98 of 110 against 64 and 83, which are the E/F numbers. The trailing clause "over all six sets it planned 111 of 171 ... refused 224 of 319" is the hybrid from R2-M1 (111 and 224 are A-to-F numerators; 171 and 319 are eight-set denominators).
- **Why it matters** As printed the sentence states one pool and quotes another, and the error inflates the rule-planner comparators (28 and 83 instead of 24 and 66) in the paper's most quotable cross-planner summary. It also silently pools GLM-5.4 runs (A to F) with GLM-5.3 runs (G and H).
- **Resolution** Report the G/H sentence on G/H numbers with its paired interval (`paired.lm_it4_llmv0`, difference 15.6 points, CI -5.0 to 36.6 for exact planning), and if the E/F and all-set totals are kept, label their pools and model eras explicitly.

**R2-M3. The transfer percentages are quoted with two different value sets, the Results version is mislabelled, and the qualified-cell sensitivity numbers exist in no frozen file**

- **Severity** Major, blocking
- **Location** Abstract, Introduction and Discussion ("fixed 29%, 25%, 2% and 5% of the open refusal failures"); Results, "Repair raised the score..." paragraph 2 ("On sets strictly blind to both the earlier and the later version ... they fixed 29%, 24%, 3% and 5% ... With the two qualified cells added, the first repair fixed 28 of 104 open failures (27%) and the second 14 of 69 (20%)")
- **Evidence pointer** `results/paper_numbers.json` keys `repair[].pct_gross` (strict pools; 31/106, 20/79, 1/40, 2/39 giving 29, 25, 2, 5), `repair[].wide_pct` (qualified-inclusive pools; 31/106, 21/87, 2/64, 2/39 giving 29, 24, 3, 5), `repair_strict` [29, 24, 3, 5], `repair_pcts` [29, 25, 2, 5], `repair_strict_signed` [19, 15, 1, 1]. No occurrence of 104, or of a 28-of-104 or 14-of-69 pair, exists in either frozen JSON (searched exhaustively)
- **Concern** The abstract, introduction and discussion quote the strict-pool percentages; the Results paragraph quotes the qualified-inclusive percentages while describing them as "strictly blind", then introduces the qualified-inclusive reading with numbers (28 of 104, 14 of 69) that match neither the strict values (31 of 106, 21 of 87) nor anything else in the frozen evidence. Their denominators (104, 69) are the pre-G/H qualified pools, so these are stale six-set numbers. The same paragraph's net changes (+19, +15, +1, +1) are correct.
- **Why it matters** The four percentages are the paper's central quantitative claim about uneven transfer and a reader meeting "29%, 25%, 2% and 5%" in the abstract and "29%, 24%, 3% and 5%" in the Results for the same described reading cannot reconcile them.
- **Resolution** Use the strict percentages [29, 25, 2, 5] wherever the text says strictly blind, keep [29, 24, 3, 5] only in an explicitly labelled qualified-inclusive sensitivity sentence backed by the current values 31 of 106 and 21 of 87, and delete or recompute 28 of 104 and 14 of 69.

**R2-M4. The claim that sets B to H pass every validation check contradicts the frozen validation record**

- **Severity** Major, blocking
- **Location** Supplementary Methods SM2 ("Sets B to H pass every check with every quote verbatim"); main text, "A freeze-blind-author..." paragraph 2 ("Each set was validated and committed before its first run"); Methods, Request sets ("No source paper is shared between sets or with the development benchmark, and no request is a near-duplicate of another set's request")
- **Evidence pointer** `results/paper_numbers.json` key `validation` (A passed false, 13 problems; B passed false, 6 problems; C passed false, 3 problems; D to H passed true)
- **Concern** The frozen summary records validation failures for sets B and C, while SM2 asserts B to H pass every check and the main text relies on the validator for the no-shared-source and no-near-duplicate guarantees. No problem list is present in `results/planner_benchmark/` to explain the discrepancy (the per-set run files carry only run problems such as unregistered modules).
- **Why it matters** The request sets are the measuring instrument; if B and C fail checks as recorded, two of the six transfer sets fail the stated admission rule, and if the failures are benign (checks added or redefined after commitment, for example against the later sets), the manuscript must say so because the current text and JSON cannot both be true.
- **Resolution** Publish the per-problem validator output for sets A, B and C alongside the paper, state which validator version was applied at commitment time and which checks were added since, and correct SM2 and the Request sets paragraph to whatever the record actually supports. If any problem is a shared source or a near-duplicate across sets, the affected sentences in the Methods are false and the affected cells need review.

**R2-M5. The pre-registered prompt-repair verdict flips under the second labels and this sensitivity is not reported, while label robustness is claimed elsewhere; the Limits paragraph also misstates the repeat structure**

- **Severity** Major
- **Location** Results, "Two sets authored blind to every result" (R2 paragraph, first-label verdicts only); Results, "Reference answers are the instrument" ("The ordering that carries the argument did not change"); Abstract ("Labels re-derived under one written rule left the ordering unchanged"); Discussion, Limits ("the generic one was run three times on two sets and the repaired one three times on one set, so its variance is only partly known")
- **Evidence pointer** `results/planner_benchmark/transfer_analysis.json` key `preregistered.v2` (G, prompt v0 to v1, refusals 25 to 26 of 29, exact_lost 2, reading "failure to transfer"; H, 48 to 47 of 52, "failure to transfer"; pooled G+H, 73 to 73 of 81 with exact 23 to 22, "failure to transfer"); the same readings under first labels are "transferred without loss" for G and pooled; `paper_numbers.json` and `RUN_MODELS.json` repeats (prompt v1 run three times on F, on G and on H; prompt v0 three times on E, F, G and H)
- **Concern** The registered R2 reading, which the Results report as passing on G and pooled and inert on H, fails on G, on H and pooled once the frozen runs are scored under the second labels (two routed requests lost on G exceeds the registered margin of one). The paper reports second-label sensitivity for the rule-planner arm (37 to 47 of 74, 116 to 148 of 189) but not for the prompt arm, whose registered verdict is the one that flips. Separately, the Limits sentence says the repaired prompt was run three times on one set; the frozen run records show three independent runs on each of F, G and H, so the variance disclosure understates the actual replication.
- **Why it matters** The paper's message is that pre-registered readings plus label re-derivation leave the conclusions unchanged; a registered verdict that reverses under the re-derived labels is exactly the sensitivity a reader needs to be told about, and it is already computed in the authors' own frozen analysis.
- **Resolution** Add one sentence to the R2 paragraph or the relabelling section reporting the second-label R2 outcome (failure on G, H and pooled, with the numbers above), and correct the Limits sentence to "three times on three sets" (v1, on F, G and H) and "four sets" (v0, on E, F, G and H).

**R2-M6. Table 1's prompt-v1 row mixes GLM-5.4 and GLM-5.3 cells without annotation, so a displayed comparison spans the model-version change**

- **Severity** Major
- **Location** Table 1, row "Language-model planner, prompt v1 (repaired from set F)", columns B, D and E; Methods, Language-model planner ("no comparison reported in the main text spans the change except where we say so")
- **Evidence pointer** `results/planner_benchmark/llm_planner/RUN_MODELS.json` (A, C, F under GLM-5.4 on 2026-12-14; B, D, E under GLM-5.3 on 2026-12-16); `results/session_ledger.json` (the 2026-12-14 GLM-5.4 v1 sessions on B, D and E have status failed and were re-run on 2026-12-16); `V1_RUNS_NOTE.md` (regression-check framing)
- **Concern** Every registered or quoted v1 comparison is same-model and therefore clean (v1 against v0 on F, both GLM-5.4; on G and H, both GLM-5.3). But Table 1 prints v1 on B, D and E from GLM-5.3 sessions directly beneath the v0 row from GLM-5.4 sessions, with no mark, and readers will compute v1-minus-v0 differences on those columns (27 against 23 on B; 13 against 14 on E) that confound the prompt change with the model-version change. The manuscript's like-for-like assurance covers the main-text narrative but not its own display item, and the failed 14 December v1 sessions and their 16 December re-runs are not narrated anywhere in the paper.
- **Why it matters** The paper's stated standard is that the model behind every run is recorded and that no reported comparison spans the change unremarked; Table 1 is a reported comparison and three of its cells break that standard as displayed.
- **Resolution** Annotate the model per cell in the prompt rows (or restrict the v1 row to F, G, H and move the A-to-E regression cells, with their mixed models, to the supplement next to the run ledger), and add one Methods sentence explaining that the 14 December v1 regression sessions on B, D and E failed at the use cap and were re-run under GLM-5.3, so those three cells are cross-version relative to v0.

## Minor concerns

**R2-m1. The prose, the table and the timeline script disagree about which cells are "qualified"**

- **Severity** Minor
- **Location** Results, "A freeze-blind-author..." paragraph 1 ("These two cells are marked as qualified (Table 1)"); Table 1 legend (¶ on iteration 2-set C and iteration 3-set D; † on iteration 1-set B); Supplementary Methods SM4
- **Evidence pointer** `results/planner_benchmark/blinding_timeline.json` key `status` ("B|it1" is "in-distribution"; "C|it2" and "D|it3" are "blind, freeze recorded with the items"); the same file's `rule` string says a freeze recorded with the run is qualified, which would cover iteration 1 on B; `paper_numbers.json` key `blinding` counts 32+2+17+5 = 56 cells plus a separate `partly_exposed` 1, i.e. 57 status assignments for 56 cells
- **Issue** The text calls iteration 1 on B and iteration 2 on C the two qualified cells; the table marks iteration 2 on C and iteration 3 on D; the script classifies iteration 1 on B as in-distribution, contradicting the rule sentence quoted beside it; and the summary counts do not reconcile.
- **Required correction** One definition of "qualified", derived by the script, with text, table legend and counts aligned. The blind cells that carry the headline numbers are consistent everywhere, so this is repair of the exception layer, not of the results.

**R2-m2. The run-to-run spread is described more broadly than it was measured, and one comparison overstates it**

- **Severity** Minor
- **Location** Figure 3 legend ("d, Run-to-run spread: three independent runs of each prompt on each set"); Results, R2 paragraph ("The run-to-run spread (R4) is wider than the pooled effect: three runs of v0 on H planned 16, 17 and 15 of 17 exactly")
- **Evidence pointer** `paper_numbers.json` key `repeats` and `transfer_analysis.json` key `repeats` (v0 three runs on E, F, G, H only; v1 on F, G, H; no v1 runs on E; H v0 exact range 15 to 17, width 2, equal to the pooled refusal effect of +2)
- **Issue** "Each prompt on each set" was not run; and the spread (2) equals, not exceeds, the pooled effect it is contrasted with.
- **Required correction** State the actual repeat coverage in the legend and write "as wide as the pooled effect".

**R2-m3. Set-level pre-registered verdicts rest on differences inside their own sampling noise, and the transfer percentages carry no intervals**

- **Severity** Minor
- **Location** Results, "Two sets authored blind to every result" (R1 "it passed" on G and H); Abstract and Discussion (29%, 25%, 2% and 5% without uncertainty)
- **Evidence pointer** `paper_numbers.json` keys `paired.G_only_base_it4`, `paired.H_only_base_it4` (H refusals difference 10.0 points, CI 0.0 to 23.1, 6.6% of resamples at or below zero; H exact CI -20.0 to 33.3), `repair[].open` (denominators 106, 79, 40, 39)
- **Issue** The paper's own rule that "no difference of one or two requests should be read on its own" is not carried into the registered verdicts, where H-level passes sit on intervals touching zero, and the four fix percentages are given as point values on modest denominators.
- **Required correction** One clause noting that the set-level R1 verdicts on H are within the paired interval's noise, and Wilson or bootstrap intervals (already computed per cell in the supplement) for the four percentages.

**R2-m4. The null-calibration uniformity failures are relegated to a parenthetical while the main text quotes only the favourable rate**

- **Severity** Minor
- **Location** Results, "Modules and their validation status" ("the differential-prevalence test rejects 0.1 per run under the null"); Methods, Null calibration ("including a uniformity check that the main text does not discuss")
- **Evidence pointer** `paper_numbers.json` key `null` (differential prevalence KS D 0.1036, p approximately 0; metabolite enrichment KS D 0.2765, p approximately 0; type I at 0.05 is 0.0492 and 0.0201 respectively)
- **Issue** The per-run any-significant rate (0.095) is quoted in the main text while the clearly non-uniform p-value distributions are flagged only as something the main text does not discuss.
- **Required correction** One main-text sentence stating that both tests' null p-value distributions deviate from uniformity (conservatively at the 0.05 level for prevalence) with the pointer to Table S39.

**R2-m5. The "26 minutes at most" freeze-to-commit gap matches nothing in the timeline**

- **Severity** Minor
- **Location** Results, "A freeze-blind-author..." paragraph 1 ("The gaps between a repair's frozen hash and the commit that carries it are 26 minutes at most")
- **Evidence pointer** `blinding_timeline.json` key `versions` (`minutes_from_freeze_to_software_commit` 0.7, 0.2, 0.1 and 0.6 for iterations 1 to 4; 238.9 for the baseline)
- **Issue** The true maximum for the four repairs is under a minute, so 26 minutes is neither the computed value nor a tight bound; it reads like a stale typed numeral.
- **Required correction** Print the actual maximum (0.7 minutes) or the derivation of 26.

**R2-m6. The entity-probe sentence lets a reader compute a denominator that does not exist**

- **Severity** Minor
- **Location** Results, "The reliability layer across studies" ("The 168 probes against the Earth Microbiome Project schema produced no false hit; the other 265 produced 38 (14.3%)")
- **Evidence pointer** `paper_numbers.json` key `probes` (455 total; 433 with no counterpart; EMP 168 with 0 false; rest 287 probes of which 265 have no counterpart, 38 false, 14.3%)
- **Issue** 455 minus 168 is 287, not 265; the 168 and 265 partition the 433 no-counterpart probes, not the probe total, and the sentence as printed implies the latter.
- **Required correction** "of the remaining 287 probes, the 265 that name no counterpart produced 38 false hits (14.3%)".

**R2-m7. The measurement-environment correction arithmetic is stated but not reconstructible**

- **Severity** Minor
- **Location** Results, "A freeze-blind-author..." paragraph 1 ("19 unaffected cells reproduce item for item, and two cells changed"); Methods, Correction of the measurement environment
- **Evidence pointer** Methods state 30 cells (five versions, six sets), six re-run stale-registry cells, 19 reproducing plus 4 unchanged plus 2 changed, i.e. 25 cells in both modes
- **Issue** Which 25 of the 30 cells were re-run in both modes (apparently all but set A's five) is never stated, so the reader cannot check the 19.
- **Required correction** One clause naming the re-run scope (sets B to F, all versions) in the Methods.

## Positive findings recorded for calibration

- All 56 Table 1 cells match `transfer_analysis.json` `cells.first` exactly, including Wilson intervals, decomposition and status.
- The blinding statuses of both language-model prompts are derived by the same commit rule as the rule planner and are consistent; prompt v0 is blind on F, G and H (committed 13:12 on 2026-12-14, before set F's items at 14:59) and not blind on A to E; prompt v1's repair source is F and it is blind on G and H; sets G and H are blind to every version, and their pre-registration was committed (11:23 on 2026-12-16) after G's items (11:22) and before the first run (11:24).
- The pre-registered readings R1 to R3 are applied verbatim, including the failures; the G/H pre-registration named the model (GLM-5.3) in advance and every G/H session used it.
- Within every repeat triple the model is constant (E and F under GLM-5.4; G and H under GLM-5.3), so the spread estimates are not confounded by the version change.
- The token range quoted in the Methods (103,000 to 360,000) matches the scored first-run sessions in `session_ledger.json` (103,482 to 360,218).
- The production simulation, probes, coverage, replay, own-data and null-calibration numbers all match the frozen JSON, as do the relabelling agreement statistics and the per-set label-change counts.

## Recommendation

**Major revision.** The measurement design and the frozen evidence behind it are sound and almost entirely verifiable, but a paper whose contribution is reporting discipline cannot go out with arithmetically impossible fractions, two conflicting values for its central percentages, sensitivity numbers that exist in no frozen file, and an undisclosed label flip of a pre-registered verdict.