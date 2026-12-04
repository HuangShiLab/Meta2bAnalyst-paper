# Meta2bAnalyst 论文 v3 组织方案（2026-12-04）

> 本文件是 v2.2 稿（56 模块/529 测试/四论文+playbook 故事线）到 v3 的
> 完整重组方案。依据：软件仓库第 6–13 轮工作（`docs/agent_state.md`
> rounds 6–13；commits e7a3d74…82bf7e0）。**先读本文件改稿，再把本文件
> 移入 archive。**

---

## 1. 一页定位：论文的"双支柱"故事

v2.2 的故事是单支柱：**"三条工作流获取路径 + 规范化层 + 诚实失败"**
（获取→执行）。第 6–13 轮攒出了第二根支柱：

> **LLM 分析代理的可靠性工程（reliability engineering），用基准量化。**

具体是一组成体系的结果：规划准确率基准（生产架构 F1=1.000 vs 单模型
glm-4.7 0.874，且生产全程零 LLM 调用）、实体解析层（对抗幻觉标识符）、
一步修复循环（构造错误 vs 数据缺失）、数据缺失拒答终裁（data_blocker）、
按场景 token 计量与确认前成本预估。这组结果把论文从"平台介绍"升格为
"平台 + 代理可靠性方法学"——正好与 MetaboT（J Cheminformatics 2026，
83.67% vs 8.16%）形成正面对话，且我们的成本数字（≈1/10）更有利。

**v3 核心论证句（替换 v2 锚点句）**：

> *Meta2bAnalyst turns natural-language goals, published Methods, and
> study-type playbooks into validated, executable workflows over a
> 66-module library; a deterministic reliability layer (entity resolution,
> one-shot repair, refusal finality) plus a 50-query planning-accuracy
> benchmark make the agent regression-testable — production planning
> matches a context-blind single-model LLM on recall while exceeding it on
> precision (1.000 vs 0.874 F1) at zero LLM calls — and honest-failure
> semantics bound where the method applies.*

## 2. v2.2 → v3 证据增量（全部已实测，来源可溯）

| # | 增量 | 数字/事实 | 来源（软件仓库） |
|---|---|---|---|
| 1 | 模块库 56 → **66** | 预处理 6 / 单组学 23 / marker 10 / 整合 20 / 可视化 7 | MODULE_REGISTRY 实测 |
| 2 | 测试基线 529 → **685 passed**（1 已知 Redis 环境项/1 skipped） | 13 轮回归 | rounds 6–13 |
| 3 | **规划准确率基准**：50 条中英文查询 × 专家参考计划，三模式 | rule 46/46 F1=1.000；production 46/46 **0 次 LLM 调用**；llm-only glm-4.7 35/46 F1=0.874（precision 0.837，过度规划：一条"关联"拉进 7 个整合方法；为缺数据会话编造计划 2/3） | `scripts/planner_benchmark.py`、`docs/planner_benchmark/*.json` |
| 4 | 首跑基准暴露并修复 **8 类规划器缺陷**（命名方法支配/模板捆绑/auto_analyze 误路由/LLM 兜底覆盖拒答/中文关键词/spec 错配…），18 guard 测试锁定 | F1 0.709→1.000 | round 10 |
| 5 | **实体解析层**：五级瀑布（exact→归一化→token-subset→同义→fuzzy≥0.80）+ 歧义拒判 + dtype 约束；correction kind 全程溯源 | MetaboT 依据：单模型失败 96% 为幻觉标识符 | round 10，`entity_resolver.py` |
| 6 | **一步修复循环**：命名错误确定性修复一次（白名单：reference/site/协变量过滤；分组/结局列绝不静默改题），失败区分"构造错误 vs 数据缺失" | 与 v2.2 诚实失败语义衔接 | round 11 |
| 7 | **数据缺失拒答终裁**（data_blocker）：上下文盲的 LLM 兜底不能再为不存在的表编造计划 | 基准 R01/R02 实测复现后修复 | round 10 |
| 8 | **计量与成本**：按场景 token 计量（JSONL）、plan-from-paper 实测 8,575 tokens/次、production 规划 0 调用、单模型规划 2,462 tokens/查询；确认前成本预估；按月×场景×用户出账端点 | 计费三段闭环 | rounds 9/11/12 |
| 9 | **新方法模块**（对应文献）：causal_effect（稳定化 IPTW + subject 聚类 SE + 假设披露，纵向 mBio 教学数据实测）、differential_prevalence（beta-binomial 患病率差，Nickols 2026"77% 关联"维度）、metabolite_class_enrichment（超几何，planted p=1/C(15,5) 精确）、metabolic_contribution（MIMOSA2-style 近似，许可决策披露）、gbdt_interaction（Zhang 2026 交互 GBDT，live 捕获验证）、enterotype JSD/auto-k/指派协议（Gao 2026）、envfit、power_analysis、maaslin3 prevalence 双家族（含完全分离守卫） | 模块 57–66 | rounds 5–13 |
| 10 | paper2agent live 闭环 9/9（glm-4.7），Zhang 2026 方法（中介/交互 GBDT）live 复现捕获归档 | `docs/paper2agent_captures/` | rounds 6/13 |
| 11 | 样例数据验收 10/10（含 .gz、误配数据 data_warnings 披露）；66 模块执行矩阵 64/66 + 2 已知 fixture 上下文 | `scripts/sample_data_acceptance.py` | rounds 8–13 |
| 12 | **多提供商 LLM 架构**：kimi/bigmodel/deepseek/openai 预设 + 任意 OpenAI 兼容端点；provider-scoped 环境防劫持；推理预算耗尽自动升级重试 | 生产零锁定 | round 5b/9 |
| 13 | 顺手修出的真 bug（Discussion 可用）：Arrow str dtype 致分类协变量 maaslin3 静默空结果；GEE var_weights 语义偏差（IPTW 换 WLS+聚类 SE） | advanced_dimred / causal_effect | rounds 7/13 |

## 3. 逐节改稿方案

### Title（微调）
保留三路径句式，但把"auditable"升为"regression-testable/reliability"：
> *Meta2bAnalyst: an agent-orchestrated platform that turns papers, plans,
> and study-type playbooks into executable multi-omics workflows — with a
> quantified reliability layer for LLM planning agents*
（或按期刊字数裁剪；Application Note 版用短题。）

### Abstract（重写后半）
前半（三条路径）保留；**删去 56/529 旧数字**；后半改为三层验证：
(i) 66 模块/685 测试/10 数据集验收；(ii) **新：50 查询规划基准**——
生产架构 F1=1.000 且零 LLM 调用，单模型 0.874 且过度规划+编造；
(iii) 四论文 49/60 步 + 五 playbook 全通（保留，一句话压缩）。
结尾句加成本："measured per-scenario token metering prices every LLM
stage before confirmation."

### Introduction（加一段，改一段）
- 第 3 段（LLM 两失败模式）**扩为三点**：③ LLM 缺会话上下文时会为
  不存在的数据编造计划——引 MetaboT 作为同时代证据（其单模型基线
  8.16%、96% 失败为幻觉标识符）。
- 第 4 段设计承诺 (ii) 扩写：规范化层 → **可靠性层**（实体解析/修复
  循环/拒答终裁），并预告基准。

### Methods（三个小节升级 + 两个新小节）
1. *Module library*：56→66；Table 1 重导出；新增方法各一句
   （IPTW 因果、患病率差、类别富集、贡献近似、JSD 肠型、envfit、
   power；每条带 provenance-披露声明——这是平台方法学立场）。
2. *Agent layer*：planner 段补"命名方法支配 + 模板兄弟裁剪"；
   新增 **Reliability layer** 小节：实体解析五级瀑布 + 歧义/dtype
   守卫、一步修复白名单语义、data_blocker 终裁——统一框为
   "deterministic guards between any plan source and execution"。
3. 新增 **Planning-accuracy benchmark** 小节：50 查询构造规则
   （三档+拒答项、BENIGN 集、P/R/F1 与拒答正确性）、三模式定义
   （rule/production/llm-only）、模型（glm-4.7、thinking disabled）、
   可复现入口（脚本+JSON 归档）。
4. 新增 **Cost metering** 小节：JSONL 计量、场景 tag、确认前预估、
   按月×用户出账（admin）。
5. *Evaluation design*：第 (v) 层加入基准与 10 数据集验收。

### Results（新增两节，压缩两节）
- **新 R4（放在 normalization 层结果之后）：*The reliability layer
  makes production planning match—and beat—a single-model LLM*。**
  修基准前 F1=0.709 暴露 8 缺陷类 → 修复后 1.000；三模式对比表 +
  llm-only 失败形态（过度规划示例：H01 一条查询 7 个整合方法；
  R01/R02 编造）；零调用 vs 50 调用/123,107 tokens 成本列。
  与 MetaboT 的 10× 结论同构但成本反向（我们 1/10 成本拿到更高
  precision + 拒答正确）。
- **新 R5：*Newly registered method modules*（模块 57–66 一段带锚点）**：
  IPTW 纵向实测恢复 planted τ、患病率差捕获 90/10 检出率结构、
  富集 p=1/C(15,5) 精确复算、JSD 对 scipy 全对 <1e-9、
  metabolic_contribution planted butyrate 归因——每个方法一个
  可复核锚点数字。
- paper2agent 四论文/playbook 两节保留但**压缩 ~30%**（细节移 SI），
  空出的版面给 R4/R5。
- Honest-failure 节扩一句：修复循环把"构造错误"从失败类中分流出
  来（基准+回归测试数据）。

### Discussion（三点增补）
1. 与 MetaboT 正面对话段：多智能体（5–8 次调用/问）vs 我们的
   规则优先+守卫+按需 LLM（生产 0 次）——"借模式不借架构"。
2. 成本与治理：per-scenario 计量→预估→出账的三段闭环作为
   教学/机构部署的运营贡献。
3. Boundaries 增补：容量近似（MIMOSA2-lite）的许可边界；基准的
   50 查询规模与单模型（glm-4.7）覆盖——跨模型扩展是后续工作
   （deepseek/openai 端点已支持，补 key 即可复跑）。

### 其余
- Declarations：66 模块、Docker/Zenodo、基准脚本与 JSON 归档
  位置补进 Data availability。
- References 新增：MetaboT (J Cheminform 2026)、Nickols 2026
  (MaAsLin3)、Pelto 2026 (DiPPER)、Zhang 2026 (Microbiome)、
  Gao 2026 (Nat Commun)、Balazadeh 2025 (CausalPFN)、
  Ridlon 2006 / Louis & Flint 2017（容量模型引用）。

## 4. 图表计划

| 编号 | 内容 | 状态 |
|---|---|---|
| Fig 1 | paper2agent 架构环（61→**66** 更新 b 面模块计数） | **已有**，改一个数字 |
| Fig 2 | Zhang 2026 中介复现 | **已有** |
| Fig 3 | v2 的四论文+playbook 验证（压缩为单栏组合） | 沿用计划 |
| **Fig 4（新）** | 规划基准：三模式分档 F1/precision/recall 条形 + 拒答正确率 + llm-only 过度规划示例（H01 七模块热条） | 数据在 `docs/planner_benchmark/*.json`，需作图 |
| **Fig 5（新，可选）** | 可靠性层管线示意（解析瀑布→修复白名单→data_blocker），或与 Fig 1b 合并 | 建议 Fig 1b 扩展替代 |
| **Table 1** | 66 模块清单（从注册表导出生成，勿手写） | 需导出 |
| Table 2/3 | 平台对比（加 MetaboT 列）、playbook 清单 | 沿用+一列 |
| **Table 4（新）** | LLM 成本表：场景 × 实测 tokens/次 × 调用次数（production 规划=0） | 数据在 llm_usage.jsonl 汇总 |

## 5. 数字更新清单（全局替换，勿漏）

56 → **66** 模块；529 → **685** tests（表述统一为
"685 passed / 1 known environment failure / 1 skipped"）；
"61" 出现处（README/Fig1b）→ 66；四论文 49/60、playbook
13/13…9/9 **保留**；新增：基准 46/46 vs 35/46、F1 1.000 vs 0.874、
拒答 4/4 vs 1/3、8,575 tokens/次、2,462 tokens/查询、123,107 tokens
/50 调用、验收 10/10、矩阵 64/66。

## 6. 投稿前补证清单（按优先级）

1. **跨模型基准第二点**：deepseek-chat（或 openai gpt-4o-mini）跑一次
   llm-only（50 调用/模型，脚本就绪）——把"单模型 0.874"从孤例变成
   模型间一致性论据。**需您提供 key**。
2. Table 1 导出脚本（registry → markdown/latex）＋ Fig 4 作图脚本
   （读 planner_benchmark JSON），均入 `figures/src/`、`scripts/`。
3. 计费 UI 截图（确认卡成本预估 + admin 用量页）作 SI 图。
4. 基准 JSON 与 llm_usage 聚合快照拷入 `results/`（冻结 evidences）。
5. 作者项：作者列表/单位/基金/仓库 URL/Zenodo DOI/AI 披露措辞。

## 7. 期刊建议（v3 内容定型后）

1. **Briefings in Bioinformatics**（方法+平台+基准，篇幅友好）——首选。
2. *Journal of Cheminformatics*（MetaboT 同刊，审稿人语境现成）。
3. *GigaScience*（可复现包叙事契合）。
4. mSystems 仍可行但基准/计量内容会显"工程"；Application Note
   （Bioinformatics, ~3 页）只保留支柱一+基准一段。

## 8. 写作顺序（建议）

Methods 两新节（基准/计量）→ 新 R4/R5 → Abstract/Intro 改写 →
Discussion 增补 → 全局数字替换 → Table1/Fig4 生成 → SI 组装 →
内部读一遍（数字-证据对照表用 §2 逐行核）。
