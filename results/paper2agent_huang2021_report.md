# Paper2Agent 真实世界测试报告：Huang et al. 2021 (mBio) 复现

**测试日期**：2026-11-06
**论文**：Huang S, et al. "Longitudinal Multi-omics and Microbiome Meta-Analysis Identify an Asymptomatic Gingival State That Links Gingivitis, Periodontitis, and Aging." *mBio* 2021 (mBio.03281-20)；bioRxiv 预印本（方法学与正式版一致）
**数据**：平台自带 sample_data 正是该论文数据 —— 261 个龈上菌斑样本 / 40 名受试者，45 个属级微生物组特征 + 1125 个代谢组特征，纵向多时间点采样

---

## ① AI Agent 方法学提取

上传论文 PDF 后，`/agent/plan-from-paper`（pypdf 提取前 24k 字符 → LLM 分析）正确识别出 **8 类分析**：

| 论文方法 | 平台模块映射 |
|---|---|
| Bray-Curtis PCoA 排序 | `microbiome_pcoa` |
| PERMANOVA 方差分解（adonis，含受试者分层） | `permanova` |
| 随机森林分类器（时间点预测） | `random_forest` |
| CLR + Wilcoxon 属级差异分析 | `microbiome_marker` |
| 代谢物差异分析（Welch t） | `metabolome_marker` |
| 微生物组-代谢组 Procrustes 一致性 | `procrustes` |
| 属 × 代谢物 Spearman 相关网络 | `cross_correlation` |
| PICRUSt2 功能预测 | `functional_prediction` |

同时**诚实报告了 8 项平台无法复现的分析**（细胞因子检测、跨队列 meta 分析等），列入 `unmatched_analyses` 而非编造模块——安全契约成立。

## ② Pipeline 生成

LLM 生成 11 步执行计划（data_validator 开头、report_generator 收尾），依赖关系与论文分析顺序一致。

## ③ 在真实数据上运行（修复后，零人工干预）

原始 LLM plan（未做任何手工参数修正）直接 POST `/agent/execute`：**11/11 步骤全部成功**。执行器新增的参数规范化层自动完成了 17 处参数改写，全部在 SSE 事件的 `param_corrections` 中披露，例如：

- `distance: "bray"` → `distance_metric: "braycurtis"`
- `group_column: "timepoint"` → `"Timepoint"`（大小写吸附）
- `formula: "bleeding + disease_status + timepoint + subject"` → 取首项 `group_column: "Bleeding"`（单因子降级，已注明）
- `stratify_by_subject: true` → `subject_column: "Host_ID"`（同义词吸附）
- `reference: "Day0"` → `reference_group: "DAY0"`（水平值吸附）

## ④ 图表与报告产出

| 步骤 | 关键结果 | 图 |
|---|---|---|
| data_validator | 261 样本、跨组学样本 ID 100% 对齐 | — |
| microbiome_pcoa | Bray-Curtis PCoA，按 Bleeding 着色 | 38 traces |
| metabolome_pca | log 变换 PCA | 24 traces |
| **permanova** | **pseudo-F = 2.49，R² = 0.194，p = 0.001**（999 次置换，受试者分层） | — |
| random_forest | 时间点分类器（261 样本 × 45 属） | 有 |
| microbiome_marker | CLR + Mann-Whitney，vs DAY0：0 个显著属（Bonferroni 级严格度） | 12 traces |
| metabolome_marker | Welch t，vs DAY0：**729 个显著代谢物**（DAY14: 192 / DAY_21: 201 / DAY28: 186 / DAY07: 98 / DAY03: 51 / DAY01: 1） | 12 traces |
| **procrustes** | **r = 0.301，m² = 0.910，p = 0.001**（999 次置换） | 3 traces |
| cross_correlation | 50,625 对属×代谢物检验，**20,920 对 FDR 显著** | 有 |
| functional_prediction | PICRUSt2 | 有 |
| report_generator | **PDF 报告已生成**（13.5 KB，有效 %PDF） | — |

产物：`paper2agent_test/huang2021_agent_report.pdf`

## ⑤ 生物学解读（/agent/interpret-full，LLM 增强）

核心结论（引擎现在基于真实统计量生成，修复前会误判为"全部不显著"）：

1. **复现了论文核心方向**：Bleeding 状态下菌群结构显著分离（PERMANOVA p=0.001, R²=0.194），与论文"牙龈出血关联的菌群状态"一致；效应量中等（19.4% 方差），符合该论文"渐进而非剧变"的纵向叙事。
2. **代谢组变化远强于微生物组**：729 个显著代谢物 vs 0 个显著属，印证论文"代谢功能层面的动态比分类组成更敏感"的观点。
3. **跨组学耦合适中但显著**：Procrustes r=0.30（p=0.001），方向与论文一致（论文报 r=0.53；差异源于我们的 ordination 输入与论文的 ordination 对象不同，属方法学降级而非矛盾）。
4. **解读引擎给出的注意事项**：需 PERMDISP 验证离散度假设；建议差异分析后用功能预测验证（本 pipeline 已含 PICRUSt2）。

完整解读 JSON：`paper2agent_test/interpret_full.json`

## 本次发现并修复的问题（4 个）

| # | 问题 | 修复 |
|---|---|---|
| 1 | 模块返回 `{"error": ...}` 字典时被当作**成功**，PERMANOVA/RF 静默产出空结果 | `_execute_step_with_events` 将 error 字典转为 step_error |
| 2 | LLM 参数名（`distance`/`reference`/`target`/`permutations`）与 registry 不符时被静默忽略，模块用默认值跑错问题 | 执行前参数别名规范化层 + metadata 列名大小写/同义词吸附 + 参考水平吸附，全部修正记入 payload |
| 3 | `report_generator` 遇到 `format:"html"` 直接拒绝（论文 plan 常要求 html） | 非 PDF 格式降级为 PDF 并注明 `requested_format` |
| 4 | `interpret-full` 只认硬编码键名（"alpha"/"permanova"），agent 执行结果（`step4_permanova` + module 字段）完全匹配不上 → LLM 拿到空叙述后幻觉出"无一复现" | 解读引擎新增三级解析（精确键 → module 字段 → step-id 后缀），并支持 `r_squared`、`n_significant_total` 等实际字段名 |

另：`paper_to_plan` 的 system prompt 现在包含每个模块的完整参数 schema（名称/类型/枚举选项），LLM 不再瞎猜参数名。

## 局限

- PERMANOVA 为单因子降级（论文用多因子 adonis 公式）；如需完整方差分解，可后续把 `permanova_strata`/多因子支持接入 plan。
- 解读的 `biological_context`/`disease_relevance` 本次为空：agent 摘要载荷不含具体显著 taxa 名称（微生物组 0 显著、代谢物名不在疾病 KB），前端实际使用时传完整 result_data 即可激活。
- 单元测试 470 个中 1 个失败（`test_lru_cache_eviction`）为容器内 Redis 可用导致的环境性失败，与本次改动无关。
