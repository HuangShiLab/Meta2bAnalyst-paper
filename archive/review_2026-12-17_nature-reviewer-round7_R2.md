# Reviewer 2 report, round 7 (methods and statistics)

- **Manuscript** `manuscript/meta2banalyst_manuscript_numbered.md` (read 2026-12-17)
- **Role** Reviewer 2 of 3, assigned methods and statistics; round 7, following my round-6 report `archive/review_2026-12-16_nature-reviewer-round6_R2.md` and the synthesis `archive/review_2026-12-16_nature-reviewer-round6.md`
- **Evidence consulted** `results/paper_numbers.json`; `results/planner_benchmark/transfer_analysis.json` (pools, `preregistered.first`/`v2`, `repeats`, `cells.first`/`v2`); `results/claim_checks.json`; `results/planner_benchmark/heldout_gh_preregistration.md`; `results/planner_benchmark/heldout_f_preregistration.md`; `results/planner_benchmark/user_error_probes.json` and `user_error_probes_scores.json`; `results/planner_benchmark/blinding_timeline.json`; `results/session_ledger.json`; `results/literal_numerals_allowlist.json`; per-set run aggregates and taxonomies (`heldout_F_llmv0_aggregate.json`, `heldout_F_it4_aggregate.json`, `heldout_E_it4_aggregate.json`, `heldout_E_llmv0_aggregate.json`, `heldout_B_llmv0_taxonomy.json`), `heldout_DEV_llmv0_rule.json`, `llm_only_glm47.json`, `reference_adjudication/item_attributes.json` and `rows_v2/`, `heldout_transfer_tables.md`, and `manuscript/SUPPLEMENTARY_INFORMATION.md` (SM2)
- **Date** 2026-12-17

## Summary

The round-6 repairs landed at the level of the frozen evidence, and I verified each of the five items I was asked to check. (1) The strictly-blind sequence is now 29%, 25%, 2% and 5% in the abstract, introduction, results and discussion alike, matching `repair_strict` (open failures 106/79/40/39; fixed 31/20/1/2), and the wide-pool sentence ("the first repair fixed 31 of 106 (29%) and the second 21 of 87 (24%)") matches `repair_wide_fixed` exactly; the impossible "28 of 104"/"14 of 69" sentences are gone from the manuscript. (2) Denominators now match their pools throughout the abstract, introduction and results: 83/187 with "the four sets blind to every version", 32/77 and 77 with "the two sets blind to every version and to every prompt", 171/319 with "all eight sets", 490/36 papers with the eight-set sentence, and the upstream/analysis-level strata (81 and 106; 78 vs 57; 71 vs 60) match the four-set pool — with one exception in the Discussion (R2-M1). All 56 Table 1 cells, every status mark (‡, †, ¶, §, ‖), and the three cross-model ‖ marks on the prompt-v1 cells of B, D and E reproduce from `cells.first` and `RUN_MODELS`; the Methods sentence naming the three spanning comparisons is correct. The registered readings R1–R3 match `preregistered.first` applied verbatim, including both honest failures, and the second-label reversal of R2 is now reported in the Results and in the abstract's last sentence, with R1 surviving as the frozen `preregistered.v2` shows. (4) SM2 now states the real validation record (set A 13 problems, B 6, C 3, D–H pass), matching `validation` exactly, with a credible problem list. (5) The user-error probe analysis is internally consistent and labelled post hoc: 30 probes in six named kinds from set F items, one run per planner, the rule planner planning silently on 14 of 15 error requests, wrong module sets on 2 of 6 paraphrases, the model clarifying on 14 of 15 and keeping all 10 paraphrase and switch base plans, and "29 of 30 as expected against 12" reconstructing exactly from the probe file's acceptance rules (I counted 8 exact + 3 acceptable typo clarifications + 1 clarification = 12 for the rule; 29 for the model). Repeats carry per-run models, constant within every triple, and the Limits sentence now states the true repeat structure; the per-set second-label counts (18→9, 40→14, 12→7, 18→15, 15→11; F kept 36 with four unresolved) match `cells.v2`.

Two problems remain at the Major level, both cheap to fix and neither touching the measurements. One Discussion sentence still attaches the four-set effect sizes (14.5 and 17.1 points, CIs 4.4–23.3 and 11.3–24.3, 0% of resamples at or below zero) to "the two sets blind to every version" — the sole survivor of round 6's blocking pool-mismatch class, and on the paper's most quotable number. And the set F pre-registration's pre-specified pooled reading ("pooled over sets E and F, the two sets blind to every version, by items, with Wilson intervals and a percentile interval from 4,000 bootstrap resamples of the eight papers") is reported nowhere in the manuscript and computed in no frozen file — no E+F pool exists in `transfer_analysis.json` — while the paper instead features the larger four-set pool that the G/H pre-registration itself labels post hoc. A registered reading silently superseded by an unregistered one is precisely the failure mode this paper exists to name, even though the direction of the result is unchanged. The remainder is wording-level: two sentences whose subjects contradict themselves (the "two qualified cells" antecedent, shared with the Fig. 1a caption, and the set F overlap clause whose direction is inverted), a "26 minutes" bound that matches no quantity in the timeline, "wider than" where the run-to-run spread equals the pooled effect, and the probe analysis's acceptance conventions living only in a results-file note. The statistical design itself — frozen deterministic planners, commit-derived blinding, paper-level cluster intervals with an explicit warning against ranking, registered rules applied verbatim including their failures, no tests between versions, post hoc labelling — remains sound and is now almost perfectly reconciled with the frozen evidence.

## Major concerns

**R2-M1. The Discussion still carries one six-set-era pool label on four-set numbers**

- **Severity** Major (last instance of the round-6 blocking class; one-word fix)
- **Location** Discussion, paragraph 1: "The four together raised exact planning by 14.5 points and refusal accuracy by 17.1 points on the two sets blind to every version (paired over papers; 0% of bootstrap resamples at or below zero for refusals)."
- **Evidence pointer** `paper_numbers.json` `paired.base_it4` (sets E, F, G, H; 16 papers; exact diff 14.5, CI 4.4–23.3; refusal diff 17.1, CI 11.3–24.3, `le0` 0.0) vs `ef.it4_vs_base` (E, F only: 15.7/17.3 points) and `every_lm.it4_vs_base` (G, H only: 12.5/16.9 points)
- **Concern** The printed effect sizes are the four-set values and no other pool produces them, but the noun says "the two sets". There are four sets blind to every version; the only "two sets" readings (E+F, or G+H) give different numbers. A reader quoting the Discussion gets a false denominator for the paper's headline effect.
- **Resolution** "on the four sets blind to every version"; while editing, harmonize the rounding with the Introduction (+14 vs 14.5 for the same quantity).

**R2-M2. The set F pre-registration's pre-specified pooled reading over E and F is unreported and uncomputed**

- **Severity** Major (selective reporting of a registered analysis)
- **Location** Results, "Repair raised the score on its own set" (the pooled paragraph reports only the four-set pool, labelled post hoc by rule R5); Methods, Analysis ("Each pre-registered decision rule is applied verbatim to the cell it was written for")
- **Evidence pointer** `results/planner_benchmark/heldout_f_preregistration.md`, "Pre-specified readings" 1 and 4 (pooled over sets E and F, by items, Wilson intervals and a percentile interval from 4,000 bootstrap resamples of the eight papers; re-read under the second labels); `transfer_analysis.json` `pools` (no pool with sets exactly [E, F]); `paper_numbers.json` `ef` (base 20/51 exact, 64/110 refused; it4 28/51, 83/110; points 15.7/17.3; no intervals computed)
- **Concern** Reading 1 of the F pre-registration — the shipped planner pooled over E and F with pre-specified intervals — appears nowhere in the paper and in no results file; reading 4's second-label re-read of the F readings is likewise unreported. The manuscript replaced a registered pooled reading with a larger post hoc pool and labels the replacement honestly, but the omission itself is undisclosed, and the Methods sentence quoted above is therefore not true of this reading. Omitting a registered analysis in favour of a different one is the paper's own definition of a reporting failure, even though the subset shows the same effect.
- **Resolution** Compute and report the registered E+F pooled reading (28 of 51 exact, 83 of 110 refused; +15.7 and +17.3 points paired over papers) with its pre-specified item-level and paper-level intervals, in the Results or the supplement, and add the one-line second-label re-read (on F, neither registered reading changes: `preregistered.v2` F_base_it4 is still "transferred without loss"; the model-vs-shipped direction still reproduces). If the reading is deliberately dropped, say so in Methods in one sentence.

## Minor concerns

**R2-m1. "These two cells are marked qualified" — prose and the Fig. 1a caption point at a different pair than the table, and the "two qualified cells added" sentence overstates**

- **Severity** Minor
- **Location** Results, "A freeze–blind-author…" paragraph ("Iteration 1's hash is first recorded with its first run on set B … These two cells are marked qualified (Table 1)"; "With the two qualified cells added … the first repair fixed 31 of 106 (29%)"); Fig. 1a legend ("the two qualified cells are iteration 1, whose hash is first recorded with its first run on set B, and iteration 2, which was being finished when set C's delivery summary arrived"); Table 1 legend (¶ definition)
- **Evidence pointer** `blinding_timeline.json` `status` (the only two qualified cells are `C|it2` and `D|it3`, both "blind, freeze recorded with the items"; `B|it1` is "in-distribution"); `paper_numbers.json` `repair[0]` (it1 `sets` = `wide_sets` = C–H; strict pool 106 = wide pool 106) and `repair[1]` (it2 strict 79 open vs wide 87)
- **Concern** The narrative's two problem cells are (iteration 1, B) and (iteration 2, C), but the table's qualified marks (¶) sit on (it2, C) and (it3, D); (it1, B) is marked † (not blind). The Fig. 1a caption repeats the wrong pair, contradicting the table legend's own ¶ definition (a hash recorded in the same commit as the items — not true of iteration 1 on B, whose hash is recorded after B's run). Also, "with the two qualified cells added" cannot reproduce "31 of 106": iteration 1's strict and wide pools are identical, since neither qualified cell belongs to its pool; only the second figure (21 of 87) reflects an added qualified cell.
- **Resolution** Name the two qualified cells as (iteration 2, set C) and (iteration 3, set D) in the prose and the Fig. 1a caption; keep the (it1, B) hash-with-run exposure as the reason that cell is †; and reword the sensitivity sentence so the added-cell claim applies only where it changes a number (it2: 20 of 79, 25% → 21 of 87, 24%).

**R2-m2. "The gaps … are 26 minutes at most" matches no quantity in the timeline**

- **Severity** Minor
- **Location** Results, "A freeze–blind-author…" paragraph 1; Discussion ("the four iterations were written and frozen within two and a half hours")
- **Evidence pointer** `blinding_timeline.json` `versions` (hash first recorded → software commit carrying it: it1 43.2 min, it2 9.7, it3 6.8, it4 34.1; max 43.2); `paper_numbers.json` `timeline` (`software_lag_min` 0.1–0.7; `gaps_min` [45, 26, 28] = consecutive freeze-to-freeze gaps 44.5/25.5/27.5)
- **Concern** Under the stated quantity (frozen hash to carrying commit) the maximum is 43.2 minutes, above the printed bound; the JSON's own lag field gives 0.1–0.7 minutes; and 26 appears only as one of the freeze-to-freeze gaps. No reading yields "26 at most".
- **Resolution** Print the four actual hash-to-commit gaps (43.2, 9.7, 6.8, 34.1 minutes) or the `software_lag` values with their definition, and delete 26.

**R2-m3. The set F overlap sentence states the second comparison in the wrong direction, contradicting its own first clause**

- **Severity** Minor (all four underlying numbers verified correct)
- **Location** Results, "A language model…": "11 of its exact plans and 11 of its correct refusals are requests that the shipped rule planner failed; the rule planner fails none of the model's exact plans and two of its correct refusals."
- **Evidence pointer** `heldout_F_llmv0_aggregate.json` and `heldout_F_it4_aggregate.json` `non_perfect` (per item: model-only exact 11; model-only correct refusals 11; shipped-only exact 0; shipped-only correct refusals 2; shipped exact ⊆ model exact)
- **Concern** As printed, the second clause asserts the rule planner fails none of the model's exact plans — which the first clause has just denied (it fails 11). The true facts are that the model fails none of the rule planner's exact plans and two of its correct refusals (0 and 2, verified per item).
- **Resolution** Swap the subject: "the model, in turn, fails none of the rule planner's exact plans and two of its correct refusals."

**R2-m4. Two enumerations were not extended to sets G and H**

- **Severity** Minor
- **Location** Methods, Request sets ("Every quote was verified programmatically … (86 of 86, 35 of 35, 76 of 76, 70 of 70, 91 of 91)"); Fig. 1a legend ("Timeline (local time, 13–14 December 2026)")
- **Evidence pointer** SM2 ("Sets D to H pass every check with every quote verbatim"); `blinding_timeline.json` `sets`/`first_run_of_any_version` (G and H items, pre-registration and first runs on 2026-12-16); `heldout_gh_preregistration.md` (G sha256, 42 items; validator verdict passed)
- **Concern** Five quote-verification counts are given for the seven sets that have saved sources; G (42) and H (67) are missing from the Methods although SM2 asserts their quotes were verified. The Fig. 1a caption dates the whole timeline to 13–14 December, but the G/H items, their registration and every run on them are 16 December commits.
- **Resolution** Add the G and H quote counts (and, if different for these sets, the check used) and change the caption's range to 13–16 December.

**R2-m5. The user-error probe analysis has no Methods description, and its acceptance conventions live only in a results-file note**

- **Severity** Minor
- **Location** Results, "Two sets authored blind to every result" (probe sentence); Limits ("the post hoc error probes measure that gap")
- **Evidence pointer** `user_error_probes.json` note ("A typo probe expects the base modules but a clarification is also acceptable; wrong_layer accepts refusal or clarification and contradiction accepts clarification or refusal … encoded as expect_refusal"); absence of any probe entry in the Methods; no model field in `user_error_probes.json`/`user_error_probes_scores.json`
- **Concern** The counts are correct (I reconstructed 12 and 29 exactly), but "as expected" is not reproducible from the paper: a reader cannot know that a clarification counts as acceptable on typo probes, or that contradiction and vague probes accept refusal as well as clarification. The probe files also do not record the model behind the runs, which the paper's own standard ("the model behind every run is recorded with it") requires; "(GLM-5.3)" is currently an inference from the session date.
- **Resolution** Add a short Methods paragraph (construction from set F items after every run, one run per planner, the acceptance conventions per probe kind, scoring, post hoc status, not a source of headline numbers) and record the model per probe run in the evidence.

**R2-m6. The run-to-run spread is still described more broadly than it was measured**

- **Severity** Minor
- **Location** Fig. 3 legend ("d, Run-to-run spread: three independent runs of each prompt on each set"); Results, R2 paragraph ("The run-to-run spread (R4) is wider than the pooled effect")
- **Evidence pointer** `transfer_analysis.json` `repeats` (v0: E, F, G, H; v1: F, G, H; no v1 runs on E); H v0 exact [16, 17, 15] and refusal [48, 46, 46] (range width 2); R2 pooled refusal effect +2 (73→75), pooled exact effect 0
- **Concern** "Each prompt on each set" is false for v1 on E; and against R2's primary endpoint (correct refusals, +2) the spread equals, not exceeds, the pooled effect — it is wider only against the exact endpoint (0).
- **Resolution** State the actual repeat coverage in the legend ("the generic prompt on E, F, G and H, the repaired prompt on F, G and H") and write "as wide as the pooled refusal effect (and against an exact effect of zero, larger)" or name the endpoint.

**R2-m7. "Keeps 14 of 15" is a full-set count presented inside a debatable-exclusion frame**

- **Severity** Minor
- **Location** Results, "Reference answers are the instrument": "Without the 49 supported requests that a labelling session flagged debatable, of 83 (Fig. 4b), every exact plan of the rule planner on set E sits on a debatable request, while the language-model planner keeps 14 of 15"
- **Evidence pointer** `reference_adjudication/item_attributes.json` set E (11 of 15 first-label plan items debatable); `heldout_E_llmv0_aggregate.json` (14 exact of 15, of which 10 on debatable items; 4 of 4 exact on the non-debatable items)
- **Concern** The verified facts are that all five rule-planner exact plans on E sit on debatable requests, while the model is exact on all four non-debatable plan items (14 of 15 overall). As printed, "keeps 14 of 15" invites the false reading that the model keeps 14 of 15 after the exclusion (it keeps 4 of 4).
- **Resolution** "…while the language-model planner is exact on all four of the non-debatable ones (14 of 15 on the full set)".

**R2-m8. The four transfer percentages still carry no intervals, and the H-level registered verdict is still not qualified as within noise**

- **Severity** Minor (carried over from round 6, R2-m3, unresolved)
- **Location** Abstract, Introduction, Results and Discussion (29%, 25%, 2%, 5% as point values); Results, "Two sets authored blind to every result" (R1 "it passed" on H)
- **Evidence pointer** `paper_numbers.json` `repair[].open` (106, 79, 40, 39) and `paired.H_only_base_it4` (refusal diff 10.0 points, CI 0.0–23.1, 6.6% of resamples at or below zero; exact CI −20.0 to 33.3)
- **Concern** The paper's own rule that small differences not be read on their own is applied to pools but not to these four headline percentages (denominators 39–106) or to the H-level pass, whose refusal interval touches zero.
- **Resolution** Give Wilson or bootstrap intervals for the four percentages (they are one line each) and one clause noting that the H-level verdict sits inside its paired interval's noise.

**R2-m9. The null-calibration uniformity deviations remain flagged only as something the main text does not discuss**

- **Severity** Minor (carried over from round 6, R2-m4, unresolved)
- **Location** Results, "Modules and their validation status" ("rejects 0.1 per run under the null"); Methods, Null calibration ("including a uniformity check that the main text does not discuss")
- **Evidence pointer** `paper_numbers.json` `null` (differential prevalence KS D 0.1036, p ≈ 0; metabolite class enrichment KS D 0.2765, p ≈ 0; type I at 0.05 = 0.0492 and 0.0201)
- **Concern** The main text quotes the favourable per-run rate while both p-value distributions are visibly non-uniform, one of them anti-conservatively at the per-run level; the self-describing sentence ("does not discuss") advertises the omission.
- **Resolution** One main-text sentence stating that both null p-value distributions deviate from uniformity (per-run rejection 0.095 for differential prevalence; conservative at 0.05 for class enrichment) with the pointer to the supplement.

**R2-m10. Evidence-hygiene bundle: stale allowlist, "S1–S48.0", the token-range scope, the re-run scope, and the era composition of the eight-set model totals**

- **Severity** Minor
- **Location** `results/literal_numerals_allowlist.json`; "Supplementary information" ("Tables S1–S48.0"); Methods, Language-model planner ("the set sessions used between 103,000 and 360,000 tokens"); Methods, Correction of the measurement environment; Discussion ("over all eight sets it planned 140 of 171 … and refused 297 of 319")
- **Evidence pointer** allowlist entries for 28/104 with six-set reasons and contexts absent from the current manuscript (N1 passes only manuscript→allowlist); SI last table is S48; `session_ledger.json` (scored first-run planning sessions 103,482–360,218 tokens; G/H repeat sessions 434,433–528,960; `planning_min` 86,677 is a non-set session); `paper_numbers.json` `timeline` (25 = 19 + 6 re-run cells, sets B–F × five versions, never stated); `lm.per_set` (llmv0 exact 140 = 111 under GLM-5.4 on A–F + 29 under GLM-5.3 on G,H; refusals 297 = 224 + 73)
- **Concern** Five loose ends, none affecting a result: the audit allowlist still justifies numerals the manuscript no longer contains, with reasons that were false in round 6 and are now moot; "S48.0" is a formatting artifact; the token range is true only of scored first-run sessions and silently excludes repeats that reach about 529,000 tokens; the both-modes re-run scope (sets B to F) is left for the reader to infer from 19 + 6 = 25; and the eight-set model totals pool the two model eras without composition.
- **Resolution** Regenerate the allowlist from the current build; "S1–S48"; scope the token sentence to scored first-run sessions; add "(sets B to F, all five versions)" to the correction paragraph; and give the era split beside the eight-set totals.

## Positive findings recorded for calibration

- All 56 Table 1 cells and every mark match `paper_numbers.json` `cells` and `blinding_timeline.json` `status`; the ‖ marks fall on exactly the three prompt-v1 cells (B, D, E) whose v0/v1 pairs span the model change per `llm_models.runs`, and the Methods sentence names those three comparisons and no others — round-6 R2-M6 is resolved in substance.
- The strictly-blind sequence, the wide-pool sensitivity sentence, the signed net changes (−1 of 113, +12 of 101, +4 of 83, +1 of 83) and the in-distribution gains (2/2, 16/21, 7/7, 12/23) all match the frozen values; the round-6 blocking prose-pool class is resolved everywhere except R2-M1.
- R1–R3 are applied verbatim with both failures intact; the R2 reversal under the second labels is now in the Results and the abstract, and R1's survival matches `preregistered.v2`; the G/H pre-registration named GLM-5.3 in advance and every G/H session used it.
- SM2 now matches `validation` (A 13, B 6, C 3, D–H clean) and states that no problem changes a reference after any run — round-6 R2-M4 resolved.
- The user-error probe analysis is internally consistent, single-run, derived from set F items, and labelled post hoc; I reconstructed every quoted count (14/15, 2/6, 14/15, 10/10, 29 vs 12) from the frozen files.
- The set F overlap facts (11, 11, 0, 2), the B-llmv0 second-label claim (15 false refusals, 9 still refusals under v2), the dev-set numbers (45/46 and 4/4; 46 and 4; 35 and 2), parity 201/204, the production simulation (E 7/15, 45/55; F 25/36, 35/55), coverage (14/30/117/11; 81 on-table; 14 with the paper's parameters), the entity-resolution probes (38/433, 8.8%; 168/0; 265/38, 14.3%; 14 of 22 missed), the relabelling statistics (474/471/433/437; 55 = 42+8+5; 19 unresolved; 74 disputed) and the four-set paired bootstrap all reproduce from the frozen evidence.
- The measurement-environment correction, the two qualified cells' pool treatment (strict vs wide), the post hoc labelling of the E–H pool, and the refusal to report tests between versions remain statistically sound; separating determinism from sampling variance and warning against ranking versions on 4–7 papers are still the right calls.

## Recommendation

**Minor revision.** The measurements and their frozen evidence are now almost perfectly reconciled and the two remaining Major items are a one-word pool label in the Discussion and the reporting of one pre-registered reading the authors' own pre-registration requires, so the paper should be accepted once these, the self-contradicting sentences, and the wording minors above are fixed.
