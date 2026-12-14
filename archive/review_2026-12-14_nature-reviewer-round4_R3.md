# Referee report, Reviewer 3

Manuscript under review is "Meta2bAnalyst: turning published Methods and study designs into executable microbiome–metabolome workflows, with a blind test of its planner", submitted as a Nature Methods Article.

Pre-assigned emphasis is novelty, significance and presentation. The other four journal criteria are covered below with less weight.

## Review setup

**Input scope.** I read the whole packet before writing. It comprised the numbered manuscript (main text, Methods, references, figure legends, Tables 1 and 2), the Supplementary Information file, Supplementary Tables S1 to S18 in full, the five figure images (Fig. 1 to Fig. 3 and Supplementary Figs. 1 and 2) and the cover letter, together with the three reference files of the review method. For the novelty and positioning axis only, I also ran four short look-ups outside the packet, which I identify where they are used. These were the arXiv record of Paper2Agent (https://arxiv.org/abs/2509.06917), the PubMed record of MicrobiomeAnalyst 2.0 (https://pubmed.ncbi.nlm.nih.gov/37166960), two searches on agent-benchmark validity (for example https://arxiv.org/abs/2507.02825) and the QIIME 2 home page (https://qiime2.org). They are not evidence about the manuscript's results, and the authors should verify them.

**Assessment boundary.** I review the manuscript as submitted. I had no access to the software and evidence repositories, the request files, the pre-registrations, the change logs, the frozen planner outputs, the four paper plans or the deployment. The following cannot be settled from the packet, and I assume neither their truth nor their falsehood. (i) Whether the four paper plans were edited before execution, and which modules they invoked. (ii) Who or what wrote the four planner iterations, and on what dates. (iii) What the earlier benchmark rounds were, since the header of Table S7 reads "round 15". (iv) Whether any group outside the authors has used the platform. (v) Whether the repositories contain what the text says they contain, and whether the script that the cover letter mentions re-checks 107 numbers. (vi) Whether the categorical statements about other systems in Supplementary Table S18 are correct. (vii) Whether the references are accurate, beyond comparing two descriptions in the text with the titles in the reference list.

**Shared manuscript claim summary.**

1. The authors present Meta2bAnalyst, an open web platform that composes 66 registered modules into microbiome and metabolome workflows from natural-language requests, from the Methods section of a paper (paper2agent) or from study-type playbooks, with every plan passing through one deterministic layer that resolves names against the user's data, repairs naming errors once and refuses when data are absent.
2. Plans reconstructed from four published studies executed 49 of 60 steps on real data, and five playbooks ran to completion on public datasets.
3. The natural-language planner was evaluated as a predictive model would be, with five frozen versions each run once on five held-out request sets derived from 24 papers.
4. Each repair raised refusal accuracy by 21 to 40 points on the set that inspired it and by at most 4 points on the next blind set, and the shipped planner, measured blind, refused 46 of 55 unsupported requests and planned 5 of 15 supported requests exactly.
5. The authors conclude that scores on a repaired set do not predict behavior on the next paper, that refusal is the safer failure for an analysis agent, and that the freeze-and-test protocol should become routine.

**Visible evidence base.** The abstract has 146 unreferenced words by a whitespace count (limit 150). The main text has about 3,730 words excluding Methods (Introduction about 590, Results about 2,330, Discussion about 810; the stated range is 3,000 to 5,000) and the Methods about 2,890. There are three main figures and two main tables (five display items, limit six), 37 references, Supplementary Methods SM1 to SM7, Supplementary Tables S1 to S18 and two supplementary figures. I recomputed the following from the packet, and they agree with the text. The 66 modules by category (6, 23, 10, 20, 7) and by implementation class (8, 45, 11, 2) agree with Table S1 and Table S14. The step counts (49 of 60) and the playbook fractions agree with Table S17 and Table 2. All 25 cells of Table 1 and its pooled blind and in-distribution rows reproduce from the per-request Tables S7 to S11 and from Table S5. The in-distribution gains (40, 35, 30 and 21 points) and the next-set gains (2, 4, 2 and 0 points) shown in Fig. 2c are correct. The two Wilson intervals quoted for set E (72 to 91% and 15 to 58%) are correct. The session column of Tables S7 to S11 gives 98 two-omics, 168 microbiome-only and 19 metabolome-only sessions, as the text says, and also five requests in sessions with no data that the text does not mention.

**Missing materials affecting confidence.** No figure, table or passage shows the modules invoked by the four paper plans, any comparison of a module's output with its reference implementation, any count for one-shot repair, any blind measurement of the production configuration (rules plus LLM fallback), or any observation of users. Each is treated below as a gap in the manuscript, not as a presumed failure.

## Reviewer 3

**Overall assessment.**

This manuscript carries two papers inside one cover. The first is a platform paper, with a registry of 66 modules, three ways of producing a plan, a deterministic reconciliation layer, five playbooks and eight new modules. The second is an evaluation paper, in which the platform's own rule-based planner is frozen in five versions, hashed and run once on five committed request sets, and found to gain 21 to 40 points on the set each repair was written from and at most 4 points on the next. The second is the more original part, and the authors say as much in the cover letter. The title, the first half of the abstract, Fig. 1, Fig. 3, Table 2 and the section on new modules present the first.

In my reading both halves are mispriced. The platform is oversold at the level of title and abstract. Its validation counts steps that ran to completion. The packet contains no evidence that any of the 45 Python re-implementations agrees with the method it is named after. Three of the four paper plans ran on an independent dataset rather than on the paper's own data. The planner that the abstract names as one of three plan sources planned 5 of 15 supported requests exactly when blind, so that, by my arithmetic from the reported counts, only 5 of the 20 plans it returned on the last blind set were what was asked for. The negative result is not oversold as a failure. It is reported with a candor that is rare, and I regard it as the part of the paper most worth publishing. It is oversold as a lesson, because it comes from one planner, one team, four iterations and request sets written by language-model agents and dominated by out-of-scope requests. It is undersold where it bears on the platform, because the non-transfer of exact planning, which is the endpoint that matters to a user, can be derived from Table 1 and seen in Fig. 2b, but the Results never compare it across the repair source and the next blind set, and the abstract does not mention it.

What the packet supports is the descriptive finding about this planner and the internal consistency of its evaluation; the per-request tables let a reader check every cell. What is weak is the validation of the module library, the comparison with language-model planners, the calibration of the new modules, the evidence for the entity-resolution guard (32 probes written by the authors), the absence of any count for one-shot repair, and every statement about practical use. What is not assessable is listed under Assessment boundary.

**Who would be interested in the results, and why.**

- Builders and evaluators of language-model analysis agents, in any field where a request in text is mapped onto a fixed catalogue of actions. The protocol and the result speak to them directly, and the failure taxonomy in Table S6 (a whole template for a single analysis, the nearest module for an unlisted tool, preprocessing only without a refusal flag) is a useful resource.
- Microbiome and metabolomics researchers who want to run a published analysis or a standard study type without writing code. They would be served by the playbooks and by paper2agent, provided that the modules can be trusted and that the platform can be reached.
- Developers of workflow systems and web platforms who are deciding whether to add natural-language or paper-derived entry points. The residual failures show what such an entry point does wrong.
- Readers concerned with the use of language models in methods development. The Methods state plainly that the platform, the scripts, the manuscript and the held-out sets were produced in agent sessions.

The first and third groups are served by the second half of the paper only, and the second group by the first half, which carries the weaker evidence.

**Major strengths.**

1. Candor. The abstract gives the blind numbers. The limits paragraph names the unmeasured fallback, the agent-authored sets, the refusal-heavy composition and the judgement in the references. The blinding record discloses where blinding was imperfect. The two approximations are disclosed in the registry and in the text.
2. Auditability. Planner versions were frozen and hashed, request sets were validated and committed before their first run, provenance quotes were checked programmatically, and Tables S7 to S11 give the outcome of every version on every request. I could reproduce every cell of Table 1 from them.
3. A sound design principle. Refusing rather than substituting, the registry and executor contract enforced by a test, and typed correction records carried with each step are sensible answers to the problem of identifiers that do not exist in the user's data.
4. A specific, checkable failure analysis. The section on what the shipped planner still gets wrong names each failure with the planner's own output, and its closing remark that each earlier iteration began from a list that looked the same is the kind of statement that helps a reader more than a score does.
5. Clear writing where it matters most. The Discussion states the protocol in one sentence and the lesson in plain words.
6. Format compliance. The abstract, the length of the main text and the number of display items are within the limits, and Online Methods and a code and data availability statement are present.

**Major Concerns.**

**R3-M1 [novelty-significance]**

**Severity** Major

**Blocking** Yes

**Claim pointer** The title claims that Meta2bAnalyst turns published Methods and study designs into executable workflows "with a blind test of its planner", and the abstract presents the platform with its three plan sources as the advance, supported by "Plans from four papers executed 49 of 60 steps".

**Evidence pointer** Title. Abstract, sentences 2, 3 and 6. Introduction, paragraphs opening "Existing tools address parts of this problem." and "The natural-language planner decides what gets run". Results, section "Blind held-out sets separate repair from transfer", paragraph opening "On the set it was derived from" (planned 5 of 15 supported requests exactly). Discussion, paragraphs opening "Meta2bAnalyst narrows the distance" (the contribution is how the parts are held together) and "Several limits qualify these numbers" ("paper2agent reproduces analytical methods, not study designs"). Results, section "New modules and their calibration". Cover letter, paragraph opening "The second half of the paper".

**Concern** Three advances are on offer in one manuscript. They are a platform (registry, reliability layer, paper2agent, playbooks), an evaluation protocol with a negative result, and eight new modules with two upgrades. The title, the first half of the abstract, Fig. 1, Fig. 3, Table 2 and the second paragraph of the Introduction present the platform. The cover letter states that the blind test is "the part your readers will find most useful", and two of the four Discussion paragraphs, together with much of the paragraph on limits, concern its lesson. The new modules stand at the end of the Results without a stated connection to either. The paper's own evidence does not support reading the platform as the established advance. The natural-language planner, named in the abstract as one of the three sources, planned 5 of 15 supported requests exactly when blind. paper2agent has been tried on four papers chosen by the authors, and its plan-generation step has had no blind test. Playbooks are templates. At the same time the title appends the evaluation as a subordinate clause and withholds its outcome, the phrase "study designs" conflicts with the limits sentence quoted above, and "its planner" does not say that only the natural-language planner, with the LLM fallback disabled, was tested.

**Why it matters** A Nature Methods Article must say what the method is and establish it. Read as a platform paper, the manuscript shows that plans run but not that the platform delivers what the title promises, and its own blind numbers count against that reading. Read as an evaluation-methodology paper, the protocol has been demonstrated on one system, with no comparator and with the production configuration unmeasured (R3-M3), and the lesson is stated more generally than the design allows (R3-M5). Under either reading the central case is not established at present, and a reader cannot tell which case is being made.

**Resolution test** (1) State in the abstract and at the end of the Introduction which contribution is the method advance and which are instruments. (2) If the protocol is the advance, retitle so that the protocol and its finding lead, compress the platform to what the protocol needs, move the new modules out of the main text (R3-M7), and meet R3-M3 and R3-M5. (3) If the platform is the advance, retitle to what was shown, supply the evidence required by R3-M2, report the planner's blind result as a limitation of the platform together with the user-facing number of R3-M6, and state the status of paper2agent's plan-generation step. (4) In both cases reconcile "study designs" in the title with the limits sentence. The test is that a reader of the title and the abstract alone can say what the advance is, what its principal evidence is, and that the cover letter's statement of the most useful part matches the title.

**R3-M2 [claim-moderation]**

**Severity** Major

**Blocking** Yes, for the platform as the claimed advance. It lapses if the platform is presented as the instrument of an evaluation paper (R3-M1).

**Claim pointer** The registry makes "every plan a composition of validated parts"; plans from four papers "executed 49 of 60 steps"; "a substantial fraction of published analysis plans executes on corresponding data without intervention"; "the run recovers the paper's direction where its figures permit a check".

**Evidence pointer** Results, section "A registry–executor contract" (8 modules call an R package, 45 "implement a named method in Python", 11 are native, 2 are approximations; "63 of 66 execute"). Supplementary Table S1 (entries worded "ALDEx2-style", "MaAsLin3-style", "Songbird-style", "mmvec-style", "DIABLO-style", "WGCNA-style" and "MOFA+ style"; the maaslin3 entry reads "pure-Python implementation, not the R biobakery package"; the unifrac entry reads "DISCLOSED APPROXIMATION: distances computed on a simulated feature dendrogram because no phylogeny input is accepted in v1"). Results, paragraph opening "paper2agent extracts the Methods section" (Procrustes r = 0.301 against r = 0.53 in the paper; three plans on "an independent dataset"). Results, paragraph opening "Playbooks encode" ("a threading bug that silently downgraded ANCOM-BC to its Python approximation"). Methods, section "Reliability layer", and Supplementary Methods SM5 and Table S13 (entity resolution only). Discussion, paragraph opening "Several limits qualify these numbers" ("execution shows that an analysis family runs rather than numerical equivalence with published statistics"). Fig. 3a and Supplementary Table S17 (step counts only). Supplementary Tables S7 to S11 (ten held-out requests have the unifrac module as their reference, HO-L2, HO-M3, HB04, HB58, HB65, HB72, HB75, HD27, HD28 and HD49, and one has metabolic_contribution, HO-H3).

**Concern** The validation reported for the module library is that modules execute. For 45 of the 66 modules the implementation is a Python re-implementation of a method named after an R package or a tool, and for unifrac the platform computes a different quantity, namely distances on a simulated dendrogram. The packet contains no comparison of any of these implementations with the reference package on any data. "Validated" in the Introduction therefore means "runs without error", and the blind evaluation scores the approximation module as the correct answer for UniFrac requests. The headline result for paper2agent inherits this. It counts steps that ran to completion, three of the four plans ran on an independent dataset rather than the paper's own, and the single numerical comparison in the manuscript (Procrustes r = 0.301 against r = 0.53) disagrees and is explained by a difference in ordination object. Table S17 lists step counts but not which modules each plan invoked, so a reader cannot tell whether the disclosed approximations were among the executed steps. The three guards of the reliability layer are unevenly evidenced. Entity resolution rests on 32 probes written by the authors, with which an observed mis-resolution rate of zero is compatible with a true rate of roughly one in ten. One-shot repair has no reported count of how often it fired or succeeded in any run. Refusal finality is evidenced through the planner benchmark only. Finally, the existence of a "Python approximation" of ANCOM-BC that a bug could select silently shows that the implementation classes of Table S1 do not exhaust what the executor can run.

**Why it matters** If the advance is turning published Methods into executable workflows, "executable" must mean "executes the published analysis". The authors concede in the limits paragraph that they show only that an analysis family runs. With that concession the title and the abstract claim more than the evidence, and "49 of 60 steps" in the abstract and Fig. 3a will be read by most readers as a validation result.

**Resolution test** (1) For each module invoked by the four paper plans and the five playbooks, report agreement with the reference implementation on the bundled data (for example concordance of test statistics, of significant feature sets, or of ordinations up to rotation), or else mark the module as an approximation wherever it is planned and in every output it produces. (2) List the modules invoked by each of the four plans and say for each executed step whether a bridged package, a re-implementation or an approximation ran. (3) For the Huang 2021 plan, print each published statistic that can be compared side by side, including PERMANOVA and Procrustes, and repeat the Procrustes comparison with the paper's ordination choice. (4) Report how often one-shot repair fired and succeeded across the four-paper and playbook runs. (5) Replace "validated parts" with wording that says what was tested, and label the abstract number as steps that ran to completion.

**R3-M3 [experimental-design]**

**Severity** Major

**Blocking** No

**Claim pointer** "Large language models (LLMs) used directly to plan an analysis have three further failure modes", and the deterministic layer makes "the LLM a replaceable component rather than a trusted source of identifiers"; "The shipped planner refused 46 of 55 unsupported requests".

**Evidence pointer** Introduction, paragraph opening "Existing tools address parts of this problem". Results, paragraph opening "To measure the planner we wrote 50 requests" ("A context-blind single-model baseline (GLM-4.7 given the request and the module catalogue) ... fabricates plans for both sessions that hold no feature table (2 of 4 refusals correct)"). Methods, section "Development planning benchmark" ("4 refusal items (a metadata-only session, an empty session, two named but unimplemented methods)"; chain-of-thought disabled; "the single-model arm was run once, so no variance estimate exists for it"). Supplementary Table S3 (the single model refused both named unimplemented methods, M04 and R03, and failed only R01 and R02). Results, section "What the shipped planner still gets wrong" ("that path was not measured"). Discussion, paragraph opening "Several limits qualify these numbers" ("The LLM fallback of the production planner was not measured on any held-out set, because the provider balance ran out"). Methods, section "Use of large language models" (one vendor's models for every platform call and for the development agents). Supplementary Table S18 and Fig. 2f.

**Concern** The paper's reason for building a rule-first planner behind a deterministic layer is that LLMs fail in three ways. The evidence for the third and most emphasized failure, planning for data that do not exist, comes from a baseline that was not told what data exist. Of the four refusal items in the development benchmark, two require session knowledge, and those are exactly the two the single model failed; it refused both named unimplemented methods. The comparison therefore shows that a model not told what data exist will plan for data that do not exist, which is close to a tautology, and it does not show that a model given the same session context as the rule planner would fail. The baseline is also one model from the vendor whose agents built the platform, run without chain-of-thought and run once. All of this is on the development set, which the paper itself says predicts nothing about the next paper. The packet reports no run of an LLM-only planner or of a general-purpose agent on the 290 held-out requests, and the production planner's own LLM fallback, which is the configuration a user meets, was never measured blind. The first two failure modes are stated without citations. The manuscript therefore cannot say whether the deterministic layer performs better than an LLM given the same information, nor how the shipped planner behaves blind. The sentence in the abstract about "the shipped planner" describes the rule planner with the fallback disabled.

**Why it matters** The positioning against language-model agents is the part of the novelty claim with the widest readership, and it is the part with the weakest evidence. By the paper's own argument an in-distribution comparison is not a basis for a design claim.

**Resolution test** (1) Run the production configuration (rules plus LLM fallback) once on each frozen set and report it as an additional column in Table 1. If that cannot be done, replace "shipped planner" in the blind numbers with "rule planner, fallback disabled". (2) Run an LLM-only planner given the same session context as the rule planner (file names and omics availability), and at least one current general-purpose data-analysis or coding agent, once on the committed sets, and report refusal correctness and exact sets beside the rule planner. (3) Restate the three failure modes in the Introduction as hypotheses, each tied to evidence in this paper or to a citation. (4) Add the compared agents to Supplementary Table S18 with citations and access dates.

**R3-M4 [novelty-significance]**

**Severity** Major

**Blocking** No

**Claim pointer** "Workflow environments such as Galaxy, with its shared templates and the curated pipelines of nf-core, and command-line ecosystems such as QIIME 2 provide composable steps but leave assembly and parameterization to the user"; "Web platforms such as MicrobiomeAnalyst offer fixed, well-validated routes that cannot be recomposed or derived from a publication".

**Evidence pointer** Introduction, paragraph opening "Existing tools address parts of this problem." (one sentence for each class of prior work). References 3 to 6 (Galaxy 2018, nf-core 2020, QIIME 2 2019, MicrobiomeAnalyst 2017). Supplementary Table S18 (cells such as "No (fixed routes)" and "None reported", with no citations, versions or access dates; row "Study-type templates" credits Galaxy with "Shared workflows and nf-core pipelines (file-level parameters)"). Methods, section "Data ingestion", and Results, section "A registry–executor contract" (the 2bRAD tool family is named as the platform's input family, and the reference list of 37 entries contains no citation for it). Title (the component is named paper2agent, and "Meta2b" is not expanded anywhere in the text).

**Concern** The novelty against two of the three classes named in the Introduction is asserted in one sentence each and rests on papers that are six to nine years old. My own look-ups outside the packet, which the authors should verify, raise three points. First, a framework named Paper2Agent (Miao, Davis, Zhang, Pritchard and Zou, arXiv 2509.06917, September 2025) converts research papers into AI agents. The manuscript's component has the same name, is not distinguished from it and does not cite it. Second, MicrobiomeAnalyst has a later major release (MicrobiomeAnalyst 2.0, Lu et al., Nucleic Acids Research 2023, PMID 37166960) that the manuscript does not cite, so the description of that platform as fixed routes, and the "None reported" cells of Table S18, need to be checked against the current release. Third, the QIIME 2 home page now describes QIIME 2 as a "microbiome multi-omics data science platform", and its FAQ already anticipates that "an AI tool builds and runs the workflow" with results that can be inspected. The manuscript's picture of QIIME 2 is drawn from the 2019 paper. Within the packet, the only stated difference between playbooks and Galaxy templates is that parameters are roles resolved against the user's metadata, which places the novelty of playbooks in the entity-resolution machinery, whose evidence is the 32 probes noted under R3-M2. Supplementary Table S18 makes categorical statements about other systems that a reader cannot check. The tools that give the platform its name and its distinctive input formats are uncited, and the name is never explained.

**Why it matters** For a methods journal the distinction from prior work has to be explicit and credible. At present a reader who knows Galaxy, MicrobiomeAnalyst or the agent literature cannot tell what is new here beyond the combination, and a reader who searches for the name of the paper-to-plan component will find a different project under the same name.

**Resolution test** (1) Rewrite the second paragraph of the Introduction as an explicit comparison, with citations to the current releases, stating for each class what the platform adds. (2) Give Supplementary Table S18 a citation, a version and an access date for every cell, or restrict it to capabilities the authors have verified. (3) Add one worked example that shows what the platform does that the cited systems do not, for instance the Huang 2021 plan from PDF to report with the user's interventions enumerated. (4) Either rename the component or cite Paper2Agent and state the difference. (5) Cite the 2bRAD, Tag2bMap and Strain2bScan methods and expand "Meta2b" at first use.

**R3-M5 [claim-moderation]**

**Severity** Major

**Blocking** No, as the paper is framed at submission.

**Claim pointer** "A planner repaired on one held-out set recovered most of that set's failures and few of the next set's, four times running, whether the repairs were written one item at a time or one mechanism at a time"; "our results suggest that any gap between an agent's reported and its actual reliability will widen when the benchmark has also been used for repair"; "The protocol that exposed it is cheap enough to be routine".

**Evidence pointer** Abstract, sentences 4 and 5. Results, section "Blind held-out sets separate repair from transfer", all four paragraphs. Discussion, paragraph opening "The blind evaluation carries a simpler and more general lesson". Methods, section "Held-out request sets" ("Reference rules were made explicit before set D was authored"; set A "was derived from six published studies and one field review in the authors' working session"; "the source texts of set A were no longer available for re-checking"). Methods, section "Evaluation protocol" ("The pre-registrations of sets C, D and E fixed the endpoints before the first run"; the transfer criterion is stated "for D and E"). Methods, sections "Blinding record" and "Use of large language models". Supplementary Table S7 (header "round 15, 2026-12-13"; sources include Moving Pictures, EMP release 1, American Gut and Thomas 2019). Headers of Supplementary Tables S8 to S11 (all "Authored 2026-12-14"). Supplementary Table S13 (the same four studies are the platform's curated collections). Supplementary Table S9, item HC11, against Supplementary Table S8, item HB16, Supplementary Table S10, item HD35 and Supplementary Table S2, item M04. Table 1, second part, and the Results paragraph opening "On the set it was derived from" (57%, 62%, 71%, 72%). Cover letter, paragraph opening "The second half of the paper" ("pre-registered before the first run" for four sets) against Supplementary Methods SM2 (three pre-registrations).

**Concern** The descriptive result is real and cleanly reported. In this planner, four repairs each recovered 21 to 40 points on their source set and at most 4 points on the next. The lesson drawn from it is broader than the design in six respects.

(a) One planner, written and repaired by one team, whose code the Methods say was developed in agent sessions. The manuscript does not say who or what wrote each of the four iterations, and the table headers date the authoring of all five sets to 13 and 14 December 2026, from which the repairs appear to have been made within a day or two of seeing each failure list. A lesson about how repairs generalize depends on how the repairs were made.

(b) "Item by item or by mechanism" compares one item-level iteration with three mechanism-level ones, and every next-set gain for refusals is a single item (one of 46, one of 23, one of 58) or none (0 of 55). The Methods state that with one deterministic run per cell no test between versions is meaningful. These margins cannot carry the comparison.

(c) The sets were written by language-model agent sessions on topics chosen by the planner's author, and set A was written by the planner's author. Four of its six studies (Moving Pictures, EMP release 1, American Gut and Thomas 2019) are the platform's own curated collections, which Table S13 lists among the "five curated collections" on which the entity-resolution cascade was evaluated, and three of them also served in the playbook exercises. Two of its requests derive from a field review rather than a Methods section. The header of Table S7 calls set A "round 15", and the text does not say what the earlier rounds were.

(d) Reference rules changed before set D. LEfSe is a refusal item in the development set (M04), in set B (HB16) and in set D (HD35), but a supported request with reference aldex2 in set C (HC11), where all five versions asked for clarification and were scored wrong. Pooled numbers therefore mix conventions, and the "Blind: refusals" column of Table 1 (57%, 62%, 71%, 72%) is computed on a different set of sets for each version, so it is not a trajectory.

(e) 187 of 290 requests are refusals, mostly upstream processing, and the exact-set endpoint has 12 to 18 supported items per set; the interval for 5 of 15 runs from 15% to 58%.

(f) The abstract gives only the per-iteration contrast. Cumulatively on set E, refusal correctness rose from 34 to 46 of 55 across the four iterations while exact planning went from 4 to 5 of 15. By my reading of Table S11, the iterations fixed 15 baseline failures on set E and introduced two regressions (HE56 lost a correct refusal at iteration 2 and HE57 lost an exact plan at iteration 4); 17 of the 19 residual failures have the same planner output as at baseline.

There is also no control that would attribute the non-transfer to paper-to-paper shift rather than to the difficulty of particular items. The only citation for the general phenomenon is Recht et al. The literature on agent benchmarks that discusses overfitting and held-out evaluation (for example Kapoor et al., "AI Agents That Matter", and Zhu et al. 2025, arXiv 2507.02825; from my own look-ups, outside the packet) is not cited, although the cover letter names one of its authors as a suggested reviewer. The cover letter also describes four sets as pre-registered, whereas the Methods and SM2 record three pre-registrations.

**Why it matters** This concern becomes blocking if the lesson is made the central claim, as the cover letter proposes. The proposal that the protocol become "a reporting standard for this class of tool", and the sentence about where an agent's reported and actual reliability will diverge, are the paper's claim on readers outside microbiome analysis. They are offered on the strength of one system and four rapid iterations.

**Resolution test** (1) State the bounds in the abstract and in the Discussion (one planner, one team, sets written by language-model agents, refusal share, change of reference rule, three pre-registered sets of five, a pre-specified transfer reading for two of four iterations). (2) Report both endpoints for analysis-level requests separately from upstream-processing and clinical-statistics requests, and for each reference rule. (3) Replace "four times running" and the comparison of repair styles with the item counts behind each comparison. (4) Add a within-set control, repairing on a random half of a new committed set and testing on the other half beside the across-set transfer, so that the protocol is shown to separate paper-to-paper shift from item-level overfitting. (5) Apply the protocol to a second planner (the LLM-only configuration of R3-M3 or an external agent) and report whether the same separation appears; otherwise limit every general sentence to this planner. (6) Say what the earlier rounds were, who or what wrote each iteration, and on what dates. (7) Correct the cover letter, or supply the fourth pre-registration.

**R3-M6 [claim-moderation]**

**Severity** Major

**Blocking** No

**Claim pointer** "Reusing a published multi-omics analysis on new data means turning prose Methods into a correctly parameterized workflow"; "Second, the interface matters as much as the score. The web interface shows a plan before it runs, so a user who knows the analysis can see that it is not what was asked for".

**Evidence pointer** Abstract, sentence 1. Results, paragraph opening "Five request sets (A–E) were derived" (refusal items are read processing, annotation, tree building, named tools absent from the catalogue and ordinary statistics on clinical variables). Discussion, paragraphs opening "Several limits qualify these numbers" ("187 of 290 requests describe work the catalogue does not do") and "Two consequences follow" ("still answered 9 of 55 with a plan"; "For a user who needs the agent, neither safeguard is sufficient"). Table 1 (set E, 5/15 and 46/55). Results, section "What the shipped planner still gets wrong". Supplementary Table S6. Methods, section "System architecture" ("The deployment used for this study runs on a university intranet"; the one-call analysis endpoint). Supplementary Table S15 (plan_from_paper, 11 calls, 1 user; planner_fallback, 57 calls, 0 users; interpret_narrative, 3 calls, 0 users). Supplementary Table S11 (refusal items such as HE01, HE17, HE30, HE57 and HE60).

**Concern** Three things stand between the paper's practical claim and a reader's judgment of it. First, 187 of the 290 blind requests are refusal items (read processing, annotation, tree building, named tools absent from the catalogue and ordinary statistics on clinical variables), and the authors say that most Methods text is read processing. A user who has uploaded abundance tables to a web platform, which is the situation the Overview describes, would seldom type the upstream steps. The headline blind numbers therefore describe mostly how the planner treats out-of-scope text, and the paper does not report the endpoints for analysis-level requests on their own. Second, the paper reports refusal correctness and exact sets, but not the number a user experiences. From the counts in Table 1, the Results and Table S6, the shipped planner returned 20 plans on set E (9 to unsupported and 11 to supported requests), of which 5 were exact, and it returned a clarification on 50 requests, of which 46 were correct refusals. Three quarters of the plans it offered were not what was asked for. That ratio appears nowhere in the paper. Third, the Discussion's second consequence, that the interface lets a user see that a plan is wrong, is asserted without observation, and it protects users who already know the analysis, who are the users who need the planner least. The packet also contains no evidence of use. The platform is on an intranet, and the usage log in Table S15 records one user of paper-to-plan and no users of the fallback and narrative features.

**Why it matters** The paper's promise to readers is a correctly parameterized workflow for people who cannot build one. The blind evidence says that, at present, a returned plan is more often wrong than right, and that the stated safeguard presupposes expertise. Without the user-facing number and without evidence about users, a reader cannot tell for whom the platform is useful now, which is the question a methods journal asks of a software resource.

**Resolution test** (1) Add to Table 1 or Fig. 2, for each blind set, a two-by-two table of response (plan or clarification) against request type (supported or unsupported), and state the proportion of returned plans that are exact. (2) Report both endpoints for analysis-level requests separately. (3) Either add a small structured observation of users detecting wrong plans in the interface (domain and non-domain users) or remove the "interface matters" claim and state plainly which users the planner can serve in its present state. (4) State how a reader can run the platform (installation effort and whether an LLM key is needed for each feature) and whether any group outside the authors has used it.

**R3-M7 [data-resource-quality]**

**Severity** Major

**Blocking** No

**Claim pointer** "Eight modules registered since the original library, and two substantial upgrades, extend the catalogue to signal dimensions that landmark analyses showed to matter"; "Each ships a planted-structure test".

**Evidence pointer** Results, section "New modules and their calibration". Supplementary Table S12, column "Uniformity" (differential_prevalence "KS D=0.1036 p=0.0"; metabolite_class_enrichment "KS D=0.2765 p=0.0"; envfit "KS D=0.0483 p=0.1173"). Supplementary Methods SM4 (the uniformity statistic is not defined). Supplementary Table S16 and Supplementary Fig. 1 (one planted dataset, seed 42, n = 24; a planted at 1.2 and recovered at 1.4607). Results, section "A registry–executor contract" (metabolite class enrichment is one of the three modules that do not execute in the acceptance matrix). Supplementary Table S1 (power_analysis is described as "teaching support"). Discussion, paragraph opening "Several limits qualify these numbers" ("null-calibration evidence exists for four of the ten").

**Concern** The section presents ten modules as an advance. The mediation module is evidenced by one planted dataset of 24 samples with one seed, in which the first path is over-estimated by about a fifth. The differential-prevalence test has a per-run false-positive rate of 0.095, which the text reports. Supplementary Table S12 adds a uniformity statistic that the text omits. For differential prevalence, and much more strongly for class enrichment (D = 0.2765), the null p-values depart from the expected distribution, with the p-value printed as 0.0. If that column tests the uniformity of null p-values, the p-values of both modules are not calibrated across their range, for class enrichment markedly so, yet readers of the main text are told only a rejection rate of 0.020, which is conservative at the 5% level. The class-enrichment module is also one of the three that cannot execute in the acceptance matrix. The packet shows a planted-structure result for two modules (mediation and class enrichment) and null simulations for four, whereas the text says that each of the ten ships a planted-structure test. For the other five no result is shown, and one of the ten is described in the registry as teaching support. The section is not connected to the planner evaluation beyond the remark that 32 of 66 modules were the reference of at least one held-out request.

**Why it matters** In a methods journal, new analytical modules are read as validated methods. The section enlarges the apparent advance without meeting the standard the paper applies to its own planner, and the selective reporting between text and supplement sits uneasily with the candor of the rest of the manuscript.

**Resolution test** Either move the section to the Supplementary Methods with a complete table for each module (planted effect, replicates, type-I error, p-value uniformity, coverage) and one sentence in the main text stating each module's calibration status; or keep in the main text only the modules that have multi-replicate null and planted-effect simulations with uniform null p-values, define the uniformity statistic, report it for every module, and mark non-uniform or uncalibrated modules in the plan and in the output.

**R3-M8 [figures-and-tables]**

**Severity** Major

**Blocking** No

**Claim pointer** Fig. 1 is titled "Architecture of Meta2bAnalyst", and its legend says the three plan sources "converge on one shared deterministic layer"; Fig. 2 is titled "Planning accuracy on blind held-out request sets"; Fig. 3a reports the "step outcomes of four paper-derived plans".

**Evidence pointer** Fig. 1a and 1c (in panel c the arrows from the paper2agent and Playbooks boxes end on the connectors downstream of the "Shared deterministic layer" box, so only the natural-language planner is drawn as passing through it; panel a has no layer box). Results, section "A deterministic reliability layer", first sentence ("Three guards run on every plan regardless of source"), and section "Overview of Meta2bAnalyst" ("Whatever the source, one deterministic reliability layer reconciles the plan with the session's data before anything runs"). Fig. 2b, 2c, 2d and 2f. Table 1, first part. Fig. 3a, 3b and 3c. Supplementary Table S17.

**Concern** (1) Fig. 1 contradicts the text on the architecture that the Discussion names as the contribution. The text says three guards run on every plan regardless of source. The figure routes two of the three sources around the layer. A reader cannot tell which is right. (2) Fig. 2 has no panel for the transfer of the secondary endpoint, exact planning, although Fig. 2b shows the blind values and Table 1 allows the comparison. By my arithmetic from Table 1, the in-distribution gains for exact planning were 4, 11, 3 and 9 items (22, 28, 25 and 50 points) for iterations 1 to 4 on sets A to D, and the next blind sets gave no gain for iterations 1 to 3 and a loss of one item for iteration 4 (7 points). That is the clearest statement of the paper's lesson for the planner's useful function, and it appears in no figure and in no sentence of the Results or the abstract. (3) Fig. 2d (parity probes phrased by the authors from the registry) and Fig. 2f (development benchmark) are development results placed under a title that says "blind held-out". (4) Fig. 3a and Table S17 report how many steps ran. No display item shows any analysis output, any correction record or the one numerical comparison with a published statistic, so the figure cannot show a reader what "executed" delivered. Fig. 3b repeats the five fractions of Table 2.

**Why it matters** The figures are where most readers will take the paper's argument from. At present the architecture figure misstates the architecture, the evaluation figure omits the half of the negative result that concerns the planner's usefulness, and the validation figure shows counts rather than validation.

**Resolution test** (1) Redraw Fig. 1 so that all three sources pass through the layer, and show the layer in Fig. 1a. (2) Add to Fig. 2 a panel for the secondary endpoint parallel to Fig. 2c, with in-distribution and next-set gains in items and in points. (3) Label Fig. 2d and 2f as development results in the panel titles, or move them to the supplement. (4) Replace Fig. 3b with a display of what a run produces (a correction record, a plan with its refusal flags, or one output compared with the published statistic). (5) Add a note to Table 1 that the pooled blind rows are not comparable across versions, or replace them with same-set comparisons.

**Minor Comments.**

**R3-m1 [figures-and-tables]**

**Severity** Minor

**Affected element** Fig. 2e and its legend

**Evidence pointer** Fig. 2e (note "red: should have been refused"; bars "Modules added" 5, "Another plan" 4, "Scaffolding only" 4, "Refused (valid)" 4, "Default pipeline" 1, "Added, missing" 1). Results, section "What the shipped planner still gets wrong" (five kinds with counts 6, 5, 4, 2, 2). Supplementary Table S6 (HE42, HE48, HE50 and HE56 have Expected set to refusal).

**Issue** The color note marks five items, but nine of the 19 were refusal items. The four "Scaffolding only" items are drawn in pale red although they too should have been refused, and the Discussion gives the correct count. The six bar labels do not correspond to the five kinds in the text and in Table S6 ("Refused (valid)" merges the two guard misfires with the two plain clarifications, and "Modules added" with "Added, missing" are the six template answers).

**Required correction** Use the five kinds of the text as labels with counts 6, 5, 4, 2 and 2; mark all nine refusal items in red; state in the legend that nine of the 19 are refusal items.

**R3-m2 [figures-and-tables]**

**Severity** Minor

**Affected element** Fig. 3b and Fig. 3c

**Evidence pointer** Fig. 3b (five bars, each equal to its total). Fig. 3c (entries overflow their boxes, for example "mapped run completes 13/13 (incl. R ANCOM-BC)" and "auto-capture: 'diagnosis' synonym (positive control)"; the row label reads "case-control metabolobomics"). Table 2. Fig. 3 legend, panel c.

**Issue** Panel b repeats five fractions that Table 2 and the text already give. Panel c is a text table rather than a figure. Its entries overlap the box borders, it contains a misspelling, it uses internal column names (group_column, empo_level) and terms that the legend does not define ("mapped run completes", "no mapping", "auto-capture"), and the color code is not explained.

**Required correction** Drop panel b or use the space for what no figure shows (the six latent defects, a correction record, or an output compared with a published statistic). Typeset panel c as a playbook-by-collection matrix with a key, define its terms and correct the spelling.

**R3-m3 [figures-and-tables]**

**Severity** Minor

**Affected element** Fig. 1 legend and in-figure labels

**Evidence pointer** Fig. 1 legend, panel a ("is mapped to a plan over the module registry, reviewed and corrected by the user"), against the panel's own box "LLM methods analyst" and against the Results paragraph opening "paper2agent extracts the Methods section" (the LLM is asked for the plan, every correction is shown, and execution follows confirmation). Fig. 1b. Captions inside Fig. 1c ("three acquisition paths (pillar 1)", "one reliability contract (pillar 2)"). Category names in Fig. 1b, in the Results and in Table S1.

**Issue** The legend's passive "is mapped" omits that an LLM makes the mapping, which the panel and the text state. "Corrected by the user" assigns to the user the corrections that the text assigns to the deterministic layer. Panel b spends half the figure on a count of modules per category and omits the implementation classes by which the text qualifies them. The "pillar" captions are project vocabulary that appears nowhere in the text. Category names differ in three places ("Viz & report", "visualization", "Visualization and reporting").

**Required correction** Align the legend with the text and name the LLM step; assign corrections to the layer and confirmation to the user; show implementation class in panel b; remove the pillar captions; use one set of category names.

**R3-m4 [figures-and-tables]**

**Severity** Minor

**Affected element** Fig. 2a, 2b and 2d

**Evidence pointer** Fig. 2 legend and image.

**Issue** Five versions are encoded by shade only, and iterations 2 to 4 are hard to tell apart at 6.2 inches. Only the first and last counts are printed, so the intermediate points that carry the argument must be looked up in Table 1. The y-axes of panels a and d start at 40, which enlarges differences that are one or two items.

**Required correction** Add a shape or line encoding for each version, print every count or reduce the points to those the text discusses, and start the axes at zero or use a display in which a truncated axis does not exaggerate.

**R3-m5 [claim-moderation]**

**Severity** Minor

**Affected element** Abstract

**Evidence pointer** Abstract, sentences 3 and 6. Results, paragraph opening "paper2agent extracts the Methods section" ("an independent dataset for the other three"). Discussion, paragraph opening "Several limits qualify these numbers". Table 1 and Table S5 (5 of 15, 95% interval 15 to 58%).

**Issue** Sentence 3 reads as a validation result and does not say that execution means completion or that three plans ran on an independent dataset. Sentence 6 says "The shipped planner" without saying that the LLM fallback was disabled and has never been measured blind, and it gives no interval. "Refusal accuracy", "unsupported", "points" and "held-out request sets" are not defined, and the abstract ends on numbers without saying what they mean for a reader. The abstract stands at 146 of 150 words, so nothing can be added unless sentences 1 and 2 are shortened.

**Required correction** Qualify sentences 3 and 6 as above, add one sentence stating the lesson and its scope (one planner, request sets written by language-model agents), and shorten sentence 2, whose parenthetical can go.

**R3-m6 [writing-clarity]**

**Severity** Minor

**Affected element** Results, planner sections

**Evidence pointer** Results, section "Blind held-out sets", paragraphs opening "Five planner versions" ("Rule mode and production mode with the LLM endpoint disabled agreed on all 1,450 set × version × request results") and "The reading of the last run" ("at most one routed item lost"). Results, section "The development benchmark and parity probes" ("declared in advance as accepted refusals"). Results, paragraph opening "Playbooks encode" ("auto-captured as a positive control"; "snapped as the grouping column").

**Issue** "Rule mode", "production mode", "routed item", "scaffolding", "cascade-skipped", "auto-capture" and "snapped" are used before or without a definition in the main text. "Declared in advance" does not say in advance of what, and since the three probes are named it matters whether they were declared before or after the run in which they failed.

**Required correction** Define each term in a clause at first use, and state when the three accepted refusals were declared.

**R3-m7 [writing-clarity]**

**Severity** Minor

**Affected element** Table 1 and the description of the request sets

**Evidence pointer** Table 1, first part, column "Papers" ("6+1"). Results, paragraph opening "Five request sets (A–E) were derived" ("every distinct statistical or bioinformatic step became one request"; "in 168 microbiome-only, 98 two-omics and 19 metabolome-only sessions"). Supplementary Table S7 (header and item list).

**Issue** "6+1" is explained only in the Methods and in Table S7 (six studies and one field review). The three session counts sum to 285, not 290; the remaining five requests (HB14, HB38, HB50, HB51 and HC25) are in sessions with no data, which the sentence omits. Two set A requests derive from a field review rather than a Methods section, which the "every step" sentence does not convey.

**Required correction** Explain "6+1" in the footnote; add the no-data sessions or say how they are counted; qualify the "every step" sentence for set A.

**R3-m8 [figures-and-tables]**

**Severity** Minor

**Affected element** Supplementary Fig. 1 and Supplementary Fig. 2

**Evidence pointer** Supplementary Fig. 2a (legend), 2c and 2d (titles), 2e (text box); the legend in the Supplementary Information (panels a to d only). Supplementary Fig. 1a. Table S16. Table S2 (tiers "low", "mid", "high").

**Issue** In panel a of Supplementary Fig. 2 the legend mixes a configuration encoding (outline color) with a metric encoding (fill color), so the six bars in each tier cannot be matched to the legend. The titles of panels c and d overlap. The text in panel e is clipped at the right edge, and panel e is not in the legend. The tier names in panel a differ from Table S2 and from "three complexity tiers" in the Methods. Supplementary Fig. 1a prints the recovered paths but not the planted values (1.2 and 1.2 in Table S16), so planted and recovered cannot be compared from the figure.

**Required correction** Use one encoding per panel, separate the titles, fit the text and complete the legend, use one set of tier names, and print planted values next to recovered values on Supplementary Fig. 1a.

**R3-m9 [reproducibility]**

**Severity** Minor

**Affected element** Cross-references and numbers

**Evidence pointer** Declarations, "Data and code availability" ("Supplementary Tables S5–S9"). Supplementary Information, list of tables (provenance of the held-out sets is in Tables S7 to S11). Supplementary Table S15 (plan_from_paper, mean 8,168.5 tokens per call) against Supplementary Table S18 ("8,575 tokens per paper-to-plan"). Supplementary Methods SM5 ("perturbations of seven kinds") against Table S13 (5 to 7 probes per collection, 32 in total) and the Results paragraph opening "Three guards run" ("32 systematic perturbations"). Declarations, "Funding".

**Issue** The table range given for the held-out source papers is wrong. Two different per-paper token figures are given. The number of perturbations of each kind per collection is not explained. A funding placeholder remains in the manuscript.

**Required correction** Correct the table range to S7 to S11; reconcile the token figures or say which run each describes; state how many perturbations of each kind were run per collection; complete the Funding statement.

**R3-m10 [claim-moderation]**

**Severity** Minor

**Affected element** Discussion, first paragraph, and the description of the four-paper exercise

**Evidence pointer** Discussion, paragraph opening "Meta2bAnalyst narrows the distance" ("executes on corresponding data without intervention"). Results, paragraph opening "paper2agent extracts the Methods section" ("four multi-omics studies"; "an independent dataset for the other three"). Fig. 3a ("Shibl 2025 (bioRxiv)"). Methods, section "Tests, regression and acceptance" ("Raw LLM plans captured for four papers are frozen as fixtures").

**Issue** "On corresponding data" holds for one of the four plans. "Without intervention" is not established, because the manuscript does not say whether the four plans were edited before execution. One of the studies described as published is a preprint.

**Required correction** Write "on public data, corresponding in one case"; state whether the four plans were edited; describe the Shibl study as a preprint.

**R3-m11 [writing-clarity]**

**Severity** Minor

**Affected element** Results, for readers outside the field

**Evidence pointer** Results, section "New modules and their calibration" (first sentence). Results, section "A registry–executor contract". Results, section "Blind held-out sets", paragraph opening "Five planner versions".

**Issue** The new-module section names eight methods with citations and says for none of them what question it answers. The registry paragraph packs counts, provenance, an acceptance matrix, a parser audit and normalization checks into long sentences with nested parentheses. The paragraph on planner versions lists mechanisms in the planner's own vocabulary before the reader has seen a single request.

**Required correction** Add one clause per new module saying what it is for; split the registry paragraph; show one worked request and its plan before the version history.

**R3-m12 [novelty-significance]**

**Severity** Minor

**Affected element** Description of reference 10

**Evidence pointer** Introduction, paragraph opening "Existing tools address parts of this problem" ("a concurrent chemistry-focused evaluation"). Reference 10 (title "MetaboT: an LLM-based multi-agent framework for interactive analysis of mass spectrometry metabolomics knowledge graphs"). Supplementary Table S18, rows "LLM planning" and "Planning-accuracy evaluation", and the note under the table.

**Issue** The text describes reference 10 as an evaluation and uses it as the only external evidence for the hallucinated-identifier failure mode, while its title describes a framework. Whether that paper reports the stated failure analysis is not assessable from the packet, and the note under Table S18 says its benchmark measures a different quantity.

**Required correction** Describe reference 10 as what it is, say exactly what it reports about single-model failures, and support the first two failure modes with citations or with the paper's own evidence.

**Technical failings that need to be addressed before the case is established.**

R3-M1 (which contribution is the method) and R3-M2 (execution is not validation) are marked Blocking Yes. R3-M5 becomes blocking if the authors make the evaluation lesson the central claim, as the cover letter proposes. The remaining Major Concerns (R3-M3, R3-M4, R3-M6, R3-M7, R3-M8) materially weaken the case and should be addressed in a revision; none of them alone prevents the case from being made.

**Assessment against the five criteria.**

**Originality.** The parts are conventional, as the authors say. What is new is their combination in this domain and, above all, the application of a freeze, commit, run-once protocol with a pre-specified reading to a planner that maps text onto a fixed catalogue, together with the finding that repairs written by mechanism transferred no better than a repair written item by item. The lesson itself is an instance of a familiar phenomenon, for which the authors cite Recht et al., and the agent-benchmark literature that discusses it is not cited. Novelty against workflow systems and web platforms is asserted rather than demonstrated (R3-M4), and the name of the paper-to-plan component collides with an existing project.

**Scientific importance.** For microbiome and metabolomics research the importance is field-local, and it depends on the platform being reachable and its modules being trustworthy, neither of which is yet shown (R3-M2, R3-M6). For the design and evaluation of analysis agents the importance could be considerable if the protocol were shown to produce the same separation on a second system and if the bounds of the lesson were stated (R3-M5). At present the paper offers a promising protocol and one case.

**Interdisciplinary readership.** Readers who build or evaluate analysis agents would be interested in the protocol and in the failure taxonomy, whatever their field. To reach them the lesson needs to be stated without microbiome vocabulary and shown to hold beyond one planner. Microbiome readers would be interested in paper2agent and in playbooks but need the equivalence evidence first. The paper currently addresses the first group with its second half and the second group with its first half, which is the weaker half.

**Technical soundness.** The planner evaluation is carefully controlled and honestly bounded (blinding record, one run per cell, Wilson intervals, references never revised), and its numbers are internally consistent to a degree I could verify cell by cell. Its weaknesses are the absent comparators and the unmeasured production configuration (R3-M3), the change of reference rule between sets and the refusal-heavy composition (R3-M5, R3-M6). The platform evidence is execution-only (R3-M2), the entity-resolution guard rests on 32 author-written probes, one-shot repair is not quantified, and the new modules are under-calibrated, with the p-value uniformity results confined to the supplement (R3-M7).

**Readability for nonspecialists.** The Discussion and the section on residual failures are clear and well written. The abstract states numbers without saying what they mean and uses terms it does not define (R3-m5). The Results on the planner use internal vocabulary before or without definition (R3-m6). The title is long, has two heads and contains an unexplained name (R3-M1, R3-M4). The figures have specific defects, the most serious being that Fig. 1 contradicts the text on the architecture and that Fig. 2 leaves out the transfer of the endpoint that matters to users (R3-M8, R3-m1 to R3-m4, R3-m8).

**Recommendation posture.**

Promising, but the broad-interest case remains underdeveloped and the framing is unresolved. I would be supportive of a resubmitted version that settles R3-M1 and then either establishes the platform with the evidence listed under R3-M2, or establishes the protocol as a method on more than one system as listed under R3-M3 and R3-M5. The blind evaluation and its negative result deserve to be published in some form, with its bounds stated. In its present form I cannot say which case the paper is making, and the case stated in the title is not established from the evidence shown.
