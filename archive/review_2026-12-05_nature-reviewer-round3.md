# 自动审稿记录 — 第 3 轮（2026-12-05）

> nature-reviewer skill，三份互盲审稿（独立子代理，冻结后综合）。
> 审稿对象：v3.2 + SI + 48→50 条参考文献后的近终稿。

## Cross-review synthesis

### 三审独立复核结果（一致性极高）
- A（统计）：**全部抽检数字与冻结文件对账通过**（聚合/区间/成本/
  校准含条件分母/实体解析/中介 ground truth/Huang 锚点）；
- B（可复现）：在沙箱副本中**逐字节复再生** supplementary_tables.md
  与 table1_modules.md；独立重实现打分规则复算 aggregate.json 全部
  数字；MANIFEST 12/12 哈希核对通过；S2 行数=50；引用路径全部存在；
- C（呈现）：逐项核验 round-2 关闭情况（标题范围/摘要限定/Fig1c/
  表注/中性标题）；内部一致性抽检全过。

### 推荐态势（显著升级）
- A：**"Near submission-ready…No blocking issue"**，accept contingent
  on 3 Major（参考文献/可用性/小引文错误）；
- B：Major revision → **disposition toward acceptance**；唯一阻塞=
  公开可用性（机械动作）；
- C：**"Disposition toward acceptance"**；阻塞项全部为 assembly 级。

### 本轮发现 → 已执行修复
| 发现 | 来源 | 处置 |
|---|---|---|
| 参考文献头标 48 vs 实际 39（我的正则把图表占位 bullet 也计入了） | A2/B3-M2 | ✅ 重建：删未引用 CausalPFN、补 11 条验证条目（MMUPHin/CSS/PICRUSt2/WGCNA/DESeq2/KEGG/HMDB/TMM/sklearn/statsmodels/vegan+Docker）、字母序、头标=50 |
| PAPER_RESULTS 声明未被脚本读取（null_calibration OUT 变量被结果 dict 遮蔽；entity_eval 全硬编码） | B3-M3/C-m2 | ✅ 双脚本全部参数化（BACKEND_ROOT/PAPER_RESULTS），容器副本同步 |
| Fig4e Rule/Production 行与 refusals 2/4 仍硬编码；Fig2 q=0.088 硬编码 | B3-m1/C-m3 | ✅ 全部数据驱动（含 refusals 计数） |
| 列数范围 16–76 应为 2–76；_meta 写 six 实为 five | A-m1/B3-m7 | ✅ 双修 |
| 模拟率无 MC 区间；0.095 措辞轻描淡写 | A-m3 | ✅ Wilson 区间入稿（0.062–0.144 等），中性措辞 |
| Huang Procrustes 隐去论文原值 0.53 | A-m4 | ✅ 按冻结报告披露原值+差异原因 |
| 5,996 分母未解释；IPTW 单一 bias 归两设计 | A-m9 | ✅ 4 个零检出特征排除说明；+0.101/+0.094 分列 |
| provenance "四例" 误读范围 | A-m2 | ✅ 限定到十个新/升级模块 |
| 摘要超限且缺实体解析结果 | C-M2/m8 | ✅ 260 词，31/32 零误解析入摘要 |
| 封面信道旧标题+内部注 | C-M3/B3-m8 | ✅ 同步+清理+补 URL |
| 中文脚手架滞留三文档 | C-M5 | ✅ 移 archive/internal_planning_notes.md；节名改 Figures and tables |
| 两支柱词汇只在图注 | C-m9 | ✅ 引言加两支柱句 |
| 字号 5.2pt 低于印刷下限 | C-M4 | ✅ fig1c/fig3 最小字号→6pt |
| S1 截断/S2 空表头/S5 空列 | A-m6/B3-m5 | ✅ 生成器修复并再生成 |
| playbook 分数同义反复 | B3-m3 | ✅ executed 字段+断言 |
| approximation 靠代码注入非 map | B3-m9 | ✅ APPROX 类入 map，生成器纯驱动 |
| planner_benchmark.py 不在包内 | B3-m6 | ✅ 拷入 scripts/ |
| 测试数无冻结锚 | A-m8 | ✅ test_suite_summary.json |
| Thomas 193/241 无锚 | A-m7 | ✅ fig3 数据 _meta |
| PAPER_OUTPUTS 九→十二、缺 SI 条目；README 陈旧 | B3-m4 | ✅ 更新 |
| Declarations 占位 | A3/B3-M1/C-M1 | ✅ 填入两个公开仓库 URL+MIT；Zenodo DOI 留待投稿（外部发布动作） |

### 剩余（记录）
- Zenodo DOI 归档（外部发布，待作者执行或投稿时）、院系/基金、
  Fig S1 计费截图（需浏览器采集）、图形摘要
- held-out 基准与跨模型（A1：非阻塞，披露已足够；执行则上限更高）
- 投稿时按期刊终排：图表字号终检、MicrobiomeAnalyst 现版本核对

---

## 以下为三份冻结报告全文

### Reviewer A（统计报告）

```
Reviewer A

- Overall assessment
Third-round review of the frozen manuscript and its evidence package, with emphasis on statistical reporting. Every requested spot check reconciles with the frozen files. results/planner_benchmark/aggregate.json reproduces all benchmark numbers in Methods, Results, abstract and the Figure 4 caption (rule and production 46 of 46 exact, macro and micro F1 1.000, Wilson 0.923 to 1.00; glm-4.7 macro precision 0.8373, macro F1 0.8735, micro precision 0.5976, micro F1 0.7481, 35 of 46 exact, Wilson 0.621 to 0.861; refusals 4 of 4 versus 2 of 4, and the two baseline refusal failures in llm_only_glm47.json are exactly the no-data sessions R01 and R02; both Wilson intervals recompute correctly from 46 and 35 of 46). cost.json matches 50 calls, 123,107 tokens, 2,462 tokens per query, 5.5 s mean, zero calls for production; llm_usage_summary.json and llm_usage_plan_from_paper_records.json match 8,168 mean over 11 invocations, 8,575 canonical run, 800 and 460 per call for interpretation and polishing. null_calibration.json matches the calibration paragraph in full, including the conditioning denominators (895 of 1,000 draws for enrichment, 5,996 p-values for prevalence) and the 0.095 family-rate discussion (type-I 0.0492, KS D 0.1036, enrichment 0.0201 and FDR 0.017, envfit 0.0433 and KS p 0.1173, IPTW coverage 0.955 and 0.9575 with bias 0.1006). entity_resolution_eval.json matches 31 of 32 with zero mis-resolution, decoy and outcome-guard rates of 1.0, and the empo_ truncation refusal. ground_truth.json matches the mediation anchor exactly (planted 1.2, 1.2, 1.44; recovered 1.4607, 1.1288, 1.6488, CI 0.946 to 2.401), and statistics.json confirms one forward and zero reverse significant triplets. supplementary_tables.md is internally consistent (S1 item counts 11, 16, 19, 4 refusal, 47 zh and 3 en, 43 single-module and 3 double-module references all recomputed from items.json; S2 per-item diffs give exactly 35 exact for the baseline; S3 to S9 match the underlying JSONs). Table 1 provenance counts (8 R bridge, 46 Python, 11 native, 1 approximation, categories 6, 23, 10, 20, 7) reconcile with module_registry_dump.json and module_service_map.json, with the approximation label applied to metabolic_contribution by the export script consistent with the registry description. The Huang anchor (pseudo-F 2.49, R2 0.194, p 0.001, 999 permutations; Procrustes r 0.301, p 0.001) matches paper2agent_huang2021_report.md. Abstract and body agree on every number checked. Prior-round concerns are resolved as they stand. New problems found are a reference apparatus that is again incomplete and internally inconsistent, pending availability items, and two quoting errors against frozen evidence (the metadata-column range in Methods and, trivially, the missing-p-value denominator and bias attribution). None of these undermines the central case.

- Residual strengths
Frozen, regenerable evidence of unusual quality for a methods paper, with generator scripts shipped alongside. Statistical reporting now includes macro and micro aggregation, Wilson intervals, null calibration with disclosed anti-conservatism (the 0.095 family rate and the discreteness-driven KS rejections are disclosed rather than tuned away), explicit conditioning denominators, and an honest no-variance disclosure for the single-run LLM arm. Development-set status of the benchmark is disclosed in the abstract, Methods and Discussion, with a specified held-out protocol. Execution-dataset honesty is fully corrected, with the Huang cohort named as the execution dataset for all four plans and the independence of three of them stated. The four-paper and playbook outcomes are consistent across Results, Table S9 and fig3_validation_data.json (49 of 60, 7 failed, 4 cascade-skipped; 13/13, 13/13, 13/13, 5/5, 9/9). Arithmetic anchors check out (1/C(15,5) = 3.33e-4; d = 0.8 gives n = 26 per group).

- Major Concerns R3-A1, R3-A2, R3-A3

- Minor Comments R3-m1, R3-m2, R3-m3, R3-m4, R3-m5, R3-m6, R3-m7, R3-m8, R3-m9, R3-m10

- Assessment against target-journal criteria
Significance, adequate to strong for NAR Genomics and Bioinformatics and Briefings in Bioinformatics; the paper-as-input planner, design-role playbooks with refusal semantics, and deterministic reliability layer address a genuine reuse gap and the claim scope is now sized to these venues. Technical soundness, strong; every spot-checked number reconciles with frozen evidence and the one perfect-score claim is correctly framed as in-distribution. Novelty, a distinguishable increment over MicrobiomeAnalyst, QIIME 2, Galaxy with nf-core, and the MetaboT line, with the architectural parallel to MetaboT handled honestly including the non-comparability of its accuracy figures. Validation rigor, five levels with frozen evidence for the benchmark, calibration, entity-resolution and reconstruction layers; the held-out split and cross-model coverage remain open and disclosed. Reproducibility and availability, exemplary inside the package, incomplete publicly (R3-A3). Readability, dense but precise, with two over-long paragraphs and a defective reference apparatus as the main defects.

- Recommendation posture
Near submission-ready for the stated venues. The science as frozen stands; what remains is a reference reconciliation, availability completion, and a set of small quoting corrections, plus a decision on whether to execute the held-out protocol before submission or rely on the now-prominent framing. No blocking issue. Posture, accept contingent on the three Major items and the Minor list.

R3-A1 / Severity Major / Blocking No / Axis validation rigor
Claim pointer. Abstract line 30 (perfect-score sentence with development-set qualifier), Methods lines 92 to 96, Results lines 138 to 140, Discussion line 164.
Evidence pointer. results/planner_benchmark/aggregate.json and items.json (50 items, author-authored reference sets, 47 Chinese and 3 English), cost.json, Methods line 96 (single-model arm run once, no variance estimate).
Concern. The only planning-accuracy evidence remains the development set the rule engine was repaired against, one model, one run, no variance estimate, and a 47 to 3 language skew. The held-out protocol (two independent authors, disjoint items, frozen planner, per-tier macro and micro with intervals) is specified but not executed.
Why it matters. F1 1.000 is the abstract headline and a regression-suite outcome is not a generalization estimate; a reader of the abstract alone can still take it as an accuracy claim.
Resolution test. Either execute the specified held-out protocol before submission, or ensure the abstract and conclusion qualifiers are at least as strong as the Methods and Discussion ones. Non-blocking because the disclosure stands and the deterministic-guards contribution does not depend on the perfect score.

R3-A2 / Severity Major / Blocking No / Axis scholarship and references
Claim pointer. Line 182 header claiming 48 entries with method references verified, entries at lines 184 to 222, TO ADD line 223.
Evidence pointer. Direct count of entries at lines 184 to 222 gives 39; grep shows CausalPFN (line 198) never cited in the body; table1_modules.md and supplementary_tables.md Table S1 name PICRUSt2, WGCNA, DESeq2 (item R03), MMUPHin, KEGG, HMDB, CSS and TMM with no corresponding entries.
Concern. The reference list is not complete despite its header count, contains a dangling entry (CausalPFN) whose venue and year are internally inconsistent (NeurIPS 2024 paired with arXiv 2506.07918, a 2025 posting), and still leaves named methods uncited even though reference completion was a prior-round resolution item.
Why it matters. A methods paper whose selling point is systematic provenance cannot ship a wrong reference count and named-but-uncited methods.
Resolution test. Reconcile the header count with the list, add the canonical citations for the named methods above plus the pending software citations, cite or delete CausalPFN, and fix its venue-year pairing.

R3-A3 / Severity Major / Blocking No / Axis reproducibility and availability
Claim pointer. Declarations line 174 (repository URL to be added, Docker on Zenodo upon acceptance, TO COMPLETE), line 26 (affiliation and funding placeholders), Supplementary Fig S1 planned screenshots.
Evidence pointer. manuscript lines 26, 174 and 180; manuscript/SUPPLEMENTARY_INFORMATION.md lines 60 to 62.
Concern. Availability statement, affiliations, funding, AI-disclosure wording and one supplementary figure are placeholders; the frozen evidence and generators exist only in a private package.
Why it matters. Both target journals require code and data availability at submission; the reproducibility claim currently has no public resolution.
Resolution test. Public repository containing the results tree and scripts verbatim, an archive DOI, completed declarations and the Fig S1 capture. Mechanical.

R3-m1 / Severity Minor / Axis statistical reporting (quoted versus frozen) / Affected element Methods line 86 / Evidence pointer results/entity_resolution_eval.json per_dataset n_columns (16, 18, 76, 2, 9) / Issue. The Methods sentence describes five datasets with a 16 to 76 column range; the frozen file shows 2-column and 9-column schemas for two of the five datasets, so the true range is 2 to 76, and the overstated range makes two schemas look harder than they are (with 2 columns mis-resolution is nearly impossible by construction); the file meta string also says six curated collections while covering five / Required correction. Quote 2 to 76 or list per-dataset counts as Table S5 already does, and fix the six versus five wording in the evidence file meta.

R3-m2 / Severity Minor / Axis clarity, provenance / Affected element Methods line 56 / Evidence pointer results/table1_modules.md (Python implementations of R-reference methods include aldex2, wgcna, opls_da, anosim, rda, enterotype, envfit, maaslin3, differential_prevalence, dysbiosis_index, source_tracking, mofa, diablo), Discussion line 166 / Issue. The Methods cross-reference to the four re-implemented cases can be read as claiming only four of the 46 Python modules re-implement R packages, while the Discussion correctly scopes the four to the new and upgraded modules / Required correction. Scope the Methods sentence to the ten new and upgraded modules.

R3-m3 / Severity Minor / Axis statistical reporting / Affected element Results lines 144 and 150 / Evidence pointer results/null_calibration.json (200 replicates behind 0.095 and 0.049, 895 draws behind 0.020, 300 tables behind 0.043), entity_resolution_eval.json (31 of 32) / Issue. Simulated rates carry no Monte-Carlo uncertainty; with 200 replicates the standard error on 0.095 is about 0.021, so the wording slightly above the nominal family level understates a nearly two-fold exceedance that is statistically distinguishable from 0.05 / Required correction. Attach binomial or MC intervals to each simulated rate and use a neutral description of the exceedance; the disclosure itself is good and should stay.

R3-m4 / Severity Minor / Axis transparency / Affected element Results line 116, Huang anchor / Evidence pointer results/paper2agent_huang2021_report.md lines 51 and 64 (platform r 0.301 versus published r 0.53 with a stated methodological reason) / Issue. The manuscript quotes the recovered Procrustes r 0.301 as direction-level consistency but omits the original 0.53 that its own frozen report contains / Required correction. State the published value and the reason for the difference as the frozen report does, pre-empting a selective-anchoring reading.

R3-m5 / Severity Minor / Axis references / Affected element lines 193, 195, 198 and Introduction line 38 / Evidence pointer reference list lines 184 to 223 / Issue. Gao 2026 DOI ends in a letter, atypical for Nature Communications; Nickols 2026 pairs a 2026 volume with a 2025 DOI series; in-text MetaboT citation style differs from the author-year style used elsewhere; the four validation papers sit out of alphabetical order at the head of the list / Required correction. Verify DOIs at proof, normalize style and ordering.

R3-m6 / Severity Minor / Axis supplementary quality / Affected element results/supplementary_tables.md Tables S1, S2, S5 / Evidence pointer lines 37 to 54 (session strings truncated mid-token), line 62 (empty header cells), lines 135 to 143 (empty Notes column) / Issue. Rendering artifacts in the generated tables / Required correction. Wrap or widen the session column, emit proper headers, drop or fill the Notes column, regenerate.

R3-m7 / Severity Minor / Axis evidence anchoring / Affected element Results line 128, Thomas cohort parenthetical of 193 samples and 241 species / Evidence pointer no match for 193 or 241 anywhere under results/ / Issue. Cohort dimensions have no frozen anchor in the package / Required correction. Add the dimensions to a frozen artifact such as fig3_validation_data.json or drop the parenthetical.

R3-m8 / Severity Minor / Axis evidence anchoring / Affected element Abstract, Introduction lines 42, Methods and Results lines 104 and 110 / Evidence pointer counts 687, 685, 41 flows, 23 and 16 regression tests, 18 guard tests, 64 of 66 acceptance matrix, ten datasets appear only in the manuscript / Issue. Headline test and acceptance numbers cannot be verified from frozen evidence in this package / Required correction. Ship a machine-readable CI or pytest summary as frozen evidence or point to the repository workflow that produces them.

R3-m9 / Severity Minor / Axis statistical reporting / Affected element Results line 150 / Evidence pointer results/null_calibration.json (n_pvalues 5996 versus 200 x 30 = 6000; longitudinal bias 0.0937 versus the quoted +0.10 which matches only the cross-sectional arm) / Issue. Four missing p-values unexplained; a single bias value attributed to both IPTW designs / Required correction. Explain the 5,996 denominator and give the two biases separately.

R3-m10 / Severity Minor / Axis figure robustness and readability / Affected element Figure 4 caption line 230, Methods line 56 and Discussion line 166 / Evidence pointer figures/src/make_fig4_benchmark.py lines 196 to 197 and 204 (hardcoded 46/46, F1 1.000 and refusals 2/4 strings in the summary panel) while panel d does read cost.json / Issue. The caption no-hardcode claim is scoped to panel d and is accurate, but the summary panel hardcodes the perfect-score strings the paper is most criticized for; the Methods module-library paragraph and the Discussion boundaries paragraph are very long / Required correction. Compute the summary panel from the frozen JSONs like the other panels and split the two longest paragraphs.

Unsupported or not-assessable items. First-run rule-planner metrics (F1 0.709, recall 0.830, precision 0.679, 25 of 47) and the eight defect classes and 18 guard tests [software-repository round log and git history, not frozen]; 687/685/1/1 test outcome, 41 browser flows, 23 and 16 regression tests, 64 of 66 acceptance matrix with two unnamed modules, ten-dataset harness, six matrix defects and three thread tests [software repository only]; Thomas cohort 193 samples and 241 species [no frozen anchor]; MetaboT external figures (83.67 versus 8.16 percent, about 22,240 tokens, 0.06 dollars per question, five to eight calls per question) and the MaAsLin3 IBD prevalence claim [external papers]; bibliographic details of Shibl 2025, Bekbergenova 2026, Nickols 2026, Zhang 2026, Gao 2026, Pelto 2026 [not externally verifiable here]; glm-4.7 decoding configuration and repeat-generation step counts 17 versus 18 [not frozen]; repository URL, Docker DOI, affiliations, funding, Fig S1 [pending]; archive/ prior-review files present in the repository were excluded from this review per the mutual-blindness rule.
```

### Reviewer B（可复现与包完整性）

```
Reviewer B
- Overall assessment [Third round, emphasis reproducibility and package integrity. I executed the package rather than trusting it. Running scripts/export_supplementary.py in a sandbox copy of the frozen inputs reproduces results/supplementary_tables.md byte for byte, and scripts/export_table1.py reproduces table1_modules.md and .tex byte for byte. I re implemented the SM1 scoring rules over results/planner_benchmark/items.json plus the three per configuration JSONs and reproduced every number in aggregate.json exactly for all three arms (rule and production 46 of 46 exact, macro and micro precision, recall and F1 all 1.000, refusals 4 of 4, Wilson 0.923 to 1.00; single model macro precision 0.8373, macro F1 0.8735, micro precision 0.5976, micro F1 0.7481, 35 of 46 exact, Wilson 0.621 to 0.861, refusals 2 of 4), and mean latency 5.53 s over 50 items recomputes from the frozen elapsed fields. The benchmark composition claims verify (50 items, 47 zh and 3 en, tiers 11, 16, 19, refusal 4, exactly 3 two module items M01, M02, M12). MANIFEST.tsv covers all 12 numbered figure files in three formats and every SHA 256 digest and byte count matches my recomputation. Table S2 has exactly 50 data rows. Every results file the manuscript cites by path exists in the package. The registry cross tab (66 modules, categories 6, 23, 10, 20, 7, provenance 8 R bridge, 46 Python, 11 native, 1 approximation), the null calibration numbers, the entity resolution counts (32 probes, 31 correct, 0 mis resolution), the mediation ground truth versus recovery, and the LLM usage table all reconcile number for number between manuscript, SI, and frozen JSONs. I also confirmed the prior rounds' fixes are genuinely in place (language split 47 to 3, execution dataset honesty, the corrected 8 module R bridge list now matching module_service_map.json, mediation ground truth shipped, the 11 record plan_from_paper extract containing the canonical 8,575 token run, full 64 hex digests, Zhou cascade wording, tier renaming with reference set disclosure). What remains is one blocking packaging item (availability placeholders) and a short list of claims about the package that the package itself contradicts, most notably a reference section header asserting 48 entries over a list of 39, an SI statement that script roots are configurable via a PAPER_RESULTS environment variable that no script reads, and residual hardcoded result strings in two figure generators that the round 2 record had marked as fully data driven. The engineering core is sound and unusually auditable; the residual defects are documentation and claims hygiene, not evidence integrity.]
- Residual strengths [1. The supplementary and Table 1 pipelines are genuinely deterministic. Byte identical regeneration from frozen JSONs in a clean sandbox is the strongest form of the paper's own recomputability thesis. 2. The benchmark aggregates are independently recomputable from raw per item outputs without the unshipped scorer script, because per item precision, recall, F1, extra and missing sets plus the SM1 formulas suffice, and my independent implementation matched aggregate.json exactly including Wilson intervals. 3. The figure manifest is complete and verifiable, 12 of 12 files with matching full digests and sizes, and fig3 carries assertion self checks pinning 49 of 60 and playbook steps 13, 13, 13, 5, 9 which I confirmed against the data. 4. The evidence JSONs are internally consistent to an unusual degree; I found zero numeric mismatches between manuscript, SI tables, and frozen files among the hundreds of figures I cross checked, with the two exceptions flagged below as claims text versus evidence. 5. Honesty architecture survives intact (development set disclosure, held out protocol, refusal asymmetry disclosure, single run no variance statement). 6. The prior review rounds' corrections were applied faithfully where I could verify them, which is itself evidence of a functioning revision process.]
- Major Concerns [B3-M1, B3-M2, B3-M3]
- Minor Comments [B3-m1, B3-m2, B3-m3, B3-m4, B3-m5, B3-m6, B3-m7, B3-m8, B3-m9]
- Assessment against target-journal criteria [Significance. Real and timely for NAR Genomics and Bioinformatics and Briefings in Bioinformatics, unchanged from prior rounds. Soundness. The quantitative core is now fully checkable from the package and survived my independent recomputation; residual soundness issues are the development set bound (self disclosed) and the claims versus package mismatches listed below. Novelty. The systems contribution (deterministic guards in front of a replaceable LLM, fixture replay regression, refusal finality) remains the defensible core. Validation rigor. High for execution correctness and calibration reporting, with honest boundaries; playbook completion and browser, test suite, and acceptance matrix counts remain software repo assertions not verifiable from this package. Reproducibility and availability. Within the package, exemplary for tables, figures, and benchmark arithmetic; across the availability boundary, the manuscript still carries placeholders for the repository URL, Docker DOI, affiliations, and funding, and SI Fig S1 is unshot, so the open claim is unverifiable from the manuscript itself even though the GitHub repository named in the package README is publicly reachable. Readability. Good; the internal Chinese scaffolding block is still present as declared for deletion and must not survive submission.]
- Recommendation posture [Major revision with disposition toward acceptance for NAR Genomics and Bioinformatics or Briefings in Bioinformatics. B3-M1 is blocking and mechanical, insert the public repository URL (the repository named in README.md is already publicly reachable per my check, though I did not verify its contents match this package), archive the Docker image DOI, complete declarations, capture Fig S1, delete the scaffolding. B3-M2 and B3-M3 are one line corrections of false self descriptions. The minors are editorial and engineering hygiene. No new science is required for the target venues. Nature Methods remains out of reach pending the held out, multi model protocol the manuscript itself specifies.]

Concern ID. B3-M1
Severity. Major
Blocking. Yes
Axis. Reproducibility and availability, submission completeness
Claim pointer. Abstract ("an open, agent-orchestrated web platform"); Declarations, "[repository URL — to be added]", "A Docker image snapshot will be archived on Zenodo upon acceptance. [TO COMPLETE]", "[Department/school affiliations and funding statements to be completed]", contribution and competing interest brackets; SUPPLEMENTARY_INFORMATION.md Supplementary Figures, "Fig. S1 (planned) ... screenshots to be captured"
Evidence pointer. /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/manuscript/meta2banalyst_manuscript.md Declarations section; /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/manuscript/SUPPLEMENTARY_INFORMATION.md lines 59 to 63; scripts/planner_benchmark.py and sample_data/collections/ exist only in the software repository [not provided in this package]; the GitHub URL https://github.com/HuangShiLab/Meta2bAnalyst named in /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/README.md is publicly reachable per my fetch (179 commits, MIT) but I did not verify its contents reproduce this package
Concern. The availability statement remains a placeholder set. The manuscript asserts openness but names no resolvable artifact, the Docker DOI is promised rather than archived, affiliations and funding are unfilled, and the one declared supplementary figure is unshot.
Why it matters. Both target journals require functional code and data availability at submission for methods papers, and the paper's thesis that reliability is auditable is only testable against a publicly reachable artifact. Every other defect in this package I could verify myself; this one a journal reader cannot.
Resolution test. Insert the repository URL and a tagged frozen release whose contents reproduce supplementary_tables.md, table1_modules.md, the four numbered figures, and aggregate.json; archive the Docker DOI; complete declarations; capture or drop Fig S1. Resolved when an independent reader can regenerate the package artifacts from the public repository alone.

Concern ID. B3-M2
Severity. Major
Blocking. No
Axis. Claims accuracy, internal numeric consistency
Claim pointer. Manuscript line 182, "# Key references (48 entries; method references verified 2026-12-05; software citations to be added per journal style at submission)"
Evidence pointer. /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/manuscript/meta2banalyst_manuscript.md lines 184 to 223; counting the entries in that section yields 39 reference bullets, plus one bracketed "[TO ADD at submission ...]" placeholder for software citations
Concern. The reference section header asserts 48 entries but the list contains 39. Even counting the to add placeholder the count is 40. The stated completion of the reference list (a prior round fix) is therefore misreported by nine entries.
Why it matters. A package whose central claim is numeric fidelity should not carry a self description that fails a thirty second count, and the header also asserts the entries were verified on a specific date, which compounds the misstatement. Reviewers and copy editors will catch this at first pass.
Resolution test. Either add the nine missing entries or correct the header to the true count (39, or the final count after the software citations are added). Resolved when the parenthetical count equals the number of entries in the section.

Concern ID. B3-M3
Severity. Major
Blocking. No
Axis. Reproducibility documentation versus code reality
Claim pointer. SUPPLEMENTARY_INFORMATION.md SM2, "(run inside the backend container; roots configurable via `BACKEND_ROOT` and `PAPER_RESULTS`)"; PAPER_OUTPUTS.md line 46, entity_resolution_eval.json "... Script: `scripts/entity_resolution_eval.py` (container, env-parameterized)"
Evidence pointer. /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/scripts/null_calibration.py line 17 reads BACKEND_ROOT but line 168 writes to the hardcoded path /paper_results/null_calibration.json; /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/scripts/entity_resolution_eval.py contains no environment lookup at all (sys.path.insert(0, "/app"), COLL = Path("/app/sample_data/collections"), OUT = "/paper_results"); grep for PAPER_RESULTS across scripts/ returns nothing
Concern. The SI and the evidence inventory assert a degree of script parameterization that does not exist. PAPER_RESULTS is read by no script, and the entity resolution evaluator is fully hardcoded to container paths. The round 2 fix for script runnability was applied only partially (one import root in one script) while the documentation now overstates what was done.
Why it matters. SM2 and SM4 are the instructions a reader would follow to re execute the calibration evidence; a false statement about configurability in the reproducibility documentation is exactly the class of defect this paper argues agents must not have. The scripts remain non runnable outside the undisclosed container regardless.
Resolution test. Implement PAPER_RESULTS (and BACKEND_ROOT in entity_resolution_eval.py) with documented defaults, or delete the claim and state plainly that both scripts execute only inside the backend container with fixed mount points. Resolved when each documented environment variable is actually read by the script it is attributed to.

Concern ID. B3-m1
Severity. Minor
Axis. Figure reproducibility, residual hardcoded values (recurrence of an incompletely applied round 2 fix)
Affected element. Figure 4 panel e; Figure 2 panel a annotation; Figure 2 panel b annotation
Evidence pointer. /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/figures/src/make_fig4_benchmark.py lines 196 to 197 and 204 hardcode the strings "Rule 46/46 F1 1.000", "Production 46/46 F1 1.000" and "(refusals 2/4)" while the single model line in the same block is computed; /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/figures/src/make_figures.py lines 224 to 225 hardcode "(95% CI 0.95–2.40)" and "bootstrap P < 0.002, FDR q < 0.01" although path_coefs.json is loaded; line 257 hardcodes "q = 0.088"; archive round 2 disposition table records these as fully data driven
Issue. The hardcoded strings currently agree with the frozen evidence (CI 0.946 to 2.401, padj 0.088, refusals 2 of 4, verified), so there is no live numeric error, but a data refresh would silently desynchronize panels within a figure, and the internal claim that the fix was complete is inaccurate. Figure 1 panel b, by contrast, is now genuinely dump driven with an assert.
Required correction. Derive the panel e strings from the loaded rows as the trailing self check already does, build the Figure 2 annotations from mediation_table.csv and path_coefs.json, and correct the internal fix record.

Concern ID. B3-m2
Severity. Minor
Axis. Claims versus frozen evidence, evaluation scope description
Affected element. Methods, Reliability layer, entity resolution paragraph
Evidence pointer. /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/manuscript/meta2banalyst_manuscript.md line 86, "across five datasets with 16–76 metadata columns"; /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/entity_resolution_eval.json per_dataset n_columns values are 16, 18, 76, 2, 9 (mirrored in Table S5)
Issue. The quoted column count range excludes two of the five evaluated datasets; the true range is 2 to 76. The two smallest schemas, including the two column Thomas metadata, are outside the stated range.
Required correction. Correct the range to 2 to 76, or state the range for the three complex schemas and give the counts for the other two.

Concern ID. B3-m3
Severity. Minor
Axis. Package integrity, evidence schema expressiveness
Affected element. Table S9 playbook block; Figure 3 panel b annotation
Evidence pointer. /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/scripts/export_supplementary.py lines 173 to 175, the Steps cell is generated as f"{x['steps']}/{x['steps']}"; /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/figures/src/make_fig3_validation.py line 94 uses the same pattern; /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/fig3_validation_data.json playbooks carry a single steps field with no executed count
Issue. The completion fractions 13 of 13, 5 of 5, 9 of 9 are tautologically rendered from one field; the frozen schema cannot express partial playbook execution, so the perfect completion record is asserted rather than computed from a numerator and denominator.
Required correction. Add an executed steps field (or per step outcome list) to fig3_validation_data.json and render the fraction from both fields, keeping the fig3 assert as the reconciliation gate.

Concern ID. B3-m4
Severity. Minor
Axis. Package documentation drift
Affected element. PAPER_OUTPUTS.md; README.md
Evidence pointer. /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/PAPER_OUTPUTS.md line 99 says "frozen hashes for all nine figure files" while /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/figures/numbered/MANIFEST.tsv lists 12; results/supplementary_tables.md and its generator are absent from the PAPER_OUTPUTS evidence inventory although SUPPLEMENTARY_INFORMATION.md SM5 claims "PAPER_OUTPUTS.md maps every results file to its generator and freeze date" and several listed entries (planner_benchmark, zhang2026_mediation, llm_usage_summary, table1) carry no freeze date; README.md still says the numbered figure set "will be frozen here with a manifest once the figure list stabilizes" and the archive policy is "to be added", both stale
Issue. The inventory document that SM5 points to as the complete map is itself incomplete and contains a wrong file count, and the README describes a pre freeze state.
Required correction. Update PAPER_OUTPUTS.md to list all results files including supplementary_tables.md with generators and freeze dates, fix nine to twelve, and refresh the stale README statements.

Concern ID. B3-m5
Severity. Minor
Axis. SI table rendering quality
Affected element. Table S1 session column; Table S2 header
Evidence pointer. /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/supplementary_tables.md lines 37 to 54 show session cells cut mid string ("metabolome_abundance.cs") due to the 60 character truncation at /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/scripts/export_supplementary.py line 38; Table S2 is emitted with two empty header columns (script line 63) producing blank columns in the rendered markdown
Issue. Truncation mid token makes the session contexts of the cross omics items unreadable in the SI, and the empty columns are a formatting artifact.
Required correction. Truncate at a token boundary with an ellipsis or widen the limit, and emit a single column per configuration or a paired mark plus detail column with a header.

Concern ID. B3-m6
Severity. Minor
Axis. Declarations clarity, artifact location ambiguity
Affected element. Declarations, Data and code availability
Evidence pointer. /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/manuscript/meta2banalyst_manuscript.md line 174 lists scripts/planner_benchmark.py in the same parenthetical as package paths results/planner_benchmark/...; scripts/ in the package contains only export_table1.py, export_supplementary.py, null_calibration.py, entity_resolution_eval.py; Methods line 96 and README.md correctly state the script lives in the software repository
Issue. The benchmark scorer is the one service script not shipped in the paper package while its two siblings are, and the Declarations sentence does not say which repository holds it. Mitigated by the fact that I recomputed all aggregates from the raw per item JSONs under the SM1 rules without the script.
Required correction. Either include planner_benchmark.py in the package for symmetry with the other two service scripts, or state in the Declarations that it ships with the source repository only.

Concern ID. B3-m7
Severity. Minor
Axis. Frozen artifact metadata consistency
Affected element. results/entity_resolution_eval.json _meta field
Evidence pointer. /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/entity_resolution_eval.json _meta says "over real metadata schemas of the six curated collections" while per_dataset contains five datasets; /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/scripts/entity_resolution_eval.py TARGETS comment documents hmp1_16s_2012 as excluded (full text only, no data tables)
Issue. The artifact's own metadata says six collections while it evaluates five, with the exclusion documented only in the script comment.
Required correction. Correct the _meta string to five of six with the exclusion reason, or record the exclusion inside the JSON.

Concern ID. B3-m8
Severity. Minor
Axis. Package internal consistency, cover letter
Affected element. COVER_LETTER_draft.md title
Evidence pointer. /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/manuscript/COVER_LETTER_draft.md line 6, "...executable multi-omics workflows..."; /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/manuscript/meta2banalyst_manuscript.md line 20, "...executable microbiome–metabolome workflows..."
Issue. The round 2 scope correction of the title (microbiome to metabolome qualifier) was applied to the manuscript but not propagated to the cover letter.
Required correction. Synchronize the cover letter subject and body title with the manuscript title.

Concern ID. B3-m9
Severity. Minor
Axis. Generator purity, provenance classification
Affected element. Table 1 and Table S6 provenance taxonomy
Evidence pointer. /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/scripts/export_table1.py line 39 (_APPROX dict) and /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/scripts/export_supplementary.py lines 135 to 136 both special case metabolic_contribution as Approximation in code rather than reading a class from module_service_map.json, whose class for it is PY
Issue. The single approximation label, load bearing for the manuscript's 8 plus 46 plus 11 plus 1 provenance accounting, is injected by a hardcoded module name in both generators rather than carried by the frozen evidence, so the taxonomy is not fully dump driven.
Required correction. Add an approximation class (or flag) for metabolic_contribution to module_service_map.json and delete the code side overrides.

Unsupported or not-assessable items. Test suite outcomes 687 total, 685 passed, 1 environment failure, 1 skipped; 41 browser flows; 23 paper2agent regression and 16 playbook tests and 18 guard tests with their fixtures; 64 of 66 acceptance matrix and its two disclosed failures; ten dataset acceptance harness; first run rule planner F1 0.709 with 25 of 47 and the eight defect classes (round log and git history only); Huang PERMANOVA and Procrustes statistics (pseudo F 2.49, R squared 0.194, r 0.301); Thomas cohort dimensions 193 samples and 241 species; playbook by dataset boundary matrix raw log at sample_data/collections/README.md [not in this package]; scripts/planner_benchmark.py [not in this package]; contents of the public software repository versus this package (URL reachable, contents unverified); MetaboT external figures 83.67 versus 8.16 percent and about 22,240 tokens; glm 4.7 decoding configuration; Docker DOI; repository URL, affiliations, funding, Fig S1 screenshots; whether the SI table set survives journal template conversion with Chinese scaffolding removed.
```

### Reviewer C（呈现与投稿就绪）

```
Reviewer C

- Overall assessment. Judged as it stands for NAR Genomics and Bioinformatics and Briefings in Bioinformatics, the manuscript is scientifically and rhetorically at acceptance level, and the residual distance to submission is now almost entirely operational. On my axis the round 2 findings are verifiably closed. The title is scoped to microbiome and metabolome and names the differentiator. The abstract at 284 words carries the in-distribution caveat inline and splits the 11 non-executed steps correctly into failed or cascade-skipped. Figure 1 now has three panels and panel c genuinely carries the two pillar story, with three plan sources converging on one shared deterministic layer before the executor, labeled as pillar 1 and pillar 2. Results order is logical (library, paper2agent, playbooks, shared layer, benchmark, new modules, boundary) at 2,783 words total, and the Discussion at 1,016 words gives real estate to limits. Tables 2 and 3 are delivered with the MetaboT non comparability footnote, the SI assembles SM1 to SM5 with generated Tables S1 to S9, and the reference list is complete at 48 verified entries. Internal consistency held in every spot check I ran (provenance counts 8/46/11/1 against Table S6, language split 47/3, benchmark aggregates against Table S3, Huang statistics against the frozen report). What remains are five submission readiness defects, four of them mechanical, namely availability placeholders in the Declarations, an abstract above typical venue limits, a cover letter whose title is the pre revision multi omics title, embedded scaffolding across all three submission documents, and figure text at 5.2 pt in the two most important panels.

- Residual strengths. The honesty architecture survives intact and is now better packaged, with the in distribution caveat attached to the perfect score at every level and the first run defect history disclosed with both readings. The evidence argument is self contained, since a reader can go from abstract claim to Table 2 or 3 to Tables S1 to S9 to frozen JSON without leaving the package. Fig 1c is the visual the paper always needed and its caption matches what is drawn. Figure generation is data driven for the load bearing panels with machine audits (fig1 alignment and collision verdicts PASS). Tone is neutralized where round 2 asked (the benchmark Results heading is now descriptive, not combative). The platform comparison is fair, crediting Galaxy and nf core precisely on the axis that differentiates playbooks and flagging the MetaboT metric non comparability in the table note itself.

- Major Concerns [C3-M1, C3-M2, C3-M3, C3-M4, C3-M5]

- Minor Comments [C3-m1 through C3-m12]

- Assessment against target-journal criteria. Significance and fit. A methods and resource paper converting papers and study types into executable workflows with benchmarked guard reliability is squarely in scope for both target venues and the length profile (938 word Introduction, 3,197 word Methods, 2,783 word Results) fits their software paper formats. Presentation. Title effective and honestly scoped, abstract dense but accurate, Fig 1c lands the two pillar claim, Results well ordered with one dense spot (the new modules section, the natural SI offload candidate), Discussion balanced with limits given a full paragraph. Self containedness. Tables 2 and 3 plus the SI close the argument, with the residual gaps being Fig S1 not yet captured and the truncated S1 session column. Over and under claims. The honesty revisions hold, the calibration and refusal wording now matches the frozen files, and the remaining exposure is small, an abstract closing sentence that generalizes reliability as an engineering property from one development set benchmark, a Methods disclosed but abstract unstated fact that the benchmark is 47 of 50 Chinese, and the opposite problem that the entity resolution result, the strongest new pillar 2 evidence, never reaches the abstract. Not competitive for Nature Methods on current evidence, consistent with the authors' own scoping. The blocking items for the target venues are assembly items, not science items.

- Recommendation posture. Disposition toward acceptance at NAR Genomics and Bioinformatics or Briefings in Bioinformatics once C3-M1 through C3-M3 and C3-M5 are resolved, all of which are mechanical except the repository release, which is the one item that cannot be fixed inside the manuscript and should be completed before or at submission. C3-M4 should be fixed at proof but will not change any verdict. No new experiments are required, and I would caution only against trimming the abstract in a way that drops the in distribution caveat or the failure taxonomy precision. Prior round findings on my axis are closed and I verified rather than assumed each closure.

Concern ID. C3-M1
Severity. Major
Blocking. Yes
Axis. Submission readiness and availability
Claim pointer. Abstract, "an open, agent-orchestrated web platform"; Declarations, "available at [repository URL — to be added]", "A Docker image snapshot will be archived on Zenodo upon acceptance. [TO COMPLETE]", plus the affiliations bracket, the contributions confirmation bracket, the competing interests bracket, and the AI clause "[Adjust per journal policy]"
Evidence pointer. /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/manuscript/meta2banalyst_manuscript.md lines 26, 174, 176 to 180; README.md points to github.com/HuangShiLab/Meta2bAnalyst as the software source but its liveness and content cannot be verified from this package [not provided]; no license is stated anywhere
Concern. The word open and the entire auditability thesis still rest on a repository the reader cannot reach, and the Declarations remain a template with five unresolved brackets. This is the third consecutive round in which availability is recorded as unresolved.
Why it matters. Both target journals condition publication of software papers on functional code and data availability, and the paper's central claim, that reliability is auditable, is inert until the artifact is public. A reviewer with only the submitted files can verify nothing.
Resolution test. Publish the repository at a resolvable URL whose tagged contents regenerate the manuscript numbers, deposit the Docker image with a DOI, and complete every Declarations field including license. Resolved when an independent reader can regenerate aggregate.json, table1_modules.md, and the four numbered figures from the public artifact alone.

Concern ID. C3-M2
Severity. Major
Blocking. Yes
Axis. Abstract effectiveness and journal compliance
Claim pointer. Abstract section, 284 words by direct count, single paragraph, carrying macro and micro F1 values, token metering detail, and coverage percentages
Evidence pointer. /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/manuscript/meta2banalyst_manuscript.md lines 28 to 30; venue limits should be confirmed against current author guidelines, with typical ceilings for these venues in the 150 to 250 word range [not provided as exact figures]
Concern. The abstract was trimmed from 301 to 284 words but remains above the norm for both target venues and retains implementation grade detail (both F1 aggregations, per stage metering) that the Results already carry.
Why it matters. Over limit abstracts are a desk return risk at both venues, and the trim priority matters, since the in distribution caveat and the failed or cascade skipped precision are the two elements that must survive any shortening.
Resolution test. Cut to the venue limit while preserving the in distribution qualifier on the perfect score, the 7 plus 4 failure taxonomy, and the refusal contrast, moving the micro F1 and metering detail to Results. Resolved when the word count is within the venue's stated limit with those three elements intact.

Concern ID. C3-M3
Severity. Major
Blocking. Yes
Axis. Cover letter quality and package coherence
Claim pointer. Cover letter subject and opening paragraph, "turning papers and study designs into executable multi-omics workflows with a benchmarked reliability layer"; heading note naming Briefings in Bioinformatics with an internal alternative venue remark; no repository URL or DOI anywhere in the letter
Evidence pointer. /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/manuscript/COVER_LETTER_draft.md lines 1 to 24 versus the manuscript Title at line 20, which now reads "executable microbiome–metabolome workflows"
Concern. The cover letter quotes the superseded title, so the two documents a editor reads first disagree on the paper's own name, and it carries an internal Chinese alternative venue note that must not survive into a sent letter. The substance is otherwise good, with the two contributions named correctly and the development set caveat stated.
Why it matters. A title mismatch between cover letter and manuscript signals an unproofed package at the desk stage, and the internal venue note would be an embarrassing leak. The letter also asserts openness with no pointer while the repository is still unreleased, compounding C3-M1.
Resolution test. Synchronize the letter title with the manuscript title, delete the internal note, add the repository URL and DOI once available, and add the venue standard items (suggested reviewers if required, preprint status, data availability confirmation). Resolved when the letter and manuscript agree on title and every claim in the letter is checkable.

Concern ID. C3-M4
Severity. Major
Blocking. No
Axis. Figure print legibility
Claim pointer. Figure 1 caption for panel c, "the two-pillar overview", and Figure 3 caption
Evidence pointer. /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/figures/numbered/fig1_paper2agent_architecture.svg, panel c text elements rendered at font size 5.2 pt on a 527 by 398 pt canvas (183 mm final width) per figures/src/make_figures.py lines 166 to 180 (fs=5.2); fig3_validation.svg smallest elements at 5.2 to 5.6 pt; fig2 y tick labels at 5.5 pt. Round 2 flagged 6 to 7 px type and the round 2 synthesis records font review as unresolved
Concern. The smallest text in the figure set sits in exactly the panels that carry the paper's argument, the new two pillar panel c and the boundary matrix in Fig 3, and at final print width 5.2 pt is below the common 6 pt floor for journal figures.
Why it matters. The two pillar overview is the skimmer's entry point to the contribution and it is currently the least legible element in the paper. Production teams will bounce or shrink these figures, and shrinking makes them worse.
Resolution test. Regenerate with a minimum effective size of about 6 to 7 pt at final dimensions for all label text, which panel c has room for given its box sizes. Resolved when no text element in any numbered figure falls below the venue's minimum at final print size.

Concern ID. C3-M5
Severity. Major
Blocking. Yes
Axis. Scaffolding deletion and document assembly
Claim pointer. Top of manuscript, Chinese blockquote marked "投稿前删除" spanning lines 3 to 14; section heading "Figure and table placeholders" holding delivered Tables 1 to 4; Figure 2 caption parenthetical "(The three-workflow-paths overview diagram is folded into Figure 1 at final assembly or moves to supplementary.)"; SI header work note; cover letter Chinese heading
Evidence pointer. /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/manuscript/meta2banalyst_manuscript.md lines 1 to 16 and 225 and 228; manuscript/SUPPLEMENTARY_INFORMATION.md lines 3 to 5; manuscript/COVER_LETTER_draft.md line 1
Concern. Internal scaffolding is still embedded in all three submission documents, and the Figure 2 note is now stale, since Fig 1c already contains the three paths overview it says might be folded in later. Delivered tables still sit under a heading named "placeholders".
Why it matters. Any of these leaking into a submitted or circulated package contradicts the paper's own discipline about disclosure and provenance, and the stale Fig 2 note contradicts the assembled Fig 1. These deletions have been planned since round 1 and are now the last content level blocker.
Resolution test. Delete the blockquote, the SI work note, and the cover letter heading note, rename the placeholder section to Figures and tables, remove the stale Fig 2 parenthetical, and sweep for remaining bracketed production notes. Resolved when a full text search of all three documents returns no Chinese characters and no assembly conditionals.

Concern ID. C3-m1
Severity. Minor
Axis. Supplementary table integrity
Affected element. Table S1, session context column
Evidence pointer. /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/supplementary_tables.md lines 37 to 54, where every cross omics row's session string terminates mid name at "metabolome_abundance.cs"
Issue. The generated table truncates cell content, so the frozen session contexts for the 19 high tier items are not fully readable in the SI.
Required correction. Regenerate via scripts/export_supplementary.py with wrapped or full width cells so session contexts match items.json verbatim.

Concern ID. C3-m2
Severity. Minor
Axis. SI accuracy against shipped scripts
Affected element. Supplementary Methods SM2
Evidence pointer. manuscript/SUPPLEMENTARY_INFORMATION.md lines 21 to 24 claim roots configurable via BACKEND_ROOT and PAPER_RESULTS; scripts/null_calibration.py line 17 implements only BACKEND_ROOT while lines 168 to 169 hardcode the /paper_results output path; scripts/entity_resolution_eval.py lines 17 and 27 to 28 hardcode /app and /paper_results entirely
Issue. The SI states a configurability the scripts do not implement, so the regeneration instructions will fail for a reader following them outside the container.
Required correction. Implement PAPER_RESULTS in the scripts or restate SM2 to describe the actual container requirement, matching SM4's honest description.

Concern ID. C3-m3
Severity. Minor
Axis. Figure data drivenness
Affected element. Figure 4 panel e
Evidence pointer. figures/src/make_fig4_benchmark.py lines 196 to 197 hardcode the strings "Rule 46/46 F1 1.000" and "Production 46/46 F1 1.000" while the single model row on the next line is computed from loaded rows; the round 2 archive synthesis records figure hardcoding as fully fixed
Issue. Two of three summary rows are literals, so a data refresh could desynchronize panel e from panels a to d, and the archive record overstates what was fixed. The manuscript caption claims data drivenness only for panel d, so there is no text inconsistency.
Required correction. Derive the rule and production strings from the loaded rows exactly as the single model row already is.

Concern ID. C3-m4
Severity. Minor
Axis. Caption to SI cross reference
Affected element. Figure 1 caption
Evidence pointer. manuscript line 227 states a deployment schematic belongs in supplementary material; manuscript/SUPPLEMENTARY_INFORMATION.md contains SM1 to SM5, Tables S1 to S9, and a planned Fig S1 for billing screenshots, with no deployment schematic
Issue. The caption points to supplementary content the assembled SI does not contain.
Required correction. Add the schematic to the SI or delete the sentence from the caption.

Concern ID. C3-m5
Severity. Minor
Axis. SI completeness
Affected element. Supplementary Figure S1
Evidence pointer. manuscript/SUPPLEMENTARY_INFORMATION.md lines 58 to 63, Fig S1 marked planned with screenshots to be captured at submission packaging [not provided]
Issue. The SI is one figure short of its declared contents.
Required correction. Capture the confirmation cost card and administrator usage screenshots from the running stack, or drop Fig S1.

Concern ID. C3-m6
Severity. Minor
Axis. Reference completeness
Affected element. Key references section
Evidence pointer. manuscript line 223, "[TO ADD at submission, vegan (Oksanen et al.), scikit-learn, statsmodels, Docker — software citations per journal style]", following 48 complete entries
Issue. Software citations for named tools are still a to do line rather than entries.
Required correction. Add the software citations with versions before submission.

Concern ID. C3-m7
Severity. Minor
Axis. Evidence anchoring
Affected element. Discussion, first paragraph
Evidence pointer. manuscript line 160, "repeat generation on the same PDF produced plans differing in step count (17 versus 18)"; no pointer into any frozen artifact [not provided]; recurrence of round 2 m 14
Issue. A quantitative non determinism claim used to motivate fixture freezing remains narrative only.
Required correction. Point to the plan log or fixture pair in the repository, or soften to a qualitative statement.

Concern ID. C3-m8
Severity. Minor
Axis. Under claim in the abstract
Affected element. Abstract
Evidence pointer. Results line 144 and Table S5, 31 of 32 adversarial probes resolved correctly with zero mis resolutions and both guards holding; the abstract mentions entity resolution only as a design element with no number
Issue. The strongest quantitative pillar 2 result added in the last revision, and the direct answer to round 2's hardest pressed concern, never reaches the abstract.
Required correction. Add one clause to the abstract stating the adversarial entity resolution result, space that the C3-M2 trim will free up.

Concern ID. C3-m9
Severity. Minor
Axis. Vocabulary alignment between figure and text
Affected element. Figure 1 caption versus Introduction
Evidence pointer. manuscript line 227 uses "two-pillar overview"; the Introduction (lines 40 to 42) frames four design commitments and three acquisition paths and never uses the pillar vocabulary
Issue. The organizing term appears only in a caption, so figure and text never share the framing the figure is meant to carry.
Required correction. Name the two pillars once in the Introduction or Discussion so the caption term lands on prepared ground.

Concern ID. C3-m10
Severity. Minor
Axis. Freeze discipline
Affected element. Repository state
Evidence pointer. git status of the paper repository shows the modified manuscript plus untracked SUPPLEMENTARY_INFORMATION.md, results/supplementary_tables.md, and scripts/export_supplementary.py; no tag exists; PAPER_OUTPUTS.md promises tagged frozen snapshots with manifests; recurrence of round 2 B2 m7
Issue. The round 3 additions this review assessed are not committed or tagged, so the version control record again lags the assessed state.
Required correction. Commit and tag the round 3 snapshot with a manifest before circulation or submission.

Concern ID. C3-m11
Severity. Minor
Axis. Caption hygiene
Affected element. Captions for Figures 3 and 4
Evidence pointer. manuscript lines 229 to 230, captions carry generator paths, self check descriptions, and "visually verified" notes
Issue. Repo facing production notes are embedded in reader facing captions.
Required correction. Move regeneration provenance to SM5's evidence inventory and keep captions descriptive.

Concern ID. C3-m12
Severity. Minor
Axis. Comparator currency in Table 2
Affected element. Table 2, MicrobiomeAnalyst column
Evidence pointer. manuscript lines 234 to 245; the MicrobiomeAnalyst citation at line 190 is the 2017 NAR paper; current platform versions were not verifiable from this package [not provided]; round 2 B2 m8 already asked for cell by cell verification at proof
Issue. Feature cells for a comparator may be assessed against an eight year old citation while the platform has newer releases.
Required correction. Verify each Table 2 cell against the comparator's current documentation at proof stage and cite the version assessed.

Unsupported or not-assessable items. Public repository URL liveness (github.com/HuangShiLab/Meta2bAnalyst referenced only in README) and Docker DOI; exact venue abstract limits [not provided, verify against author guidelines]; MetaboT external figures (83.67 versus 8.16 percent, about 22,240 tokens, 0.06 dollars per question); MicrobiomeAnalyst current version features in Table 2; the 687 of 685 test suite outcome, 41 of 41 browser flows, 64 of 66 acceptance matrix, ten dataset acceptance harness, and 23 plus 16 regression tests; Shibl per step execution record; intranet multi user deployment evidence; the 17 versus 18 step plan anecdote; Fig S1 content; graphical abstract (absent).
```
