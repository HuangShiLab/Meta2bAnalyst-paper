# Simulated peer review for Nature Methods, round 4. Reviewer 2

## Review setup

- Input scope. Every packet item was opened once with the Read tool, and nothing else was opened. The main text (abstract, Introduction, Results, Discussion, Methods, Declarations, references, figure legends, Tables 1 and 2); the Supplementary Information (SM1 to SM7, the list of tables, the legends of Supplementary Figs. 1 and 2); Supplementary Tables S1 to S18, read in five chunks; Fig. 1, Fig. 2, Fig. 3, Supplementary Fig. 1 and Supplementary Fig. 2 as images; the cover letter. The three reference files of the review method were read in my own context.
- Assessment boundary. I review the manuscript as submitted. I had no access to the data, the code, the two repositories, the pre-registrations, the commit history, the change logs or the re-checking script that the text and the cover letter refer to. Where a claim can be settled only there, I say that it is not assessable from the manuscript and do not assume it to be true or false. Counts that I made by hand from the per-item tables (Tables S7 to S11) are offered for the authors to confirm, not as corrected results.
- Shared manuscript claim summary. Meta2bAnalyst is an open, container-deployed platform in which a typed registry of 66 modules is composed into executable microbiome and metabolome workflows by three plan sources (a natural-language planner, paper2agent and study-type playbooks), with one deterministic layer that resolves entities against the user's data, repairs naming errors once and refuses when data are absent. Plans generated from four papers executed 49 of 60 steps on a bundled cohort, the other 11 stopping on a disclosed cause, and five playbooks ran to completion on landmark datasets. The natural-language planner was then evaluated like a predictive model, with five frozen versions each run once on five held-out request sets (290 requests from 24 papers). Repairs raised refusal accuracy by 21 to 40 points on the set that inspired them and by 0 to 4 points on the next blind set. Measured blind, the shipped planner refused 46 of 55 unsupported requests and planned 5 of 15 supported requests exactly, against a perfect score on the development benchmark, and the authors propose the freeze, blind-author, pre-register, run-once protocol as a reporting standard for analysis agents.

## Reviewer 2

### Overall assessment

The paper does two separate things. It describes a platform, and it reports a blind evaluation of one of the platform's components. The evaluation half is the stronger one. The freeze-and-hash protocol, the isolated authoring of four sets with verbatim provenance, the commitment of each set before its first run and the reporting of the blind number beside the in-distribution number are a model of how a rule-based planner should be judged, and the result itself (large in-distribution gains, small gains on the next unseen set) is reported without softening.

The platform half, which carries the title, is less established than its numbers read. Three findings in the packet drive my assessment. First, the execution evidence for paper2agent and for the playbooks counts steps that completed. The manuscript does not show that a completed step ran with the grouping variable, reference level and covariates that the paper or the study type specified, and several reported successes are runs in which a role was filled by a surrogate column. Second, the deterministic layer that the authors name as their contribution is supported by one small experiment on misspelled column names. The repair and refusal guards have no reported measurement, the planner benchmarks carry no metadata and so never exercise the layer, and Fig. 1c draws the playbook source as bypassing it. Third, the blind evaluation measures the rule planner with the language-model fallback switched off, against reference labels that are inconsistent within and across sets and were written by model sessions of the same class that wrote the planner. Its headline transfer claim holds for the chronologically next set and is weaker than stated for the one set that is blind to every version.

Supported by the packet. The cells I recounted in Tables S8 to S11 reproduce the corresponding cells of Tables 1 and S5, with one ambiguity (HB47). The module counts by category and implementation class reproduce from Table S1 (6, 23, 10, 20 and 7; 8, 45, 11 and 2). The four-paper and playbook counts are internally consistent across the Results, Table S17, Table 2 and Fig. 3. The null-calibration and planted-chain numbers in the Results match Tables S12 and S16 and Supplementary Fig. 1. The abstract is about 146 words by my count, unreferenced.

Weak. The meaning of "executed" (R2-M1); the evidence for the reliability layer and the claim that every plan passes through it (R2-M2); the generality of the transfer conclusion (R2-M3); the validity of the reference labels (R2-M4); the relation between what was measured and what is shipped, and the absence of a fair language-model comparator (R2-M5); the validity of named-method modules (R2-M6).

Not assessable from the manuscript. Whether the repositories are public and complete at submission; the planner hashes and the order of commits; the test counts (993, 357, 48, 23 and 16) and what the 23 fixture tests assert; the acceptance matrix (63 of 66) and the acceptance harness beyond the statements given; the six latent defects; the contents of the pre-registrations; the cover letter's 107 re-checked numbers.

### Who would be interested in the results, and why

Builders and evaluators of language-model analysis agents, because the paper gives a concrete and cheap protocol and a concrete failure (repair on a held-out set that carries little to the next set). Microbiome and metabolomics groups that want a container they can run on an intranet with 66 modules, a paper-to-plan path and study-type templates. Researchers concerned with computational reproducibility of published analyses, for whom paper2agent is a deliberate alternative to code-writing agents. Statisticians who work on compositional and multi-omics methods will want to know how the 45 Python implementations of named methods relate to the reference software.

### Major strengths

- The evaluation protocol and its transparency. Frozen and hashed planner versions, isolated authoring sessions, sets committed before their first run, endpoints fixed in advance for sets C to E, one run per cell, and every residual failure listed with the planner's own account (Table S6).
- Per-item provenance. Verbatim Methods quotes for 267 of 290 requests, verified programmatically, with the unverifiable remainder disclosed (Methods, "Held-out request sets").
- Honest-failure design. Refusal in place of substitution, cascade-skipping of dependents while independent branches continue, a report that always runs, and user confirmation before execution on the web path.
- Disclosure of limits. The blinding record, the unmeasured fallback, the refusal-heavy composition of the sets, model authorship of code, tests, sets and text, and the two disclosed approximations are all stated by the authors.
- Engineering discipline that can be checked later. A registry and executor contract enforced by a test, frozen plan fixtures replayed through the real executor, and an implementation class for every module in Table S1.

### Major Concerns

#### R2-M1 [experimental-design]

**Severity** Major
**Blocking** Yes
**Axis** technical soundness (experimental design, with a claim-moderation element)
**Claim pointer** The abstract states that plans from four papers executed 49 of 60 steps, each other step stopping on a disclosed cause, and the Discussion states that published analysis plans execute on corresponding data without intervention once the reliability layer absorbs vocabulary differences.
**Evidence pointer** Results, section "paper2agent and playbooks execute published and study-type analyses", paragraph opening "paper2agent extracts the Methods section"; Table S17 (counts and a cause column only); Fig. 3a and its legend (all four plans on the Huang 2021 cohort); Methods, sections "paper2agent" (24,000-character window) and "Tests, regression and acceptance" (the paper2agent browser flow stopped on HTTP 429); Table S15 (11 calls in the plan_from_paper scenario); Fig. 1a (unmatched analyses go to a feature-request pool).
**Concern** The manuscript's only evidence for the feature named in the title has four gaps. (1) Executed means completed. For none of the 60 steps does the manuscript say how the metadata parameters were obtained (user mapping, exact match, synonym, fuzzy match or one-shot repair), whether any grouping column was filled by a column with another meaning, or whether the plans were edited before confirmation. For the Lloyd-Price plan 19 of 19 steps executed on a gingival cohort, and the text does not say how an inflammatory bowel disease grouping was resolved there, although for the Zhou and Shibl plans the same kind of column is said to have no counterpart in the metadata. (2) Three of the four plans ran on data unrelated to the paper. That shows that the modules run on some data, not that a published analysis was reconstructed. The only numerical check is for the Huang plan, two statistics, one of which (Procrustes r = 0.301 against 0.53) differs from the paper. (3) The denominator is the generated plan, not the paper. How many analyses each Methods section contains, how many became plan steps and how many went to the feature-request pool of Fig. 1a are not reported, so plan recall is unknown. (4) The number of plan-generation attempts per paper, whether the frozen fixtures are first outputs, the full step lists and the source of the two Huang statistics are absent from the Supplementary Information, and the only end-to-end test of the live paper2agent chain in the browser suite failed. The platform also curates HMP2/IBDMDB data (Fig. 3c; Table S13), the cohort of reference 1, so execution on corresponding data was possible for at least a second paper.
**Why it matters** The 49 of 60 figure is the first quantitative claim in the abstract and the basis for "turning published Methods into executable workflows" in the title. If some executed steps ran on a surrogate grouping column or depend on a hand-made mapping, the figure overstates what paper2agent does without intervention, and the reader cannot tell.
**Resolution test** Provide a per-step table for all 60 steps with paper, step, module, parameters as generated, how each metadata parameter was resolved (tier or user mapping), whether one-shot repair fired and what it reset, and outcome. State the number of plan-generation attempts per paper and whether plans were edited. Run at least one further paper on its own public data (the shotgun and metabolome layers of HMP2/IBDMDB for reference 1) and report at least one statistic per paper that the paper itself reports. Report, per paper, the analyses in the Methods section against plan steps and feature requests. Make the browser flow pass, or show the live chain output for one paper. If any executed step depended on a user mapping or on repair, say so in the Results and in the abstract.

#### R2-M2 [mechanism-evidence]

**Severity** Major
**Blocking** Yes
**Axis** technical soundness (mechanism evidence, reproducibility)
**Claim pointer** The Introduction states that three plan sources share one contract, the Results that three guards run on every plan regardless of source, the Discussion that the contribution is how the parts are held together, and the abstract that the layer resolves entities, repairs naming errors once and refuses when data are absent.
**Evidence pointer** Fig. 1c and its legend; Methods, sections "Playbooks", "paper2agent" (stage 3) and "Reliability layer"; Results, section "A deterministic reliability layer" (32 perturbations); Supplementary Method SM5; Table S13; Fig. 3c; Table 2; Methods, section "Development planning benchmark" (session context carries no metadata columns); Results, paragraph opening "Playbooks encode" (ANCOM-BC threading bug).
**Concern** (a) The architecture claim is not consistent within the manuscript. Fig. 1c draws the playbook source with an arrow straight into the executor, while the natural-language planner and paper2agent pass through the shared layer; the legend says all three converge on it. The Methods then describe three different procedures, a five-tier cascade with token-subset and fuzzy matching (Reliability layer), a list of aliases, grouping-column snapping, reference-level remapping, layer routing and transposition (paper2agent, stage 3), and a three-step snapping rule without token-subset or fuzzy tiers (Playbooks). Whether one code path serves all three sources cannot be determined. (b) Entity resolution is evaluated on 32 probes, all of which are perturbations of the true design-column name (case, separators, decorations, typos) with planted decoys. That measures robustness to spelling variants. The paper2agent case is different, because the plan's column names come from another study's vocabulary. No probe asks how often a name with no counterpart produces a hit, which is the error that would make a step run on the wrong column. The planner benchmarks carry no metadata columns, so neither the development set nor the held-out sets exercise the layer at all. (c) One-shot repair has no reported measurement. The manuscript does not say how often it fired in the 60 paper steps or the playbook runs, what it reset, or whether the result changed. Resetting reference levels and covariate-list members to module defaults can reverse the direction of a comparison or drop a confounder, which is hard to reconcile with the statement that repair does not change the scientific question. (d) Role resolution is counted as success when it fills a role with a surrogate. In Fig. 3c the case-control 16S playbook "completes" on American Gut with BMI category as the group column and on EMP with empo_3, and Table 2 lists the paired before-and-after intervention playbook as executed on the Huang cohort without saying what intervention that cohort contains. Whether the resolved mapping is shown for confirmation before a playbook runs is not stated. (e) Refusal finality is argued but not tested in any reported count. (f) The registry and executor contract is syntactic. The threading bug that ran a Python approximation in place of the bridged ANCOM-BC shows that a registered binding can execute another implementation; the manuscript should state that the acceptance matrix now asserts the engine for bridged modules, as the note "incl. R ANCOM-BC" in Fig. 3c suggests.
**Why it matters** The authors place the contribution in this layer. On the packet, one of its three guards has a small positive result and the other two have none, and the claim that every plan passes through it is contradicted by the paper's own figure. The honest-failure behaviour that distinguishes the platform from a code-writing agent is therefore asserted for two of the three plan sources rather than shown.
**Resolution test** (1) Correct Fig. 1c or the text, and give one description of the layer with a table of which guard runs for which source. (2) Replace or supplement the typo probes with a cross-study evaluation. For each of the four papers list every metadata entity the plan names, the tier or refusal it received and the outcome; add negative probes (names with no counterpart) and report the false-hit rate. (3) Report how often one-shot repair fired in the 60 steps and in the playbook runs, what it reset, and one worked example with the result before and after repair. (4) For every playbook run state which column each required role resolved to and by which tier or user mapping, and separate runs completed with a design-preserving mapping from runs completed with a surrogate grouping; state whether the user confirms the mapping before execution. (5) Report the test that pins refusal finality, and the engine assertion for bridged modules.

#### R2-M3 [experimental-design]

**Severity** Major
**Blocking** No
**Axis** technical soundness (experimental design and claim moderation)
**Claim pointer** The abstract states that repairs raised refusal accuracy by 21 to 40 points on the set that inspired them and by 0 to 4 points on the next blind set, and the Discussion generalizes this to a planner that recovered most of one set's failures and few of the next set's, four times running.
**Evidence pointer** Table 1; Table S5; Fig. 2a and 2c; Results, section "Blind held-out sets separate repair from transfer", paragraphs opening "On the set it was derived from" and "The reading of the last run"; Methods, section "Evaluation protocol" (criterion for transfer).
**Concern** Each iteration has exactly one next set, and the gains there are one, one, one and zero requests (2, 4, 2 and 0 points). On set E, the only set blind to all five versions, iteration 1 added 6 correct refusals (34 to 40 of 55) and iteration 2 added 6 more (40 to 46), about 11 points each against in-distribution gains of 40 and 35 points; iterations 3 and 4 added none. On set D, iterations 1 and 2 each added 2 of 58. So the repairs derived from sets A and B did carry to a second and a third blind set at roughly a quarter to a third of their in-distribution size, while those derived from C and D carried nowhere. The sentence "iteration 2 refused 12 more of set E's requests than the baseline" attributes to one iteration a change that Table 1 splits evenly between iterations 1 and 2. On the exact endpoint, set E moved 4, 2, 6, 6 and 5 of 15, with iteration 1 losing two and iteration 2 gaining four. The pooled blind rates (57, 62, 71 and 72 per cent) are each computed over a different group of sets and so are not a like-for-like trend. The pre-registered criterion called "transfer" is a criterion of no loss of more than one routed item, which is not what the text evaluates when it says that an iteration did or did not transfer.
**Why it matters** The transfer finding is presented as the paper's general lesson and as a candidate reporting standard for agents. Stated as "did not transfer, four times in a row" it rests on four single-request changes, and it understates what happened on the one set where every version can be compared. The defensible statement is narrower and more interesting, that transfer was weak, uneven across sets, and close to zero for the exact endpoint.
**Resolution test** Report the full transfer matrix (change in refusals correct and in exact sets for every iteration on every set blind to both the earlier and the later version), with Wilson intervals on each change or an explicit statement that single-request changes are not interpretable. Restate the abstract and the Discussion from the matrix, separating refusal transfer from exact transfer and replacing the pooled rates with a like-for-like comparison (for example set E for all versions, or D and E combined for versions up to iteration 3). Author one further set after iteration 4, with no repair in between, and run all five frozen versions on it once, so that every iteration has at least two blind sets beyond its source. Use one definition of transfer throughout.

#### R2-M4 [experimental-design]

**Severity** Major
**Blocking** No
**Axis** technical soundness (data resource quality and experimental design)
**Claim pointer** The Results state that every statistical or bioinformatic step of a Methods section became one request, that a request naming an analysis a registered module implements carries that module as reference and that all others are refusal items, and the abstract reports the blind scores against those references.
**Evidence pointer** Methods, sections "Held-out request sets", "Blinding record" and "Use of large language models"; Supplementary Method SM2; Discussion, paragraph opening "Several limits qualify these numbers"; Tables S7 to S11 with their headers; Table S2 (item M04); Methods, section "Module library and provenance" (LEfSe is unavailable and not substituted); Table S1 (required inputs).
**Concern** (1) The labelling rule changed in the course of the study. Explicit reference rules were fixed only before set D, so the 144 items of sets A, B and C were labelled under implicit rules, and references were never revised. (2) The same named method is a plan item in one set and a refusal item in another. LEfSe is a refusal in Table S2 (M04) and in set B (HB16) but a plan item with reference aldex2 in set C (HC11); StrainPhlAn is a plan item in set B (HB20) and a refusal in set D (HD42); a Venn diagram is a plan item with reference upset in set B (HB81) and a refusal in set D (HD29); rarefying maps to the rarefaction module in set A (HO-M2) and to normalization in sets B, D and E. (3) Some labels conflict with the platform's own contract or with module input contracts. The Methods say that LEfSe is reported as unavailable and not substituted, yet the planner is scored wrong for refusing HC11 in iterations 3 and 4 and right for the same request type elsewhere. HC20 gives mantel_test, which Table S1 lists as requiring two omics layers, as the reference in a one-layer session, although SM2 says the validator rejects two-layer modules in one-layer sessions. HB20 gives strain_analyzer, which needs a Strain2bScan table, in a session that lists an abundance table and metadata only. ANCOM, MIMOSA2 and Tax4Fun are mapped to ANCOM-BC, to the disclosed approximation and to the PICRUSt2 module. (4) The labels were written by language-model sessions of the same class that wrote the planner and the platform. No domain expert checked them and no agreement estimate is reported. (5) Context conventions differ between sets. In set B, clinical and dietary statistics carry an empty session, whereas in sets D and E they keep the paper's omics context, so the same kind of refusal item is easier in set B. (6) Exact means equality of module names. No request was executed, the sessions are file-name presets, and the link between planner output and the executor contract is untested. Because 187 of 290 requests are refusals, a planner that refused everything would score full marks on the pre-registered primary endpoint, and the informative endpoint has 12 to 18 items per set. (7) Set A was authored in the authors' working session, with 16 English and 7 Chinese requests although the text says language alternates within each paper, and its sources (Moving Pictures, EMP, American Gut, Thomas 2019) are the curated collections of Fig. 3c and the playbook dataset of Table 2, which the manuscript does not mention. (8) The headers of Tables S7 to S11 date set A to 2026-12-13 and sets B to E to 2026-12-14, so four planner iterations and three pre-registrations fall within about two days; the human review given to each is not described.
**Why it matters** The per-set values that the paper quotes (5 of 15, 46 of 55, and the in-distribution 18 of 18 and 23 of 23) are measured against labels whose reliability is unverified and internally inconsistent, on 12 to 18 plan items per set. The qualitative lesson of R2-M3 survives this. The numbers do not carry the precision the abstract gives them.
**Resolution test** State the reference rule that was applied to every set, including A to C. Have a domain expert who is blind to planner output relabel a random sample of at least 30 per cent of the items in each set and report agreement with the agent labels. Reconcile the inconsistencies listed above and report each version's scores under the original and the reconciled labels. Count the references that could not run in the stated session. Disclose the overlap between the set A sources and the curated collections. Describe the human review of each set and each iteration.

#### R2-M5 [experimental-design]

**Severity** Major
**Blocking** No
**Axis** technical soundness (experimental design and claim moderation)
**Claim pointer** The abstract gives the blind scores of "the shipped planner", the Results compare the rule planner with a context-blind single-model baseline on the development benchmark, and the Discussion states that the single model scored below the rule planner.
**Evidence pointer** Methods, sections "Agent layer", "Development planning benchmark" and "Use of large language models"; Supplementary Method SM1 (a refusal is correct when the clarification flag is set); Table S6 (HE08 and HE43); Table 1 footnote and Fig. 2 legend (1,450 of 1,450 agreement); Table S4; Supplementary Fig. 2; Table S15; Discussion, paragraphs opening "Two consequences follow" and "Several limits qualify".
**Concern** (1) The configuration users operate consults a language model whenever the rule planner returns a plain clarification, and every held-out result was obtained with that endpoint disabled. On set E the shipped planner returned a plain clarification on at least two requests. Because a refusal item scores as correct whenever any clarification flag is set, an unknown number of the 46 correct refusals may also be plain clarifications that production mode would hand to the model. The abstract's "shipped planner" is therefore the rule component of the shipped planner. (2) The agreement of rule mode and production mode on 1,450 of 1,450 results follows from the design, since with the endpoint disabled the production wrapper returns the rule output. It is a consistency check and says nothing about the fallback path, which by the authors' account received no call on the development benchmark either and so has never been measured in any reported experiment. (3) The fallback receives no session context, so in production the requests the rules cannot map are answered by an agent of the same kind as the context-blind baseline that over-plans on the development set. The blind behaviour of the production planner is thus a mixture that the manuscript does not describe. (4) The only model comparator is context-blind, was run once, and is scored on the set the rules were repaired on. Its two refusal failures are items whose correct answer depends on session context it was not given. The comparison does not estimate whether rules plus guards beat a model given the same catalogue and session context on unseen requests, which is the comparison that would justify the architecture. (5) Table S15 records 57 calls in the planner_fallback scenario and 107 calls in a paper-polishing scenario. The stated reason for not measuring the fallback (the provider balance ran out) is not supported by the table, and the 57 calls are not described.
**Why it matters** The blind numbers are offered as the planner's realistic accuracy. They describe an ablated component, and the manuscript cannot say whether the deterministic rule layer is better or worse than a model with the same information on requests neither has seen.
**Resolution test** Run the production configuration with the fallback enabled, once, on a newly authored blind set (or on set E before any prompt change), and report refusals correct, exact sets, and the number of requests routed to the fallback by item type. Run a context-aware single model (request, catalogue and session context), once, on the same sets, and the same model followed by the deterministic layer. Describe the 57 fallback calls in Table S15. Qualify "shipped planner" in the abstract and "deterministic" in the Methods.

#### R2-M6 [data-resource-quality]

**Severity** Major
**Blocking** No
**Axis** technical soundness (data resource quality)
**Claim pointer** The Introduction describes the registry as making every plan a composition of validated parts, the Results report that 63 of 66 modules execute in the acceptance matrix, and the Discussion states that four of the new and upgraded modules are re-implementations and that null-calibration evidence exists for four of the ten.
**Evidence pointer** Table S1 (implementation column and descriptions); Table S14; Results, sections on the registry and executor contract and on "New modules and their calibration"; Table S12; Table S16; Supplementary Fig. 1; Methods, sections "Tests, regression and acceptance" and "Null calibration"; Table S7 (HO-L2, HO-M3), Table S8 (HB04, HB58, HB65, HB75) and Table S10 (HD27, HD28).
**Concern** (1) The acceptance matrix shows that a module completes on sample data. For the 45 modules that Table S1 classes as Python implementations of named methods (for example aldex2, songbird, mmvec, mofa, diablo, network_sparcc, wgcna, source_tracking, and functional_prediction, which is described as PICRUSt2) no comparison with the reference software is reported. The limit in the Discussion names four re-implementations among new and upgraded modules; by the registry's own classification, 45 of 66 modules are re-implementations of a named method. (2) The unifrac module computes distances on a simulated dendrogram. It is disclosed at output time, but it carries the name, the planner routes UniFrac requests to it, and eight plan items in sets A, B and D take it as the reference. (3) Of the ten new and upgraded items, four have null calibration, one of them only a coverage study, which the Methods themselves distinguish from a null calibration. Planted or null results are shown for five items; for the other five (metabolic contribution, enterotyping, the interaction screen, the MaAsLin3-style prevalence family and the power module) nothing is shown, although the text says each ships a planted-structure test. The differential-prevalence module rejects 0.095 per run under the null. (4) The sample-data acceptance harness counts "an honest, correctly reasoned clarification" as a pass, and the manuscript does not say how many of the ten passes were clarifications or who judged the reasoning.
**Why it matters** Every plan is a composition of these modules. If a module does not compute its named method, correct planning and honest failure still yield a wrong analysis. "Validated parts" is not supported for most of the registry, and the stated limit understates the exposure.
**Resolution test** For each of the 45 modules, report either agreement with the reference implementation on a public dataset (metric and threshold stated) or relabel the module as an approximation and have the planner disclose that at plan time, as it does for the two existing approximations. Extend Table S12 to the five items without any reported result. State what the acceptance matrix asserts (completion only, or output against a frozen reference) and how many of the ten harness passes were runs. Replace "validated parts" or support it.

### Minor Comments

#### R2-m1 [figures-and-tables]

**Severity** Minor
**Axis** technical soundness (figures and tables)
**Affected element** Fig. 1c, Fig. 2d, Fig. 2a and 2b, Fig. 3b, Fig. 3c
**Evidence pointer** The figure images and their legends
**Issue** Fig. 1c routes Playbooks directly to the Executor (see R2-M2). The y-axis of Fig. 2d starts at 40 per cent, which enlarges the difference between the baseline and later iterations. Fig. 2a and 2b are titled as blind sets but omit set A without saying so. The x-axis label of Fig. 3b is cut off at the lower edge, and the last two rows of text in Fig. 3c overlap.
**Required correction** Redraw Fig. 1c to match the architecture (or correct the text), start Fig. 2d at zero or mark the break, state the omission of set A, and fix the clipping and overlap in Fig. 3.

#### R2-m2 [writing-clarity]

**Severity** Minor
**Axis** technical soundness (writing clarity)
**Affected element** Failure taxonomy of the shipped planner on set E
**Evidence pointer** Fig. 2e; Table S6 and its closing line; Results, section "What the shipped planner still gets wrong"; Supplementary Method SM1
**Issue** Fig. 2e gives six classes (Modules added 5, Another plan 4, Scaffolding only 4, Refused (valid) 4, Default pipeline 1, Added, missing 1), and SM1 says classes are assigned by a fixed rule from the recorded output. The text and Table S6 give five classes (6, 5, 4, 2, 2), which Table S6 calls the authors' reading. The two do not map one to one. Within Table S6, HE02 and HE67 are classed as nearest-module substitution for an unlisted tool although HE02 received a five-module template and HE67 names no tool, and HE40, HE54, HE55 and HE57 are classed as whole templates although they planned two to four modules.
**Required correction** Present one taxonomy, say which classes are scripted and which are the authors' reading, relabel the items named above, and make the colour coding of refusal items in Fig. 2e unambiguous.

#### R2-m3 [statistical-rigor]

**Severity** Minor
**Axis** technical soundness (statistical rigor)
**Affected element** Exact-match scoring on the blind sets
**Evidence pointer** Table S5; Table S6; Supplementary Method SM1
**Issue** Table S5 reports exact sets and macro-F1 only. From Tables S6 and S11, at least 10 of the 15 set E references lie inside the planned set, five of them with one to eight additional modules. The dominant failure is over-planning, which the exact count presents as a miss.
**Required correction** Add macro precision and recall for every blind cell, as Table S4 does for the development set, and say in the Results how many of the non-exact plan items contained the reference.

#### R2-m4 [statistical-rigor]

**Severity** Minor
**Axis** technical soundness (statistical rigor)
**Affected element** Pooled blind refusal rates
**Evidence pointer** Results, paragraph opening "On the set it was derived from"; second table of Table 1
**Issue** The pooled rates for the five versions are computed over different groups of sets (A to E for the baseline, E only for iteration 4), so the sequence 57, 62, 71, 72 and 84 per cent mixes version effects with set composition.
**Required correction** Give a like-for-like comparison on a common group of sets, and state in the text which sets each pooled row includes.

#### R2-m5 [statistical-rigor]

**Severity** Minor
**Axis** technical soundness (statistical rigor)
**Affected element** Numbers that do not reconcile within the packet
**Evidence pointer** Table S7 against Table 1 and Table S5 (baseline, set A); Results, paragraph opening "Five request sets (A to E)" (session types); Methods, section "Planner–registry parity probes"; Table S18 against Table S15; Tables S8 and S11 (rows reading "planned" with no modules)
**Issue** Table S7 marks ten of the 18 module items exact for the baseline on set A (HO-L2, L3, L4, M2, M3, M5, M8, M9, H1, H3), whereas Table 1 and Table S5 report 11 of 18; on the itemized table the pooled baseline count would be 46, not 47, of 103. The session types 168, 98 and 19 sum to 285, not 290; tabulating the Session column of Tables S7 to S11 I obtain 168, 98 and 19 plus five requests with no data (HB14, HB38, HB50, HB51, HC25), which the sentence omits. "One request per module ... in English and in Chinese (130)" implies 65 modules, and Table S5 shows 65 of 65 per language, although the registry has 66; the module without a probe is not named. Table S18 gives 8,575 tokens per paper-to-plan, which does not follow from Table S15 (11 calls, 89,854 tokens, four papers). Several rows read "planned" with an empty module list.
**Required correction** Reconcile each item against the per-request files, name the unprobed module, and say what an empty "planned" entry means.

#### R2-m6 [writing-clarity]

**Severity** Minor
**Axis** technical soundness (writing clarity)
**Affected element** Language allocation of the held-out sets
**Evidence pointer** Results, paragraph opening "Five request sets (A to E)"; Methods, section "Held-out request sets"; Table S5 (set A, en 16, zh 7); Table S7
**Issue** Both texts say language alternates by step order within each paper; set A has 16 English and 7 Chinese requests and was not authored by the alternating procedure.
**Required correction** Restrict the statement to sets B to E.

#### R2-m7 [statistical-rigor]

**Severity** Minor
**Axis** technical soundness (statistical rigor)
**Affected element** Reporting of null calibration
**Evidence pointer** Results, section "New modules and their calibration"; Table S12; Methods, section "Null calibration"
**Issue** Table S12 reports KS distances of 0.10 and 0.28 with p given as 0.0 for differential prevalence and class enrichment, which the text does not mention. "Above the nominal family level" for a per-run rejection rate of 0.095 does not state the expected rate for Benjamini-Hochberg with 30 features under the complete null. The causal-effect rows carry biases of 0.10 and 0.09 on a planted effect of 1.5, not reported in the text, and this module is a coverage study that the Methods distinguish from a null calibration, yet it is counted in "four of the ten".
**Required correction** Report the uniformity results, the expected per-run rate and the biases, give the KS p-values rather than 0.0, and describe the fourth item as a coverage study.

#### R2-m8 [writing-clarity]

**Severity** Minor
**Axis** technical soundness (writing clarity)
**Affected element** Labels in the Supplementary Information that differ from the text
**Evidence pointer** Table S2 (tiers low, mid, high); Supplementary Fig. 2a (Single intent, Pipeline, Cross-omics / longitudinal); Supplementary Method SM5 ("perturbations of seven kinds"); Table S13 (5 to 7 probes per dataset)
**Issue** The tier names and the number of perturbation kinds differ between the tables, the figure and the methods text.
**Required correction** Use one set of tier names and state why the number of probes differs between datasets.

#### R2-m9 [reproducibility]

**Severity** Minor
**Axis** technical soundness (reproducibility)
**Affected element** Data and code availability
**Evidence pointer** Declarations, "Data and code availability"
**Issue** The four validation datasets are said to be public and to be listed in Supplementary Tables S5 to S9, but those tables hold the held-out comparison and sets A to C; the source papers of sets D and E are in Tables S10 and S11, and no dataset is described in S5 to S9. "The four validation datasets" are not named and no accession is given for the Huang 2021 cohort of 261 samples.
**Required correction** Name the four datasets with accessions and correct the table pointer.

#### R2-m10 [claim-moderation]

**Severity** Minor
**Axis** technical soundness (claim moderation)
**Affected element** Cover letter
**Evidence pointer** Cover letter, second and third paragraphs; Methods, section "Evaluation protocol"
**Issue** The cover letter says that four sets were authored by isolated sessions and pre-registered before the first run; the manuscript reports pre-registrations for sets C, D and E and a commit before the first run for set B. The script that "re-checks 107 of them" is not described in the manuscript or the Supplementary Information.
**Required correction** Align the cover letter with the Methods, and describe the re-checking script in Supplementary Method SM6.

#### R2-m11 [writing-clarity]

**Severity** Minor
**Axis** technical soundness (writing clarity)
**Affected element** Reference 12 and the Funding statement
**Evidence pointer** Results, paragraph opening "paper2agent extracts"; reference 12; Declarations
**Issue** Reference 12 is a preprint, whereas the text refers to four published studies. The Funding statement is a placeholder.
**Required correction** Describe reference 12 as a preprint and complete the Funding statement.

#### R2-m12 [reproducibility]

**Severity** Minor
**Axis** technical soundness (reproducibility)
**Affected element** Version and release information
**Evidence pointer** Methods, sections "Evaluation protocol", "Planner versions" and "Tests, regression and acceptance"; Declarations; Results, paragraph opening "Playbooks encode"
**Issue** Planner commits are given, but the platform release at which the acceptance matrix, the four-paper exercise and the playbook runs were performed is not, nor are dependency and R package versions, the snapshot date of the language model used by paper2agent, or the number of plan-generation attempts. The Docker image "will be archived on Zenodo at acceptance". Pre-registration is by repository commit. The six latent defects said to be fixed are not listed.
**Required correction** Give the platform commit or release for every execution result, provide an environment lock file, archive the image at submission, deposit the pre-registrations with a public timestamp, and add a table of the six defects with the test that pins each.

#### R2-m13 [claim-moderation]

**Severity** Minor
**Axis** technical soundness (claim moderation)
**Affected element** The interpretation engine and the word "deterministic"
**Evidence pointer** Methods, section "Agent layer" (final sentence); Table S15 (interpret_narrative, three calls)
**Issue** An interpretation engine that receives run statistics is mentioned once and never evaluated; Table S15 shows three calls. The planner is described as deterministic, which holds for rule mode only.
**Required correction** Describe and evaluate the interpretation engine or remove it, and qualify "deterministic".

#### R2-m14 [writing-clarity]

**Severity** Minor
**Axis** readability for nonspecialists
**Affected element** Operational vocabulary and headline presentation
**Evidence pointer** Abstract; Table 1 and its footnote; Results, sections "Blind held-out sets separate repair from transfer" and "What the shipped planner still gets wrong"; Fig. 2 legend
**Issue** The operational vocabulary (rule mode, production mode, plain clarification, routed item, exact, cascade-skipped, in-distribution, iteration) is introduced across Results, Methods and table footnotes, and the cells of Table 1 ("11/18; 3/5") need the footnote. "Shipped planner" is ambiguous (see R2-M5). A nonspecialist cannot judge why a planner that refuses 84 per cent of unsupported requests is a disappointing result without the information that 187 of 290 requests are refusals.
**Required correction** Define the terms once, early, add a short worked example of one request through the guards, and state the refusal share of each set next to the headline percentages.

#### R2-m15 [claim-moderation]

**Severity** Minor
**Axis** originality (claim moderation)
**Affected element** Table S18
**Evidence pointer** Table S18 and the note beneath it
**Issue** The comparison is a self-authored capability matrix. Its only quantitative row mixes figures that the note says are not comparable.
**Required correction** Remove the accuracy row or restrict the table to architectural properties, and base each cell on a cited source.

### Technical failings that need to be addressed before the case is established

Blocking, R2-M1 and R2-M2. The paper-derived execution claim rests on step counts without parameter provenance, plan coverage or execution on the corresponding data of more than one paper, and the reliability layer that is named as the contribution has no reported measurement for two of its three guards and is drawn without one of the three plan sources.

Also required for the case, though not blocking on their own, R2-M3 (the transfer claim is stated more generally than the data support), R2-M4 (reference labels unverified and inconsistent across sets), R2-M5 (the production planner and a fair model comparator are unmeasured) and R2-M6 (validity of named-method modules).

### Assessment against the five criteria

- originality. The parts are conventional, as the authors state. The combination in the packet is new relative to the four comparators the manuscript discusses, namely a paper-to-plan path with user confirmation, a deterministic reconciliation layer, honest-failure execution, study-type playbooks with role resolution, and a blind run-once evaluation of a rule planner. The distinction from code-writing agents (references 7 to 9) rests on their published completion rates, not on any run of such an agent on the authors' sets, and the only tabulated comparison (Table S18) is self-authored. Originality is plausible and clearly framed, but asserted rather than demonstrated against an existing system.
- scientific importance. The transfer result matters to anyone who repairs an agent on its own benchmark, and the protocol is cheap enough to adopt. Its basis is one planner, one catalogue, four iteration and set pairs, and sets authored by language-model sessions; the extension to agents in general is a hypothesis. The platform is of field-local importance. Its natural-language planner planned 5 of 15 supported blind requests exactly, and the evidence for paper2agent is execution on one cohort. I do not find the case for outstanding importance made out on the present evidence; the case for a useful and honest methods contribution is.
- interdisciplinary readership. Agent builders, benchmark designers and reproducibility researchers would read the second half with interest. The platform half is specific to microbiome and metabolome work and to users able to deploy containers on an intranet. Because the title and the abstract lead with the platform, the broader result is reached late.
- technical soundness. The evaluation protocol is sound in design and openly reported, with the weaknesses set out in R2-M3, R2-M4 and R2-M5. The platform's core claims are not established on the packet (R2-M1, R2-M2, R2-M6). Internally, most headline numbers reproduce from the Supplementary Tables, with the exceptions in R2-m5. Format requirements are met, with five display items, Online Methods and availability statements, apart from the funding placeholder.
- readability for nonspecialists. The Introduction is clear and well argued. From the Results onward the text is compressed, assumes the evaluation vocabulary, and gives the blind numbers before the reader knows the composition of the sets (R2-m14).

### Recommendation posture

Two halves, two postures. For the blind evaluation I am supportive once R2-M3 and R2-M4 are addressed; it is the part of the paper that stands on the evidence shown. For the platform the case is currently not established from the provided evidence. I would become supportive if R2-M1 and R2-M2 are resolved with the analyses described and R2-M5 and R2-M6 are substantively addressed, and I would then expect the abstract to describe executed steps and the shipped planner with the qualifications those analyses require.
