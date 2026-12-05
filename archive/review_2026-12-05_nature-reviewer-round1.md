# 自动审稿记录 — 第 1 轮（2026-12-05）

> nature-reviewer skill，三份互盲审稿（独立子代理，冻结后综合），
> 标准设定为 Nature Methods / NAR Genomics and Bioinformatics /
> Briefings in Bioinformatics。审稿对象：v3 稿（66 模块/685 测试/
> 双支柱故事）。本文件为内部记录，非作者回应。

## Cross-review synthesis（审稿后综合，审稿人不可见）

### 共识阻塞项（≥2 位独立提出，两位标记 Blocking）
1. **基准自作者循环**（R1-M1、R2-M2、R3-M1）：50 条查询与参考计划
   由构建规则引擎的同一团队撰写，且引擎针对该集合修复至满分——
   F1=1.000 是开发集回归分数，非泛化估计；无 held-out 划分、无独立
   标注者、基线单模型单次运行无方差。
2. **Artifact 可用性**（R2-M1、R3-M4，均 Blocking）：仓库 URL/DOI
   占位、基准条目与参考计划未随包分发、成本数字不可从冻结文件复算
   （Fig 4d 硬编码）。

### 其他共识 Major
- 注册表-稿件漂移（R1-M3、R2-m2/m3/m9）：enterotype JSD、maaslin3
  prevalence 家族、归一化方法清单——**已核实为注册表描述侧过期**
  （代码已实现，描述未更新）。
- 基线公平性/聚合方式（R1-M2）：macro 聚合未声明（micro 下
  F1=0.911→实算 0.748）；空会话拒答项对上下文盲基线结构性不公平；
  解码参数未披露。
- 植入结构测试不足以验证统计方法（R1-M4，Blocking）：缺零校正
  （type-I/FDR/覆盖）与参考实现真实数据对照。
- 执行≠重建（R2-M3、R3-M3）：49/60 只证明可执行；至少需要一个
  与发表值的定量一致性锚点。
- 实体解析层未被量化（R2-M4）；成本计量数字不可审计（R2-M5、R3-m5）；
- 64/66 验收矩阵算术自相矛盾（R1-M5、R2-m1）。
- 呈现（R3-M5）：摘要 494 词、图表占位、Fig 2 与图目不符。

### 处置（本轮已执行）
- 注册表描述更新（enterotype/maaslin3）+ 全量重 dump + Table 1
  增设 Implementation provenance 列（8 R-bridge/35 Python 重实现/
  22 native/1 disclosed approximation），软件仓 685 测试通过确认无损。
- **新增零校正证据** `results/null_calibration.json`（容器内真服务
  函数实测）：患病率 type-I 0.049（α=0.05）、富集 type-I 0.020/
  全局 FDR 0.017（保守）、envfit 置换零分布 KS p=0.117、IPTW 覆盖
  0.955/0.958（含截断偏倚 +0.10 披露）→ 稿件 R5 新增校正段。
- **聚合与区间**：micro P 0.598/F1 0.748（llm-only）与 Wilson 区间
  冻结于 `aggregate.json`；Methods 声明 macro 聚合 + micro 并报。
- **基准包完整化**：items.json（50 条查询+参考集+会话上下文）、
  cost.json（Fig 4d 改为数据驱动）、llm_usage_summary.json
  （180 条计量记录按场景聚合：plan_from_paper 11 次均值 8,168）。
- **稿件诚实化**：摘要 494→~300 词重写（含 in-distribution 声明与
  micro 数字）；标题精简带 reliability；基准 Methods 明示自作者性、
  开发集地位、拒答项结构性不公平、单次运行无方差、解码参数；
  8 缺陷史双读法句；Discussion 新增 held-out 协议段（冻结引擎→
  独立作者→双参考集→不改引擎重评）；失败归因 7+4 精确化；归一化
  清单对齐代码（TSS/CSS/CLR/ILR/TMM/rarefaction + 代谢组 5 法）；
  IPTW pooled single-PS 披露入稿；患病率模型精确表述；CH 选 k 引
  Gao 2026 协议依据；Huang 增方向级定量锚点（pseudo-F=2.49,
  R²=0.194, p=0.001; Procrustes r=0.301）+ 边界声明；35-case 改为
  可验证构成（23+16+18）；687 总数；GLM-4.7 引用补入；MetaboT
  指标不可比声明；近似模块枚举 4+1；Fig 2 图目对齐已生成工件。
- 未能本轮解决（记录为边界/后续）：held-out + 跨模型基准（需独立
  标注者与 API key）、实体解析对抗性评估、与参考包的真实数据一致
  性对照、Table 2/3、Fig 3、图形摘要、部署负载数据。

### 三审稿人推荐态势
R1：Major revision（NM 现阶段不够，NAR/BIB 修订后有力）；
R2：Major revision（阻塞项可在无新科学的前提下解决）；
R3：Major revision，勿投 NM（BIB/NAR 为宜）。
共识：**平台+可靠性方法学故事成立；证据需按上述补强；BIB/NAR 为
现实目标，NM 需 held-out 多模型基准。**

---

## 以下为三份冻结报告全文（审稿人互相不可见时生成）

### Reviewer 1（统计/基准效度侧重）

```
Reviewer 1
- Overall assessment [This manuscript presents Meta2bAnalyst, an agent-orchestrated platform for multi-omics microbiome analysis with 66 registered modules, three workflow-acquisition paths (natural-language planning, paper2agent, curated playbooks), and a deterministic reliability layer. The engineering contribution is genuine and the disclosure culture is unusually good for this genre. My emphasis is statistical and methodological validity, and here the manuscript falls short of its own headline claims. The planning-accuracy benchmark that anchors the abstract (F1 1.000 versus 0.874) was authored by the same team that built and then iteratively repaired the rule planner on the same 50 items until it scored perfectly, with no held-out items and no independent reference author; the single-model baseline is context-blind by design yet scored on refusal items that require session context; the aggregation behind the headline numbers is never specified (I verified they are macro-averages, under which recall 1.000 and precision 0.837 yield mean per-item F1 0.874, whereas the same triple under micro aggregation would give 0.911). The ten new statistical modules are described attractively but two of the claimed upgrades (Jensen-Shannon enterotyping, MaAsLin3 prevalence families) are absent from the frozen registry dump that Table 1 is generated from, the IPTW text omits a material longitudinal approximation that the registry itself discloses, and every new inferential module is validated only by a single planted-structure scenario with no calibration or real-data comparison against the reference implementations. There are also checkable internal numeric inconsistencies (a 64/66 acceptance-matrix claim that contradicts its own "every module against each of ten datasets" framing, mismatched normalization-method lists, and test-count bookkeeping). The platform story is promising; the evidence for the quantitative reliability and statistical-validity claims is not yet strong enough for the target venues.]
- Who would be interested in the results, and why [Microbiome and multi-omics bioinformaticians who want to reuse published analyses on their own data; core-facility staff and instructors who need guided, auditable workflows for non-programmers; developers of LLM-driven analysis agents, who will find the deterministic-guard-plus-frozen-fixture pattern and the honest-failure semantics transferable; and reviewers of agent papers, who may reuse the refusal-finality benchmark design once its construction is made independent.]
- Major strengths [1. The deterministic reliability layer (five-tier entity resolution with ambiguity and outcome-type guards, one-shot whitelisted repair, refusal finality) addresses the correct failure class for scientific agents, identifier and context hallucination, at zero marginal LLM cost, and is a real architectural contribution. 2. Honest-failure semantics with per-plan correction logs, cascade-skipping, and always-generated reports is the right contract for scientific execution and is consistently implemented across all three acquisition paths. 3. The frozen benchmark JSONs are internally consistent with the manuscript's per-item claims; I independently recomputed 46 module plus 4 refusal items, 35/46 exact and 2/4 refusals for the glm-4.7 baseline, macro precision 0.837, macro F1 0.874, and mean latency 5.5 s, all matching the text. 4. The registry-executor contract, the 66-module count, and the 6/23/10/20/7 category split in Table 1 all reconcile exactly with the frozen registry dump. 5. The adversarial playbook-by-dataset matrix (EMP, AGP, HMP2) probed the role-resolution boundary rather than the happy path and surfaced real defects, which is commendable validation practice. 6. Step arithmetic in the four-paper exercise is internally consistent (11/11, 19/19, 9/13, 10/17 sum to 49 of 60) and failure attribution is specific.]
- Major Concerns [R1-M1, R1-M2, R1-M3, R1-M4, R1-M5]
- Minor Comments [R1-m1 through R1-m9]
- Technical failings that need to be addressed before the case is established [R1-M1 and R1-M4 are blocking; R1-M2, R1-M3, and R1-M5 must also be resolved before the quantitative reliability claims and the statistical-module claims can stand]
- Assessment against target-journal criteria [Significance. The problem (reconstructing published analyses on new data, reliable LLM planning) is real and timely for all three venues. Novelty. The reliability layer and playbook mechanics are novel relative to MicrobiomeAnalyst, Galaxy, and QIIME 2, but the individual statistical modules are reimplementations of existing methods (acknowledged in part), so novelty rests on the systems contribution. Technical soundness. Undermined by the in-sample benchmark (R1-M1), the aggregation and baseline asymmetries (R1-M2), and the description-versus-evidence mismatches in the new statistical modules (R1-M3). Validation rigor. The five-level validation pyramid is impressively engineered for execution correctness but weak for inferential correctness; planted-structure tests cannot establish calibration or agreement with reference implementations (R1-M4). Reproducibility and availability. The frozen benchmark JSONs and registry dump are commendable, but the repository URL, Docker DOI, author list, benchmark item texts, prompts, and reference sets are all absent placeholders, so nothing is currently externally reproducible. Readability. The manuscript is long and dense but clearly written for non-specialists, with honest boundaries in the Discussion. Venue fit. In current form the evidence base is below Nature Methods, which would expect independent benchmark construction and calibration-grade validation of new statistical methods. After the revisions implied by R1-M1 through R1-M5, the paper would be a strong candidate for NAR Genomics and Bioinformatics or Briefings in Bioinformatics as a methods-resource paper.]
- Recommendation posture [Major revision, not acceptable in current form. I am not recommending rejection because the architectural contribution is sound, the frozen evidence matches the reported per-item numbers, and the deficiencies are fixable by redesigning benchmark provenance, adding a context-matched baseline arm, reconciling the manuscript with the platform's own registry disclosures, and adding calibration plus real-data anchors for the ten new inferential modules. The two blocking concerns must be resolved before the central quantitative claims can be assessed as established.]

For each Major Concern
- Concern ID R1-M1
- Severity Major
- Blocking Yes
- Axis benchmark construction, circularity and self-authorship bias, generalization of F1 1.000
- Claim pointer [Methods, Planning-accuracy benchmark, "Each request carries an expert-authored reference module set" defined as "the modules a domain expert says the question actually names"; same section, "we constructed a benchmark of 50 natural-language analysis requests"; Results, The reliability layer section, "The first benchmark run, before any corrective work, scored the rule planner at F1 = 0.709" and "Each class was fixed at the routing or registry level and pinned by 18 standing guard tests"; Abstract, "the production configuration answers every module item exactly (F1 = 1.000)".]
- Evidence pointer [results/planner_benchmark/rule_final.json and production_final.json (all 46 module items at recall, precision, F1 = 1.0; 4 refusal items ok; production elapsed 0.00 to 0.01 s, consistent with zero LLM calls); benchmark item texts, reference sets, authorship provenance, and the first-run rule outputs are not in the packet [not provided]]
- Concern [The same team constructed the 50 requests, authored the reference module sets, built the rule planner, observed F1 0.709 on the first run, repaired eight planner defect classes against these very items, and then reported perfection on the same items. There is no held-out split, no second independent rater, no inter-rater agreement on the gold sets, and no statement that the domain experts are independent of the authors. One borderline item was reclassified from module to refusal between benchmark versions (47/3 to 46/4) after results were seen. A keyword-routing planner evaluated on team-authored queries phrased in module vocabulary is favored by construction; the manuscript does not report how items were sampled (real user logs versus authored), so selection bias toward rule-addressable phrasing cannot be excluded.]
- Why it matters [F1 1.000 versus 0.874 is the abstract's quantitative core and the stated basis for calling agent reliability "an engineering property, measurable by benchmark". An in-sample, self-authored, post-repair score cannot support a generalization claim; it demonstrates only that the planner was fitted to this fixed item set. With 46 items and no tuning separation, even the in-sample 95 percent interval for item exactness is roughly 0.92 to 1.00, and the 4-of-4 refusal result is nearly uninformative (interval roughly 0.40 to 1.00), yet no uncertainty is reported.]
- Resolution test [Freeze the current planner. Have at least two domain experts independent of the author team author a disjoint held-out item set with reference sets, report inter-rater agreement, and rerun all three configurations without any planner modification, with per-tier scores and confidence intervals. If production remains near-perfect on untouched items, the claim stands; if it degrades toward the 0.709 first-run level, the headline must be restated as in-sample regression performance.]

- Concern ID R1-M2
- Severity Major
- Blocking No
- Axis baseline fairness and statistical reporting of the benchmark comparison
- Claim pointer [Methods, Planning-accuracy benchmark, "(iii) a single-model baseline that prompts the LLM directly with the query and the module catalogue" and "glm-4.7 with chain-of-thought disabled"; Results, The reliability layer section, "The single-model baseline ... also achieves perfect recall ... but its precision is 0.837 (F1 = 0.874, 35/46 exact)" and "fabricates executable-looking plans for the two sessions that have no data (2/4 refusals correct)"; Abstract, "a context-blind single-model baseline (glm-4.7) over-plans (precision 0.837, F1 = 0.874) and fabricates plans for empty sessions".]
- Evidence pointer [results/planner_benchmark/llm_only_glm47.json; my recomputation gives macro recall 1.000, macro precision 0.837, macro F1 0.874, 35/46 exact, refusals 2 of 4 with R01 and R02 failing; every failed module item has an empty missing list, so all baseline errors are extra modules; token counts and the baseline prompt text are not in the frozen JSONs [not provided]]
- Concern [Four compounding issues. First, the headline triple (recall 1.000, precision 0.837, F1 0.874) is arithmetically coherent only as arithmetic means of per-item scores; under micro aggregation the same recall and precision give F1 0.911, and the Methods define only per-item formulas with no cross-item aggregation stated anywhere. Second, the two failed refusal items require knowledge of the session (empty or metadata-only), which the baseline is deliberately denied, so its 2-of-4 refusal score is confounded by construction while the production configuration receives the fabricated session context; the abstract nevertheless counts these fabrications as a reliability differential. Third, the baseline is one model, one run, chain-of-thought disabled, with temperature, decoding parameters, and prompt text unspecified, so no variance or robustness can be assessed for a stochastic system. Fourth, there is no context-matched single-model arm (catalogue plus the same session summary) that would isolate the contribution of the deterministic guards from the context asymmetry, which is the comparison the claims actually require.]
- Why it matters [The comparison as designed cannot attribute the gap to the reliability layer rather than to the deliberate information asymmetry and the aggregation choice. A reader could reasonably infer that any LLM denied context would fail these items, which makes the 0.874 number a benchmark of context-blindness, not of the guards.]
- Resolution test [State macro aggregation explicitly and report micro scores alongside; add a context-matched single-model arm and at least one additional model; run each LLM arm with repeats and report variance; separate refusal scoring into context-dependent and context-free categories; publish the baseline prompt.]

- Concern ID R1-M3
- Severity Major
- Blocking No
- Axis precision and defensibility of statistical-module descriptions versus frozen evidence
- Claim pointer [Results, Ten new method modules section, "enterotyping gains a true Jensen–Shannon distance (exact to scipy on all pairs), automatic k selection by Calinski–Harabasz scan"; same section, "the stabilized IPTW causal-effect estimator (binary exposure, logistic propensity model with truncation-disclosed weights, weighted outcome stage with subject-clustered sandwich standard errors for longitudinal repeated measures, and mandatory ignorability/positivity/SUTVA disclosure)"; same section, "the differential-prevalence module (conjugate beta-binomial with Jeffreys prior, Monte-Carlo posterior of the between-group difference, BH-FDR)"; Methods, module library, "an explicit provenance disclosure of what the implementation approximates relative to the reference method".]
- Evidence pointer [results/module_registry_dump.json; enterotype spec reads "PAM/K-means on Jaccard or Bray-Curtis distances" with no JSD mention and an empty constraints list; maaslin3 spec reads only "MaAsLin3 multivariate association analysis with mixed-effects models"; causal_effect constraints read "Longitudinal tables use a pooled single-PS marginal model (cumulative MSM refinement pending)" and "WLS/HC1, or subject-clustered sandwich SEs for longitudinal repeated measures"; differential_prevalence constraints read "No covariate adjustment or random effects (v1) -- NOT the R DiPPER package"]
- Concern [The manuscript describes features its own frozen registry does not contain (JSD enterotyping, MaAsLin3 prevalence families with per-family FDR and a separation guard), so these claims are unevidenced by the supplied anchor that Table 1 is generated from, and the registry dump is either stale or the text overstates. The IPTW description presents subject-clustered sandwich standard errors as the longitudinal treatment while omitting the registry's disclosure that longitudinal data use a pooled single propensity-score marginal model with the cumulative MSM refinement pending; clustered standard errors alone do not validate a pooled cross-sectional weighting scheme under time-varying confounding, and Table 1's truncated text even lists "WLS/HC1" (non-clustered) as an outcome-stage option. The prevalence module's "conjugate beta-binomial with Jeffreys prior" conflates a beta-posterior binomial model with an overdispersed beta-binomial model, never states which quantity is fed to BH-FDR (mixing Bayesian posterior summaries with frequentist FDR control), and the no-covariate limitation disclosed in the registry is absent from the manuscript. Calinski-Harabasz k selection deviates from the silhouette standard of the enterotyping literature, assumes roughly Euclidean structure, and is applied without justification.]
- Why it matters [These modules emit p-values, credible intervals, and causal estimates to non-specialist users; imprecise descriptions and omitted approximations directly affect the scientific correctness of downstream analyses. The manuscript's own stated contract, provenance disclosure of approximations, is violated by its own frozen evidence for at least two modules and under-ported for a third.]
- Resolution test [Regenerate Table 1 from a registry whose specs verifiably contain the JSD and prevalence-family implementations or correct the text; import the pooled single-PS and HC1 disclosures into the manuscript; state the exact prevalence model and the FDR input; justify or replace the Calinski-Harabasz choice; reconcile every approximation listed in registry constraints with a corresponding manuscript disclosure.]

- Concern ID R1-M4
- Severity Major
- Blocking Yes
- Axis sufficiency of planted-structure synthetic tests as validation anchors for statistical methods
- Claim pointer [Results, Ten new method modules section, "Each ships with a planted-structure test whose recovery is pinned in the test suite, so the methods are verifiable rather than merely invoked"; "recovers the planted effect of a synthetic confounded outcome and runs on the platform's bundled longitudinal teaching dataset"; "recovers a planted 90%-versus-10% detection gap that an abundance-only test of the same table misses"; "reproduces a planted bile-acid enrichment exactly (p = 1/C(15,5) = 3.33 × 10⁻⁴)".]
- Evidence pointer [manuscript Results, Ten new method modules section (the only validation described for these modules); calibration simulations, real-data comparison outputs, and the planted tests themselves are not in the packet [not provided]]
- Concern [Every new inferential module is validated by one planted scenario (and, for IPTW, additionally running on the bundled teaching dataset, which is execution rather than validation). Planted recovery verifies that code detects large synthetic signals; it cannot establish empirical FDR control for the prevalence and enrichment modules, coverage of the clustered sandwich standard errors or bootstrap intervals, or type-I error of permutation p-values in envfit. The bile-acid anchor is a combinatorial identity (C(15,5) = 3003, so 1/3003 = 3.33e-4, arithmetic that checks out) that tests hypergeometric code, not inference under correlated metabolites. No module is compared on real data with the reference implementation it approximates (MIMOSA2, MaAsLin3, DiPPER, vegan envfit, ANCOM-BC), so approximation fidelity is unquantified. The four-paper reconstruction validates plan executability, 49 of 60 steps ran, not numerical correctness; the Huang outcome is judged by figure families matching the Methods, not by agreement with published statistics.]
- Why it matters [For a platform whose users are explicitly non-experts, silent miscalibration of new inferential modules is the primary scientific risk, and the manuscript's claim that the methods are verifiable rather than merely invoked is exactly the claim that planted tests cannot establish. A methods journal publishing these modules as validated needs at least null-calibration evidence and one real-data anchor per method family.]
- Resolution test [For each new inferential module, provide null-simulation calibration (empirical FDR or type-I error near nominal, interval coverage near nominal, across replications) and at least one public-dataset comparison against the reference implementation or the original published analysis with concordance quantified; publish the planted tests as runnable artifacts.]

- Concern ID R1-M5
- Severity Major
- Blocking No
- Axis internal numeric consistency of validation-coverage claims
- Claim pointer [Results, A 66-module library section, "A module-execution acceptance matrix runs every registered module against each of the platform's ten curated sample datasets through the real API path: 64 of 66 module–dataset combinations execute successfully, and the two remaining combinations are known fixture-context mismatches".]
- Evidence pointer [same sentence in the manuscript; results/module_registry_dump.json confirms 66 modules; 66 modules against each of ten datasets implies 660 combinations, not 66; the matrix artifact itself is not in the packet [not provided]]
- Concern [The sentence contradicts itself. If every module ran against each of ten datasets, the denominator is 660; a denominator of 66 implies each module ran once on some designated dataset. Either the coverage claim (every module against each dataset) or the denominator is wrong, and readers cannot determine which of the 594 unreported combinations were never exercised.]
- Why it matters [This is a validation-coverage claim in the Results; if most module-dataset combinations were not run, the acceptance evidence is substantially weaker than the sentence implies, and the two known failures cannot be interpreted without the matrix.]
- Resolution test [Publish the full module-by-dataset outcome matrix and restate the coverage precisely, including which datasets each module was exercised on and the identity and cause of the two failures.]

For each Minor Comment
- Concern ID R1-m1
- Severity Minor
- Axis internal consistency
- Affected element [Methods, Data ingestion and compatibility; Table 1 normalization row; registry dump normalization spec]
- Evidence pointer [manuscript Methods lists "six normalization methods (TSS, CSS, upper-quartile, CLR, RLE, TMM)"; Table 1 and results/module_registry_dump.json list "TSS/CSS/CLR/ILR/TMM/Rarefaction"]
- Issue [The two six-method lists disagree; upper-quartile and RLE appear only in the Methods, ILR and rarefaction only in the registry and Table 1.]
- Required correction [Reconcile to a single authoritative list and update both the Methods text and the registry export.]

- Concern ID R1-m2
- Severity Minor
- Axis internal consistency of test counts
- Affected element [Evaluation design level (ii); Results, Playbooks section]
- Evidence pointer [Evaluation design, "(35 test cases in total)" for four paper fixtures plus playbook tests; Results, "Sixteen regression tests pin instantiation and execution of the library"]
- Issue [Four paper fixtures plus sixteen playbook tests is twenty, not thirty-five; the composition of the remaining fifteen cases is never itemized, and the separate "18 standing guard tests" figure for benchmark defects invites confusion.]
- Required correction [Provide an explicit decomposition of the 35 cases (paper replays, playbook instantiation, playbook execution, guard tests) so all quoted counts reconcile.]

- Concern ID R1-m3
- Severity Minor
- Axis failure-cause attribution
- Affected element [Abstract; Introduction; Results, paper2agent section]
- Evidence pointer [Evaluation design defines failed (raised) versus skipped (dependency cascade); Results reports Zhou 4 failures and Shibl 3 failures plus 4 cascade-skipped; Introduction says "every one of the 11 failures was caused by study-specific metadata columns"]
- Issue [Eleven is the count of non-executed steps (7 failed plus 4 skipped); skipped steps did not themselves fail on missing metadata, they inherited a dependency failure, so "every failure ... caused by study-specific metadata" overstates for four of the eleven.]
- Required correction [Report 7 failed and 4 cascade-skipped, and attribute the missing-metadata cause to the failed steps with the cascade noted for skipped steps.]

- Concern ID R1-m4
- Severity Minor
- Axis module-count bookkeeping
- Affected element [Results section title "Ten new method modules, each with a checkable anchor"; Methods module-library paragraph]
- Evidence pointer [manuscript Results paragraph describes anchors for nine items and says the GBDT screen "completes the set"; results/module_registry_dump.json contains bidirectional_mediation as a distinct new registration with no anchor described; enterotype and maaslin3 are described with "gains" (upgrades) yet counted among the "ten modules registered since the original library", in tension with the 56 to 66 arithmetic if both pre-existed]
- Issue [The count of ten does not match the nine anchors described; the tenth registration (bidirectional mediation) is omitted from the section; and two of the listed ten are upgrades of pre-existing modules, not new registrations.]
- Required correction [Either describe ten anchors including bidirectional mediation with its associational-not-causal caveat, or retitle the section and give a consistent count of new registrations versus upgrades.]

- Concern ID R1-m5
- Severity Minor
- Axis precision of quantitative example
- Affected element [Abstract; Results, The reliability layer section ("one 'associate the microbiome with the metabolome' request drew seven integration modules")]
- Evidence pointer [results/planner_benchmark/llm_only_glm47.json item H01; extras are mantel_test, metabolome_pca, microbiome_pcoa, mofa, o2pls, procrustes, sparse_cca; results/module_registry_dump.json categorizes metabolome_pca and microbiome_pcoa as individual_omics]
- Issue [Five of the seven extra modules are integration-category; two are ordination modules, so "seven integration modules" overstates.]
- Required correction [Rephrase to seven extra modules, of which five are integration modules.]

- Concern ID R1-m6
- Severity Minor
- Axis approximation disclosure completeness
- Affected element [Discussion, boundaries paragraph ("Two of the new method modules are approximations")]
- Evidence pointer [manuscript Discussion then names the metabolic-contribution module plus the enterotype and prevalence-family implementations (three); results/module_registry_dump.json additionally marks envfit ("Pure-Python linear formulation of envfit, not the R implementation") and differential_prevalence ("NOT the R DiPPER package") as reimplementations]
- Issue [The count "two" underdiscloses; the registry's own constraints identify at least four reimplementation or approximation cases among the new set.]
- Required correction [Enumerate all approximated or reimplemented modules explicitly, matching the registry constraints.]

- Concern ID R1-m7
- Severity Minor
- Axis test-suite reporting
- Affected element [Abstract; Evaluation design level (i)]
- Evidence pointer ["685 automated tests passing (one known environment-dependent Redis failure, unrelated; one skipped)"]
- Issue [If one test failed and one was skipped, the passing count 685 must be a subset of a larger total (687), but the total is never given, so the summary is ambiguous.]
- Required correction [Report total, passed, failed, skipped explicitly.]

- Concern ID R1-m8
- Severity Minor
- Axis table completeness
- Affected element [Table 1 (results/table1_modules.md)]
- Evidence pointer [rows for metabolite_class_enrichment, causal_effect, metabolic_contribution, envfit, cross_omics_gbdt, gbdt_interaction, bidirectional_mediation end in ellipses; the full text exists in results/module_registry_dump.json]
- Issue [Several descriptions are truncated mid-sentence, including the causal_effect row, where the truncation hides the SE options central to R1-M3.]
- Required correction [Render full descriptions (or complete parameter-level detail) in the submission version.]

- Concern ID R1-m9
- Severity Minor
- Axis reproducibility and availability
- Affected element [Declarations, Data and code availability; benchmark distribution claim]
- Evidence pointer ["available at [repository URL — to be added]"; "A Docker image snapshot will be archived on Zenodo upon acceptance"; the frozen JSONs contain per-item scores only, without item texts, prompts, reference sets, or token counts]
- Issue [No repository URL, no archived image, no author or funding information, and the benchmark items and reference plans referenced as distributed are not in the packet, so none of the headline claims beyond the per-item scores is currently externally checkable.]
- Required correction [Populate availability statements with resolvable DOIs or URLs at submission and include the benchmark item file, reference sets, and both config prompts in the distributed archive.]

Unsupported or not-assessable items noticed [benchmark item texts, reference module sets, item-language split (32 Chinese, 18 English), baseline prompt and decoding parameters, first-run rule-planner scores (F1 0.709, 25/47), token totals (50 calls, 123,107 tokens, 8,575 per paper-to-plan), the 64/66 acceptance matrix artifact, the planted-structure test code and outputs, repository URL and Docker DOI, all 2026-dated citations' bibliographic details (MetaboT 83.67 percent versus 8.16 percent comparison, MaAsLin 3, DiPPER, Zhang 2026, Gao 2026), and the four validation papers' PDFs and datasets].
```


### Reviewer 2（软件工程/可复现侧重）

```
Reviewer 2

- Overall assessment
The manuscript presents Meta2bAnalyst, an agent-orchestrated web platform for multi-omics microbiome analysis, and argues that a deterministic reliability layer plus honest-failure execution makes LLM-driven analysis agents regression-testable and auditable. The engineering story is coherent and unusually candid about defects and approximations, and the one validation artifact set that actually ships (frozen per-item benchmark JSONs) does recompute to the headline numbers (I verified 35/46 exact, precision 0.837, F1 0.874, refusals 2/4, and mean latency 5.5 s for the single-model baseline). However, the paper's central quantitative superiority claim (production F1 1.000 at zero LLM calls versus 0.874 for a single-model baseline) rests on a 50-request benchmark that the authors themselves built, debugged the rule engine against until it was perfect, and never split into held-out items; the production and rule configurations are item-for-item identical in the frozen outputs, so the LLM fallback path the production system actually depends on for out-of-coverage requests is never measured. Reproducibility posture is currently the weakest axis; the repository URL and DOI are placeholders, the benchmark script the Methods cite as distributed is absent from the package, and none of the evidence behind the 685 tests, 35-case regression, 64/66 matrix, 10/10 acceptance, 49/60 four-paper steps, playbook executions, or any token-metering number is present in the supplied material. The case is promising but not established in its current form.

- Who would be interested in the results, and why
Microbiome researchers who want to reuse a published analysis on their own data rather than rebuild it; bioinformatics core facilities and instructors (the playbooks and the zero-LLM planning default are directly usable for teaching and multi-tenant deployments); builders of LLM analysis agents, for whom the deterministic-guard pattern (freeze LLM outputs as fixtures, replay through a real executor, guard plan-to-data mapping with rules rather than more model calls) is a transferable architecture; and institutional operators who need per-user LLM cost accounting before permitting hosted models.

- Major strengths
(1) The benchmark artifacts that do ship are genuinely frozen and checkable; I recomputed every aggregate the manuscript quotes from them (35/46, precision 0.837, F1 0.874, refusals 4/4, 4/4, 2/4, mean latency 5.5 s) and all match exactly (results/planner_benchmark/*.json). (2) Exceptional disclosure culture; the paper reports its own first-run failure (rule F1 0.709), enumerates the eight defect classes, discloses that two modules are approximations, and treats failures as first-class outputs. (3) The registry-executor contract with a standing enforcement test, and Table 1 generated mechanically from a frozen registry dump rather than hand-written, is good practice (scripts/export_table1.py, results/module_registry_dump.json; 66 modules, category counts 6/23/10/20/7 verified). (4) Honest-failure semantics (localized failure, cascade-skip, report always generated) is the right design instinct for scientific agents. (5) The playbook-by-dataset adversarial matrix with positive and negative controls (auto-capture, rejection, reference-level boundary) is a well-constructed self-test as described.

- Major Concerns
R2-M1, R2-M2, R2-M3, R2-M4, R2-M5 (detail below).

- Minor Comments
R2-m1 through R2-m10 (detail below).

- Technical failings that need to be addressed before the case is established
Blocking: R2-M1 (artifact availability; the open, auditable-platform claim cannot be assessed while the repository URL, DOI, benchmark script, benchmark items, reference plans, fixtures, and per-run evidence are placeholders or absent) and R2-M2 (benchmark independence; the headline F1 1.000 at zero LLM calls is in-distribution fit to a self-authored, iteratively-debugged-against item set with no held-out split and no uncertainty). Required for the target-journal bar but not strictly blocking: R2-M3, R2-M4, R2-M5, plus the registry-manuscript drift items R2-m2, R2-m3, R2-m9.

- Assessment against target-journal criteria
Significance. The problem (distance from a published Methods section or a study type's customary analysis to an executed workflow on new data) is real and well argued; the audience is substantial, though the impact is concentrated in the microbiome multi-omics community. Technical soundness. The architecture is plausible and the mechanisms are named with thresholds, but the reliability layer's entity-resolution tiers have no dedicated quantitative evaluation, thresholds carry no sensitivity analysis, and the module library is largely re-implementations or approximations of existing methods (disclosed). Validation rigor. Uneven; the planning benchmark is self-authored and fitted against, the four-paper exercise measures execution rather than scientific equivalence, no claim carries uncertainty, and the stochastic baseline is scored from a single 50-call run despite the manuscript itself documenting LLM run-to-run variance. Reproducibility and availability. Currently the weakest axis; placeholders for the repository and DOI, a cited benchmark script that does not ship, and no shipped evidence for most quantitative claims, partially offset by the good practice of freezing the three benchmark JSONs and generating Table 1 from a frozen dump. Readability. The prose is dense and systems-heavy but competent; non-specialists will struggle with the agent-layer terminology, and the internal planning blockquote must be removed (its presence in a circulated draft also leaked numbers that must be reconciled with the English body before submission). Against the three targets, Nature Methods is out of reach in the current form (breadth and rigor bar not met); NAR Genomics and Bioinformatics and Briefings in Bioinformatics are plausible homes after a major revision that resolves M1 and M2.

- Recommendation posture
Major revision; reject in current form at Nature Methods. The two blocking concerns (artifact deposit with real URLs and DOIs including the benchmark items, reference plans, aggregation script, fixtures, and per-run logs; and demonstration that the planning result survives items not used to build the rule engine, with uncertainty over repeated baseline runs) are achievable without new science and would make the paper competitive at NAR Genomics and Bioinformatics or Briefings in Bioinformatics. I would be willing to re-assess after those revisions.

For each Major Concern

- Concern ID R2-M1
- Severity Major
- Blocking Yes
- Axis Reproducibility and availability; claims-evidence fit
- Claim pointer Declarations, "Source code ... are available at [repository URL — to be added]" and "A Docker image snapshot will be archived on Zenodo upon acceptance. [TO COMPLETE]"; Methods (Planning-accuracy benchmark), "The benchmark, its per-item raw outputs for all three configurations, and the aggregation script are distributed with the source (`scripts/planner_benchmark.py` and archived JSON results)"
- Evidence pointer /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/scripts/ contains only export_table1.py and .gitkeep (no planner_benchmark.py); /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/planner_benchmark/ contains three per-item score JSONs only (no request texts, no reference module sets, no session contexts, no aggregation script); no paper-plan fixtures, correction logs, per-step outcome files, or sample_data/collections/ in the package; Figures 1-3 and Tables 2-3 are placeholders
- Concern The paper's positioning is an open, auditable platform, yet nothing that would let a reader recompute or challenge a single headline number beyond re-averaging the three benchmark JSONs is present. The 685 tests, the 35-case regression harness and its fixtures, the 41 browser flows, the 64/66 acceptance matrix, the 10/10 dataset acceptance, the 49/60 four-paper step outcomes and failure classifications, the playbook execution records, and every token-metering number are asserted from an unavailable repository. The benchmark as shipped is unscoreable from first principles, because neither the 50 requests nor the expert reference plans are included, so F1 values cannot be recomputed even in principle from this package; the aggregation script named in the Methods does not exist at the cited path in this repository.
- Why it matters All three target journals require functional code and data availability for methods or software papers; more fundamentally, the manuscript's thesis is that reliability is "measurable by benchmark, enforced by deterministic guards, and therefore auditable", and auditability is exactly what the current package cannot support.
- Resolution test Deposit a public repository (real URL, versioned release, Zenodo DOI) containing the source, the benchmark items with reference plans and session contexts, the aggregation script at the cited path, the frozen first-run and final outputs, the four-paper plans with per-step outcomes and correction logs, the playbook fixtures, and sample_data/collections/, such that an independent reader can re-run the aggregation and obtain 46/46, 4/4, and 35/46 (F1 0.874) from the shipped artifacts.

- Concern ID R2-M2
- Severity Major
- Blocking Yes
- Axis Validation rigor; claims-evidence fit (benchmark validity)
- Claim pointer Abstract, "a 50-request planning-accuracy benchmark in which the production configuration answers every module item exactly (F1 = 1.000) ... whereas a context-blind single-model baseline (glm-4.7) over-plans"; Results, "The first benchmark run, before any corrective work, scored the rule planner at F1 = 0.709 ... Each class was fixed at the routing or registry level and pinned by 18 standing guard tests"; Methods, "Each request carries an expert-authored reference module set — the modules a domain expert says the question actually names"
- Evidence pointer /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/planner_benchmark/rule_final.json and production_final.json are identical item-for-item (all 46 module items perfect in both; the fallback never fired); llm_only_glm47.json is a single run with no variance; no held-out split is mentioned anywhere in the manuscript
- Concern The rule engine was iteratively debugged against the same 50 requests until it answered all of them perfectly, the reference sets were authored by the same team, and the 18 guard tests pin the fixed defect classes on those same items. There is no held-out set, no third-party requests, and no inter-annotator check on the reference sets, so F1 1.000 measures in-distribution fit, not planning accuracy in any generalization sense. Relatedly, the zero-LLM property of the production configuration is guaranteed by construction once the rules cover the benchmark ("the rule planner resolves every benchmark request"), so the benchmark measures only the rule path and provides zero evidence about the LLM fallback that production consults for open-ended requests, where production cost and error behavior are uncharacterized. Finally, the refusal items are structurally unfair to the context-blind baseline, which is prompted with "the query and the module catalogue" and no session context; a model never told the session is empty must fail the empty-session items, so "fabricates plans for empty sessions" is partly a property of the baseline's deliberate information deprivation rather than of the model, and the single stochastic run is reported without variance even though the manuscript elsewhere documents that "the same PDF yielded 17- and 18-step plans on different runs".
- Why it matters The comparison "production F1 1.000 versus single-model 0.874 at zero LLM cost" is the paper's headline quantitative claim and the basis for the "zero-LLM default is tenable" operational argument; if it is an artifact of benchmark composition, the central case collapses to an anecdote about a keyword router covering its own training items.
- Resolution test Report results on requests authored or reviewed by people outside the author team, held out from all rule-engine development, with at least two independent reference sets and agreement statistics; run the single-model baseline (and, importantly, the production fallback on requests the rules cannot map) over multiple seeds and report dispersion; state explicitly in the Abstract and Results that the 46/46 result is in-sample for the rule engine.

- Concern ID R2-M3
- Severity Major
- Blocking No
- Axis Validation rigor (execution versus scientific reproduction)
- Claim pointer Evaluation design, "A step was counted as executed when it completed and produced its declared outputs"; Results (Huang), "the reproduced figures (PCoA, volcano, Procrustes alignment) match the analysis family described in the paper's Methods"; Abstract, "49 of 60 planned steps executed to completion and every failure was localized, explained, and traced to study-specific metadata absent from the test datasets"
- Evidence pointer No per-step outcome files, plans, or correction logs are shipped [not provided]; the arithmetic 11+19+13+17 = 60 steps and 11+19+9+10 = 49 executed is internally consistent; one of the four validation papers (Shibl et al. 2025) is an unrefereed preprint
- Concern Execution success is necessary but not sufficient for the claim that published analyses are reconstructed. No output is compared quantitatively against the original papers' results; the strongest statement offered is that figures "match the analysis family", which would also be true of an analysis that produced wrong numbers. The failure-cause classification (all 11 failures attributed to absent study-specific metadata) is performed by the authors from their own logs with no shipped evidence, and a plan that quietly executes a different contrast than the paper intended (the exact risk the reliability layer exists to prevent) would be counted as a success under this metric.
- Why it matters For venues that publish methods claiming to convert published Methods into workflows, reviewers and readers will assume "reconstructs published multi-omics analyses" implies scientific equivalence, not merely that steps did not throw; the gap between the two is where silent-wrong-answer risk lives.
- Resolution test Ship the four generated plans, per-step outputs, and correction logs, and add at least one quantitative equivalence check per paper (for example, concordance of differential-abundance rankings or variance-explained values against the published analysis or a trusted reimplementation), or systematically weaken "reconstructs" to "executes the analysis family of" throughout.

- Concern ID R2-M4
- Severity Major
- Blocking No
- Axis Technical soundness; reimplementability and quantification of the reliability layer
- Claim pointer Abstract and Introduction, "named entities (columns, group levels) resolve against the session's actual tables through a five-tier cascade with ambiguity and data-type guards"; Methods (Reliability layer), "difflib fuzzy matching at a ≥0.80 similarity threshold ... an ambiguity guard refuses to guess when the two best candidate columns score within 0.03 of each other"; Methods (Benchmark), "a fabricated session context (uploaded file names and omics availability)"
- Evidence pointer /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/planner_benchmark/*.json score module-set selection only; no entity-resolution evaluation, correction-log fixtures, synonym-table contents, or threshold sensitivity analysis ship anywhere in the package [not provided]
- Concern The reliability layer is the paper's claimed novelty, yet no experiment quantifies it. The benchmark's fabricated contexts contain file names and omics availability but no metadata columns, so column-level resolution (the five-tier cascade, the 0.80 and 0.03 thresholds, the numeric-only outcome rule) cannot be exercised by it; the layer's behavior is attested only through the unavailable 35-case regression fixtures. Thresholds are stated without justification or sensitivity analysis, the synonym groups "ordered from strong to weak design terms" are not enumerated, the repair whitelist is specified in prose only, and no isolation experiment (for example, single-model plans passed through the same guards, or an LLM given session context) isolates the marginal value of the guards, which is the quantity the Discussion's transferable-design argument depends on.
- Why it matters A reader cannot reimplement the cascade faithfully from the manuscript alone, and a reviewer cannot distinguish a guarded mechanism from a described intention; the analogy to multi-agent entity resolution (five to eight calls) is a literature contrast, not a measured comparison.
- Resolution test Ship the resolver with its synonym tables and whitelist, correction-log fixtures for each tier, and a dedicated adversarial evaluation (real and perturbed metadata schemas, near-duplicate column names, non-numeric outcomes) reporting resolution accuracy and mis-resolution rate with threshold sensitivity; add at least one condition that isolates the guards' marginal contribution.

- Concern ID R2-M5
- Severity Major
- Blocking No
- Axis Claims-evidence fit; reproducibility of cost metering
- Claim pointer Results, "The single-model baseline consumed 50 LLM calls (123,107 tokens; 2,462 tokens per query; mean latency 5.5 s)" and "paper-to-plan generation costs a measured 8,575 tokens per invocation (glm-4.7)"; Table 4 placeholder
- Evidence pointer /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/planner_benchmark/llm_only_glm47.json contains fields item_id, mode, tier, elapsed, kind, ok, recall, precision, f1, missing, extra only; no token or call-count fields; /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/figures/src/make_fig4_benchmark.py hardcodes calls=[0,0,50] and tokens=[0,0,123107]; no JSONL metering log ships [not provided]
- Concern None of the token figures is verifiable from what ships. The per-query mean 2,462 is arithmetically consistent with 123,107/50 and the latency mean 5.5 s does recompute from the frozen elapsed fields, but the token totals exist only as assertions and as literals baked into the figure script; the 8,575 tokens per paper-to-plan invocation is stated without the number of invocations averaged, and the 1-4 thousand-token range for interpretation and polishing has no supporting distribution. The Methods describe the metering mechanism (append-only JSONL, call-site tags, admin aggregation) credibly, but cost governance is a selling point of the paper and none of its numbers are auditable.
- Why it matters The cost argument (strictly better planning "at a fraction of the cost") is quantitative; unauditable quantities in a paper whose thesis is auditability undermine the thesis, and hardcoded figure values will silently diverge from any re-run.
- Resolution test Ship the benchmark run's metering JSONL (or per-item token fields in the frozen JSONs), the aggregation behind the 8,575 figure with its invocation count, and derive Figure 4's cost panel from those files instead of literals, so that regeneration reproduces 123,107 and 2,462 exactly.

For each Minor Comment

- Concern ID R2-m1
- Severity Minor
- Axis Claims-evidence fit
- Affected element Results, "A 66-module library under a registry-executor contract" (acceptance matrix)
- Evidence pointer Manuscript text only; no matrix output shipped [not provided]
- Issue The sentence says the harness "runs every registered module against each of the platform's ten curated sample datasets" but then reports "64 of 66 module–dataset combinations", which is arithmetically impossible for a full 66 x 10 cross (660 combinations); the actual design (one designated dataset per module, or a partial cross) cannot be determined from the text.
- Required correction State the matrix design precisely (which modules on which datasets, and the denominator's meaning) and ship the matrix output.

- Concern ID R2-m2
- Severity Minor
- Axis Internal consistency; registry-manuscript drift
- Affected element Methods, "Data ingestion and compatibility" (normalization methods)
- Evidence pointer Manuscript "six normalization methods (TSS, CSS, upper-quartile, CLR, RLE, TMM)" versus /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/module_registry_dump.json, normalization entry "TSS/CSS/CLR/ILR/TMM/Rarefaction for microbiome; z-score/Pareto/Quantile/Sum/log1p for metabolome"
- Issue The manuscript's normalization list does not match the registry it declares the single source of truth (upper-quartile and RLE appear only in the manuscript; ILR, Rarefaction, and the metabolome methods appear only in the registry).
- Required correction Reconcile the Methods list with the registry dump, or regenerate the registry and Table 1 if the dump is stale.

- Concern ID R2-m3
- Severity Minor
- Axis Internal consistency; registry-manuscript drift
- Affected element Methods (module library) and Results (ten new modules), enterotype description
- Evidence pointer Manuscript "enterotyping with Jensen–Shannon distance" and "enterotyping gains a true Jensen–Shannon distance" versus registry dump and Table 1, "Enterotype clustering (PAM/K-means on Jaccard or Bray-Curtis distances)"
- Issue The manuscript attributes a Jensen-Shannon implementation to a module whose shipped specification names Jaccard or Bray-Curtis; one of the two is wrong, and the discrepancy sits in a section claiming each module "ships with" checkable anchors.
- Required correction Update the registry dump and Table 1, or correct the Methods and Results text, so the shipped specification and the manuscript agree.

- Concern ID R2-m4
- Severity Minor
- Axis Internal consistency
- Affected element Results, "The normalization layer is what makes source-vocabulary plans executable"
- Evidence pointer Manuscript "all six fixture plans execute as pinned by the 35 regression tests" versus the same paper's "raw LLM plans captured for four papers ... alongside instantiation and execution tests pinning all five playbooks"
- Issue Four paper plans plus five playbooks is nine plan sources, not six; "six fixture plans" is consistent only with an older two-playbook library and contradicts the current five-playbook description.
- Required correction Correct the count or define exactly which six plans are frozen fixtures.

- Concern ID R2-m5
- Severity Minor
- Axis Reproducibility of figures
- Affected element Figure 4 (cost panel d) and its legend
- Evidence pointer /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/figures/src/make_fig4_benchmark.py hardcodes calls and token totals rather than reading them from results/planner_benchmark/
- Issue The figure legend says the panel is generated from the frozen JSONs, but the cost values are literals in the script; panels a, b, c, e do derive from the JSONs (and recompute correctly), so panel d breaks the stated provenance.
- Required correction Emit per-item token counts into the frozen JSONs (see R2-M5) and read them in the script.

- Concern ID R2-m6
- Severity Minor
- Axis Unsupported deployment claims
- Affected element Methods (System architecture) and Discussion (multi-provider client)
- Evidence pointer Manuscript "the deployment used for this study runs on a university intranet and serves multiple concurrent student accounts" and "the platform's multi-provider client already supports additional endpoints"; no configuration, load data, or provider documentation shipped [not provided]
- Issue The multi-user intranet claim and the multi-provider client are asserted without any evidence (no usage metrics, no concurrency test, no list of supported providers or protocol details).
- Required correction Either supply deployment evidence (a short usage or load characterization, and the client's provider configuration surface) or soften both claims to design intentions.

- Concern ID R2-m7
- Severity Minor
- Axis Manuscript completeness
- Affected element Figures 1-3, Tables 2-3, Declarations, reference list
- Evidence pointer "Figure and table placeholders" section; "[TO COMPLETE]" entries; reference list ends with "[TO ADD: mixOmics, MOFA2, mmvec, ANCOM-BC, ALDEx2, Songbird, SPIEC-EASI, FEAST, ComBat-seq, compositional-data references]"
- Issue Load-bearing figures and comparison tables do not yet exist, availability and authorship declarations are incomplete, and the bibliography omits the very methods most modules approximate; the Chinese planning blockquote is marked for deletion and must be removed (its numbers should also be reconciled with the English body, e.g. the same 685/66/64 figures appear there).
- Required correction Produce the figures and tables, complete the declarations and references before re-review, and delete the scaffolding block.

- Concern ID R2-m8
- Severity Minor
- Axis Reimplementability
- Affected element Methods (paper2agent, stages 1-2)
- Evidence pointer Manuscript "a fixed token budget with a quarter reserved for the paper head" and "retries with doubled budgets up to a bounded cap"
- Issue The budget value, the cap, and the growth schedule are unspecified, so the extraction windowing cannot be reproduced or stress-tested by a reader.
- Required Correction State the numeric budget, cap, and retry schedule (and ideally ship the extraction module).

- Concern ID R2-m9
- Severity Minor
- Axis Registry-manuscript drift (new modules section)
- Affected element Results, "Ten new method modules, each with a checkable anchor"
- Evidence pointer Registry dump, maaslin3 entry ("MaAsLin3 multivariate association analysis with mixed-effects models", empty constraints) versus the manuscript's "prevalence (logistic presence/absence) family reported alongside abundance"; bidirectional_mediation exists in the registry but is not enumerated in the Results list of ten
- Issue The Results paragraph appears to enumerate nine modules while claiming ten, the registry's maaslin3 specification does not reflect the claimed dual prevalence/abundance families, and the registry labels power_analysis as "teaching support" for a specific trial while the Results presents it as a new signal-dimension module.
- Required correction Reconcile the ten-module list, the registry descriptions, and the manuscript text to a single consistent account.

- Concern ID R2-m10
- Severity Minor
- Axis Citation verifiability
- Affected element Reference list (2026-dated entries)
- Evidence pointer MetaboT (J Cheminformatics 2026), DiPPER (arXiv 2602.05938), Zhang 2026 (Microbiome), Gao 2026 (Nat Commun), MaAsLin 3 (Nat Methods 2026) [not assessable by this reviewer]
- Issue Several load-bearing comparisons (the MetaboT accuracy contrast in the Discussion) rest on citations this reviewer cannot verify from the supplied material, and the glm-4.7 model itself is uncited.
- Required Correction Supply verifiable citations (DOIs checked) and a citation for the model and decoding configuration used.

Unsupported or not-assessable items noticed: 685 tests; 35-case regression fixtures and contents; 41/41 browser flows; 64/66 acceptance matrix; 10/10 dataset acceptance; 49/60 four-paper step outcomes, plans, and correction logs; playbook execution counts (13/13 x3, 5/5, 9/9); 123,107 tokens and 50 calls; 2,462 tokens per query (only arithmetic); 8,575 tokens per paper-to-plan invocation; 1-4 thousand-token interpretation/polishing costs; first-run benchmark F1 0.709; the 50 benchmark request texts, reference plans, and session contexts; intranet multi-user deployment; multi-provider client details; 2026-dated citations.
```


### Reviewer 3（显著性/呈现侧重）

```
Reviewer 3
- Overall assessment [This is a well engineered, unusually candid platform paper. The two pillars are real. Three workflow-acquisition paths (natural language, paper2agent, playbooks) share one normalization and reliability contract, and the reliability engineering message (deterministic guards, refusal finality, zero LLM calls in production planning) is the most transferable idea in the paper. The five-level validation pyramid is above community norm for tool papers, and the honest-failure framing is commendable. The central weaknesses sit exactly where my brief points. The flagship benchmark number (F1 1.000 at zero LLM calls) was obtained on the same 50 items that were used to debug the planner, against a single context-blind baseline running one model with chain-of-thought disabled, so the headline reads as a regression-test outcome presented as a generalization result. The novelty case against MicrobiomeAnalyst, QIIME 2, Galaxy, and MetaboT is argued in prose but the demonstration artifact (Table 2) is a placeholder, and no quantitative measure of what a user saves is offered. The paper2agent validation equates step execution with reconstruction and never checks agreement with the published findings. Presentation is not submission-ready (494-word single-paragraph abstract, all figures and Tables 2 to 4 as placeholders, availability statement unfilled). Strong candidate for major revision at NAR Genomics and Bioinformatics or Briefings in Bioinformatics; not competitive for Nature Methods in current form.]
- Who would be interested in the results, and why [Three audiences. First, developers of LLM-driven analysis agents, who will find the deterministic-guard pattern (entity resolution cascade, one-shot whitelist repair, refusal finality) and the fixture-replay regression strategy directly reusable; the MetaboT juxtaposition makes this concrete. Second, microbiome researchers who want to reuse a published analysis or a standard study design on their own data without scripting; the playbook and paper2agent paths target them. Third, institutional facilities and educators; the cost metering, confirmation-time estimates, and zero-LLM default speak to multi-tenant classroom deployment, and the bundled teaching dataset and landmark collections lower adoption cost. Nature Methods readers would engage mainly with the reliability-engineering claim, which in its current single-baseline form is under-powered for that venue.]
- Major strengths [1. A clear and mostly honest central argument; the Introduction's three LLM failure modes (vocabulary mismatch, non-determinism, context-free fabrication) set up the reliability layer as a systems answer, and the design commitments in the fourth Introduction paragraph map one-to-one onto the Results. 2. The reliability benchmark is fully frozen and distributable; I independently recomputed the aggregates from the archived JSONs and they match the manuscript exactly (rule and production 46/46 module items at F1 1.000 with refusals 4/4; single-model 35/46, macro precision 0.837, macro F1 0.874, refusals 2/4). 3. Honest-failure semantics are validated rather than asserted; the Zhou and Shibl failures are localized, cause-classed, and the boundary is stated plainly ("cannot invent study design variables the new data do not contain"). 4. The playbook-by-dataset adversarial matrix (EMP, AGP, HMP2) tests rejection behavior, not just the happy path, and the disclosed bug harvest (comma-containing TSV headers, rpy2 thread-context ANCOM-BC downgrade) builds trust. 5. The Discussion's limitations paragraph is genuinely candid about approximations, single-model coverage, and heuristic PDF windowing.]
- Major Concerns [R3-M1 benchmark circularity and baseline weakness; R3-M2 novelty positioning asserted but not demonstrated; R3-M3 paper2agent validation equates execution with reconstruction; R3-M4 artifact availability and declarations incomplete; R3-M5 abstract and figure/table placeholders block submission readiness]
- Minor Comments [R3-m1 Chinese scaffolding block remains; R3-m2 benchmark versioning aside interrupts Results; R3-m3 Table 1 lacks a provenance column; R3-m4 MetaboT metric juxtaposition invites conflation; R3-m5 cost figures absent from frozen artifacts; R3-m6 implementation jargon and changelog prose in Results; R3-m7 abstract omits the test-suite caveat; R3-m8 title over-specified; R3-m9 "fraction of the cost" wording when cost is zero]
- Technical failings that need to be addressed before the case is established [R3-M1 and R3-M4; R3-M2 and R3-M3 are required for the significance level claimed at the target venues but do not block the core two-pillar case; R3-M5 is required before any submission]
- Assessment against target-journal criteria [Significance. For microbiome workflow reuse the platform is significant; the reliability-engineering message has broader reach but its evidence base (one model, one development-tuned benchmark) limits it. Technical soundness. Architecture and test discipline are sound; the benchmark inference (M1) and the execution-versus-reconstruction gap (M3) are the soundness risks. Novelty. The combination is novel; paper2agent plus deterministic guards is the defensible core, while playbooks resemble shareable Galaxy workflows and nf-core-style curated templates, prior art the manuscript does not confront (M2). Validation rigor. Five levels is impressive on the engineering axis; scientific-output equivalence with the four reconstructed papers is absent. Reproducibility and availability. Intent is exemplary (frozen benchmark JSONs, fixtures, registry dump, generator scripts for Table 1 and Figure 4), but the repository URL, Docker DOI, and completed declarations are pending (M4); I could not inspect the software repository or sample_data/collections. Readability. Introduction and Discussion are clear for non-specialists; the Abstract (494 words, one paragraph) and two Results subsections (reliability benchmark, playbook-by-dataset matrix) are not. Venue fit. Best at NAR Genomics and Bioinformatics or Briefings in Bioinformatics as a full-length application paper; Nature Methods would require a held-out multi-model benchmark and some demonstration of scientific equivalence, and even then the contribution reads as software engineering plus integration rather than a new measurement method.]
- Recommendation posture [Major revision. At NAR Genomics and Bioinformatics or Briefings in Bioinformatics the manuscript should be re-reviewed once M1 (held-out or explicitly reframed benchmark, at least one context-aware baseline), M2 (delivered Table 2 plus a user-savings measurement), M3 (at least one quantitative agreement check against a published finding), M4 (live artifact), and M5 (figures, abstract) are resolved. Do not submit to Nature Methods in current form.]

For each Major Concern
- Concern ID R3-M1
- Severity Major
- Blocking Yes
- Axis validation rigor / novelty support (benchmark claim)
- Claim pointer [Abstract; "a 50-request planning-accuracy benchmark in which the production configuration answers every module item exactly (F1 = 1.000) and every honest-refusal item correctly while making zero LLM calls, whereas a context-blind single-model baseline (glm-4.7) over-plans (precision 0.837, F1 = 0.874)". Results, "The reliability layer makes production planning match" section; "The first benchmark run, before any corrective work, scored the rule planner at F1 = 0.709 ... Each class was fixed at the routing or registry level and pinned by 18 standing guard tests." Methods, "Planning-accuracy benchmark"; "the model behind the LLM configurations was glm-4.7 with chain-of-thought disabled".]
- Evidence pointer [/Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/planner_benchmark/rule_final.json, production_final.json, llm_only_glm47.json. I recomputed aggregates; they match the manuscript (46 module + 4 refusal items; production 46/46 macro-F1 1.000, refusals 4/4; llm-only 35/46, macro precision 0.837, macro F1 0.874, recall 1.0, refusals 2/4). What the JSONs cannot show is independence between tuning and evaluation; the development sequence is documented only in the Results narrative.]
- Concern [The benchmark served as the development set. The rule planner was iteratively repaired against these exact 50 items until it scored perfectly, and 18 guard tests now pin those items, so the reported F1 1.000 is a statement about the benchmark the system was fitted to, not an unbiased estimate of planning accuracy on unseen requests. In addition the only baseline is a context-blind single-model configuration running one model (glm-4.7) with chain-of-thought disabled and no session context, so the comparison conflates the value of providing session context and rule routing with the value of the reliability layer itself. The manuscript is transparent about the sequence but the Abstract and Conclusion present the post-fix number without the development-set caveat.]
- Why it matters [The zero-LLM F1 1.000 result is one of the two load-bearing claims of the paper and the explicit point of comparison with MetaboT. If it is a regression score rather than a generalization estimate, the transferable-design conclusion in the Discussion ("the analogous accuracy gain ... obtained at zero rather than multiplied LLM cost") overstates what was demonstrated, and expert reviewers at any of the three venues will read it as train-on-test.]
- Resolution test [Score the production configuration and at least one context-aware single-model baseline (session context provided, one additional model family) on a held-out set of requests authored blind to the fixes and not covered by the 18 guard tests, and report those numbers alongside the in-sample 1.000; alternatively reframe every headline instance of the benchmark as a regression suite outcome and move the generalization claim to future work. Publication-ready if held-out production F1 remains substantially above the matched baseline, or if the claims are consistently reframed.]

- Concern ID R3-M2
- Severity Major
- Blocking No
- Axis novelty and positioning
- Claim pointer [Introduction, paragraph 2; "None of these accept a published paper as input, and none offers the customary analysis of a study type" as a first-class object; Discussion, paragraph 1; "Relative to fixed-route web platforms, the module registry plus planner makes routes recomposable; relative to notebook workflows, the registry contract and test harness make agent-generated routes auditable." Figure and table placeholders; "Table 2. Platform comparison; Meta2bAnalyst vs MicrobiomeAnalyst / QIIME 2 / Galaxy / MetaboT (recomposability, paper-as-input, study-type templates, LLM planning, reliability layer, regression testing, measured cost, deployment)."]
- Evidence pointer [No comparison-table content exists in the manuscript body (placeholder only) [not provided]; no quantitative user-benefit comparison (time-to-workflow versus manual QIIME 2 assembly or a MicrobiomeAnalyst fixed route) anywhere in Results [not provided]. The existing generated artifact is only Table 1 (/Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/table1_modules.md), which lists modules but does not compare platforms.]
- Concern [The novelty argument against the four named competitor systems rests entirely on prose assertion plus a promised table. Two specific gaps. First, Galaxy has supported shareable, parameterized workflow templates with automated testing for years, and nf-core distributes curated study-type pipelines; the playbook concept (versioned JSON templates with role placeholders instantiated against user metadata) is a strong implementation of a familiar idea, yet the manuscript claims study-type analysis is offered by "none" of the existing classes without discussing shared workflows as prior art. Second, the paper never quantifies what a user saves; the claim of lowering "the distance between a published result and its reuse" is supported only by step-completion counts, not by any comparison of user effort, time, or expertise against the alternatives.]
- Why it matters [For Briefings in Bioinformatics and NAR Genomics and Bioinformatics the comparison table against MicrobiomeAnalyst, QIIME 2, Galaxy, and MetaboT is the element readers will consult first to judge the contribution; its absence leaves the positioning unfalsifiable. The brief's question of whether this is genuine novelty or integration of known parts cannot be answered from the manuscript as written.]
- Resolution test [Deliver Table 2 with the MetaboT column and a row citing Galaxy shared workflows and nf-core as prior art for templates, with a sentence explaining what playbooks add (metadata role resolution with disclosure and refusal, shared reliability contract across all three paths). Add one measured user-benefit number, for example median wall-clock and interaction steps from goal to executed workflow for one playbook and one paper2agent run against a documented manual reproduction of the same analysis in QIIME 2. Concern resolved if the table survives scrutiny and at least one quantitative savings claim is grounded.]

- Concern ID R3-M3
- Severity Major
- Blocking No
- Axis validation rigor / significance
- Claim pointer [Abstract; "a real-world study reconstructing the analysis plans of four landmark multi-omics papers ... in which 49 of 60 planned steps executed to completion". Results, Huang paragraph; "the reproduced figures (PCoA, volcano, Procrustes alignment) match the analysis family described in the paper's Methods". Results heading; "paper2agent reconstructs published multi-omics analyses".]
- Evidence pointer [Results, "paper2agent reconstructs published multi-omics analyses" section reports per-step execution outcomes only; per-paper reports exist in the repository (/Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/paper2agent_huang2021_report.md, paper2agent_generalization_report.md) but no numeric agreement with any published result is reported in the manuscript [not provided].]
- Concern [The validation ceiling for paper2agent is step execution. Executing 11 of 11 steps on the Huang dataset demonstrates that a runnable pipeline was produced, not that the reconstructed analysis agrees with what the paper reported; "match the analysis family" is a category statement, not a measurement. Since the test datasets are the papers' own public datasets, at least one quantitative anchor (for example recovering the direction and approximate magnitude of a headline association, or PERMANOVA R-squared within a stated tolerance of the published value) is feasible but absent. The manuscript's own careful wording ("reproduces the analytical method of a study ... on new data") is defensible; the Abstract's "real-world study reconstructing" framing invites the stronger reading.]
- Why it matters [The significance claim, narrowing the distance between a published result and its reuse, ultimately depends on outputs agreeing, not on steps completing. Without one agreement check the 49/60 number measures workflow executability, which competitors could also achieve on their own routes; with it, the claim becomes uniquely attributable to paper2agent. This is the difference between a tool note and a paper that carries the two-pillar story at the target venues.]
- Resolution test [For at least one of the four papers (Huang is the natural choice since 11/11 executed and the dataset is bundled), report one or two quantitative comparisons between the platform's outputs and the published values, with tolerance and any discrepancies discussed. Concern resolved if the direction of the headline finding is recovered and the magnitude discrepancy is explained.]

- Concern ID R3-M4
- Severity Major
- Blocking Yes
- Axis reproducibility and availability
- Claim pointer [Declarations; "available at [repository URL" to be added]; "A Docker image snapshot will be archived on Zenodo upon acceptance. [TO COMPLETE]"; "**Author contributions.** [TO COMPLETE]"; "**Competing interests.** [TO COMPLETE]". References; "[TO ADD; mixOmics, MOFA2, mmvec, ANCOM-BC, ALDEx2, Songbird, SPIEC-EASI, FEAST, ComBat-seq, compositional-data references]".]
- Evidence pointer [Manuscript text itself (placeholders as quoted). The paper repository under review contains the frozen benchmark JSONs, Table 1 and its generator outputs, and figure sources, but the software repository (source code, 685-test suite, playbook JSONs, sample_data/collections) is not reachable from any URL in the manuscript [not provided].]
- Concern [For a platform paper the released artifact is the contribution. Every load-bearing count (66 modules, 685 tests, 35 regression cases, five playbooks, the collections library) is currently unverifiable because the repository URL, Docker DOI, author contributions, and competing interests are unfilled, and the reference list is explicitly incomplete for the very methods the modules implement or approximate. The benchmark and Table 1 are exemplary in being frozen and regenerable; the rest of the availability story lags that standard.]
- Why it matters [None of the three target journals will send a platform paper to review without a functioning availability statement, and reviewers cannot check the registration-contract invariant, the playbook schemas, or the honest-failure executor behavior without the code. The claim that the reliability layer is "auditable by construction" is only testable against the artifact.]
- Resolution test [Provide the public repository URL with a tagged release matching manuscript numbers, archive the Docker image with a DOI (Zenodo before review is preferable to upon acceptance), complete all declarations, and close the reference list including the TO ADD entries. Concern resolved when a reviewer can run one playbook and the benchmark script from the archived artifact and reproduce the frozen JSONs.]

- Concern ID R3-M5
- Severity Major
- Blocking No
- Axis presentation and readability
- Claim pointer [Abstract; a single 494-word paragraph (measured from the manuscript file) covering all five validation levels with inline numbers including "50 calls and 123,107 tokens". "Figure and table placeholders" section; Figures 1 to 4 and Tables 2 to 4 listed as placeholders to be added.]
- Evidence pointer [Manuscript file (/Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/manuscript/meta2banalyst_manuscript.md), Abstract section (494 words, one paragraph); figures directory (/Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/figures/numbered/) contains fig1_paper2agent_architecture, fig2_mediation_reproduction, and fig4_planning_benchmark but no Figure 3, and the existing fig2 is a mediation-reproduction figure that does not correspond to the described Figure 2 (three workflow-acquisition paths). Tables 2, 3, and 4 have no generated artifacts [not provided].]
- Concern [The manuscript is not submission-ready in form. The Abstract is roughly double or triple the norm at all three target venues and tries to carry the entire five-level validation narrative; a non-specialist reader cannot extract the contribution in one pass. All four figures and three of four tables are placeholders, and the figure work that exists has already drifted from the manuscript's figure plan, which signals that Figure 3 (the central validation figure) is unwritten. There is also no graphical abstract, which both NAR Genomics and Bioinformatics-style venues and Briefings increasingly expect for platform papers [not provided].]
- Why it matters [The paper's argument is architecture-plus-evidence; without Figure 2 (three paths, one contract) and Figure 3 (per-step outcomes with failure causes) the two-pillar story cannot be absorbed by the readership it targets, and the Abstract as written will be cut by editors rather than read.]
- Resolution test [Rewrite the Abstract to 150 to 250 words carrying exactly four claims (three acquisition paths, reliability layer, benchmark outcome with its development-set status stated honestly, four-paper reconstruction with failure semantics). Produce all four figures matching the placeholder plan, regenerate fig2 to the three-paths design, add a graphical abstract, and deliver Tables 2 to 4. Concern resolved when the figures and abstract stand alone.]

For each Minor Comment
- Concern ID R3-m1
- Severity Minor
- Axis presentation
- Affected element [Chinese planning blockquote, manuscript lines 3 to 14 (structural notes, change logs, evidence ledger)]
- Evidence pointer [Manuscript header; "中文结构说明（非正文，投稿前删除）" and the v2/v2.1/v2.2/v3 change-log entries; the note also lists target journals "mSystems、GigaScience 或 NAR Genomics and Bioinformatics", which conflicts with the stated targets of this assessment.]
- Issue [Internal scaffolding with unfilled author lists, figure to-dos, and a venue list inconsistent with the cover targets remains in the submission file; if any version circulates with it, reviewers see the internal change log (including the defect harvest history) out of context.]
- Required correction [Delete the entire blockquote before any submission and reconcile the venue plan with the current cover letter; verify no number in the body depends solely on the scaffolding.]

- Concern ID R3-m2
- Severity Minor
- Axis readability
- Affected element [Results, "The reliability layer makes production planning match" section, first paragraph]
- Evidence pointer ["the benchmark's first version carried 47 module and 3 refusal items, and one borderline item was reclassified as a refusal in the final release version, giving 46 module and 4 refusal items"]
- Issue [Benchmark version bookkeeping interrupts the results narrative and forces the reader to reconcile 47/46 and 3/4 counts mid-paragraph, weakening an already contested result.]
- Required correction [Move the item-reclassification note to the Methods benchmark section (or a supplementary table of benchmark versions); keep only the final counts in Results.]

- Concern ID R3-m3
- Severity Minor
- Axis presentation / claim accuracy
- Affected element [Table 1 and the module registry naming]
- Evidence pointer [/Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/table1_modules.md; module ids such as `ancom_bc`, `aldex2`, `maaslin3`, `mofa`, `mefisto`, `mmvec` carry package names while descriptions hedge inconsistently ("ANCOM-BC" versus "ALDEx2-style", "MaAsLin3 multivariate association" versus "MIMOSA2-STYLE"); Methods state provenance disclosure only for the ten new modules ("each ships with ... an explicit provenance disclosure of what the implementation approximates").]
- Issue [Without a systematic provenance flag per module, users cannot tell which of the 66 modules invoke the original package, which reimplement it, and which approximate it; the Discussion admits reimplementations exist ("the enterotype and prevalence-family implementations reimplement reference methods rather than invoking the original packages").]
- Required correction [Add a provenance column to Table 1 (original package invoked via R bridge, reimplementation, approximation) generated from the registry, and state the counts of each class in Methods.]

- Concern ID R3-m4
- Severity Minor
- Axis positioning
- Affected element [Discussion, third paragraph]
- Evidence pointer ["report dramatic accuracy gains over single-model baselines (MetaboT: 83.67% versus 8.16%) ... so the analogous accuracy gain — production F1 = 1.000 versus a single-model 0.874 — is obtained at zero rather than multiplied LLM cost"]
- Issue [MetaboT's percentage accuracy on knowledge-graph question answering and this paper's module-set F1 are different metrics on different tasks; the phrase "analogous accuracy gain" invites direct numeric comparison across incompatible scales.]
- Required correction [State explicitly that the metrics are not numerically comparable and that the parallel is architectural (deterministic entity resolution versus multi-agent resolution), or drop the numbers and keep the pattern comparison.]

- Concern ID R3-m5
- Severity Minor
- Axis reproducibility
- Affected element [Cost figures; Results reliability section ("123,107 tokens; 2,462 tokens per query; mean latency 5.5 s"), Methods cost-metering section ("8,575 tokens per invocation"), Table 4]
- Evidence pointer [The frozen benchmark JSONs (results/planner_benchmark/*.json) contain no token or usage fields (verified by key inspection); llm_plan_raw.json likewise carries no usage data; the metering JSONL log itself is not in the paper repository [not provided].]
- Issue [The cost numbers that anchor Table 4, Figure 4d, and the zero-cost claim are not reproducible from any distributed artifact.]
- Required correction [Ship an aggregated, anonymized extract of the metering log (per scenario, calls, tokens, latency) alongside the benchmark archive so the 123,107 and 8,575 figures can be recomputed.]

- Concern ID R3-m6
- Severity Minor
- Axis readability for non-specialists
- Affected element [Results, playbook sections (final paragraph) and Methods reliability section]
- Evidence pointer ["an rpy2 threading-context bug under which the executor's thread pool silently downgraded ANCOM-BC to its Python approximation"; "The plan object therefore carries an explicit `data_blocker` flag"; "difflib fuzzy matching at a ≥0.80 similarity threshold"]
- Issue [Results prose uses implementation vocabulary (rpy2, difflib, data_blocker, param_corrections) and enumerates six fixed defects in changelog style; a microbiologist reader loses the thread of the scientific argument.]
- Required correction [Move defect enumerations to a supplementary table; keep one illustrative example in Results; on first use, gloss implementation terms in plain language or relegate them to Methods.]

- Concern ID R3-m7
- Severity Minor
- Axis claim precision
- Affected element [Abstract, validation sentence]
- Evidence pointer [Abstract; "We validated the platform at five levels; 685 automated tests"; Methods, Evaluation design; "685 automated backend tests passing (one known environment-dependent Redis failure, unrelated; one skipped)".]
- Issue [The unqualified 685 in the Abstract slightly overstates a suite that the Methods describe as 685 passing with one failure and one skip.]
- Required correction [Either state "685 passing" with the caveat deferred to Methods consistently, or mirror the Methods caveat in brief.]

- Concern ID R3-m8
- Severity Minor
- Axis title and framing
- Affected element [Title]
- Evidence pointer [Title; "Meta2bAnalyst; an agent-orchestrated platform that converts natural-language goals, published Methods, and study-type playbooks into executable multi-omics microbiome workflows" (18 words, 176 characters)]
- Issue [The title enumerates all three input modalities and the output class, leaving no room for the paper's actual differentiator (deterministic reliability, honest failure); it reads as a feature list.]
- Required correction [Shorten to foreground one acquisition hook plus reliability, for example referencing paper-to-workflow reconstruction with deterministic reliability guards; keep under roughly 15 words.]

- Concern ID R3-m9
- Severity Minor
- Axis wording precision
- Affected element [Results, reliability section, final sentence]
- Evidence pointer ["it delivers strictly better planning behavior at a fraction of the cost"]
- Issue ["A fraction of the cost" implies a nonzero reduced cost, but the stated cost is exactly zero; the rhetoric slightly blurs the paper's sharpest number.]
- Required correction [State "at zero rather than multiplied LLM cost" as in the Discussion, or "at no LLM cost".]

Unsupported or not-assessable items noticed: software repository URL and Docker DOI (placeholders), Figures 1 to 4 content and graphical abstract (placeholders; no Figure 3 artifact exists), Tables 2 to 4 content, token and cost figures 123,107 / 8,575 / 2,462 (no usage fields in frozen artifacts), sample_data/collections library and the 685-test suite (not inspectable from the paper repository), any held-out benchmark or user-time savings measurement (absent), and quantitative agreement between reconstructed and published analyses (absent).
```
