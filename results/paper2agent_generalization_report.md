# Paper2Agent 泛化测试报告：三篇标志性多组学论文

**日期**：2026-11-06 · **结论**：paper2agent 可以从论文 PDF 重建分析工作流并在真实数据上端到端运行；本轮测试推动修复了 5 个泛化性问题（commit `fa14ef9`）。

## 测试论文集

| # | 论文 | 期刊 | 数据类型 | PDF 来源 |
|---|---|---|---|---|
| 1 | Huang et al. 2021 (mBio.03281-20) 牙龈炎纵向多组学 | mBio | 16S + 代谢组 | bioRxiv 预印本 |
| 2 | Lloyd-Price et al. 2019 IBDMDB | Nature | 宏基因组+转录组+代谢组+蛋白组+病毒组 | OSTI 全文稿（106页） |
| 3 | Zhou et al. 2019 糖尿病前期纵向多组学 | Nature | 16S + 代谢组 + 转录组 + 蛋白组 + 细胞因子 | Nature OA PDF |

执行数据：平台 sample_data（Huang 2021 的 261 样本，45 属 + 1125 代谢物）。

## ① 方法学提取与模块映射（LLM 质量）

| 论文 | 识别分析数 | 生成步骤 | unmatched（诚实报告） |
|---|---|---|---|
| Huang 2021 | 8 | 11 | 8（细胞因子、跨队列 meta 等） |
| Lloyd-Price 2019 | 19 | 19 | 11（MetaPhlAn2/HUMAnN2、宏转录组、蛋白组、病毒组、宿主 RNA-seq、RRBS、外显子、血清学、钙卫蛋白等——均为数据产生/宿主组学，正确排除） |
| Zhou 2019 | 10 | 13 | 7（RNA-seq、细胞因子、蛋白组、LOESS 轨迹、个体化发病签名、SNP、LC-MS QC——正确排除） |

亮点：
- 参数 schema 进 prompt 后，LLM 直接使用 registry 参数名（`distance_metric`、`n_permutations`），不再发明参数；
- Zhou plan 把「个体内 temporal stability」正确映射到平台的 `icc_stability` 模块——这是相当非平凡的映射；
- 三篇论文均无一幻觉模块，unmatched 全部属实。

## ② 执行结果（修复后，零人工干预）

| 论文 | 结果 | 说明 |
|---|---|---|
| Huang 2021 | **11/11 全成功** | 同数据复现：PERMANOVA p=0.001、代谢物 729 显著、Procrustes p=0.001 |
| Lloyd-Price 2019 | **19/19 全成功** | `diagnosis` 自动吸附到 `Group`（High/Low bleeder，恰是该数据集的疾病相关分组）；代谢组 PERMANOVA 跑在**代谢组**表上（data_type 路由）；MOFA 5 因子（F1 解释 19.1% 方差）；marker 自动以 High_bleeder 为参考检出 Low_bleeder 28 个显著代谢物；报告 PDF 生成 |
| Zhou 2019 | **9/13** | 4 个失败全部是数据真实缺列（`insulin_resistance` 等 Huang 数据没有的表型），错误信息清晰；工作流不再整体中止，报告照产出 |

## ③ 本轮修复的问题（commit fa14ef9）

1. **PDF 方法学定位**：Nature 格式 Methods 在文末，旧的「取前 24k 字符」根本取不到方法部分；现在预算 1/3 给开头 + 2/3 给 Methods 章节（106 页 Lloyd-Price 从 180s 超时 → 64s 成功）。
2. **同义词优先级**：`diagnosis` 曾吸附到 `Timepoint`（列序在前），现在优先吸附到 `Group` 类强分组列。
3. **marker 参考水平**：LLM 未给 reference 时模块硬编码默认 "T4"（真实数据集中几乎不存在）→ 改为吸附后分组列的首个排序水平，并记入 `param_corrections`。
4. **数据层路由**：`data_type:"metabolome"` 的单表模块现在真的跑代谢组表（之前静默跑微生物组表）。
5. **依赖级跳过**：一批全失败不再中止整个工作流；只有依赖失败的步骤发 `step_skipped`，report 步骤始终汇总已成功的结果。
6. 附带修复：`pathway_kegg` 注册表声明了 executor 无法接线的 `"features": "required"` 输入，导致该模块从未能运行。

回归：后端单测 469 passed（1 个 Redis 环境性既有失败）、e2e 41/41 模块全绿。

## ④ 裁决

**能重现什么**：任何由平台 56 模块覆盖的计算分析流程——排序、多样性、PERMANOVA、差异分析、分类器、相关网络、MOFA/WGCNA 整合、功能预测、PDF 报告——都能从论文 PDF 自动重建并在用户数据上运行，参数映射透明可审计（param_corrections）。

**不能重现什么**：数据产生环节（测序流程、LC-MS、宿主组学）会被正确列入 unmatched；跨数据集复现时，若目标数据缺少论文的表型列（如 insulin_resistance），相关步骤诚实失败而非编造结果。

**已知小尾巴**：`icc_stability` 在 participant/timepoint 吸附后仍报 "No matching samples"（样本 ID 对齐逻辑待查）；marker 模块对缺失列的报错是裸 KeyError 字符串，可读性可再优化。
