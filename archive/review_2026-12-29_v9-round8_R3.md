# Reviewer 3

## Overall assessment

I reviewed this manuscript with an emphasis on reproducibility and clarity. I asked whether a careful reader could re-derive every headline number from the described procedures (commits, commands, parameters, seeds, counts, inclusion rules), whether terms are defined at first use and hold one meaning, whether the prose is readable for a non-specialist, and whether the abstract, Results, Discussion, Methods, figure legends and cover letter agree in wording and in scope. On the first axis the manuscript is unusually strong. Nearly every headline number I tested closes arithmetically inside the packet. The acceptance matrix closes as 720 cells (80 modules on 9 datasets) with 460 completed and 260 refused, and the per-dataset bars of Fig. 2b (43/37, 24/56, 74/6, 67/13, 64/16, 65/15, 34/46, 67/13, 22/58) sum to those totals, as do the nine refusal groups of Fig. 2c. The round trip closes as 93 steps per round over nine playbooks, 279 executions over three runs, 92 with statistics compared. The paper-plan records close as 46 records in 26 of 81 steps (60 bundled-cohort steps, 19 own-cohort steps, 2 corrected runs) and the ablation closes as 81 less 2 corrected less 7 summarising steps equals 72, split 27 recorded and 45 not, with 8 plus 13 plus 6 and 31 plus 14 and 54 plus 14 plus 4 all summing. Coverage closes as 161 analyses (19, 49, 40, 53) with 14, 30 and 117, and the entity counts close as 38 (15 by role synonym, 1 by name, 2 defaulted, 20 unresolved) and 455 (433 without and 22 with a counterpart, 38 false hits at 16, then 36, then 38, and 8 right hits plus 14 misses). The planner evaluation closes as 490 requests (23, 86, 35, 76, 70, 91, 42, 67) with 171 supported and 319 refusal requests under the first labels and 119, 352 and 19 unresolved under the second, the transfer percentages match the pools given in Supplementary Methods 9 (31 of 106 is 29.2 percent, 20 of 79 is 25.3, 1 of 40 is 2.5, 2 of 39 is 5.1), the language-model counts (29 of 32 and 73 of 77 against 24 of 32 and 66 of 77) match Supplementary Fig. 4c, and the release-planner counts (127 of 171 and 265 of 319, and 153 and 314 without set A) close against set A's first-label split of 18 supported and 5 refusals. Procedures are named to the level of commits (the five planner versions with hashes, the release commit 1bb3a27, the capture commit fa14ef9, the prompt freeze f9b87f3), scripts, seeds (20261214 for the bootstrap and the PERMANOVA subset; fixed seeds for every planted test), matching constants, and the record files said to hold each result.

On clarity the manuscript falls short of what the journal asks for readers who are not specialists. The main text runs to 4,998 words by my count of the packet file, two words under the 5,000 ceiling and far above the 3,000 guideline, and the abstract sits exactly at 150 words; the compression that this required has been paid for in sentence structure, with single sentences that carry a dozen or more numerals and several nested qualifications. I also found two internal inconsistencies that a careful reader cannot resolve from the packet (the release-planner paragraph contradicts itself about whether the added lines changed a verdict; MaAsLin3 cannot be placed in the five-class fidelity partition from the text), and one display-item label that appears to miscount the schemas probed. All of these are fixable by text and figure edits.

I could not verify anything that lives outside the packet. The contents of the 67 supplementary tables, the repositories, the scripts and the distributed records were not available to me, so every claim that resolves into a table or a repository file was checked only for internal consistency against the main text, Methods and figures. Nothing I found undermines the measurements themselves. The scope discipline is real and consistent across sections (identity claimed within one image build on one host and not across hosts; the show-before-run claim scoped to the interface; the guarantee covering plans through the executor and not the MCP tool; "no gain over a menu is measured"), and the same scopes appear in the abstract, Table 1, the legends and the cover letter.

## Who would be interested in the results, and why

Builders of analysis platforms and of language-model agents for data analysis would get a transferable evaluation protocol from this paper: request sets authored by isolated sessions and committed before first runs, planner versions frozen and hashed, blinding status derived by script from commit histories rather than from memory, pre-registrations, and a sensitivity analysis of the label instrument itself. Microbiome and metabolome researchers who want to carry a published Methods section to new data would get a quantified answer about how much survives the transfer (14 of 161 analyses with the paper's parameters under one enumeration, 14 of 133 under the other, bounded between 9 and 17 across the two audits) together with a mechanism for the failure (the role-synonym tier adds false hits without recovering a counterpart on the 455 cross-study probes). Users of workflow systems get a precise statement of what a saved plan does and does not guarantee, including the honest boundary that the canvas's own save-and-load and cross-account sharing are shown to complete but not to preserve identity.

## Major strengths

1. The arithmetic is re-derivable. I list in the overall assessment the chains I verified; none failed. Percentages, denominators, per-panel sums and per-paper stacks agree between text, figures, legends and Supplementary Methods wherever the packet allows the check.
2. Provenance is stated at the level a re-analyst needs. Each planner version carries its commit and a recorded SHA-256 of its source; the diff of the release planner against the last revision is given as a command and a count (288 lines added, 8 removed); each acceptance-matrix dataset family names its role mappings and every cell's record is said to repeat the parameters it ran with; the bootstrap seed is fixed so that each interval regenerates.
3. Claims are matched to their evidence and the scopes are stable across the paper. The abstract, Table 1 and the cover letter all scope the bit-identity claim to one session, cohort, image and host, with one further x86 repetition; the coverage headline is always quoted as "9 to 17 analyses (133 to 161, two model sessions' enumerations)"; the weakest component is named as such ("The rule planner is therefore the component the evidence supports least"); and the paper states what it does not measure ("no gain over a menu is measured").
4. The blinding instrument is itself checkable. A script derives blind, qualified and in-distribution status from the commit histories of both repositories; the timeline distinguishes the baseline's content freeze (4 December) from its recorded hash (the morning of the evaluation); push events fetched before a stated cutoff corroborate the December 13 to 14 artefacts; and the one order that is not on record (set A's items and first results committed together) is said to be not on record.
5. Defects are disclosed where they were found. Two builder defects and six library defects, each fixed and pinned by a test; three account-isolation gaps closed; the six stale-registry cells re-run under a correction rule committed before the re-run; and the six defects' reach into the planted tests is tabulated (Table S58).

## Major concerns

**R3-M1.** Severity Major. Blocking No. Axis Readability for non-specialists.
Claim pointer. The abstract sentence "On nine datasets every module, one parameterization each, completed or refused, error text recorded: failures are announced, not analyses validated." and the Results sentence "Each revision raised refusal accuracy on the set that inspired it by 40, 35, 30 and 21 points, but on the sets blind to both the earlier and the later version the same revisions fixed, in gross, 29.2%, 25.3%, 2.5% and 5.1% of the refusal failures open when they were written, 31 of 106, 20 of 79, 1 of 40 and 2 of 39, while opening 12, 5, 0 and 1 new ones, so that the net was 19, 15, 1 and 1 (Fig. 5a, b; Table S12; the sets in each pool, Supplementary Methods 9)."
Evidence pointer. Packet item 1. My word counts from the packet file give 150 words for the abstract and 4,998 for the main text from the first Introduction paragraph to the end of the Discussion, against a guideline of about 3,000 and a ceiling of 5,000; the Methods add roughly 6,200 more.
Concern. The limit is met, so the problem is not length alone but the sentence structure the compression forced. The transfer sentence above asks a reader to hold eighteen numerals and four clause boundaries; the abstract's matrix sentence is elliptical to the point of ambiguity on a first read; and the module-library sentence "Those completing number 7 that run published software, 12 reimplementations, 7 that follow a published approach, 4 approximations and 44 without a fidelity record, and the ones among them that name their engine number 5, 8, 7, 2 and 6 in that order" uses "number" twice as a verb over five paired lists and is close to unparseable. The Methods carry the same style (the Planner evaluation paragraph runs to sentences well over a hundred words). A reader who is not a specialist in agent evaluation, which the journal's readership includes, cannot carry these sentences.
Resolution test. An edit pass that shortens sentences, moves per-item enumerations into the tables that already exist (Tables S12 and S13 hold them), keeps at most one qualification per clause, and is validated by a read-through from someone outside the subfield.

**R3-M2.** Severity Major. Blocking No. Axis Consistency across sections.
Claim pointer. "The added lines changed no verdict on these sets; the modules they name are in no set." (Results, the release-planner paragraph.)
Evidence pointer. The same paragraph states "the two differ on one refusal request of set F and on none of the two sets blind to every version (Table S15)" and gives 267 refusals correct for the last revision against 266 for the release planner under the second labels; the cover letter and Table 1 both say the release planner "matched the last revision on all but one request".
Concern. As written the paragraph asserts both that the two planners differ on one verdict and that the added lines changed no verdict. A reader cannot tell whether the one differing request of set F is caused by the 288 added lines, by the 8 removed lines or by something else in the diff, nor which sets "these sets" covers (set F, all eight sets, or only the two blind sets). The point matters because this paragraph is the paper's only evidence about what the release change did, and the surrounding abstract, Table 1 and cover letter all repeat the "all but one" formulation.
Resolution test. State where the one differing verdict sits, what caused it, and restrict the sentence to the sets on which it is true; Table S15 presumably holds the answer.

**R3-M3.** Severity Major. Blocking No. Axis Terms used with one meaning.
Claim pointer. "the other 46 carry no such field, among them the MaAsLin3 approximation, which the registry names and the result does not (Table S66)." (Results, the module-library section.)
Evidence pointer. Methods, Module library, cites reference 28 (the MaAsLin 3 paper) inside "12 reimplement a published method ^26,27,28,29,30^" and illustrates the four approximations with UniFrac and a MIMOSA2-style module; the Supplementary Fig. 6 caption calls the same engine "a disclosed approximation"; Fig. 4c shows the plan step "MaAsLin 3, no random effect". The scoping sentence "the planted-structure and reference tests address that for the 11 reimplementations that have them and for no other module" depends on the partition.
Concern. The five-class fidelity partition (7 published software, 12 reimplementations, 8 in the style of, 4 approximations, 49 without a record) is a headline of the library analysis and is displayed in Fig. 2a, but from the packet a reader cannot place MaAsLin3 in it, because one section attaches its citation to the reimplementations and two other places call it an approximation. The counts still sum to 80 and to 74 completing, so I take the partition itself as consistent, but the classification of this one module is not derivable from the text.
Resolution test. Name MaAsLin3's class once in Methods from the registry record, align the citation, and confirm that the classes still sum to 80 and to 74.

## Minor comments

**R3-m1.** Severity Minor. Affected element. Figure 4, panel d, axis label and row counts.
Evidence pointer. Panel d's axis reads "% of the schema's probes without a counterpart in the target schema that returned a hit (6 bundled schemas)"; the panel lists eight schemas and Methods says "the metadata tables of 8 bundled datasets" with "all 56 ordered pairs of the 8 schemas".
Issue. The label appears to say six schemas where eight are listed and eight are described in Methods. Separately, the row-level probe counts are difficult to read in the rendered figure and the legible values (168, 79, 59, 45, 37, 17, 17, 7) sum to 429 against the 433 of the panel title; one digit may render poorly rather than the rows failing to close.
Required correction. Verify the printed label against the eight schemas and confirm the printed row counts sum to 433.

**R3-m2.** Severity Minor. Affected element. Results sentence "Separately, all 13 sample-data sets pass the acceptance harness, which replays whole plans through the live stack (Methods)."
Evidence pointer. Methods, Tests, regression and acceptance, where the 13 are defined (seven demo datasets with the multi-site dataset run once per body site, plus five collections).
Issue. At its first and only use in the main text the number 13 is unexplained; the reader has met nine datasets and 720 cells.
Required correction. Add a clause at first use deriving the 13 from the seven datasets, the per-site re-run and the five collections.

**R3-m3.** Severity Minor. Affected element. Results sentence on the null simulations, "differential prevalence, calibrated at every cut checked but with a spike-train null distribution".
Evidence pointer. Supplementary Methods 13 gives the designs and the KS statistics but never uses the phrase "spike-train"; Table S43 (not in the packet) is the only place the shape appears.
Issue. The term is undefined and the "calibrated at every cut checked" clause is compressed beyond recovery.
Required correction. Define the shape in one plain clause or drop the metaphor and point to Table S43.

**R3-m4.** Severity Minor. Affected element. Fig. 5a legend, "(in-distribution)".
Evidence pointer. Methods, Terms, defines blind and qualified but not in-distribution; the definition sits in Supplementary Methods 3.
Issue. A display-item legend uses a term the main text never defines.
Required correction. Add in-distribution to the Terms paragraph alongside blind and qualified.

**R3-m5.** Severity Minor. Affected element. Cover letter, "Development of the platform, the analysis, the blind authoring and labelling sessions and the drafting of the manuscript were assisted by large language models, as documented in the Methods".
Evidence pointer. Methods, Use of large language models, states that these activities "were carried out in agent sessions of that family, directed by the authors".
Issue. "Assisted by" understates the Methods disclosure, which says the sessions carried the work out; the two documents should not differ in the strength of a disclosure.
Required correction. Align the cover letter wording with the Methods formulation.

**R3-m6.** Severity Minor. Affected element. Discussion sentence "What the platform guarantees is narrower than correctness: that a plan is what it says, that what runs is the plan, and that a step which cannot run says why".
Evidence pointer. Results, the ablation paragraph ("Run as written, 21 of the 27 recorded steps fail or differ"); Methods, System architecture (corrections applied and recorded).
Issue. "What runs is the plan" can be misread as the plan as written, which the paper's own ablation shows is not what runs; what runs is the reconciled plan.
Required correction. Rephrase to "what runs is the plan as reconciled, with every change recorded and shown".

**R3-m7.** Severity Minor. Affected element. Supplementary Fig. 6 caption, "refused unless demo mode is asked for".
Evidence pointer. Missing elsewhere; "demo mode" appears nowhere in the main text or Methods.
Issue. A mode of the platform is named once in a legend and defined nowhere.
Required correction. Define demo mode at the caption's first use or remove the dependency on the term.

**R3-m8.** Severity Minor. Affected element. Results sentence "The production configuration, in which the language model is consulted only where the rules return a plain clarification, was simulated rather than run".
Evidence pointer. The parenthetical definition appears in Table 1 and in Methods, Terms; the first use in the Results precedes both.
Issue. A load-bearing term is used in the Results before it is defined anywhere the reader has passed.
Required correction. Move the parenthetical definition ("one with no named unavailable method and no missing data") to the term's first use in Results.

**R3-m9.** Severity Minor. Affected element. Abstract, Results ("only a reference level or a covariate list is changed") and Fig. 1b, which all describe the retry as "changing" a reference level or covariate list.
Evidence pointer. Methods, The executor's retry, states the mechanism precisely ("A parameter is then dropped only if it is the reference level"; "A list is filtered only if it is one of the covariate lists").
Issue. The short form says "changed" where the mechanism is a drop or a filter of the named parameter; only Methods states this.
Required correction. State the drop-or-filter mechanism once in the Results where the retry is introduced, keeping the short form elsewhere.

**R3-m10.** Severity Minor. Affected element. Results sentence "The same protocol ran once more on a hosted x86 runner, on images built from the same commit (Methods): identical again in 9 of 9 playbooks."
Evidence pointer. Methods, Workflow Builder round-trip protocol, where the x86 comparison covers statistics over steps completing on both hosts and counts a step with empty statistics on both hosts as compared and identical.
Issue. "Identical again" does not say what was identical (plans, layouts, outcomes, statistics), and the empties-count-as-identical convention that qualifies the 73 of 92 figure is stated only in Methods.
Required correction. Say in the Results sentence what the x86 run compared and note the convention.

**R3-m11.** Severity Minor. Affected element. Supplementary Methods 2, "Sessions are file-name presets: 195 microbiome-only, 240 two-omics, 50 metabolome-only, 5 empty".
Evidence pointer. Missing; the term "file-name preset" is not defined.
Issue. The sentence is cryptic and the counts' denominator (requests, papers, sessions) is unstated.
Required correction. Define the term and state what the four numbers count.

**R3-m12.** Severity Minor. Affected element. Supplementary Methods 2 versus Supplementary Methods 4 on set authoring.
Evidence pointer. SM2 says sets B to E "ran prescribed searches in a fixed order"; SM4 says "The search topics of sets A to E were chosen by that session's author".
Issue. The two statements leave unclear who prescribed the searches for sets B to E and when, which matters for a reproducibility narrative built on commit times.
Required correction. Reconcile the two statements (who wrote the searches, in which artefact, before which run).

**R3-m13.** Severity Minor. Affected element. Reference list (items 1 to 33) against Supplementary Methods 17.
Evidence pointer. SM17 names HAllA, OPLS-DA, similarity network fusion, iCluster, SPIEC-EASI and the partial Mantel method as reimplemented or pinned implementations; none has an entry in the reference list.
Issue. The reimplementations are tied to published methods by table (Table S53, not in the packet) rather than by citation, and several methods are uncited anywhere.
Required correction. Add the primary citations for each reimplemented method, or state in Methods that the module-to-reference mapping is in Table S53 and cite there.

**R3-m14.** Severity Minor. Affected element. Declarations, Funding.
Evidence pointer. "[To be completed by the authors before submission.]"
Issue. The placeholder remains.
Required correction. Complete before submission.

**R3-m15.** Severity Minor. Affected element. Abstract length.
Evidence pointer. A whitespace count of the abstract in the packet gives exactly 150 words; SM16 says the build checks the journal limits "with the abstract counted two ways".
Issue. The abstract sits at the ceiling with no margin, so any counting convention that splits hyphenated tokens or parentheticals would exceed it.
Required correction. Trim a few words to leave a margin under the least favourable convention.

**R3-m16.** Severity Minor. Affected element. Style in the module-library section.
Evidence pointer. "the other 1 (sparse canonical correlation analysis, CCA) to behaviour tests only"; "Those completing number 7 that run published software...".
Issue. Numeral-as-noun constructions ("the other 1") and verb-as-noun constructions ("Those completing number 7") add parsing load in the section where the reader must track five classes.
Required correction. Prose edit ("the twelfth"; restructure the completing-modules sentence as a small table or list).

## Technical failings that need to be addressed before the case is established

None blocks as drafted. R3-M1, R3-M2 and R3-M3 must be fixed for the record to be self-consistent and readable, but none of them undermines a measurement, and the corrections are textual.

## Assessment against the journal criteria

Originality. The platform idea (one registry, four sources of plans, one reconciling layer) is positioned honestly beside menu platforms and workflow environments the paper cites, and the paper does not claim capability novelty over them. What appears new, as far as the packet shows, is the measurement discipline: request sets authored blind and committed before first runs, planner versions frozen with hashes, blinding status derived by script from commit histories, pre-registrations, and an ablation that separates what the reconciling layer changes from what the plans say. The protocol-as-contribution claim ("the protocol that found them is distributed for other platforms to apply to their own components") is the original core.

Scientific importance. The durable results are the negative one with a mechanism (executed is not reconstructed; run as written, 21 of 27 recorded steps of the paper plans fail or differ; the role-synonym tier adds false hits without recovering a counterpart on 455 probes) and the uneven transfer of the planner revisions (net 19, 15, 1 and 1 on strictly blind pools, with the release planner indistinguishable from the last revision and the language model no better on exact planning). Both tell other builders what to expect, which is what the paper says it wants to offer.

Readership. The platform targets microbiome and metabolome analysis, and the evaluation protocol generalizes to any component driven by language models, so the audience spans microbiome researchers, metabolomics researchers and agent builders. The limit on reach is not scope but prose density (R3-M1).

Technical soundness. Claims are matched to evidence to an unusual degree, and the scope statements are stable across abstract, Results, Discussion, Methods, legends, Table 1 and cover letter. Where I pressed on numbers they closed. The exceptions are the two internal inconsistencies (R3-M2, R3-M3) and a figure label (R3-m1). The heavy reliance on model-session labels, audits and even drafting is disclosed at every use and bounded by second sessions and fixed rules, but no person verifies any ground truth, which the paper itself names as its weakest link; I note it here as disclosed rather than as an overclaim.

Readability for non-specialists. Currently the weakest criterion. The vocabulary is well managed (terms are defined at first use, abbreviations are expanded, the reliability layer is tied to the executor in one sentence), but sentence length and numeral density defeat the effort, and the main text's position two words under the ceiling suggests the compression cannot be relieved without cutting material or moving it to tables.

## Assessment boundary

I worked only from the twelve packet items. I did not run the software, fetch either repository, or open any distributed record, script or dataset, so every commit, hash, seed, session ledger entry and record file is taken as described rather than verified. The contents of the 67 supplementary tables are not in the packet; every count that resolves into a table (for example S12, S13, S15, S36 to S38, S54 to S57, S65, S67) was checked only for internal consistency against the main text, Methods and figures, not against the tables themselves. Supplementary Figures 1 and 2 are referenced in the Supplementary Information but were not among the packet's figure items, so I could not view them. Figures were read as rendered images; small numerals, notably the per-row probe counts of Fig. 4d, could not be verified digit by digit, and I flag them as items to confirm rather than as established errors. The four request-set source papers of the planner evaluation and the papers behind the remaining demo datasets are identified only in tables not in the packet. I did not recompute bootstrap intervals or rerun derivations; I checked counts, percentages and interval endpoints for internal consistency. The claims that depend on what an agent session read (briefs, blinding of sessions, the model version behind each session) cannot be checked from the packet at all.

## Recommendation posture

Major revision. The measurement record is re-derivable to a degree I rarely see and the claims are honestly scoped, but the manuscript must resolve its two internal inconsistencies and the figure-label discrepancy, and be rewritten for sentence-level clarity, before a non-specialist reader can carry the case it makes. These are text-level repairs, and none of them removes a measurement from the paper.
