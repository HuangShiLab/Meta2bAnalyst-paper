# Reviewer 1

## Overall assessment

This manuscript reads unusually well as a reader's path. The title names the four forms an intention takes (a sentence, a paper's Methods section, a protocol, a sketch) and the single reliability layer that meets them. The abstract converts that framing into concrete, checkable statements and states its own epistemic limit inside itself, in the words "which shows that nothing fails silently, not that a completed analysis is right". The opening paragraphs sharpen the framing into a question the rest of the paper keeps ("is a plan that executes the same as a plan that reproduces the analysis?"), and the Results sections arrive in nearly the order the abstract promises, so a reader can hold the paper to its own abstract. The contribution is genuinely distinct from the three neighbours it names. From menu platforms the distinction is architectural, and the paper says plainly that it "does not measure a gain over them". From language-model agents the distinction is methodological, since the rule planner is evaluated as a predictive model under frozen, blind, run-once request sets while a language model serves as comparator rather than as the system. From Paper2Agent the distinction is complementary and, in my reading, fair. Two joints in this opening case are weak. The distinction from workflow environments, which already let users save, share, reload and rerun their own assembled workflows, is asserted as "architectural" without a single main-text sentence saying what the saved object here carries that a saved Galaxy workflow does not. And significance is demonstrated at the level of process, not of outcome.

On the match between claims and evidence, almost every abstract claim is carried by a Results measurement, and most panel numbers reconcile with the text where the packet allows arithmetic (the 460, 260 and 0 cells of Fig. 2b and c, the 161 analyses of Fig. 4a summing as 19, 49, 40 and 53, the 38 false hits in 433 probes and the 14 misses in 22 probes of Fig. 4d and e, and the pooled 40 to 52 of 83 and 117 to 149 of 187 of Fig. 5c). Two claims fall short of their own evidence. The builder round trip in the abstract drops two scopes the paper itself states, that the equivalence ran "on the API path" with playbook templates rather than through the canvas's own save and load, and that bit-for-bit identity holds within one deployment image on one host. The 14 of 161 coverage figure describes plans "generated on 2026-11-06 by a model the platform no longer uses under a registry of 66 modules", and the shipped configuration of the paper-to-plan route is never measured, so the abstract reports a vintage number as though it were the route's number. The Discussion's account of limits is, by the standards of platform papers, exceptional. It names the 49 modules without fidelity records, the two null-simulated modules that depart from uniform P values, the four-papers-and-one-cohort scope of the paper audit, the model-family authorship of labels and request sets, and the 319 of 490 requests that must be refused, and each of those is checkable somewhere in the packet.

The five figures and Table 1 use the full allowance of six display items, and each is cited in the text with one exception, panel e of Fig. 5, which the legend defines and no sentence mentions. The remaining format rules are met (introduction without a heading, discussion without subheadings, abstract without references), with two frictions. The abstract sits at the 150-word ceiling and passes only under whitespace tokenization, which counts three dash-joined word pairs as single tokens. And the Supplementary Information file shows assembly defects, including unfilled template placeholders in Supplementary Methods 13 (the literal string "{N:null.differential_prevalence.ks_uniformity.D}"), Supplementary Methods 16 listed after 17, and duplicated passages in Supplementary Methods 3, 6 and 9. The cover letter matches every number I checked (80 modules, 720 cells over nine datasets, two defects found and fixed in the round trip, six defects found and fixed in the matrix, nine playbooks run three times), with two wording frictions and one inconsistency, in the reviewer list, which is said to be "drawn from the work cited" while the Biomni work of the proposed reviewer Jure Leskovec appears nowhere in the reference list.

My posture follows from the gap between what is measured and what an Article here needs to show. The reliability layer, the quantified negative results and the evaluation protocol are real contributions and the honesty is exemplary. What is missing is evidence that the platform moves a practitioner to a correct analysis on new data better than the routes it means to replace, which the paper itself defers ("left to a task-based comparison"), together with a handful of claim-scope repairs in the abstract and cover letter. These are addressable without dismantling the work.

## Who would be interested in the results, and why

Microbiome and metabolome researchers who want to rerun a published analysis on their own data get a sobering, useful quantification of what survives translation, 14 of 161 audited analyses carried with the paper's parameters, with the mechanism (role-synonym binding, 38 false hits in 433 cross-study probes) shown alongside. Builders of analysis platforms in any domain get a worked example of a reviewable plan layer and of an acceptance matrix whose refusal taxonomy (Fig. 2c) is directly imitable. The benchmark-rigour community, whose concerns the introduction cites (refs 7 to 11), gets a complete, distributed protocol for blind, run-once evaluation of a deterministic component, including a blinding timeline derived from commit histories rather than memory (Supplementary Fig. 3). Educators get protocol playbooks that load into a canvas as teaching objects. Users of language-model agents for data analysis get a measured caution, that repairs written against the set that inspired them transferred only 29, 25, 2 and 5 percent of the refusal failures open when they were written, and that a generic language model given the catalogue planned comparably to the shipped planner on the blind sets.

## Major strengths

1. Framing and reader path. The intention-first framing, the four sources over one registry, and the question "is a plan that executes the same as a plan that reproduces the analysis?" give the paper a spine that the abstract, the introduction and the Results all hold. The abstract even carries its own hedges, which is rare and earned here.

2. Claim-evidence discipline, including negative results. The paper quantifies what did not work and keeps the quantification in view (14 of 161; 20 of 38 entity bindings resolving to nothing; transfer of 29, 25, 2 and 5 percent; two of four own-data statements agreeing). The sentence "The rule planner is therefore the platform's weakest component" is the kind of statement reviewers usually have to extract from authors.

3. Reproducibility infrastructure. Frozen planner versions with recorded hashes, request sets committed before their first runs, pre-registrations for sets C to H, a blinding timeline derived by script from commit histories (Supplementary Fig. 3), a session ledger with briefs and token counts, and scripts that recompute the quoted numbers. This exceeds what the journal asks and is itself a contribution readers can copy.

4. Honest, specific limitations. The Discussion's final paragraph names each limit with its magnitude, and the limits are the right ones (label authorship, set authorship, registry vintage, single cohort, 49 unvalidated modules, two departures from uniform nulls, unrepresentative demo cuts). Nothing in it is boilerplate.

5. Display items that reconcile with the text. Wherever I could check panel numbers against text arithmetic within the packet, they agree (460 completed, 260 refused, 0 crashed of 720; 161 analyses; 38 of 433 and 14 of 22; the 9 of 9 round trip with 92 statistics-compared steps implied by the figure's 9 (8) row).

## Major concerns

**R1-M1.** Severity Major. Blocking Yes. Axis significance and demonstrated value.
Claim pointer. Abstract, "Meta2bAnalyst turns all four into executable workflows"; Discussion, "whether that places analyses better than a practitioner would from a menu is left to a task-based comparison".
Evidence pointer. Results, paper-derived plans, "Run on its own cohort's data, the IBD plan agreed with two of four statements fixed in advance" (Fig. 4c); a task-based or outcome measurement is elsewhere missing from the packet.
Concern. Every measurement in the paper concerns process (round trip, honest refusal, coverage, transfer), none concerns whether a user reaches a correct analysis on new data more reliably or faster than by the routes the platform means to replace. The single own-data test is thin and partly negative, and its two agreements are qualified in the paper's own figure, S1 "agrees in direction, not subjects, are treated as independent" and S2 "agrees on the size of the effect; the plan's step failed", with the value produced by a corrected hand run rather than by the plan as generated. The abstract's interface claim that "the interface shows every correction before anything runs" is likewise carried by design description and a browser-suite pass count, not by any measurement that a reader notices or benefits from the shown corrections. For an Article, the significance claim therefore rests on architecture alone, which the Discussion concedes but the abstract does not.
Resolution test. One scoped demonstration of outcome, for example the pre-specified statement-check design already built for the IBD cohort applied to at least one further paper and cohort, or a small task-based comparison against the menu route with the platform's own target users; or an explicit narrowing of the abstract and Discussion significance claims to the process guarantees that are measured.

**R1-M2.** Severity Major. Blocking No. Axis claim-evidence alignment in the abstract.
Claim pointer. Abstract, "Plans reloaded from the visual Workflow Builder matched their originals bit for bit across nine playbooks".
Evidence pointer. Results, builder section, "on the API path" and "the canvas's own save and load and the per-account sharing are exercised by the browser-level suite, not by this equivalence run"; Methods, tests, "Bit-for-bit identity of statistics is claimed within the deployment image on one host architecture" and "identity across hosts and image rebuilds was not tested".
Concern. The abstract states the strongest form of the property while the paper's own text narrows it twice, once on the path measured (API template save and load, not the canvas UI's own save and load) and once on the scope of identity (one image, one arm64 host). A reader who stops at the abstract takes "bit for bit" as a platform-wide guarantee, and the phrase is doing real persuasive work in the paper's strongest result.
Resolution test. Carry the two scopes into the abstract sentence (or replace "bit for bit" with "exactly, within one deployment image"), and add a cross-host or cross-image replication, or state plainly in the Discussion that none was run.

**R1-M3.** Severity Major. Blocking No. Axis claim-evidence alignment, vintage of the measured configuration.
Claim pointer. Abstract, "On new data, paper-derived plans executed but carried 14 of 161 audited analyses with the paper's parameters".
Evidence pointer. Results, "generated on 2026-11-06 by a model the platform no longer uses under a registry of 66 modules"; Methods, "the plans were not regenerated, so their coverage and tier counts describe the route as it ran on that date".
Concern. The paper-to-plan route is one of the two sources the cover letter calls new, yet its only quantified performance comes from a deprecated model and a 66-module registry, and the shipped configuration (80 modules, current model) is unmeasured. The reader cannot tell whether the shipped route is better or worse than the audited vintage, and the abstract presents the vintage number without the vintage.
Resolution test. Regenerate and audit at least one plan under the shipped registry and model under the same pre-specified rule, or state the vintage inside the abstract sentence itself.

**R1-M4.** Severity Major. Blocking No. Axis evaluation validity.
Claim pointer. Results, planner section, "The rule planner is therefore the platform's weakest component"; Methods, planner evaluation, the production configuration "was simulated from the recorded outputs rather than run on the held-out sets".
Evidence pointer. Supplementary Methods 7, the substitution takes "the recorded language-model output" of planning sessions and states "the platform's fallback has its own prompt, which was not run on these sets"; Fig. 5c and Supplementary Fig. 4c, where the generic language model (29 of 32 exact, 73 of 77 refusals) outperforms the shipped planner (24 and 66) on the sets blind to every version.
Concern. The configuration users actually receive, rules with a language-model fallback on plain clarifications, is never run on the held-out sets; it is simulated by substituting outputs from a differently prompted planning session. Combined with the paper's own finding that a generic prompt beats the shipped rules on the blind sets, the architectural argument for shipping the rule planner (determinism, evaluability) remains an argument, and the reader cannot tell what users gain or lose by it in the shipped configuration.
Resolution test. Run the true production configuration, with its own fallback prompt, once on sets F to H under the same protocol, or measure a downstream difference that would justify the choice, or mark the choice as unmeasured in the Discussion.

**R1-M5.** Severity Major. Blocking No. Axis evaluation instrument.
Claim pointer. Discussion, "its repairs were written by agent sessions on sets authored by agent sessions of the same model family as the language-model planner" and "no person outside those sessions audited the labels".
Evidence pointer. Supplementary Fig. 5c, inter-session agreement (kappa from 0.42 to 1.00 depending on set); Supplementary Methods 8, disputed requests left unresolved and debatable requests excluded from the secondary readings.
Concern. Every headline planner number (40 to 52 of 83, 117 to 149 of 187) is scored against reference labels written by model sessions, with moderate agreement on some sets, and the paper's well-built second labelling is still model against model. The Discussion concedes all of this, which is to its credit, but the concession does not cure the instrument, and the reference truth of the paper's central evaluation is never anchored outside the model family that produced the planners being scored.
Resolution test. A small expert-audited subsample (for example 50 requests spread across sets) with agreement statistics against the model labels, reported next to the headline numbers.

**R1-M6.** Severity Major. Blocking No. Axis positioning and novelty.
Claim pointer. Discussion, "What distinguishes the platform from menu-driven tools and from workflow environments is architectural"; Introduction, workflow environments characterized as "a tool palette in a workflow environment".
Evidence pointer. Main text, nothing further; Table S49, "Platform comparison (architectural)", exists in the packet only as a title, its contents not included.
Concern. Cited workflow environments already let users save, list, share, reload and rerun assembled workflows, so the Workflow Builder is not new as a category; what is new in the paper is the measured round-trip equivalence property and the typed-registry validation with shown corrections. The main text never states this difference, so the novelty of the builder rests on a comparison the reader cannot see, and the "tool palette" characterization of environments such as QIIME 2, which have their own provenance and semantic-type machinery, is thinner than those systems deserve.
Resolution test. Two or three sentences in the main text stating what the saved object here carries that saved workflows in the cited environments do not (typed registry validation, role binding, corrections shown before execution), with a pointer to Table S49, and a characterization of the cited environments that their own documentation would recognise.

## Minor comments

**R1-m1.** Severity Minor. Affected element. Abstract length.
Evidence pointer. Abstract as submitted.
Issue. By whitespace tokenization the abstract is 149 words, because three dash-joined word pairs in the first and fourth sentences each count as one token; counted as separate words it is about 152, over the 150-word ceiling.
Required correction. Trim two to four words so the count is unambiguously within the limit under any tokenization.

**R1-m2.** Severity Minor. Affected element. Figure 5, panel e.
Evidence pointer. Legend, "What became of the supported requests on those sets"; the main text cites Fig. 5a to d only.
Issue. Panel e is never cited in the text, so a defined display element is orphaned, and the panel-level check implied by the cover letter's script claim does not reach panels.
Required correction. Cite Fig. 5e at the sentence on the decomposition of plan items, or drop the panel.

**R1-m3.** Severity Minor. Affected element. Results, planner section, pooled differences.
Evidence pointer. Text, "+14 points (+4.4 to +23.3) and +17 points (+11.3 to +24.3)", against the Fig. 5c annotation "+14.5 points" and "+17.1 points".
Issue. 14.5 is printed in the text as 14, which is truncation rather than rounding, although Supplementary Methods 9 promises one decimal in figures "where the text rounds to integers".
Required correction. Print 15 (or 14.5) and 17 consistently in text and figure, and state the rounding rule.

**R1-m4.** Severity Minor. Affected element. Results, paper-derived plans, corrections count.
Evidence pointer. "46 corrections before execution in 26 of 81 steps", against plan sizes of "11, 19, 13 and 17 steps" (60 steps) in Methods and five bars totalling 71 steps in Fig. 4b.
Issue. The denominator of 81 cannot be reconstructed from any stated count in the packet (whether it sums plot steps, the own-cohort replay, or something else is not said).
Required correction. Define the 81 in one clause, or give the corrections per replay.

**R1-m5.** Severity Minor. Affected element. Methods, paper-derived plans, own-data table dimensions.
Evidence pointer. "932 taxa × 1,638 metagenomic samples; the 2,000 most abundant metabolites × 546 samples", against the demo cut "one sample per participant" with "the 578 species" in Methods, Demo datasets.
Issue. The two descriptions cannot describe the same bundled tables (932 against 578 species; 1,638 against 546 samples under a one-per-participant pairing rule that should give equal layer counts), and the packet does not say which assembly the own-data comparison ran on.
Required correction. State which HMP2 assembly the own-data comparison used, and reconcile or correct the dimensions.

**R1-m6.** Severity Minor. Affected element. Supplementary Methods 13.
Evidence pointer. The literal strings "{N:null.differential_prevalence.ks_uniformity.D}" and "{N:null.metabolite_class_enrichment.ks_uniformity.D}" in the submitted file.
Issue. Template placeholders were never substituted, so the two null-calibration departures that the Discussion asserts carry no numbers anywhere in the packet, and the cover letter's account of scripts that recompute every number is contradicted for this file.
Required correction. Run the substitution pass over the Supplementary Information and re-verify the built file.

**R1-m7.** Severity Minor. Affected element. Supplementary Information assembly.
Evidence pointer. SM17 listed before SM16; SM3 carries a repeated "For every set and version" passage; SM6 and SM9 each repeat a description of scoring and of the transfer matrix.
Issue. Editing residue suggests the Supplementary file missed the final build pass that the main text evidently received.
Required correction. Reorder, deduplicate, and regenerate the file from the build scripts named in SM16.

**R1-m8.** Severity Minor. Affected element. Fig. 4b legend versus Methods.
Evidence pointer. Legend tiers, "value is a column", "attached by name", "attached by role synonym", "reference level defaulted", "resolved to nothing", against Methods kinds, "a parameter alias, a column synonym or normalized name, the data layer, a default reference level, the first term of a formula".
Issue. Two non-identical correction taxonomies appear without a mapping, and a non-specialist cannot tell whether they are the same thing described twice; the two blue tones of the legend are also hard to tell apart at print scale, which is where the text's 15 role-synonym bindings live.
Required correction. Add one sentence mapping tier to kind (or stating that they differ), and increase the visual separation of the two blue categories.

**R1-m9.** Severity Minor. Affected element. Fig. 1 legend and panel a.
Evidence pointer. "MCP endpoint /mcp" in the panel, unexpanded in the legend.
Issue. The abbreviation is expanded only in the Methods; a figure-first reader meets an unexplained protocol name in a paper aimed at a broad readership.
Required correction. Expand MCP at first use in the legend.

**R1-m10.** Severity Minor. Affected element. Discussion, determinism parenthetical.
Evidence pointer. "a property, tested on every commit".
Issue. The packet evidences a round-trip record at the shipped commit plus source-level seeding tests; no statement says which determinism test runs on every commit, so the parenthetical outruns its shown support.
Required correction. Cite the test or workflow that runs per commit, or weaken the parenthetical to the shipped-commit run plus the source-level tests.

**R1-m11.** Severity Minor. Affected element. Abstract and Results, silence claim.
Evidence pointer. Abstract, "which shows that nothing fails silently"; Results, "found six defects that a status hid".
Issue. The six defects show that statuses did hide failures until they were found by reading results, so the matrix demonstrates that failures are announced, not that silence is impossible; the shipped fixes cover the six found, and the general claim is an extrapolation the sentence does not mark.
Required correction. Scope the sentence to the shipped matrix and the audited results (for example, no module in the shipped matrix crashes and every refusal names its condition), or attribute the guarantee to the matrix plus the result audit.

**R1-m12.** Severity Minor. Affected element. Cover letter, acceptance-matrix sentence.
Evidence pointer. "completed or refused with a reason that names the missing input", against Fig. 2c categories such as "needs a reference server (offline in this run)" and Methods, "names the missing input or the condition it needs".
Issue. Some refusals name conditions other than missing inputs, so the letter's wording is narrower than the platform's own behaviour and than the Methods' wording.
Required correction. Use the Methods wording, "names the missing input or the condition it needs", in the letter.

**R1-m13.** Severity Minor. Affected element. Cover letter, reviewer list.
Evidence pointer. "drawn from the work cited" above the suggestion of Jure Leskovec for "general-purpose biomedical AI agents (Biomni)".
Issue. Biomni and Leskovec appear nowhere in the manuscript's reference list (refs 1 to 33), unlike the other five suggestions, so the framing sentence is not true of the whole list.
Required correction. Cite the Biomni work in the manuscript, or drop the "drawn from the work cited" framing for this name.

**R1-m14.** Severity Minor. Affected element. Fig. 3c, left panel.
Evidence pointer. Legend, "the same Procrustes fit five times"; the panel as rendered shows three points before the fixes and four squares in the shipped era.
Issue. Five fits imply four comparisons per era, and the pre-fix era as drawn shows three, which the legend does not explain (overlapping differences or a missing point).
Required correction. State in the legend why the visible point counts differ between eras, or verify the rendering.

**R1-m15.** Severity Minor. Affected element. Fig. 4b, row labels and bars.
Evidence pointer. Rows such as "IBD plan (gingival cohort), 19 steps" drawn as bars of 16 entities.
Issue. The legend says bars are metadata entities, but the printed step counts beside entity bars invite misreading (19 against a bar that sums to 16).
Required correction. Add "entities" to the row labels or a note that steps and named entities differ per plan.

**R1-m16.** Severity Minor. Affected element. Declarations, funding.
Evidence pointer. "[To be completed by the authors before submission.]"
Issue. The placeholder is unresolved in the submitted packet.
Required correction. Complete the funding statement before submission.

## Technical failings that need to be addressed before the case is established

R1-M1 blocks in the present form. The paper measures its process properties well, but the Article's case needs at least one scoped, pre-specified demonstration that the platform moves a user toward a correct analysis on data the platform has not seen, or an explicit narrowing of the significance claims to the guarantees that are actually measured. Nothing else in my list blocks.

## Assessment against the journal criteria

Originality. The combination is original and clearly differentiated in the packet's own terms. Four plan sources over one typed registry with one executor layer is a new architecture for a microbiome platform; the measured round-trip equivalence, the acceptance matrix with a refusal taxonomy, and the blind, run-once evaluation with a commit-derived blinding timeline are, as far as the packet shows, new as measurements. The weakest originality link is the Workflow Builder as a category, since saved, shared, reloaded workflows exist in the cited environments and the main text does not say what is added (R1-M6).

Scientific importance. The negative results are important and will be cited, especially 14 of 161 for paper-to-plan coverage with the binding mechanism, and the uneven transfer of planner repairs. The positive results are solid properties of the shipped artifact. What limits importance is the absence of any outcome-level demonstration (R1-M1) and the fact that the paper's own comparators show a generic language model planning comparably or better on the blind sets while the shipped configuration was simulated rather than run (R1-M4).

Readership. The fit to a broad methods readership is real. The reliability-layer pattern, the acceptance matrix, and the evaluation protocol generalise beyond microbiome-metabolome data, and the paper says so without overclaiming domain reach. The platform itself serves a substantial community, and the paper-to-plan audit speaks to anyone who has tried to port a published analysis.

Technical soundness. Within the packet, claims are generally matched to evidence at a level few platform papers reach, with the specific exceptions raised above (abstract scopes in R1-M2, the vintage configuration in R1-M3, the simulated production mode in R1-M4, the model-authored reference labels in R1-M5). Internal arithmetic I could check reconciles, with the unreconstructable 81-step denominator (R1-m4) and the HMP2 table dimensions (R1-m5) as the two consistency defects, and the Supplementary file's placeholders and ordering as assembly defects.

Readability for non-specialists. The spine of the paper is clear and the abstract is a model of scoped claims. The Results paragraphs are dense, long sentences carry many qualifiers, and the tier vocabulary of Fig. 4b arrives with two unlabeled taxonomies (R1-m8); a reader outside microbiome informatics will work hard in the planner and paper-to-plan sections. The figures are largely self-contained against their legends, with the exceptions noted (MCP, point counts in Fig. 3c, steps against entities in Fig. 4b).

## Assessment boundary

The contents of Supplementary Tables S1 to S54 are not in the packet, so every number resting on them was accepted on the manuscript's word. This includes the second-labels comparator for the shipped planner ("the shipped planner 21 and 66 of the same", shown in no figure in the packet), the 55-of-490 relabelling count, the coverage verdicts behind the 161 and the 14, the 46 corrections and the 81 steps, the parity probes, the null-simulation magnitudes (placeholders in any case), the user-error probes of Table S39, the session ledger, and the platform comparison of Table S49. Supplementary Figures 1 and 2 were not in the packet, so their legends were assessed from text only. The evidence and software repositories are outside the packet, so commit-history claims (Supplementary Fig. 3), test counts, and the distribution of records were checked only for internal consistency, not against the repositories. I did not run the software, per the brief. The main-text word count is by inspection, roughly at the 3,000-word guideline and far below the 5,000-word ceiling. Figure panels were assessed as the provided PNGs at their provided resolution, so print-scale legibility of the smallest segments could only be judged from those renders.

## Recommendation posture

Major revision. The platform, its measurements and its candour are close to what an Article needs, but the case for significance rests on process properties while the paper's own framing invites an outcome-level demonstration or a correspondingly narrowed claim, and several abstract and cover-letter sentences outrun the scopes the paper itself states. The required work is scoped experiments and disciplined claim repair rather than new science, so I do not lean toward rejection.
