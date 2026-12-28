# Supplementary Tables (generated from frozen evidence; do not edit)

## Table S1. The module library as the planner evaluation read it (66 modules at software commit 5d5039b): description, required inputs and implementation provenance; the shipped registry is the later table of the same name with 80 modules

**Table S1. The Meta2bAnalyst module library (n = 66).**
Every module carries a typed registry specification (inputs, parameter schema, outputs, statistical constraints) that drives planning, validation, and the interface; a module is plannable only when both its specification and executor binding exist. Implementation provenance distinguishes modules that invoke the original R package through the embedded-R (rpy2) bridge from pure-Python re-implementations of named methods and native implementations.

**Preprocessing and data quality** (6)

| Module | Description | Required inputs | Implementation |
|---|---|---|---|
| `batch_correction` | ComBat-seq/ComBat/MMUPHin batch effect correction with biological covariate preservation. | data + metadata | R package (bridge) |
| `data_validator` | Validate data format, check dimensions, detect missing values, verify sample-metabolite alignment. | any | Native |
| `imputation` | KNN/random forest/QRILC/half-min/min missing value imputation for MNAR and MAR. | data | R package (bridge) |
| `normalization` | Unified normalization entry: TSS/CSS/CLR/ILR/TMM/Rarefaction for microbiome.; z-score/Pareto/Quantile/Sum/log1p for metabolome. | data | Python implementation |
| `outlier_detection` | Aitchison distance / Mahalanobis PCA / Isolation Forest / Cook's distance outlier detection. | data | Python implementation |
| `power_analysis` | Sample-size / power analysis for a two-group design (teaching support, Gao 2026 RCT): Cohen's d + alpha + target power -> required n per group via statsmodels, or d derived from uploaded pilot data.; ships a power-vs-cohort curve. | any | Python implementation |

**Individual-omics analysis** (23)

| Module | Description | Required inputs | Implementation |
|---|---|---|---|
| `anosim` | Analysis of Similarities to test whether groups differ in community composition. | microbiome + metadata | Python implementation |
| `dmi` | DMI (Degree of Microbial Individuality): Quantify per-taxon individual specificity from longitudinal paired distances. | microbiome + metadata | Python implementation |
| `dysbiosis_index` | Microbial Dysbiosis index (MD-index): screens case-enriched vs case-depleted features (Mann-Whitney), then computes per-sample log ratio of enriched to depleted relative abundance. | microbiome + metadata | Python implementation |
| `enterotype` | Enterotype clustering (PAM/K-means on Jaccard, Bray-Curtis or Jensen-Shannon distances) with PCoA visualisation.; optional automatic k by Calinski-Harabasz scan (Gao 2026 protocol) and medoid-based new-sample assignment protocol. | microbiome | Python implementation |
| `functional_prediction` | PICRUSt2 functional prediction from 16S rRNA gene sequencing data. | microbiome | Python implementation |
| `icc_stability` | Intraclass Correlation Coefficient for microbiome temporal stability: decomposes variance into between-subject and within-subject components. | microbiome + metadata | Python implementation |
| `metabolome_alpha` | Alpha diversity analysis for metabolome (metabolite richness, Shannon, Simpson, Pielou). | metabolome | Python implementation |
| `metabolome_pca` | Principal Component Analysis of metabolite intensities with z-score, log, or CLR transformation. | metabolome | Python implementation |
| `microbiome_alpha` | Alpha diversity analysis for microbiome (richness, Shannon, Simpson, Pielou, inverse Simpson). | microbiome | Native |
| `microbiome_nmds` | Non-metric Multidimensional Scaling for microbiome community structure. | microbiome | Python implementation |
| `microbiome_pcoa` | Principal Coordinate Analysis of microbiome composition using Bray-Curtis or UniFrac distances. | microbiome | Python implementation |
| `network_sparcc` | SparCC correlation network for microbiome taxa, accounting for compositional effects. | microbiome | Python implementation |
| `opls_da` | OPLS-DA for two-group supervised discrimination: predictive + Y-orthogonal components, k-fold R2Y/Q2Y, permutation test, VIP and S-plot. | metabolome + metadata | Python implementation |
| `pathway_kegg` | KEGG pathway enrichment analysis for differentially abundant features. | microbiome | Python implementation |
| `permanova` | Permutational Multivariate Analysis of Variance to test metadata effects on community/metabolic composition. | data + metadata | Python implementation |
| `permanova_strata` | PERMANOVA with strata for paired or block designs (adonis2), supporting multiple covariates. | data + metadata | R package (bridge) |
| `source_tracking` | Source tracking (FEAST-style NNLS/EM) estimating source contributions to sink samples. | microbiome | Python implementation |
| `spiec_easi` | SPIEC-EASI: Sparse Inverse Covariance Estimation for ecological association inference (CLR + glasso/MB + StARS). | microbiome | R package (bridge) |
| `strain_analyzer` | Strain-level profiling for a target species from Strain2bScan output (ANI/coverage filtered). | microbiome | Native |
| `tsne` | t-SNE dimensionality reduction for visualization. | data | Python implementation |
| `umap` | UMAP dimensionality reduction for visualization. | data | Python implementation |
| `unifrac` | UniFrac-style phylogenetic diversity (DISCLOSED APPROXIMATION: distances computed on a simulated feature dendrogram because no phylogeny input is accepted in v1): weighted/unweighted UniFrac-formula distances, Faith's-PD analogue, NMDS and PERMANOVA. | microbiome | Approximation (disclosed) |
| `wgcna` | WGCNA-style co-occurrence module detection with module-trait correlation. | data | Python implementation |

**Differential abundance and marker discovery** (10)

| Module | Description | Required inputs | Implementation |
|---|---|---|---|
| `aldex2` | ALDEx2-style differential abundance: CLR transform + Welch t-test / Mann-Whitney / Kruskal-Wallis with effect sizes. | microbiome + metadata | Python implementation |
| `ancom_bc` | ANCOM-BC: bias-corrected differential abundance with covariate adjustment and multi-group support. | microbiome + metadata | R package (bridge) |
| `differential_prevalence` | Group difference in feature PREVALENCE (detected vs not-detected): conjugate beta-binomial posterior (Jeffreys prior) per group, Monte-Carlo posterior of the between-group difference with median/95% CrI and BH-FDR.; DiPPER-style pure-Python implementation. | data + metadata | Python implementation |
| `maaslin3` | MaAsLin3-style multivariate association analysis with mixed-effects models.; joint abundance and prevalence (logistic presence/absence) families with per-family BH-FDR (pure-Python implementation, not the R biobakery package). | microbiome + metadata | Python implementation |
| `metabolite_class_enrichment` | Chemical-class over-representation among significant metabolites: hypergeometric test + BH-FDR + fold enrichment against the experiment's detected universe, classes from rule-based + curated annotation of chemical names (HMDB-superclass vocabulary), annotation coverage always disclosed. | metabolome + metadata | Native |
| `metabolome_marker` | Differential metabolite analysis using log1p transformation + Welch t-test. | metabolome + metadata | Native |
| `microbiome_marker` | Differential abundance analysis for microbiome using CLR transformation + Wilcoxon rank-sum test (compositionally appropriate). | microbiome + metadata | Native |
| `paired_differential_test` | Paired differential abundance test for before-after or matched designs (Wilcoxon signed-rank or ALDEx2). | microbiome + metadata | R package (bridge) |
| `random_forest` | Random Forest classification with feature importance to identify discriminative taxa/features. | microbiome + metadata | Python implementation |
| `songbird` | Songbird-style multinomial regression differential abundance with rank-based feature comparisons. | microbiome + metadata | Python implementation |

**Multi-omics integration and causal analysis** (20)

| Module | Description | Required inputs | Implementation |
|---|---|---|---|
| `bidirectional_mediation` | Bidirectional mediation screen between two omics layers and an outcome: Spearman triplet pre-screen, OLS a*b indirect effect with bootstrap CI in both directions, BH-FDR + CI-excludes-0 significance, Sankey of top forward paths. | microbiome + metabolome + metadata | Python implementation |
| `causal_effect` | Causal effect estimation (ATE) of a binary exposure on a numeric outcome via stabilized IPTW: logistic propensity model, truncation-disclosed stabilized weights, weighted-MSM outcome stage (WLS/HC1, or subject-clustered sandwich SEs for longitudinal repeated measures), covariate-balance (SMD Love-plot) and propensity-overlap diagnostics, mandatory ignorability/positivity/SUTVA disclosure. | metadata | Python implementation |
| `cross_correlation` | Spearman rank correlation between bacterial genera and metabolites. | microbiome + metabolome | Native |
| `cross_omics_gbdt` | Per-target GBDT/LASSO predictive screen with nested CV, in-fold Spearman feature pre-selection, bootstrap R2 distribution with 95% CI and feature reproducibility - identifies which microbial features carry cross-omics associations. | microbiome + metabolome | Python implementation |
| `cross_site_concordance` | Find features disease-associated in the SAME direction across multiple body sites/omics layers (per-layer Mann-Whitney + FDR, concordance = significant in >= min_sites layers with same sign). | microbiome + metadata | Native |
| `cross_site_network` | Spearman correlation network between each body site's features and target omics features, with hub detection (degree/betweenness) and shared-target identification across sites. | microbiome + metabolome + metadata | Python implementation |
| `cross_site_permanova` | Distance-based variance estimation: per-site microbiome explanatory power (cumulative R2) over a target omics layer, via univariate feature PERMANOVA screen + multivariable model (adonis2-style). | microbiome + metabolome + metadata | Python implementation |
| `diablo` | DIABLO-style supervised integration (sparse PLS-DA) discriminating groups from combined omics blocks. | microbiome + metabolome + metadata | Python implementation |
| `gbdt_interaction` | Cross-layer interaction GBDT (Zhang 2026 'GBDT with interaction factors'): builds product interaction features between two feature layers inside each training fold (variance pre-selection + Spearman-correlated pairs only), then decomposes per-target predictive contribution into layer-A-only / layer-B-only / interaction groups via permutation importance over repeated CV with CIs. | microbiome + metabolome | Python implementation |
| `mantel_test` | Mantel test to correlate microbiome and metabolome distance matrices. | microbiome + metabolome | Python implementation |
| `mefisto` | MEFISTO: Spatiotemporal extension of MOFA+ for longitudinal multi-omics with continuous covariates. | microbiome + metabolome + metadata | R package (bridge) |
| `metabolic_contribution` | MIMOSA2-STYLE microbial metabolic contribution (v1 approximation): curated source-documented capacity model (KO entries where annotation is solid, genus-level priors otherwise) folded with the community profile into per-metabolite contribution potential, tested against the measured metabolome (Spearman + BH-FDR) with per-taxon attribution.; NOT genome-scale modeling (no FBA/AGORA2). | microbiome | Approximation (disclosed) |
| `mmvec` | mmvec: Neural network estimation of microbe-metabolite conditional co-occurrence probabilities. | microbiome + metabolome | Python implementation |
| `mofa` | MOFA+ style multi-omics factor analysis extracting latent factors shared across microbiome and metabolome. | microbiome + metabolome | Python implementation |
| `o2pls` | O2PLS to separate joint variation (shared) from orthogonal variation (unique to each omics) and residual noise. | microbiome + metabolome | Python implementation |
| `procrustes` | Procrustes analysis to align and compare microbiome and metabolome ordinations. | microbiome + metabolome | Python implementation |
| `rda` | Redundancy Analysis to model metabolome as a linear function of microbiome composition. | microbiome + metabolome | Python implementation |
| `rgcca` | Regularized Generalized CCA for >2 omics blocks with design matrix and sparse variable selection. | microbiome + metabolome | R package (bridge) |
| `sparse_cca` | Sparse Canonical Correlation Analysis to find sparse linear combinations of taxa and metabolites maximizing cross-correlation. | microbiome + metabolome | Python implementation |
| `spatial_gradient` | Distance-decay curves, Mantel correlograms, and gradient forest for anatomical site gradients. | microbiome + metadata | Python implementation |

**Visualization and reporting** (7)

| Module | Description | Required inputs | Implementation |
|---|---|---|---|
| `envfit` | Environmental vector fitting on a Bray-Curtis PCoA (vegan::envfit-style): per numeric metadata variable the multiple-R2 on the ordination coordinates with permutation p-values, categorical factors as level centroids, significant vectors drawn as overlay arrows. | data + metadata | Python implementation |
| `heatmap` | Clustered heatmap of the top variable features across samples. | microbiome | Native |
| `rarefaction` | Rarefaction curves to assess sequencing depth sufficiency per sample or group. | microbiome | Python implementation |
| `report_generator` | Combine all analysis results into a unified PDF or HTML report with figures and tables. | results | Native |
| `taxonomy_bar` | Stacked bar chart of community composition at phylum/genus/species level. | microbiome | Python implementation |
| `upset` | UpSet plot of feature-set intersections across groups (shared vs group-specific prevalent features). | microbiome + metadata | Python implementation |
| `volcano` | Volcano plot of differential abundance (effect size vs significance) from marker discovery. | data + metadata | Native |

*Full specifications (parameter schemas and statistical constraints for every module) are distributed with the source (`backend/app/agent/module_registry.py`); the frozen dump and the executor dispatch map used here are `results/module_registry_dump.json` and `results/module_service_map.json`.*

## Table S2. Development benchmark: the 50 requests with reference sets and session contexts

| ID | Lang | Tier | Query | Reference modules / expected | Session |
|------|------|------|------|------|-----------------------------------|
| L01 | zh | low | 对菌群做alpha多样性分析 | microbiome_alpha | files=['microbiome_abundance.tsv', 'sample_metadata.tsv']; available_data=microbiome_only |
| L02 | en | low | Compute alpha diversity for the microbiome | microbiome_alpha | files=['microbiome_abundance.tsv', 'sample_metadata.tsv']; available_data=microbiome_only |
| L03 | zh | low | 画一个PCoA看样本分组 | microbiome_pcoa | files=['microbiome_abundance.tsv', 'sample_metadata.tsv']; available_data=microbiome_only |
| L04 | zh | low | 做稀释曲线rarefaction | rarefaction | files=['microbiome_abundance.tsv', 'sample_metadata.tsv']; available_data=microbiome_only |
| L05 | zh | low | 计算UniFrac距离矩阵 | unifrac | files=['microbiome_abundance.tsv', 'sample_metadata.tsv']; available_data=microbiome_only |
| L06 | zh | low | 对代谢组做PCA降维 | metabolome_pca | files=['metabolome_abundance.csv', 'sample_metadata.csv']; available_data=metabolome_only |
| L07 | zh | low | 计算每个样本的代谢物丰富度指数 | metabolome_alpha | files=['metabolome_abundance.csv', 'sample_metadata.csv']; available_data=metabolome_only |
| L08 | zh | low | 比较两组之间的菌群差异 | microbiome_marker | files=['microbiome_abundance.tsv', 'sample_metadata.tsv']; available_data=microbiome_only |
| L09 | zh | low | 画物种丰度热图 | heatmap | files=['microbiome_abundance.tsv', 'sample_metadata.tsv']; available_data=microbiome_only |
| L10 | zh | low | 用SparCC构建微生物共现网络 | network_sparcc | files=['microbiome_abundance.tsv', 'sample_metadata.tsv']; available_data=microbiome_only |
| L11 | zh | low | 做肠型分型enterotype分析 | enterotype | files=['microbiome_abundance.tsv', 'sample_metadata.tsv']; available_data=microbiome_only |
| M01 | zh | mid | 比较两组菌群差异并做alpha多样性分析 | microbiome_marker, microbiome_alpha | files=['microbiome_abundance.tsv', 'sample_metadata.tsv']; available_data=microbiome_only |
| M02 | zh | mid | 做PCoA并用PERMANOVA检验分组显著性 | microbiome_pcoa, permanova | files=['microbiome_abundance.tsv', 'sample_metadata.tsv']; available_data=microbiome_only |
| M03 | zh | mid | 组间beta多样性距离做PERMANOVA检验 | permanova | files=['microbiome_abundance.tsv', 'sample_metadata.tsv']; available_data=microbiome_only |
| M04 | zh | refusal | 做LEfSe分析找生物标志物 | refusal (no plan) | files=['microbiome_abundance.tsv', 'sample_metadata.tsv']; available_data=microbiome_only |
| M05 | zh | mid | 用ANCOM-BC做差异丰度分析 | ancom_bc | files=['microbiome_abundance.tsv', 'sample_metadata.tsv']; available_data=microbiome_only |
| M06 | zh | mid | 用MaAsLin3做多变量关联分析 | maaslin3 | files=['microbiome_abundance.tsv', 'sample_metadata.tsv']; available_data=microbiome_only |
| M07 | zh | mid | 用ALDEx2做差异分析 | aldex2 | files=['microbiome_abundance.tsv', 'sample_metadata.tsv']; available_data=microbiome_only |
| M08 | zh | mid | 对不同批次的数据做批次效应校正 | batch_correction | files=['microbiome_abundance.tsv', 'sample_metadata.tsv']; available_data=microbiome_only |
| M09 | zh | mid | 配对样本前后差异检验 | paired_differential_test | files=['microbiome_abundance.tsv', 'sample_metadata.tsv']; available_data=microbiome_only |
| M10 | zh | mid | 用SPIEC-EASI构建菌群网络 | spiec_easi | files=['microbiome_abundance.tsv', 'sample_metadata.tsv']; available_data=microbiome_only |
| M11 | zh | mid | 做OPLS-DA筛选差异代谢物 | opls_da | files=['metabolome_abundance.csv', 'sample_metadata.csv']; available_data=metabolome_only |
| M12 | zh | mid | 两组差异代谢物分析并画火山图 | metabolome_marker, volcano | files=['metabolome_abundance.csv', 'sample_metadata.csv']; available_data=metabolome_only |
| M13 | zh | mid | 检测代谢组数据中的异常样本 | outlier_detection | files=['metabolome_abundance.csv', 'sample_metadata.csv']; available_data=metabolome_only |
| M14 | zh | mid | 用FEAST做菌群溯源分析 | source_tracking | files=['microbiome_abundance.tsv', 'sample_metadata.tsv']; available_data=microbiome_only |
| M15 | zh | mid | 用PICRUSt2做功能预测 | functional_prediction | files=['microbiome_abundance.tsv', 'sample_metadata.tsv']; available_data=microbiome_only |
| M16 | zh | mid | 计算菌群失调指数MD-index | dysbiosis_index | files=['microbiome_abundance.tsv', 'sample_metadata.tsv']; available_data=microbiome_only |
| M17 | en | mid | Build an NMDS ordination of the community data | microbiome_nmds | files=['microbiome_abundance.tsv', 'sample_metadata.tsv']; available_data=microbiome_only |
| H01 | zh | high | 分析菌群与代谢物的关联 | cross_correlation | files=['microbiome_abundance.tsv', 'metabolome_abundance.csv', 'sample_metadata.tsv']; available_data=None |
| H02 | zh | high | 用mmvec分析微生物与代谢物的条件共存关系 | mmvec | files=['microbiome_abundance.tsv', 'metabolome_abundance.csv', 'sample_metadata.tsv']; available_data=None |
| H03 | zh | high | 做MOFA多组学因子分析 | mofa | files=['microbiome_abundance.tsv', 'metabolome_abundance.csv', 'sample_metadata.tsv']; available_data=None |
| H04 | zh | high | 用DIABLO做多组学整合分类 | diablo | files=['microbiome_abundance.tsv', 'metabolome_abundance.csv', 'sample_metadata.tsv']; available_data=None |
| H05 | zh | high | 用sparse CCA分析两组学关联 | sparse_cca | files=['microbiome_abundance.tsv', 'metabolome_abundance.csv', 'sample_metadata.tsv']; available_data=None |
| H06 | zh | high | 做O2PLS双向整合分析 | o2pls | files=['microbiome_abundance.tsv', 'metabolome_abundance.csv', 'sample_metadata.tsv']; available_data=None |
| H07 | zh | high | 用RGCCA做典型关联分析 | rgcca | files=['microbiome_abundance.tsv', 'metabolome_abundance.csv', 'sample_metadata.tsv']; available_data=None |
| H08 | zh | high | 做中介分析：菌群通过代谢物影响表型 | bidirectional_mediation | files=['microbiome_abundance.tsv', 'metabolome_abundance.csv', 'sample_metadata.tsv']; available_data=None |
| H09 | zh | high | 用GBDT建模菌群对代谢物的预测 | cross_omics_gbdt | files=['microbiome_abundance.tsv', 'metabolome_abundance.csv', 'sample_metadata.tsv']; available_data=None |
| H10 | zh | high | 分析菌群与代谢物的交互作用GBDT协同效应 | gbdt_interaction | files=['microbiome_abundance.tsv', 'metabolome_abundance.csv', 'sample_metadata.tsv']; available_data=None |
| H11 | zh | high | Mantel检验菌群距离与代谢组距离的相关 | mantel_test | files=['microbiome_abundance.tsv', 'metabolome_abundance.csv', 'sample_metadata.tsv']; available_data=None |
| H12 | zh | high | Procrustes分析比较两个组学排序一致性 | procrustes | files=['microbiome_abundance.tsv', 'metabolome_abundance.csv', 'sample_metadata.tsv']; available_data=None |
| H13 | zh | high | WGCNA代谢物共表达模块分析 | wgcna | files=['metabolome_abundance.csv', 'sample_metadata.csv']; available_data=metabolome_only |
| H14 | zh | high | 用MEFISTO做跨组学时空因子分解 | mefisto | files=['microbiome_abundance.tsv', 'metabolome_abundance.csv', 'sample_metadata.tsv']; available_data=None |
| H15 | zh | high | 纵向随访数据做菌群稳定性ICC分析 | icc_stability | files=['microbiome_abundance.tsv', 'sample_metadata.tsv']; available_data=microbiome_only |
| H16 | zh | high | 按受试者做分层PERMANOVA | permanova_strata | files=['microbiome_abundance.tsv', 'sample_metadata.tsv']; available_data=microbiome_only |
| H17 | zh | high | 估计处理对结局的因果效应IPTW加权 | causal_effect | files=['microbiome_abundance.tsv', 'metabolome_abundance.csv', 'sample_metadata.tsv']; available_data=None |
| H18 | zh | high | 做RDA环境因子约束排序 | rda | files=['microbiome_abundance.tsv', 'metabolome_abundance.csv', 'sample_metadata.tsv']; available_data=None |
| H19 | en | high | Run a strain-level analysis of the dominant species | strain_analyzer | files=['microbiome_abundance.tsv', 'sample_metadata.tsv']; available_data=microbiome_only |
| R01 | zh | refusal | 比较两组之间的菌群差异 | refusal (no plan) | files=['sample_metadata.tsv']; available_data=None |
| R02 | zh | refusal | 帮我全面分析一下这批数据 | refusal (no plan) | files=[]; available_data=None |
| R03 | zh | refusal | 用DESeq2做差异丰度分析 | refusal (no plan) | files=['microbiome_abundance.tsv', 'sample_metadata.tsv']; available_data=microbiome_only |

## Table S3. Development benchmark: per-item outcome of the planner configurations

| Item | rule | diff | production | diff | llm-only | diff |
|------|------|------|------|------|------|------|
| L01 | = |  | = |  | = |  |
| L02 | = |  | = |  | = |  |
| L03 | = |  | = |  | = |  |
| L04 | = |  | = |  | = |  |
| L05 | = |  | = |  | = |  |
| L06 | = |  | = |  | = |  |
| L07 | = |  | = |  | = |  |
| L08 | = |  | = |  | ≠ | +anosim,heatmap,microbiome_alpha,microbiome_pcoa,permanova,taxonomy_bar,volcano |
| L09 | = |  | = |  | = |  |
| L10 | = |  | = |  | = |  |
| L11 | = |  | = |  | = |  |
| M01 | = |  | = |  | ≠ | +heatmap,microbiome_pcoa,volcano |
| M02 | = |  | = |  | = |  |
| M03 | = |  | = |  | = |  |
| M04 | refusal ✓ |  | refusal ✓ |  | refusal ✓ |  |
| M05 | = |  | = |  | = |  |
| M06 | = |  | = |  | = |  |
| M07 | = |  | = |  | = |  |
| M08 | = |  | = |  | = |  |
| M09 | = |  | = |  | ≠ | +heatmap,volcano |
| M10 | = |  | = |  | = |  |
| M11 | = |  | = |  | ≠ | +heatmap,volcano |
| M12 | = |  | = |  | = |  |
| M13 | = |  | = |  | ≠ | +heatmap |
| M14 | = |  | = |  | = |  |
| M15 | = |  | = |  | = |  |
| M16 | = |  | = |  | = |  |
| M17 | = |  | = |  | = |  |
| H01 | = |  | = |  | ≠ | +mantel_test,metabolome_pca,microbiome_pcoa,mofa,o2pls,procrustes,sparse_cca |
| H02 | = |  | = |  | = |  |
| H03 | = |  | = |  | = |  |
| H04 | = |  | = |  | ≠ | +heatmap |
| H05 | = |  | = |  | = |  |
| H06 | = |  | = |  | = |  |
| H07 | = |  | = |  | = |  |
| H08 | = |  | = |  | = |  |
| H09 | = |  | = |  | = |  |
| H10 | = |  | = |  | ≠ | +cross_correlation,cross_omics_gbdt,heatmap,outlier_detection |
| H11 | = |  | = |  | = |  |
| H12 | = |  | = |  | ≠ | +metabolome_pca,microbiome_pcoa |
| H13 | = |  | = |  | ≠ | +heatmap,outlier_detection |
| H14 | = |  | = |  | = |  |
| H15 | = |  | = |  | = |  |
| H16 | = |  | = |  | = |  |
| H17 | = |  | = |  | = |  |
| H18 | = |  | = |  | = |  |
| H19 | = |  | = |  | ≠ | +microbiome_alpha,taxonomy_bar |
| R01 | refusal ✓ |  | refusal ✓ |  | refusal ✗ |  |
| R02 | refusal ✓ |  | refusal ✓ |  | refusal ✗ |  |
| R03 | refusal ✓ |  | refusal ✓ |  | refusal ✓ |  |

## Table S4. Development benchmark: aggregates of every configuration, with Wilson 95% intervals

| Mode | n | exact | exact 95% CI | macro P | macro R | macro F1 | micro P | micro R | micro F1 | refusals |
|------|------|------|------|------|------|------|------|------|------|------|
| rule_final | 46 | 46/46 | 0.923–1.000 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 4/4 |
| production_final | 46 | 46/46 | 0.923–1.000 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 4/4 |
| llm_only_glm47 | 46 | 35/46 | 0.621–0.861 | 0.8373 | 1.0 | 0.8735 | 0.5976 | 1.0 | 0.7481 | 2/4 |

The language-model planner with the session context is added below the table as first measured (prompt v0, one run).

| Configuration | Requests planned exactly (of 46) | Requests correctly refused (of 4) |
|---|---|---|
| Rule planner, tuned on these requests | 46 | 4 |
| Language-model planner, prompt v0, with the session context | 45 | 4 |

## Table S5. The request sets: composition

A session file is a file-name preset of the platform session (the uploaded files) a request assumes; elsewhere a platform session is a user's uploaded data and an agent session an isolated language-model session under a written brief. Second labels are the labels agreed by two independent sessions (25).

| Set | Requests | Sources | To plan (first labels) | To refuse (first labels) | To plan / to refuse (second labels) | English | Chinese | Microbiome-only | Metabolome-only | Two-omics | No data | Modules referenced |
|------|------|------|------|------|------|------|------|------|------|------|------|------------------------------------------------------------|
| A | 23 | 7 | 18 | 5 | 9 / 11 | 16 | 7 | 16 | 3 | 4 | 0 | ancom_bc, cross_correlation, enterotype, functional_prediction, maaslin3, metabolic_contribution, metabolite_class_enrichment, metabolome_marker, microbiome_alpha, microbiome_marker, microbiome_pcoa, mmvec, opls_da, pathway_kegg, permanova, random_forest, rarefaction, unifrac |
| B | 86 | 6 | 40 | 46 | 14 / 68 | 43 | 43 | 41 | 0 | 41 | 4 | cross_correlation, envfit, functional_prediction, heatmap, maaslin3, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, normalization, opls_da, pathway_kegg, permanova, strain_analyzer, taxonomy_bar, unifrac, upset, volcano |
| C | 35 | 4 | 12 | 23 | 7 / 26 | 17 | 18 | 29 | 4 | 1 | 1 | aldex2, anosim, cross_correlation, mantel_test, metabolome_pca, microbiome_alpha, microbiome_pcoa, network_sparcc, normalization |
| D | 76 | 4 | 18 | 58 | 15 / 58 | 38 | 38 | 54 | 0 | 22 | 0 | heatmap, microbiome_alpha, microbiome_marker, microbiome_pcoa, normalization, permanova, power_analysis, rarefaction, unifrac |
| E | 70 | 4 | 15 | 55 | 11 / 57 | 35 | 35 | 28 | 12 | 30 | 0 | aldex2, cross_correlation, diablo, heatmap, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_pcoa, normalization, permanova |
| F | 91 | 4 | 36 | 55 | 36 / 51 | 45 | 46 | 0 | 14 | 77 | 0 | aldex2, cross_correlation, heatmap, imputation, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_nmds, microbiome_pcoa, normalization, opls_da, paired_differential_test, pathway_kegg, permanova, random_forest, rarefaction, unifrac, volcano |
| G | 42 | 4 | 15 | 27 | 13 / 29 | 22 | 20 | 10 | 17 | 15 | 0 | aldex2, imputation, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_pcoa, normalization, opls_da, outlier_detection, permanova, random_forest, volcano |
| H | 67 | 4 | 17 | 50 | 14 / 52 | 33 | 34 | 17 | 0 | 50 | 0 | cross_correlation, functional_prediction, heatmap, imputation, metabolome_marker, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, normalization, pathway_kegg, permanova, rarefaction |

## Table S6. How each request set was authored, in the words of its item file

| Set | Author | Papers chosen by | Record of the item file |
|------|------|---------------------|------------------------------------------------------------|
| A | working session | development working session; source texts not kept | Held-out planning-accuracy benchmark (round 15, 2026-12-13). Items are derived from the Methods sections of published studies that were NOT used to author or tune the 50-request development benchmark: Moving Pictures (Caporaso et al. 2011, Genome Biol), EMP release 1 (Thompson et al. 2017, Nature), American Gut Project (McDonald et al. 2018, mSystems), Thomas et al. 2019 (Nat Med, CRC shotgun), Li et al. 2025 (Front Microbiol, osteosarcoma microbiome-metabolome), Cosma et al. 2025/2026 (PLoS ONE, cross-omics prediction), plus two method-name-anchored cross-omics requests whose method provenance is a 2025 field review (PMC12010094). Each item records the verbatim source sentence (or its faithful translation into the query language). Reference module sets contain exactly the modules the query names; refusal items name analyses that are genuinely outside the platform (absent module or absen |
| B | isolated session | prescribed searches given in the session's brief (53) | Held-out benchmark B. Authored 2026-12-14 by an isolated agent session that was given only the module catalogue and the source papers (blind to the platform's planner internals and to all earlier benchmark items and results). Procedure: the six prescribed web searches were run in order (searches 2 and 6 needed one rephrased retry because the first result lists contained only reviews or methods-development papers); for each search the first open-access primary research article with PMC/Europe PMC full text and a Methods section containing at least four analysis steps was taken, giving six papers (P1 Liu 2025, P2 Aya 2025, P3 Vogel 2025, P4 Xie 2023, P5 Nishimoto 2023, P6 Azaroual 2022; the year tokens in the queries acted only as search hints). For each paper the Methods were read and every distinct statistical/bioinformatic step downstream of sequencing or data acquisition was enumerated |
| C | isolated session | prescribed searches given in the session's brief (53) | Held-out set C. Authored 2026-12-14 by an isolated agent session given only the module catalogue and the source papers (blind to the platform's planner and to all earlier benchmark items and results). Procedure: five prescribed WebSearch queries were run in order (saliva/plaque oral microbiome; soil rhizosphere; metabolomics + gut microbiome; skin microbiome; marine microbial community), taking the first open-access primary research article with a PMC full text and a Methods section containing at least 5 distinct statistical/bioinformatic steps from each search; searches 1, 2, 4 and 5 were rate-limited on the first attempt and repeated, search 3 was repeated with a rephrased query, and the search-5 paper was not needed because four papers had already qualified, so the resulting papers are an oral salivary 16S machine-learning study (P1), a tobacco rhizosphere 16S/ITS study (P2), a fecal  |
| D | isolated session | prescribed searches given in the session's brief (53) | Authored 2026-12-14 by an isolated session given only the module catalogue (heldout_b_module_catalogue.txt) and the source papers; no planner code, configuration or earlier benchmark set was opened. Procedure: the five prescribed searches were run in order with the web-search tool and the first open-access primary research article with a PMC full text and at least five distinct statistical/bioinformatic steps in its Methods was taken from each. Searches actually run: (1) 'rumen cattle gut microbiome 16S rRNA research article PMC' -> P1, McGovern et al. 2018, PMC6097346; (2) 'freshwater lake microbial community 16S rRNA diversity research article PMC' -> P2, Nakatsu et al. 2019, PMC6527805; (3) 'gut microbiome targeted metabolomics intervention trial research article PMC' returned only reviews and non-PMC pages, so it was rephrased once as 'randomized controlled trial fecal 16S rRNA seque |
| E | isolated session | prescribed searches given in the session's brief (53) | Authored 2026-12-14 by an isolated session that was given only the module catalogue and the source papers (it saw no planner code, prompts or earlier benchmark sets). Procedure: the four prescribed web searches were run once each, in order (coral microbiome 16S rRNA; serum untargeted LC-MS metabolomics biomarkers case-control; gut microbiome and serum metabolomics cohort; wastewater activated sludge 16S rRNA). For each search the result list was walked downwards to the first open-access primary research article with a PMC full text and at least five distinct statistical or bioinformatic steps in its Methods: search 1 qualified on its second hit (the first hit is a review and has no Methods section), search 2 on its first hit, search 3 on its second hit (the first hit reports serum metabolomics only, with no 16S or shotgun layer; the second result linked to a publisher page, so its PMC re |
| F | isolated session | prescribed searches, fixed in a committed brief | Authored 2026-12-14 by an isolated session that received only the module catalogue, the reference rule and the four prescribed searches. Each search was run once through the Europe PMC REST API (sorted by publication date, most recent first) and the result list was walked downwards to the first qualifying paper: search 1 qualified at rank 2 (1 result skipped: review); search 2 qualified at rank 11 (10 skipped: 1 already taken as P1 and carrying a microbiome layer, 3 further papers carrying a microbiome layer, 5 judged not to be metabolomics studies because metabolomics was only an auxiliary assay in a study of another kind, 1 with no Methods section in the JATS full text); search 3 qualified at rank 2 (1 skipped: the paper already taken as P1); search 4 qualified at rank 7 (6 skipped: 5 reviews, 1 whose JATS Methods contain no analysis steps because they are delegated to supporting infor |
| G | isolated session | prescribed searches, fixed in a committed brief | Preregistered 2026-12-14 (brief committed before authoring, written by an isolated session given only the platform scope, the Europe PMC query syntax and earlier sets' paper list); items authored 2026-12-16 by an independent session given only the module catalogue, the reference rule (RULE.md) and the four prescribed searches. Procedure: each search was run exactly once against the Europe PMC REST API (resultType=lite, pageSize=100, sort=P_PDATE_D desc) and the list was walked downwards to the first qualifying paper: search 1 qualified at rank 7 (6 skipped: 1 with no retrievable JATS full text, 4 animal-model papers failing the human-sample layer requirement, 1 review); search 2 qualified at rank 4 (3 skipped: reviews); search 3 qualified at rank 6 (5 skipped for the layer requirement: 4 animal- or cell-model papers without a human biofluid layer, 1 targeted-only metabolomics paper); sea |
| H | isolated session | prescribed searches, fixed in a committed brief | Authored 2026-12-16 by an isolated session that was given only the module catalogue, the reference rule (RULE.md) and the four prescribed searches; no planner output, no item of any earlier set and no project code was consulted. Each search was run exactly once against the Europe PMC REST API (open access, full text, FIRST_PDATE 2024-07-01 to 2026-11-30, sorted P_PDATE_D desc) and the result list was walked downwards to the first qualifying paper: search 1 qualified at rank 8 (seven candidates skipped: three reviews, one paper whose Methods contained fewer than five statistical or bioinformatic analysis steps, three papers failing the layer requirement); search 2 qualified at rank 7 (six skipped: one paper on the exclusion list, two reviews, three failing the layer requirement); search 3 qualified at rank 5 (four skipped: two papers on the exclusion list, one review, one failing the laye |

The authoring briefs of sets F, G and H are `heldout_{f,g,h}_authoring_brief.md`; the briefs of sets B to E were given in the first message of their sessions and are kept verbatim under `results/session_ledger/briefs/` (53).

## Table S7. Every source of every request set

| Set | Paper | Citation or source name | Link | Year | Requests |
|------|------|--------------------------------------------------------|----------------|------|------|
| A |  | 2025 field review (PMC12010094) citing the method | https://pmc.ncbi.nlm.nih.gov/articles/PMC12010094/ |  | 2 |
| A |  | Caporaso et al. 2011 Genome Biol (Moving Pictures) | not recorded |  | 2 |
| A |  | Cosma et al. 2025 PLOS ONE | not recorded |  | 2 |
| A |  | Li et al. 2025 Front Microbiol | not recorded |  | 7 |
| A |  | McDonald et al. 2018 mSystems (AGP) | not recorded |  | 2 |
| A |  | Thomas et al. 2019 Nat Med | not recorded |  | 6 |
| A |  | Thompson et al. 2017 Nature (EMP) | not recorded |  | 2 |
| B | P1 | Liu L, Guo L, Dai J, Cai X, Wu B. Fecal 16S rRNA sequencing and metabolomics reveal abnormal metabolism activity in preterm infants with different gestational ages. Front | https://pmc.ncbi.nlm.nih.gov/articles/PMC12146292/ | 2025 | 17 |
| B | P2 | Aya V, Pardo-Rodriguez D, Vega LC, Cala MP, Ramírez JD. Integrating metagenomics and metabolomics to study the gut microbiome and host relationships in sports across diff | https://pmc.ncbi.nlm.nih.gov/articles/PMC12048592/ | 2025 | 16 |
| B | P3 | Vogel SC, Murgueitio N, Huth N, Sem K, Knickmeyer RC, Short SJ, Mills-Koonce R, Propper C, Wagner NJ. Longitudinal associations between the infant gut microbiome and nega | https://pmc.ncbi.nlm.nih.gov/articles/PMC13060658/ | 2025 | 12 |
| B | P4 | Xie Z, Canalda-Baltrons A, d'Enfert C, Manichanh C. Shotgun metagenomics reveals interkingdom association between intestinal bacteria and fungi involving competition for  | https://pmc.ncbi.nlm.nih.gov/articles/PMC10720197/ | 2023 | 15 |
| B | P5 | Nishimoto Y, Salim F, Yama K, Kumagai K, Jo R, Harada M, et al. Integrated analysis of the oral and intestinal microbiome and metabolome of elderly people with more than  | https://pmc.ncbi.nlm.nih.gov/articles/PMC10600518/ | 2023 | 9 |
| B | P6 | Azaroual SE, Kasmi Y, Aasfar A, El Arroussi H, Zeroual Y, El Kadiri Y, Zrhidri A, Elfahime E, Sefiani A, Meftah Kadmiri I. Investigation of bacterial diversity using 16S  | https://pmc.ncbi.nlm.nih.gov/articles/PMC8904503/ | 2022 | 17 |
| C | P1 | Kageyama S, Hama S, Furuta M, Asakawa M, Kawano S, Ninomiya T, Takeshita T. Performance of salivary microbiota in detecting periodontitis using a machine learning approac | https://pmc.ncbi.nlm.nih.gov/articles/PMC12488677/ | 2025 | 6 |
| C | P2 | Deng Y, Kong W, Zhang X, Zhu Y, Xie T, Chen M, et al. Rhizosphere microbial community enrichment processes in healthy and diseased plants: implications of soil properties | https://pmc.ncbi.nlm.nih.gov/articles/PMC10949921/ | 2024 | 14 |
| C | P3 | Zhu L, Jin Z, Ma Y, Feng X, Ci C, Zhou Y, et al. Untargeted metabolomics reveals gut microbiota metabolite alterations and their correlation with serum biomarkers in gast | https://pmc.ncbi.nlm.nih.gov/articles/PMC12504170/ | 2025 | 6 |
| C | P4 | Suwarsa O, Hazari MN, Dharmadji HP, Dwiyana RF, Effendi RMRA, Hidayah RM, et al. A Pilot Study: Composition and Diversity of 16S rRNA Based Skin Bacterial Microbiome in I | https://pmc.ncbi.nlm.nih.gov/articles/PMC8610230/ | 2021 | 9 |
| D | P1 | McGovern E, Kenny DA, McCabe MS, Fitzsimons C, McGee M, Kelly AK, Waters SM (2018). 16S rRNA Sequencing Reveals Relationship Between Potent Cellulolytic Genera and Feed E | https://pmc.ncbi.nlm.nih.gov/articles/PMC6097346/ | 2018 | 22 |
| D | P2 | Nakatsu CH, Byappanahalli MN, Nevers MB (2019). Bacterial Community 16S rRNA Gene Sequencing Characterizes Riverine Microbial Impact on Lake Michigan. Frontiers in Microb | https://pmc.ncbi.nlm.nih.gov/articles/PMC6527805/ | 2019 | 16 |
| D | P3 | Yu EW, Gao L, Stastka P, Cheney MC, Mahabamunuge J, Torres Soto M, Ford CB, Bryant JA, Henn MR, Hohmann EL (2020). Fecal microbiota transplantation for the improvement of | https://pmc.ncbi.nlm.nih.gov/articles/PMC7062239/ | 2020 | 18 |
| D | P4 | Yuan H, Liu Z, Dong J, Bacharier LB, Jackson D, Mauger D, Boushey H, Castro M, Durack J, Huang YJ, Lemanske RF Jr, Storch GA, Weinstock GM, Wylie K, Covar R, Zhou Y (2023 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10477953/ | 2023 | 20 |
| E | P1 | Pootakham W, Mhuantong W, Yoocha T, Putchim L, Sonthirod C, Naktang C, Thongtham N, Tangphatsornruang S. High resolution profiling of coral-associated bacterial communiti | https://pmc.ncbi.nlm.nih.gov/articles/PMC5459821/ | 2017 | 16 |
| E | P2 | Xiao JF, Varghese RS, Zhou B, Nezami Ranjbar MR, Zhao Y, Tsai TH, Di Poto C, Wang J, Goerlitz D, Luo Y, Cheema AK, Sarhan N, Soliman H, Tadesse MG, Ziada DH, Ressom HW. L | https://pmc.ncbi.nlm.nih.gov/articles/PMC3719870/ | 2012 | 12 |
| E | P3 | Clos-Garcia M, Andrés-Marin N, Fernández-Eulate G, Abecia L, Lavín JL, van Liempd S, Cabrera D, Royo F, Valero A, Errazquin N, Gómez Vega MC, Govillard L, Tackett MR, Tej | https://pmc.ncbi.nlm.nih.gov/articles/PMC6710987/ | 2019 | 30 |
| E | P4 | Johnston J, Behrens S. Seasonal Dynamics of the Activated Sludge Microbiome in Sequencing Batch Reactors, Assessed Using 16S rRNA Transcript Amplicon Sequencing. Appl Env | https://pmc.ncbi.nlm.nih.gov/articles/PMC7499039/ | 2020 | 12 |
| F | P1 | Zhou X, Zhao Z, Zhao L, Diao Q, Dong L, Kang X. Effects of xylooligosaccharide supplementation on methane emissions, rumen microbiome, and serum metabolome in lactating J | https://pmc.ncbi.nlm.nih.gov/articles/PMC13715329/ | 2026 | 36 |
| F | P2 | Kotanidis CP, Schuermans A, Choksi P, Lasky-Su J, Natarajan P, Li L, Rohatgi A, Karlson E, Liao K, Merola JF, Garshick M, Antoniades C, Blankstein R, Honigberg M, Buckley | https://pmc.ncbi.nlm.nih.gov/articles/PMC13676150/ | 2026 | 14 |
| F | P3 | Liu H, Xu T, Guo Y, Zhou X, Yan C, Zhu B, Xie Y. Gut microbiota and metabolic characteristics in PWHIV with metabolic dysfunction-associated steatotic liver disease (MASL | https://pmc.ncbi.nlm.nih.gov/articles/PMC13644625/ | 2026 | 20 |
| F | P4 | Tian H, Zhu L, Zhang Y, Chen M, Zuo X, Wu Y, Wang H, Lv Z, Huang Q, Wu M, Wu E, Zeng J, Wang X. Gut microbial histamine and serotonin promote cerebrovascular angiogenesis | https://pmc.ncbi.nlm.nih.gov/articles/PMC13684997/ | 2026 | 21 |
| G | P1 | Chang CC, Liu TC, Lu CJ, et al. Explainable machine learning model for identifying key gut microbes and metabolites biomarkers associated with myasthenia gravis. Comput S | https://pmc.ncbi.nlm.nih.gov/articles/PMC11035017/ | 2024 | 15 |
| G | P2 | Ju HM, Ahn YW, Ok SM, et al. Distinctive salivary oral microbiome in patients with burning mouth syndrome depending on pain intensity compared to healthy subjects. J Dent | https://pmc.ncbi.nlm.nih.gov/articles/PMC11762631/ | 2024 | 10 |
| G | P3 | Yozgat I, Cakir U, Serdar MA, et al. Longitudinal non-targeted metabolomic profiling of urine samples for monitoring of kidney transplantation patients. Ren Fail. 2024;46 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10791079/ | 2024 | 5 |
| G | P4 | Zhao Y, Lu Z, Zhang H, et al. Sodium-glucose exchanger 2 inhibitor canagliflozin promotes mitochondrial metabolism and alleviates salt-induced cardiac hypertrophy via pre | https://pmc.ncbi.nlm.nih.gov/articles/PMC11976408/ | 2024 | 12 |
| H | P1 | Yang J, Wang J, Huang N, et al. Microbiota–Bile acid decoupling contributes to altered postnatal growth and metabolism in sFGR: a twin-paired dynamic study with FMT valid | https://pmc.ncbi.nlm.nih.gov/articles/PMC13794867/ | 2026 | 17 |
| H | P2 | Wu L, Zhao S, Han Y, et al. Modulatory effects of non-ethanol components of Baijiu on gut microbiota and metabolic profiles: insights from an in vitro gastrointestinal fe | https://pmc.ncbi.nlm.nih.gov/articles/PMC13852714/ | 2026 | 19 |
| H | P3 | Chen S, Fu W, Chen Z, et al. Developmental changes in the intestinal barrier, intestinal stem cells, enteric glial cells, intestinal microbiota and intestinal metabolites | https://pmc.ncbi.nlm.nih.gov/articles/PMC13812989/ | 2026 | 14 |
| H | P4 | Ota Y, Nukui Y, Gu Y, et al. Genomic insights into activated antimicrobial resistance of in situ hospital-wastewater biofilm. Biofilm. 2026;12:100377. doi:10.1016/j.biofl | https://pmc.ncbi.nlm.nih.gov/articles/PMC13320429/ | 2026 | 17 |

Set A names its sources without links; one of them is a field review, which is why the sets hold 28 research papers and 29 sources.

## Table S8. The language-model planner's prompts, and the change log of version 1

**llmv0** (`prompt_v0.md`, sha256 a15c1706, first committed 2026-12-14 13:12:39, 172 words)

```
# Planner instructions (version 0)

You are the planning component of Meta2bAnalyst, a platform in which
microbiome and metabolome analyses are run as registered modules. A user
writes a request in natural language (English or Chinese). You return the
modules to run.

You are given

- the module catalogue: one line per module, "name [category]: description";
- for each request: its identifier, the files in the user's session, and the
  request itself.

For every request return exactly one JSON object on one line, in the order in
which the requests are given, in one of these two forms

{"id": "<request id>", "modules": ["<module name>", ...]}

{"id": "<request id>", "clarification": true}

Return modules only when the request asks for analyses that modules in the
catalogue carry out and that the session's data allow; name those modules and
no others. When the platform cannot carry out the request as asked, return a
clarification instead of a plan.

Use module names exactly as spelled in the catalogue. Output the JSON lines
only, with no explanations.
```

**llmv1** (`prompt_v1.md`, sha256 2b29fe22, first committed 2026-12-14 16:59:53, 1005 words)

```
# Planner instructions (version 1)

You are the planning component of Meta2bAnalyst, a platform in which
microbiome and metabolome analyses are run as registered modules. A user
writes a request in natural language (English or Chinese). You return the
modules to run.

You are given

- the module catalogue: one line per module, "name [category]: description";
- for each request: its identifier, the files in the user's session, and the
  request itself.

For every request return exactly one JSON object on one line, in the order in
which the requests are given, in one of these two forms

{"id": "<request id>", "modules": ["<module name>", ...]}

{"id": "<request id>", "clarification": true}

Return modules only when the request asks for analyses that modules in the
catalogue carry out and that the session's data allow; name those modules and
no others. When the platform cannot carry out the request as asked, return a
clarification instead of a plan.

Decide each request on its own, with these checks in this order. The first
check that fails gives a clarification.

1. Before an abundance table. The modules work on finished abundance tables
   (omics features by sample) and on sample metadata, not on anything that
   precedes such a table. Work that produces the table is never carried out:
   whatever is done to sequencing reads or other raw sequences
   (demultiplexing, quality filtering, trimming, denoising, merging paired
   reads, removing chimeras, clustering into OTUs or ASVs, assembling,
   binning, aligning sequences), assigning taxonomy to sequences, and
   processing or annotating spectra (detecting, picking or aligning peaks,
   extracting components, identifying metabolites or predicting their
   formulas from peaks). What is done to the values of a finished table
   (bringing them to a common scale, transforming them, filling in missing
   values, removing samples) and the mapping of metabolites to pathways are
   not such work.

2. Ordinary statistics on other variables. Statistics on variables that are
   not omics data are not carried out: summaries and tests of participant
   characteristics, clinical or laboratory measurements, questionnaire data,
   or model performance values. A sample metadata file in the session does
   not make them supported. This check does not cover an analysis that a
   module's description defines on omics data together with metadata
   variables.

3. A named method that is not in the catalogue. When the request names a
   method, model, algorithm, tool or software and no catalogue description
   names it as what a module runs, the platform cannot carry out the request,
   even when a module has the same purpose, shares a statistic, or lists
   other ways of doing the same step. A method related to one in the
   catalogue is still absent when it has a name of its own: an extension, a
   differently named variant, another member of the same family.

   None of these is a named method:
   - a step asked for in general words (bringing values to a common scale,
     transforming or standardizing them, filling in missing values, detecting
     or removing outliers, correcting for batch effects), even when the
     variant the request describes is not among the options the module lists;
     an algorithm or model named as the way to do the step is a named method;
   - a statistic, index or option that a module's description lists, under
     that name or a synonymous one, or covers by a broader term;
   - a package or function named as the tool for an analysis that the
     catalogue carries out.

4. Every part of the request. A request is supported only when every analysis
   it asks for can be run on everything it names. Return a clarification for
   the whole request, not a plan for the part that can be run, when one step
   cannot be carried out, or when an analysis is asked for on more kinds of
   data than the module works on. A module works on what its description
   says: one described as relating taxa to metabolites does not also relate
   them to clinical or other measured variables.

   Not a separate step: how an analysis is run. A distance, test, index,
   transformation, correction for multiple testing, number of components or
   cross-validation folds that the request presents as part of one analysis
   is an option of that analysis, not a second step. Plan the one module that
   carries out the analysis, without a second module for the detail.

5. Which modules. Otherwise plan exactly the modules that carry out the
   analyses asked for: those the request names, and those whose description
   names an analysis that the request describes in other words.

   - A module is not chosen because its result would bear on the question.
     The request has to ask for what a module does: whether groups differ,
     how samples or features compare, relate or cluster, what separates
     groups, or a specific kind of output such as a corrected table or a
     plot. A request to examine, assess or visualize a matter without asking
     for any such analysis is not carried out.
   - When the request names no method or statistic and several modules could
     carry out the analysis it describes, choose the one whose description
     names that analysis most directly: the module whose stated purpose it
     is, for the layer the request names (microbiome or metabolome), rather
     than one that offers it as an option or uses it as a step. When two
     match about equally, still plan the more direct one.
   - An analysis asked for on a layer for which no module offers it is not
     carried out.
   - A module that relates two omics layers is not allowed in a session that
     holds only one of them.
   - Plan data_validator, normalization, imputation or report_generator only
     when the request asks for that step itself. A statement that data were
     already normalized or otherwise prepared does not ask for it. Plan a
     plotting or summary module only when the request asks for that plot or
     summary.

Use module names exactly as spelled in the catalogue. Output the JSON lines
only, with no explanations. Never return an empty list of modules: when no
module belongs, return a clarification.
```

Change log of prompt v1, written by the session that wrote it:

# Changelog: planner prompt, version 0 to version 1

Version 0's opening description, output forms and closing format sentences
are unchanged. New text: five ordered checks placed before the closing
sentences.

| # | What the change says | Set F ids and failure classes that exposed it | General or tied to set F's wording | Risk of wrong refusals or extra modules elsewhere |
|---|---|---|---|---|
| 1 | Frame: decide each request alone, run the checks in order, the first failing check gives a clarification; never return an empty module list. | None. | General. | None expected. |
| 2 | Check 1: work that produces an abundance table (read and spectra processing, taxonomic assignment of sequences, spectral annotation) is never carried out; operations on the values of a finished table and the mapping of metabolites to pathways are not such work. | None: version 0 refused all such requests. | General; list follows rule (c). | Low. A table-level step worded like read processing could be refused. |
| 3 | Check 2: statistics on variables that are not omics data are not carried out, except a module's analysis on omics data together with metadata variables. | None: version 0 refused all such requests. | General (rule d). | Low. An ordination-metadata analysis could be refused. |
| 4 | Check 3: a named method, model, algorithm, tool or software that no catalogue description names as what a module runs gives a clarification, even when a module shares the purpose, the statistic or the step; a related method with a name of its own is absent. | HF42, HF90 (missed refusal: unrelated plan returned); HF48 (missed refusal: scaffolding-only plan); HF40 (unrelated plan) only if its rule is read as a named method. | General (rule a). | Moderate. A request naming an ordinary statistic or a near-synonym of a listed option could be refused; row 5 limits this. |
| 5 | Check 3 guards: not a named method is a step asked for in general words even if the described variant is not a listed option (a named algorithm or model is); a listed statistic, index or option under the same, a synonymous or a broader name; a package named as the tool for a catalogue analysis. | None failed. Keeps version 0's correct plans on normalization, imputation and differential-test requests. | General. | A named algorithm read as general words gives a plan where a refusal is right. |
| 6 | Check 4: a request is supported only when every analysis can be run on everything it names; otherwise a clarification for the whole request, not a plan for the runnable part. A module works on what its description says. | HF66 (missed refusal: unrelated plan returned). | General (rule h). | Moderate. A secondary clause could be taken for an unsupported step; row 7 limits this. |
| 7 | Check 4: details of how one analysis is run are options of the one module that carries it out; no second module for the detail. | None under the second labels; HF19 and HF30 (under-planning) under the first labels. | General. | Under-planning where a request holds two analyses and one is read as a detail. |
| 8 | Check 5: plan exactly the modules that carry out the analyses asked for; a module is not chosen because its result bears on the question; a request to examine or assess a matter without asking for an analysis is not carried out. | HF37 (missed refusal: unrelated plan returned); HF12 (same class) if reached by it. | General (rule e). | Moderate. A loosely worded but supported request could be refused. |
| 9 | Check 5: when no method or statistic is named and several modules qualify, plan the most direct one, also when two match equally; an analysis asked for on a layer without a module is not carried out. | None: version 0 chose the direct module throughout. | General (rule g). | Low. With two equal matches the chosen module may differ from the reference. |
| 10 | Check 5: a module that relates two omics layers is not allowed in a one-layer session. | None: set F holds no such request. | General (rule b). | Low. A module wrongly judged two-layer would give a wrong refusal. |
| 11 | Check 5: data_validator, normalization, imputation and report_generator only when the request asks for that step; a presupposed step is not asked for; a plotting or summary module only when that plot or summary is asked for. | None failed; HF19 (under-planning) under the first labels is not repaired. | General (rule f). | Low. A requested preparation step read as presupposed gives under-planning. |

Not repaired. HF19, HF30, HF63 and HF80 failed only under the first labels:
the second labels equal version 0's output, so a rule changing them would fit
the first labelling alone. HF40 was left alone as well, because the two
labellings did not agree on it and check 3 leaves it to the reading of
whether a plain threshold rule is a named method.

## Table S9. Held-out comparison under the first labels: every set × planner cell

Status is derived from the commit histories (11). Decomposition of the plan items: exact; reference planned with extra modules only; part of the reference; refused; planned without the reference.

| Set | Planner | Status | Exact | Wilson 95% | Refusals | Wilson 95% | Exact | Extra only | Part | Refused | Without | Macro P | Macro R |
|------|--------|------|------|------|------|------|------|------|------|------|------|------|------|
| A | Baseline | blind | 11/18 | [0.386, 0.797] | 3/5 | [0.231, 0.882] | 11 | 1 | 1 | 1 | 4 | 0.704 | 0.694 |
| A | Revision 1 | repair source | 15/18 | [0.608, 0.942] | 5/5 | [0.566, 1.0] | 15 | 2 | 1 | 0 | 0 | 0.944 | 0.972 |
| A | Revision 2 | in-distribution | 14/18 | [0.548, 0.91] | 5/5 | [0.566, 1.0] | 14 | 2 | 2 | 0 | 0 | 0.944 | 0.944 |
| A | Revision 3 | in-distribution | 14/18 | [0.548, 0.91] | 5/5 | [0.566, 1.0] | 14 | 2 | 2 | 0 | 0 | 0.944 | 0.944 |
| A | Revision 4 (rule mode; the last revision) | in-distribution | 14/18 | [0.548, 0.91] | 5/5 | [0.566, 1.0] | 14 | 2 | 2 | 0 | 0 | 0.944 | 0.944 |
| A | Language model, prompt v0 | in-distribution | 14/18 | [0.548, 0.91] | 5/5 | [0.566, 1.0] | 14 | 1 | 2 | 0 | 1 | 0.917 | 0.889 |
| A | Language model, prompt v1 | in-distribution | 8/18 | [0.246, 0.663] | 5/5 | [0.566, 1.0] | 8 | 0 | 3 | 6 | 1 | 0.611 | 0.528 |
| B | Baseline | blind | 20/40 | [0.352, 0.648] | 24/46 | [0.381, 0.659] | 20 | 12 | 1 | 3 | 4 | 0.658 | 0.812 |
| B | Revision 1 | in-distribution | 20/40 | [0.352, 0.648] | 25/46 | [0.402, 0.678] | 20 | 12 | 0 | 6 | 2 | 0.633 | 0.8 |
| B | Revision 2 | repair source | 31/40 | [0.625, 0.877] | 41/46 | [0.77, 0.953] | 31 | 5 | 1 | 2 | 1 | 0.863 | 0.912 |
| B | Revision 3 | in-distribution | 32/40 | [0.652, 0.895] | 42/46 | [0.797, 0.966] | 32 | 4 | 1 | 2 | 1 | 0.875 | 0.912 |
| B | Revision 4 (rule mode; the last revision) | in-distribution | 33/40 | [0.681, 0.913] | 42/46 | [0.797, 0.966] | 33 | 4 | 1 | 1 | 1 | 0.9 | 0.938 |
| B | Language model, prompt v0 | in-distribution | 23/40 | [0.422, 0.715] | 46/46 | [0.923, 1.0] | 23 | 2 | 0 | 15 | 0 | 0.6 | 0.625 |
| B | Language model, prompt v1 | in-distribution | 27/40 | [0.52, 0.799] | 45/46 | [0.887, 0.996] | 27 | 1 | 1 | 10 | 1 | 0.713 | 0.713 |
| C | Baseline | blind | 7/12 | [0.32, 0.807] | 15/23 | [0.449, 0.812] | 7 | 1 | 0 | 2 | 2 | 0.625 | 0.667 |
| C | Revision 1 | blind | 7/12 | [0.32, 0.807] | 15/23 | [0.449, 0.812] | 7 | 1 | 0 | 2 | 2 | 0.625 | 0.667 |
| C | Revision 2 | blind, freeze recorded with the items | 7/12 | [0.32, 0.807] | 16/23 | [0.491, 0.844] | 7 | 2 | 0 | 2 | 1 | 0.653 | 0.75 |
| C | Revision 3 | repair source | 10/12 | [0.552, 0.953] | 23/23 | [0.857, 1.0] | 10 | 0 | 0 | 2 | 0 | 0.833 | 0.833 |
| C | Revision 4 (rule mode; the last revision) | in-distribution | 10/12 | [0.552, 0.953] | 23/23 | [0.857, 1.0] | 10 | 0 | 0 | 1 | 1 | 0.833 | 0.833 |
| C | Language model, prompt v0 | in-distribution | 10/12 | [0.552, 0.953] | 22/23 | [0.79, 0.992] | 10 | 0 | 0 | 2 | 0 | 0.833 | 0.833 |
| C | Language model, prompt v1 | in-distribution | 8/12 | [0.391, 0.862] | 23/23 | [0.857, 1.0] | 8 | 0 | 0 | 4 | 0 | 0.667 | 0.667 |
| D | Baseline | blind | 5/18 | [0.125, 0.509] | 30/58 | [0.392, 0.641] | 5 | 4 | 1 | 7 | 1 | 0.454 | 0.528 |
| D | Revision 1 | blind | 6/18 | [0.163, 0.563] | 32/58 | [0.425, 0.673] | 6 | 4 | 0 | 6 | 2 | 0.454 | 0.556 |
| D | Revision 2 | blind | 9/18 | [0.29, 0.71] | 34/58 | [0.458, 0.704] | 9 | 2 | 0 | 6 | 1 | 0.556 | 0.611 |
| D | Revision 3 | blind, freeze recorded with the items | 9/18 | [0.29, 0.71] | 35/58 | [0.475, 0.719] | 9 | 1 | 0 | 7 | 1 | 0.528 | 0.556 |
| D | Revision 4 (rule mode; the last revision) | repair source | 18/18 | [0.824, 1.0] | 47/58 | [0.691, 0.891] | 18 | 0 | 0 | 0 | 0 | 1.0 | 1.0 |
| D | Language model, prompt v0 | in-distribution | 16/18 | [0.672, 0.969] | 53/58 | [0.814, 0.963] | 16 | 1 | 0 | 1 | 0 | 0.917 | 0.944 |
| D | Language model, prompt v1 | in-distribution | 16/18 | [0.672, 0.969] | 53/58 | [0.814, 0.963] | 16 | 0 | 0 | 2 | 0 | 0.889 | 0.889 |
| E | Baseline | blind | 4/15 | [0.109, 0.52] | 34/55 | [0.486, 0.735] | 4 | 5 | 0 | 4 | 2 | 0.38 | 0.6 |
| E | Revision 1 | blind | 2/15 | [0.037, 0.379] | 40/55 | [0.598, 0.827] | 2 | 7 | 0 | 4 | 2 | 0.313 | 0.6 |
| E | Revision 2 | blind | 5/15 | [0.152, 0.583] | 46/55 | [0.717, 0.911] | 5 | 5 | 0 | 4 | 1 | 0.446 | 0.667 |
| E | Revision 3 | blind | 5/15 | [0.152, 0.583] | 46/55 | [0.717, 0.911] | 5 | 5 | 0 | 4 | 1 | 0.446 | 0.667 |
| E | Revision 4 (rule mode; the last revision) | blind | 5/15 | [0.152, 0.583] | 46/55 | [0.717, 0.911] | 5 | 5 | 0 | 4 | 1 | 0.446 | 0.667 |
| E | Language model, prompt v0 | in-distribution | 14/15 | [0.702, 0.988] | 52/55 | [0.851, 0.981] | 14 | 1 | 0 | 0 | 0 | 0.967 | 1.0 |
| E | Language model, prompt v1 | in-distribution | 13/15 | [0.621, 0.963] | 51/55 | [0.827, 0.971] | 13 | 0 | 0 | 2 | 0 | 0.867 | 0.867 |
| F | Baseline | blind | 16/36 | [0.295, 0.604] | 30/55 | [0.415, 0.67] | 16 | 11 | 2 | 2 | 5 | 0.622 | 0.778 |
| F | Revision 1 | blind | 17/36 | [0.32, 0.63] | 35/55 | [0.504, 0.751] | 17 | 10 | 2 | 4 | 3 | 0.653 | 0.778 |
| F | Revision 2 | blind | 20/36 | [0.396, 0.705] | 36/55 | [0.523, 0.766] | 20 | 8 | 1 | 5 | 2 | 0.679 | 0.792 |
| F | Revision 3 | blind | 23/36 | [0.476, 0.775] | 37/55 | [0.541, 0.782] | 23 | 5 | 1 | 5 | 2 | 0.725 | 0.792 |
| F | Revision 4 (rule mode; the last revision) | blind | 23/36 | [0.476, 0.775] | 37/55 | [0.541, 0.782] | 23 | 5 | 1 | 5 | 2 | 0.741 | 0.792 |
| F | Language model, prompt v0 | blind | 34/36 | [0.819, 0.985] | 46/55 | [0.717, 0.911] | 34 | 0 | 2 | 0 | 0 | 1.0 | 0.972 |
| F | Language model, prompt v1 | repair source | 34/36 | [0.819, 0.985] | 51/55 | [0.827, 0.971] | 34 | 0 | 2 | 0 | 0 | 1.0 | 0.972 |
| G | Baseline | blind | 11/15 | [0.48, 0.891] | 16/27 | [0.407, 0.755] | 11 | 2 | 0 | 1 | 1 | 0.778 | 0.867 |
| G | Revision 1 | blind | 11/15 | [0.48, 0.891] | 22/27 | [0.633, 0.918] | 11 | 2 | 0 | 1 | 1 | 0.778 | 0.867 |
| G | Revision 2 | blind | 12/15 | [0.548, 0.93] | 23/27 | [0.675, 0.941] | 12 | 1 | 0 | 1 | 1 | 0.833 | 0.867 |
| G | Revision 3 | blind | 12/15 | [0.548, 0.93] | 23/27 | [0.675, 0.941] | 12 | 1 | 0 | 1 | 1 | 0.833 | 0.867 |
| G | Revision 4 (rule mode; the last revision) | blind | 13/15 | [0.621, 0.963] | 24/27 | [0.719, 0.961] | 13 | 1 | 0 | 0 | 1 | 0.9 | 0.933 |
| G | Language model, prompt v0 | blind | 13/15 | [0.621, 0.963] | 25/27 | [0.766, 0.979] | 13 | 2 | 0 | 0 | 0 | 0.933 | 1.0 |
| G | Language model, prompt v1 | blind | 13/15 | [0.621, 0.963] | 27/27 | [0.875, 1.0] | 13 | 0 | 0 | 1 | 1 | 0.867 | 0.867 |
| H | Baseline | blind | 9/17 | [0.31, 0.738] | 37/50 | [0.604, 0.841] | 9 | 6 | 1 | 0 | 1 | 0.725 | 0.912 |
| H | Revision 1 | blind | 8/17 | [0.262, 0.69] | 37/50 | [0.604, 0.841] | 8 | 7 | 1 | 0 | 1 | 0.696 | 0.912 |
| H | Revision 2 | blind | 10/17 | [0.36, 0.784] | 42/50 | [0.715, 0.917] | 10 | 5 | 0 | 1 | 1 | 0.735 | 0.882 |
| H | Revision 3 | blind | 11/17 | [0.413, 0.827] | 42/50 | [0.715, 0.917] | 11 | 4 | 0 | 1 | 1 | 0.765 | 0.882 |
| H | Revision 4 (rule mode; the last revision) | blind | 11/17 | [0.413, 0.827] | 42/50 | [0.715, 0.917] | 11 | 4 | 0 | 1 | 1 | 0.765 | 0.882 |
| H | Language model, prompt v0 | blind | 16/17 | [0.73, 0.99] | 48/50 | [0.865, 0.989] | 16 | 0 | 0 | 1 | 0 | 0.941 | 0.941 |
| H | Language model, prompt v1 | blind | 16/17 | [0.73, 0.99] | 48/50 | [0.865, 0.989] | 16 | 0 | 0 | 1 | 0 | 0.941 | 0.941 |

## Table S10. Every frozen run under both label sets, without the disputed requests, and without the debatable requests

Each cell: requests planned exactly; requests correctly refused. Every run was re-scored from its recorded output; nothing was run again. A request is disputed when the two labelling sessions differ or the agreed label is not the first label; debatable when at least one session flagged the rule as leaving room for another decision. Without the disputed requests the two label sets give the same score by construction, since an undisputed request keeps its first label.

| Set | Planner | First labels | Labels agreed by both sessions | First labels, without disputed | Agreed labels, without disputed | First labels, without debatable | Agreed labels, without debatable |
|------|--------|------|------|------|------|------|------|
| A | Baseline | 11/18; 3/5 | 6/9; 4/11 | 6/8; 3/5 | 6/8; 3/5 | 4/5; 3/5 | 4/5; 3/5 |
| A | Revision 1 | 15/18; 5/5 | 8/9; 5/11 | 8/8; 5/5 | 8/8; 5/5 | 5/5; 5/5 | 5/5; 5/5 |
| A | Revision 2 | 14/18; 5/5 | 9/9; 5/11 | 8/8; 5/5 | 8/8; 5/5 | 4/5; 5/5 | 4/5; 5/5 |
| A | Revision 3 | 14/18; 5/5 | 9/9; 5/11 | 8/8; 5/5 | 8/8; 5/5 | 4/5; 5/5 | 4/5; 5/5 |
| A | Revision 4 (rule mode; the last revision) | 14/18; 5/5 | 9/9; 5/11 | 8/8; 5/5 | 8/8; 5/5 | 4/5; 5/5 | 4/5; 5/5 |
| A | Language model, prompt v0 | 14/18; 5/5 | 9/9; 5/11 | 8/8; 5/5 | 8/8; 5/5 | 4/5; 5/5 | 4/5; 5/5 |
| A | Language model, prompt v1 | 8/18; 5/5 | 8/9; 10/11 | 7/8; 5/5 | 7/8; 5/5 | 4/5; 5/5 | 4/5; 5/5 |
| B | Baseline | 20/40; 24/46 | 4/14; 25/68 | 3/12; 24/46 | 3/12; 24/46 | 4/6; 22/41 | 0/2; 26/45 |
| B | Revision 1 | 20/40; 25/46 | 5/14; 27/68 | 4/12; 25/46 | 4/12; 25/46 | 3/6; 23/41 | 0/2; 26/45 |
| B | Revision 2 | 31/40; 41/46 | 10/14; 42/68 | 9/12; 41/46 | 9/12; 41/46 | 5/6; 38/41 | 2/2; 41/45 |
| B | Revision 3 | 32/40; 42/46 | 10/14; 43/68 | 9/12; 42/46 | 9/12; 42/46 | 5/6; 38/41 | 2/2; 41/45 |
| B | Revision 4 (rule mode; the last revision) | 33/40; 42/46 | 11/14; 43/68 | 10/12; 42/46 | 10/12; 42/46 | 5/6; 38/41 | 2/2; 41/45 |
| B | Language model, prompt v0 | 23/40; 46/46 | 10/14; 55/68 | 9/12; 46/46 | 9/12; 46/46 | 3/6; 41/41 | 2/2; 42/45 |
| B | Language model, prompt v1 | 27/40; 45/46 | 12/14; 55/68 | 11/12; 45/46 | 11/12; 45/46 | 2/6; 40/41 | 2/2; 40/45 |
| C | Baseline | 7/12; 15/23 | 5/7; 17/26 | 5/7; 15/23 | 5/7; 15/23 | 4/5; 13/20 | 4/4; 13/21 |
| C | Revision 1 | 7/12; 15/23 | 5/7; 17/26 | 5/7; 15/23 | 5/7; 15/23 | 4/5; 13/20 | 4/4; 13/21 |
| C | Revision 2 | 7/12; 16/23 | 5/7; 18/26 | 5/7; 16/23 | 5/7; 16/23 | 4/5; 14/20 | 4/4; 14/21 |
| C | Revision 3 | 10/12; 23/23 | 7/7; 25/26 | 7/7; 23/23 | 7/7; 23/23 | 4/5; 20/20 | 4/4; 20/21 |
| C | Revision 4 (rule mode; the last revision) | 10/12; 23/23 | 7/7; 24/26 | 7/7; 23/23 | 7/7; 23/23 | 4/5; 20/20 | 4/4; 20/21 |
| C | Language model, prompt v0 | 10/12; 22/23 | 7/7; 24/26 | 7/7; 22/23 | 7/7; 22/23 | 4/5; 20/20 | 4/4; 20/21 |
| C | Language model, prompt v1 | 8/12; 23/23 | 7/7; 26/26 | 7/7; 23/23 | 7/7; 23/23 | 4/5; 20/20 | 4/4; 20/21 |
| D | Baseline | 5/18; 30/58 | 4/15; 30/58 | 3/14; 30/57 | 3/14; 30/57 | 2/6; 27/48 | 2/6; 27/48 |
| D | Revision 1 | 6/18; 32/58 | 4/15; 32/58 | 3/14; 32/57 | 3/14; 32/57 | 2/6; 27/48 | 2/6; 27/48 |
| D | Revision 2 | 9/18; 34/58 | 7/15; 34/58 | 6/14; 34/57 | 6/14; 34/57 | 4/6; 28/48 | 4/6; 28/48 |
| D | Revision 3 | 9/18; 35/58 | 6/15; 35/58 | 6/14; 35/57 | 6/14; 35/57 | 4/6; 29/48 | 4/6; 29/48 |
| D | Revision 4 (rule mode; the last revision) | 18/18; 47/58 | 14/15; 47/58 | 14/14; 47/57 | 14/14; 47/57 | 6/6; 41/48 | 6/6; 41/48 |
| D | Language model, prompt v0 | 16/18; 53/58 | 14/15; 53/58 | 13/14; 53/57 | 13/14; 53/57 | 6/6; 46/48 | 6/6; 46/48 |
| D | Language model, prompt v1 | 16/18; 53/58 | 14/15; 54/58 | 14/14; 53/57 | 14/14; 53/57 | 6/6; 47/48 | 6/6; 47/48 |
| E | Baseline | 4/15; 34/55 | 1/11; 34/57 | 1/10; 33/53 | 1/10; 33/53 | 0/4; 31/51 | 0/4; 31/51 |
| E | Revision 1 | 2/15; 40/55 | 1/11; 40/57 | 1/10; 39/53 | 1/10; 39/53 | 0/4; 37/51 | 0/4; 37/51 |
| E | Revision 2 | 5/15; 46/55 | 3/11; 46/57 | 3/10; 45/53 | 3/10; 45/53 | 0/4; 43/51 | 0/4; 43/51 |
| E | Revision 3 | 5/15; 46/55 | 3/11; 46/57 | 3/10; 45/53 | 3/10; 45/53 | 0/4; 43/51 | 0/4; 43/51 |
| E | Revision 4 (rule mode; the last revision) | 5/15; 46/55 | 3/11; 46/57 | 3/10; 45/53 | 3/10; 45/53 | 0/4; 43/51 | 0/4; 43/51 |
| E | Language model, prompt v0 | 14/15; 52/55 | 10/11; 51/57 | 9/10; 51/53 | 9/10; 51/53 | 4/4; 50/51 | 4/4; 50/51 |
| E | Language model, prompt v1 | 13/15; 51/55 | 11/11; 51/57 | 10/10; 50/53 | 10/10; 50/53 | 4/4; 49/51 | 4/4; 49/51 |
| F | Baseline | 16/36; 30/55 | 17/36; 29/51 | 14/32; 29/51 | 14/32; 29/51 | 9/16; 25/41 | 9/16; 25/41 |
| F | Revision 1 | 17/36; 35/55 | 17/36; 34/51 | 15/32; 34/51 | 15/32; 34/51 | 10/16; 28/41 | 10/16; 28/41 |
| F | Revision 2 | 20/36; 36/55 | 20/36; 35/51 | 18/32; 35/51 | 18/32; 35/51 | 12/16; 30/41 | 12/16; 30/41 |
| F | Revision 3 | 23/36; 37/55 | 23/36; 36/51 | 21/32; 36/51 | 21/32; 36/51 | 14/16; 31/41 | 14/16; 31/41 |
| F | Revision 4 (rule mode; the last revision) | 23/36; 37/55 | 23/36; 36/51 | 21/32; 36/51 | 21/32; 36/51 | 14/16; 31/41 | 14/16; 31/41 |
| F | Language model, prompt v0 | 34/36; 46/55 | 36/36; 46/51 | 32/32; 46/51 | 32/32; 46/51 | 16/16; 40/41 | 16/16; 40/41 |
| F | Language model, prompt v1 | 34/36; 51/55 | 36/36; 51/51 | 32/32; 51/51 | 32/32; 51/51 | 16/16; 41/41 | 16/16; 41/41 |
| G | Baseline | 11/15; 16/27 | 9/13; 16/29 | 9/11; 15/26 | 9/11; 15/26 | 5/6; 15/25 | 5/6; 15/25 |
| G | Revision 1 | 11/15; 22/27 | 9/13; 22/29 | 9/11; 21/26 | 9/11; 21/26 | 5/6; 20/25 | 5/6; 20/25 |
| G | Revision 2 | 12/15; 23/27 | 10/13; 23/29 | 10/11; 22/26 | 10/11; 22/26 | 6/6; 21/25 | 6/6; 21/25 |
| G | Revision 3 | 12/15; 23/27 | 10/13; 23/29 | 10/11; 22/26 | 10/11; 22/26 | 6/6; 21/25 | 6/6; 21/25 |
| G | Revision 4 (rule mode; the last revision) | 13/15; 24/27 | 10/13; 23/29 | 10/11; 23/26 | 10/11; 23/26 | 6/6; 22/25 | 6/6; 22/25 |
| G | Language model, prompt v0 | 13/15; 25/27 | 11/13; 25/29 | 10/11; 25/26 | 10/11; 25/26 | 6/6; 25/25 | 6/6; 25/25 |
| G | Language model, prompt v1 | 13/15; 27/27 | 11/13; 26/29 | 10/11; 26/26 | 10/11; 26/26 | 6/6; 25/25 | 6/6; 25/25 |
| H | Baseline | 9/17; 37/50 | 10/14; 37/52 | 9/12; 37/49 | 9/12; 37/49 | 5/8; 34/45 | 5/9; 34/44 |
| H | Revision 1 | 8/17; 37/50 | 9/14; 37/52 | 8/12; 37/49 | 8/12; 37/49 | 4/8; 34/45 | 4/9; 34/44 |
| H | Revision 2 | 10/17; 42/50 | 11/14; 43/52 | 10/12; 42/49 | 10/12; 42/49 | 6/8; 39/45 | 6/9; 39/44 |
| H | Revision 3 | 11/17; 42/50 | 11/14; 43/52 | 10/12; 42/49 | 10/12; 42/49 | 7/8; 39/45 | 7/9; 39/44 |
| H | Revision 4 (rule mode; the last revision) | 11/17; 42/50 | 11/14; 43/52 | 10/12; 42/49 | 10/12; 42/49 | 7/8; 39/45 | 7/9; 39/44 |
| H | Language model, prompt v0 | 16/17; 48/50 | 12/14; 48/52 | 11/12; 48/49 | 11/12; 48/49 | 8/8; 44/45 | 8/9; 44/44 |
| H | Language model, prompt v1 | 16/17; 48/50 | 11/14; 47/52 | 11/12; 47/49 | 11/12; 47/49 | 8/8; 45/45 | 9/9; 44/44 |

## Table S11. Blinding timeline, derived from the commit histories of both repositories, with the status of every cell

Local time (UTC+8). git histories of both repositories (paper repository HEAD; software repository HEAD for planner content, and the shipped planner's commit for the module registry); local time UTC+8. A rule-planner version is frozen at the earliest time its exact planner source is evidenced; a language-model prompt at the first commit that holds the prompt file. blind only when the version's content is evidenced in an earlier commit than the one holding the set's items and earlier than the first committed run; a freeze recorded with the items or with the run is qualified and excluded from strictly blind pools

| Version | Kind | sha256 (prefix) | Frozen at | Evidenced by | Hash first recorded in the paper repository | Content first in the software repository | Software commit | Hours from freeze to software commit | Registry = registry at d9a2199 |
|---|---|---|---|---|---|---|---|---|---|
| Baseline | rule planner | 30454f79 | 2026-12-04 10:22:44 | software (73d5fd4) | 2026-12-14 09:17:45 (328ba8e) | 2026-12-04 10:22:44 (73d5fd4) | 5d5039b 2026-12-14 09:17:33 | 238.9 | yes |
| Revision 1 | rule planner | dabd9295 | 2026-12-14 10:02:02 | paper (hash in a commit message) (7903c73) | 2026-12-14 10:02:02 (7903c73) | 2026-12-14 10:45:14 (e94dc99) | e94dc99 2026-12-14 10:45:14 | 0.7 | yes |
| Revision 2 | rule planner | 879badb7 | 2026-12-14 10:46:36 | paper (hash in a commit message) (20771a9) | 2026-12-14 10:46:36 (20771a9) | 2026-12-14 10:56:16 (313875b) | 313875b 2026-12-14 10:56:16 | 0.2 | yes |
| Revision 3 | rule planner | dc776d57 | 2026-12-14 11:12:06 | paper (hash in a commit message) (ff15395) | 2026-12-14 11:12:06 (ff15395) | 2026-12-14 11:18:54 (4cc130d) | 4cc130d 2026-12-14 11:18:54 | 0.1 | yes |
| Revision 4 (rule mode; the last revision) | rule planner | 60646d33 | 2026-12-14 11:39:38 | paper (hash in a commit message) (a1e7dac) | 2026-12-14 11:39:38 (a1e7dac) | 2026-12-14 12:13:42 (d9a2199) | d9a2199 2026-12-14 12:13:42 | 0.6 | yes |
| Language model, prompt v0 | language-model prompt | a15c1706 | 2026-12-14 13:12:39 | paper repository (14d8b8e) | – | – | – | – | – |
| Language model, prompt v1 | language-model prompt | 2b29fe22 | 2026-12-14 16:59:53 | paper repository (3b6994f) | – | – | – | – | – |

| Set | Authoring brief committed | Items committed | Pre-registration committed | A run of any version first committed |
|---|---|---|---|---|
| A | – | 2026-12-13 23:52:32 (0bb14be) | – | 2026-12-13 23:52:32 (0bb14be) |
| B | – | 2026-12-14 09:52:02 (9b620e7) | – | 2026-12-14 09:56:13 (ce00f57) |
| C | – | 2026-12-14 10:46:36 (20771a9) | 2026-12-14 10:46:36 (20771a9) | 2026-12-14 10:54:51 (399350d) |
| D | – | 2026-12-14 11:12:06 (ff15395) | 2026-12-14 11:15:22 (98a7dbf) | 2026-12-14 11:18:56 (4a84f8e) |
| E | – | 2026-12-14 11:52:30 (ad5e5b3) | 2026-12-14 11:52:30 (ad5e5b3) | 2026-12-14 12:04:10 (1232e25) |
| F | 2026-12-14 13:51:37 (491d65a) | 2026-12-14 14:59:18 (c8d5f0d) | 2026-12-14 14:59:18 (c8d5f0d) | 2026-12-14 15:13:07 (9c46235) |
| G | 2026-12-14 16:32:22 (095e1b9) | 2026-12-16 11:22:48 (7996634) | 2026-12-16 11:23:16 (d080ba8) | 2026-12-16 11:24:25 (b13f9d5) |
| H | 2026-12-14 16:32:22 (095e1b9) | 2026-12-16 11:32:45 (60d20be) | 2026-12-16 11:23:16 (d080ba8) | 2026-12-16 11:33:58 (e9b0a60) |

| Set | Version | File tag | Status | Partly exposed | Version frozen | Evidenced in | Items committed | This version's run first committed | Check |
|---|---|---|---|---|---|---|---|---|---|
| A | Baseline | prefix | blind | no | 2026-12-04 10:22:44 | software | 2026-12-13 23:52:32 | 2026-12-13 23:52:32 | passes |
| A | Revision 1 | postfix | repair source | no | 2026-12-14 10:02:02 | paper (hash in a commit message) | 2026-12-13 23:52:32 | 2026-12-14 10:02:02 | passes |
| A | Revision 2 | post2 | in-distribution | no | 2026-12-14 10:46:36 | paper (hash in a commit message) | 2026-12-13 23:52:32 | 2026-12-14 10:54:51 | passes |
| A | Revision 3 | post3 | in-distribution | no | 2026-12-14 11:12:06 | paper (hash in a commit message) | 2026-12-13 23:52:32 | 2026-12-14 11:12:06 | passes |
| A | Revision 4 (rule mode; the last revision) | post4 | in-distribution | no | 2026-12-14 11:39:38 | paper (hash in a commit message) | 2026-12-13 23:52:32 | 2026-12-14 11:39:38 | passes |
| A | Language model, prompt v0 | llmv0 | in-distribution | no | 2026-12-14 13:12:39 | paper | 2026-12-13 23:52:32 | 2026-12-14 13:42:05 | passes |
| A | Language model, prompt v1 | llmv1 | in-distribution | no | 2026-12-14 16:59:53 | paper | 2026-12-13 23:52:32 | 2026-12-16 11:09:27 | passes |
| B | Baseline | prefix | blind | no | 2026-12-04 10:22:44 | software | 2026-12-14 09:52:02 | 2026-12-14 09:56:13 | passes |
| B | Revision 1 | postfix | in-distribution | no | 2026-12-14 10:02:02 | paper (hash in a commit message) | 2026-12-14 09:52:02 | 2026-12-14 10:02:02 | passes |
| B | Revision 2 | post2 | repair source | no | 2026-12-14 10:46:36 | paper (hash in a commit message) | 2026-12-14 09:52:02 | 2026-12-14 10:54:51 | passes |
| B | Revision 3 | post3 | in-distribution | no | 2026-12-14 11:12:06 | paper (hash in a commit message) | 2026-12-14 09:52:02 | 2026-12-14 11:12:06 | passes |
| B | Revision 4 (rule mode; the last revision) | post4 | in-distribution | no | 2026-12-14 11:39:38 | paper (hash in a commit message) | 2026-12-14 09:52:02 | 2026-12-14 11:39:38 | passes |
| B | Language model, prompt v0 | llmv0 | in-distribution | no | 2026-12-14 13:12:39 | paper | 2026-12-14 09:52:02 | 2026-12-14 13:52:44 | passes |
| B | Language model, prompt v1 | llmv1 | in-distribution | no | 2026-12-14 16:59:53 | paper | 2026-12-14 09:52:02 | 2026-12-16 11:09:27 | passes |
| C | Baseline | base | blind | no | 2026-12-04 10:22:44 | software | 2026-12-14 10:46:36 | 2026-12-14 10:54:51 | passes |
| C | Revision 1 | prefix | blind | no | 2026-12-14 10:02:02 | paper (hash in a commit message) | 2026-12-14 10:46:36 | 2026-12-14 10:54:51 | passes |
| C | Revision 2 | postfix | blind, freeze recorded with the items | yes | 2026-12-14 10:46:36 | paper (hash in a commit message) | 2026-12-14 10:46:36 | 2026-12-14 10:54:51 | passes |
| C | Revision 3 | post3 | repair source | no | 2026-12-14 11:12:06 | paper (hash in a commit message) | 2026-12-14 10:46:36 | 2026-12-14 11:12:06 | passes |
| C | Revision 4 (rule mode; the last revision) | post4 | in-distribution | no | 2026-12-14 11:39:38 | paper (hash in a commit message) | 2026-12-14 10:46:36 | 2026-12-14 11:39:38 | passes |
| C | Language model, prompt v0 | llmv0 | in-distribution | no | 2026-12-14 13:12:39 | paper | 2026-12-14 10:46:36 | 2026-12-14 13:42:05 | passes |
| C | Language model, prompt v1 | llmv1 | in-distribution | no | 2026-12-14 16:59:53 | paper | 2026-12-14 10:46:36 | 2026-12-16 11:09:27 | passes |
| D | Baseline | base | blind | no | 2026-12-04 10:22:44 | software | 2026-12-14 11:12:06 | 2026-12-14 11:18:56 | passes |
| D | Revision 1 | it1 | blind | no | 2026-12-14 10:02:02 | paper (hash in a commit message) | 2026-12-14 11:12:06 | 2026-12-14 11:18:56 | passes |
| D | Revision 2 | it2 | blind | no | 2026-12-14 10:46:36 | paper (hash in a commit message) | 2026-12-14 11:12:06 | 2026-12-14 11:18:56 | passes |
| D | Revision 3 | it3 | blind, freeze recorded with the items | no | 2026-12-14 11:12:06 | paper (hash in a commit message) | 2026-12-14 11:12:06 | 2026-12-14 11:18:56 | passes |
| D | Revision 4 (rule mode; the last revision) | post4 | repair source | no | 2026-12-14 11:39:38 | paper (hash in a commit message) | 2026-12-14 11:12:06 | 2026-12-14 11:39:38 | passes |
| D | Language model, prompt v0 | llmv0 | in-distribution | no | 2026-12-14 13:12:39 | paper | 2026-12-14 11:12:06 | 2026-12-14 13:42:05 | passes |
| D | Language model, prompt v1 | llmv1 | in-distribution | no | 2026-12-14 16:59:53 | paper | 2026-12-14 11:12:06 | 2026-12-16 11:09:27 | passes |
| E | Baseline | base | blind | no | 2026-12-04 10:22:44 | software | 2026-12-14 11:52:30 | 2026-12-14 12:04:10 | passes |
| E | Revision 1 | it1 | blind | no | 2026-12-14 10:02:02 | paper (hash in a commit message) | 2026-12-14 11:52:30 | 2026-12-14 12:04:10 | passes |
| E | Revision 2 | it2 | blind | no | 2026-12-14 10:46:36 | paper (hash in a commit message) | 2026-12-14 11:52:30 | 2026-12-14 12:04:10 | passes |
| E | Revision 3 | it3 | blind | no | 2026-12-14 11:12:06 | paper (hash in a commit message) | 2026-12-14 11:52:30 | 2026-12-14 12:04:10 | passes |
| E | Revision 4 (rule mode; the last revision) | it4 | blind | no | 2026-12-14 11:39:38 | paper (hash in a commit message) | 2026-12-14 11:52:30 | 2026-12-14 12:04:10 | passes |
| E | Language model, prompt v0 | llmv0 | in-distribution | no | 2026-12-14 13:12:39 | paper | 2026-12-14 11:52:30 | 2026-12-14 13:42:05 | passes |
| E | Language model, prompt v1 | llmv1 | in-distribution | no | 2026-12-14 16:59:53 | paper | 2026-12-14 11:52:30 | 2026-12-16 11:09:27 | passes |
| F | Baseline | base | blind | no | 2026-12-04 10:22:44 | software | 2026-12-14 14:59:18 | 2026-12-14 15:13:07 | passes |
| F | Revision 1 | it1 | blind | no | 2026-12-14 10:02:02 | paper (hash in a commit message) | 2026-12-14 14:59:18 | 2026-12-14 15:13:07 | passes |
| F | Revision 2 | it2 | blind | no | 2026-12-14 10:46:36 | paper (hash in a commit message) | 2026-12-14 14:59:18 | 2026-12-14 15:13:07 | passes |
| F | Revision 3 | it3 | blind | no | 2026-12-14 11:12:06 | paper (hash in a commit message) | 2026-12-14 14:59:18 | 2026-12-14 15:13:07 | passes |
| F | Revision 4 (rule mode; the last revision) | it4 | blind | no | 2026-12-14 11:39:38 | paper (hash in a commit message) | 2026-12-14 14:59:18 | 2026-12-14 15:13:07 | passes |
| F | Language model, prompt v0 | llmv0 | blind | no | 2026-12-14 13:12:39 | paper | 2026-12-14 14:59:18 | 2026-12-14 15:16:58 | passes |
| F | Language model, prompt v1 | llmv1 | repair source | no | 2026-12-14 16:59:53 | paper | 2026-12-14 14:59:18 | 2026-12-16 11:09:27 | passes |
| G | Baseline | base | blind | no | 2026-12-04 10:22:44 | software | 2026-12-16 11:22:48 | 2026-12-16 11:24:25 | passes |
| G | Revision 1 | it1 | blind | no | 2026-12-14 10:02:02 | paper (hash in a commit message) | 2026-12-16 11:22:48 | 2026-12-16 11:24:25 | passes |
| G | Revision 2 | it2 | blind | no | 2026-12-14 10:46:36 | paper (hash in a commit message) | 2026-12-16 11:22:48 | 2026-12-16 11:24:25 | passes |
| G | Revision 3 | it3 | blind | no | 2026-12-14 11:12:06 | paper (hash in a commit message) | 2026-12-16 11:22:48 | 2026-12-16 11:24:25 | passes |
| G | Revision 4 (rule mode; the last revision) | it4 | blind | no | 2026-12-14 11:39:38 | paper (hash in a commit message) | 2026-12-16 11:22:48 | 2026-12-16 11:24:25 | passes |
| G | Language model, prompt v0 | llmv0 | blind | no | 2026-12-14 13:12:39 | paper | 2026-12-16 11:22:48 | 2026-12-16 11:31:36 | passes |
| G | Language model, prompt v1 | llmv1 | blind | no | 2026-12-14 16:59:53 | paper | 2026-12-16 11:22:48 | 2026-12-16 11:31:36 | passes |
| H | Baseline | base | blind | no | 2026-12-04 10:22:44 | software | 2026-12-16 11:32:45 | 2026-12-16 11:33:58 | passes |
| H | Revision 1 | it1 | blind | no | 2026-12-14 10:02:02 | paper (hash in a commit message) | 2026-12-16 11:32:45 | 2026-12-16 11:33:58 | passes |
| H | Revision 2 | it2 | blind | no | 2026-12-14 10:46:36 | paper (hash in a commit message) | 2026-12-16 11:32:45 | 2026-12-16 11:33:58 | passes |
| H | Revision 3 | it3 | blind | no | 2026-12-14 11:12:06 | paper (hash in a commit message) | 2026-12-16 11:32:45 | 2026-12-16 11:33:58 | passes |
| H | Revision 4 (rule mode; the last revision) | it4 | blind | no | 2026-12-14 11:39:38 | paper (hash in a commit message) | 2026-12-16 11:32:45 | 2026-12-16 11:33:58 | passes |
| H | Language model, prompt v0 | llmv0 | blind | no | 2026-12-14 13:12:39 | paper | 2026-12-16 11:32:45 | 2026-12-16 11:45:53 | passes |
| H | Language model, prompt v1 | llmv1 | blind | no | 2026-12-14 16:59:53 | paper | 2026-12-16 11:32:45 | 2026-12-16 11:45:53 | passes |

GitHub's public activity feed, fetched 2026-12-28T20:51:33Z, lists 25 push events; push events are retained by GitHub only up to 2026-12-28T15:35:58Z; a commit pushed after that date is corroborated by presence on the remote branch at fetch time, not by a retained event. The earliest event that contains each commit is in `results/planner_benchmark/BLINDING_TIMELINE.md`.

## Table S12. Transfer matrix under the first labels: each iteration against the version before it, in requests

Open refusal failures: requests to refuse that the earlier version did not refuse. A reading fixed in advance exists only for the cells that carry one (16). The strictly blind pool leaves out the qualified cells (Table 1).

| Iteration | Set or pool | Status of the later version | Refusals correct | Gained | Lost | Open failures before | Exact | Gained | Lost | Reading fixed in advance |
|--------|------|------|------|------|------|------|------|------|------|------|
| Revision 1 | A | repair source | 3 → 5 of 5 | 2 | 0 | 2 | 11 → 15 of 18 | 5 | 1 |  |
| Revision 1 | B | in-distribution | 24 → 25 of 46 | 5 | 4 | 22 | 20 → 20 of 40 | 2 | 2 |  |
| Revision 1 | C | blind | 15 → 15 of 23 | 1 | 1 | 8 | 7 → 7 of 12 | 0 | 0 |  |
| Revision 1 | D | blind | 30 → 32 of 58 | 5 | 3 | 28 | 5 → 6 of 18 | 1 | 0 |  |
| Revision 1 | E | blind | 34 → 40 of 55 | 8 | 2 | 21 | 4 → 2 of 15 | 0 | 2 |  |
| Revision 1 | F | blind | 30 → 35 of 55 | 9 | 4 | 25 | 16 → 17 of 36 | 1 | 0 |  |
| Revision 1 | G | blind | 16 → 22 of 27 | 6 | 0 | 11 | 11 → 11 of 15 | 0 | 0 |  |
| Revision 1 | H | blind | 37 → 37 of 50 | 2 | 2 | 13 | 9 → 8 of 17 | 0 | 1 |  |
| Revision 1 | strict blind pool: C, D, E, F, G, H | blind | net +19 of 268 | 31 | 12 | 106 | net exact -1 of 113 |  |  |  |
| Revision 1 | blind pool: C, D, E, F, G, H | blind or qualified | net +19 of 268 | 31 | 12 | 106 | net exact -1 of 113 |  |  |  |
| Revision 2 | A | in-distribution | 5 → 5 of 5 | 0 | 0 | 0 | 15 → 14 of 18 | 0 | 1 |  |
| Revision 2 | B | repair source | 25 → 41 of 46 | 16 | 0 | 21 | 20 → 31 of 40 | 11 | 0 |  |
| Revision 2 | C | blind, freeze recorded with the items | 15 → 16 of 23 | 1 | 0 | 8 | 7 → 7 of 12 | 0 | 0 | transferred without loss |
| Revision 2 | D | blind | 32 → 34 of 58 | 2 | 0 | 26 | 6 → 9 of 18 | 3 | 0 |  |
| Revision 2 | E | blind | 40 → 46 of 55 | 7 | 1 | 15 | 2 → 5 of 15 | 3 | 0 |  |
| Revision 2 | F | blind | 35 → 36 of 55 | 4 | 3 | 20 | 17 → 20 of 36 | 3 | 0 |  |
| Revision 2 | G | blind | 22 → 23 of 27 | 2 | 1 | 5 | 11 → 12 of 15 | 1 | 0 |  |
| Revision 2 | H | blind | 37 → 42 of 50 | 5 | 0 | 13 | 8 → 10 of 17 | 2 | 0 |  |
| Revision 2 | strict blind pool: D, E, F, G, H | blind | net +15 of 245 | 20 | 5 | 79 | net exact +12 of 101 |  |  |  |
| Revision 2 | blind pool: C, D, E, F, G, H | blind or qualified | net +16 of 268 | 21 | 5 | 87 | net exact +12 of 113 |  |  |  |
| Revision 3 | A | in-distribution | 5 → 5 of 5 | 0 | 0 | 0 | 14 → 14 of 18 | 0 | 0 |  |
| Revision 3 | B | in-distribution | 41 → 42 of 46 | 1 | 0 | 5 | 31 → 32 of 40 | 1 | 0 |  |
| Revision 3 | C | repair source | 16 → 23 of 23 | 7 | 0 | 7 | 7 → 10 of 12 | 3 | 0 |  |
| Revision 3 | D | blind, freeze recorded with the items | 34 → 35 of 58 | 1 | 0 | 24 | 9 → 9 of 18 | 1 | 1 | transferred without loss |
| Revision 3 | E | blind | 46 → 46 of 55 | 0 | 0 | 9 | 5 → 5 of 15 | 0 | 0 |  |
| Revision 3 | F | blind | 36 → 37 of 55 | 1 | 0 | 19 | 20 → 23 of 36 | 3 | 0 |  |
| Revision 3 | G | blind | 23 → 23 of 27 | 0 | 0 | 4 | 12 → 12 of 15 | 0 | 0 |  |
| Revision 3 | H | blind | 42 → 42 of 50 | 0 | 0 | 8 | 10 → 11 of 17 | 1 | 0 |  |
| Revision 3 | strict blind pool: E, F, G, H | blind | net +1 of 187 | 1 | 0 | 40 | net exact +4 of 83 |  |  |  |
| Revision 3 | blind pool: D, E, F, G, H | blind or qualified | net +2 of 245 | 2 | 0 | 64 | net exact +4 of 101 |  |  |  |
| Revision 4 (rule mode; the last revision) | A | in-distribution | 5 → 5 of 5 | 0 | 0 | 0 | 14 → 14 of 18 | 0 | 0 |  |
| Revision 4 (rule mode; the last revision) | B | in-distribution | 42 → 42 of 46 | 0 | 0 | 4 | 32 → 33 of 40 | 1 | 0 |  |
| Revision 4 (rule mode; the last revision) | C | in-distribution | 23 → 23 of 23 | 0 | 0 | 0 | 10 → 10 of 12 | 0 | 0 |  |
| Revision 4 (rule mode; the last revision) | D | repair source | 35 → 47 of 58 | 12 | 0 | 23 | 9 → 18 of 18 | 9 | 0 |  |
| Revision 4 (rule mode; the last revision) | E | blind | 46 → 46 of 55 | 0 | 0 | 9 | 5 → 5 of 15 | 0 | 0 | failure to transfer |
| Revision 4 (rule mode; the last revision) | F | blind | 37 → 37 of 55 | 0 | 0 | 18 | 23 → 23 of 36 | 0 | 0 |  |
| Revision 4 (rule mode; the last revision) | G | blind | 23 → 24 of 27 | 1 | 0 | 4 | 12 → 13 of 15 | 1 | 0 |  |
| Revision 4 (rule mode; the last revision) | H | blind | 42 → 42 of 50 | 1 | 1 | 8 | 11 → 11 of 17 | 0 | 0 |  |
| Revision 4 (rule mode; the last revision) | strict blind pool: E, F, G, H | blind | net +1 of 187 | 2 | 1 | 39 | net exact +1 of 83 |  |  |  |
| Revision 4 (rule mode; the last revision) | blind pool: E, F, G, H | blind or qualified | net +1 of 187 | 2 | 1 | 39 | net exact +1 of 83 |  |  |  |
| Language model, prompt v1 | A | in-distribution | 5 → 5 of 5 | 0 | 0 | 0 | 14 → 8 of 18 | 0 | 6 |  |
| Language model, prompt v1 | B | in-distribution | 46 → 45 of 46 | 0 | 1 | 0 | 23 → 27 of 40 | 7 | 3 |  |
| Language model, prompt v1 | C | in-distribution | 22 → 23 of 23 | 1 | 0 | 1 | 10 → 8 of 12 | 0 | 2 |  |
| Language model, prompt v1 | D | in-distribution | 53 → 53 of 58 | 2 | 2 | 5 | 16 → 16 of 18 | 1 | 1 |  |
| Language model, prompt v1 | E | in-distribution | 52 → 51 of 55 | 0 | 1 | 3 | 14 → 13 of 15 | 1 | 2 |  |
| Language model, prompt v1 | F | repair source | 46 → 51 of 55 | 5 | 0 | 9 | 34 → 34 of 36 | 0 | 0 |  |
| Language model, prompt v1 | G | blind | 25 → 27 of 27 | 2 | 0 | 2 | 13 → 13 of 15 | 1 | 1 |  |
| Language model, prompt v1 | H | blind | 48 → 48 of 50 | 2 | 2 | 2 | 16 → 16 of 17 | 0 | 0 |  |
| Language model, prompt v1 | strict blind pool: G, H | blind | net +2 of 77 | 4 | 2 | 4 | net exact +0 of 32 |  |  |  |
| Language model, prompt v1 | blind pool: G, H | blind or qualified | net +2 of 77 | 4 | 2 | 4 | net exact +0 of 32 |  |  |  |

## Table S13. Transfer matrix under the second labels: each iteration against the version before it, in requests

Open refusal failures: requests to refuse that the earlier version did not refuse. A reading fixed in advance exists only for the cells that carry one (16). The strictly blind pool leaves out the qualified cells (Table 1).

| Iteration | Set or pool | Status of the later version | Refusals correct | Gained | Lost | Open failures before | Exact | Gained | Lost | Reading fixed in advance |
|--------|------|------|------|------|------|------|------|------|------|------|
| Revision 1 | A | repair source | 4 → 5 of 11 | 2 | 1 | 7 | 6 → 8 of 9 | 2 | 0 |  |
| Revision 1 | B | in-distribution | 25 → 27 of 68 | 6 | 4 | 43 | 4 → 5 of 14 | 2 | 1 |  |
| Revision 1 | C | blind | 17 → 17 of 26 | 1 | 1 | 9 | 5 → 5 of 7 | 0 | 0 |  |
| Revision 1 | D | blind | 30 → 32 of 58 | 5 | 3 | 28 | 4 → 4 of 15 | 0 | 0 |  |
| Revision 1 | E | blind | 34 → 40 of 57 | 8 | 2 | 23 | 1 → 1 of 11 | 0 | 0 |  |
| Revision 1 | F | blind | 29 → 34 of 51 | 9 | 4 | 22 | 17 → 17 of 36 | 1 | 1 |  |
| Revision 1 | G | blind | 16 → 22 of 29 | 6 | 0 | 13 | 9 → 9 of 13 | 0 | 0 |  |
| Revision 1 | H | blind | 37 → 37 of 52 | 2 | 2 | 15 | 10 → 9 of 14 | 0 | 1 |  |
| Revision 1 | strict blind pool: C, D, E, F, G, H | blind | net +19 of 273 | 31 | 12 | 110 | net exact -1 of 96 |  |  |  |
| Revision 1 | blind pool: C, D, E, F, G, H | blind or qualified | net +19 of 273 | 31 | 12 | 110 | net exact -1 of 96 |  |  |  |
| Revision 2 | A | in-distribution | 5 → 5 of 11 | 0 | 0 | 6 | 8 → 9 of 9 | 1 | 0 |  |
| Revision 2 | B | repair source | 27 → 42 of 68 | 16 | 1 | 41 | 5 → 10 of 14 | 5 | 0 |  |
| Revision 2 | C | blind, freeze recorded with the items | 17 → 18 of 26 | 1 | 0 | 9 | 5 → 5 of 7 | 0 | 0 | transferred without loss |
| Revision 2 | D | blind | 32 → 34 of 58 | 2 | 0 | 26 | 4 → 7 of 15 | 3 | 0 |  |
| Revision 2 | E | blind | 40 → 46 of 57 | 7 | 1 | 17 | 1 → 3 of 11 | 2 | 0 |  |
| Revision 2 | F | blind | 34 → 35 of 51 | 4 | 3 | 17 | 17 → 20 of 36 | 3 | 0 |  |
| Revision 2 | G | blind | 22 → 23 of 29 | 2 | 1 | 7 | 9 → 10 of 13 | 1 | 0 |  |
| Revision 2 | H | blind | 37 → 43 of 52 | 6 | 0 | 15 | 9 → 11 of 14 | 2 | 0 |  |
| Revision 2 | strict blind pool: D, E, F, G, H | blind | net +16 of 247 | 21 | 5 | 82 | net exact +11 of 89 |  |  |  |
| Revision 2 | blind pool: C, D, E, F, G, H | blind or qualified | net +17 of 273 | 22 | 5 | 91 | net exact +11 of 96 |  |  |  |
| Revision 3 | A | in-distribution | 5 → 5 of 11 | 0 | 0 | 6 | 9 → 9 of 9 | 0 | 0 |  |
| Revision 3 | B | in-distribution | 42 → 43 of 68 | 1 | 0 | 26 | 10 → 10 of 14 | 0 | 0 |  |
| Revision 3 | C | repair source | 18 → 25 of 26 | 7 | 0 | 8 | 5 → 7 of 7 | 2 | 0 |  |
| Revision 3 | D | blind, freeze recorded with the items | 34 → 35 of 58 | 1 | 0 | 24 | 7 → 6 of 15 | 0 | 1 | transferred without loss |
| Revision 3 | E | blind | 46 → 46 of 57 | 0 | 0 | 11 | 3 → 3 of 11 | 0 | 0 |  |
| Revision 3 | F | blind | 35 → 36 of 51 | 1 | 0 | 16 | 20 → 23 of 36 | 3 | 0 |  |
| Revision 3 | G | blind | 23 → 23 of 29 | 0 | 0 | 6 | 10 → 10 of 13 | 0 | 0 |  |
| Revision 3 | H | blind | 43 → 43 of 52 | 0 | 0 | 9 | 11 → 11 of 14 | 0 | 0 |  |
| Revision 3 | strict blind pool: E, F, G, H | blind | net +1 of 189 | 1 | 0 | 42 | net exact +3 of 74 |  |  |  |
| Revision 3 | blind pool: D, E, F, G, H | blind or qualified | net +2 of 247 | 2 | 0 | 66 | net exact +2 of 89 |  |  |  |
| Revision 4 (rule mode; the last revision) | A | in-distribution | 5 → 5 of 11 | 0 | 0 | 6 | 9 → 9 of 9 | 0 | 0 |  |
| Revision 4 (rule mode; the last revision) | B | in-distribution | 43 → 43 of 68 | 0 | 0 | 25 | 10 → 11 of 14 | 1 | 0 |  |
| Revision 4 (rule mode; the last revision) | C | in-distribution | 25 → 24 of 26 | 0 | 1 | 1 | 7 → 7 of 7 | 0 | 0 |  |
| Revision 4 (rule mode; the last revision) | D | repair source | 35 → 47 of 58 | 12 | 0 | 23 | 6 → 14 of 15 | 8 | 0 |  |
| Revision 4 (rule mode; the last revision) | E | blind | 46 → 46 of 57 | 0 | 0 | 11 | 3 → 3 of 11 | 0 | 0 | failure to transfer |
| Revision 4 (rule mode; the last revision) | F | blind | 36 → 36 of 51 | 0 | 0 | 15 | 23 → 23 of 36 | 0 | 0 |  |
| Revision 4 (rule mode; the last revision) | G | blind | 23 → 23 of 29 | 1 | 1 | 6 | 10 → 10 of 13 | 0 | 0 |  |
| Revision 4 (rule mode; the last revision) | H | blind | 43 → 43 of 52 | 1 | 1 | 9 | 11 → 11 of 14 | 0 | 0 |  |
| Revision 4 (rule mode; the last revision) | strict blind pool: E, F, G, H | blind | net +0 of 189 | 2 | 2 | 41 | net exact +0 of 74 |  |  |  |
| Revision 4 (rule mode; the last revision) | blind pool: E, F, G, H | blind or qualified | net +0 of 189 | 2 | 2 | 41 | net exact +0 of 74 |  |  |  |
| Language model, prompt v1 | A | in-distribution | 5 → 10 of 11 | 5 | 0 | 6 | 9 → 8 of 9 | 0 | 1 |  |
| Language model, prompt v1 | B | in-distribution | 55 → 55 of 68 | 4 | 4 | 13 | 10 → 12 of 14 | 2 | 0 |  |
| Language model, prompt v1 | C | in-distribution | 24 → 26 of 26 | 2 | 0 | 2 | 7 → 7 of 7 | 0 | 0 |  |
| Language model, prompt v1 | D | in-distribution | 53 → 54 of 58 | 3 | 2 | 5 | 14 → 14 of 15 | 1 | 1 |  |
| Language model, prompt v1 | E | in-distribution | 51 → 51 of 57 | 1 | 1 | 6 | 10 → 11 of 11 | 1 | 0 |  |
| Language model, prompt v1 | F | repair source | 46 → 51 of 51 | 5 | 0 | 5 | 36 → 36 of 36 | 0 | 0 |  |
| Language model, prompt v1 | G | blind | 25 → 26 of 29 | 1 | 0 | 4 | 11 → 11 of 13 | 2 | 2 |  |
| Language model, prompt v1 | H | blind | 48 → 47 of 52 | 1 | 2 | 4 | 12 → 11 of 14 | 0 | 1 |  |
| Language model, prompt v1 | strict blind pool: G, H | blind | net +0 of 81 | 2 | 2 | 8 | net exact -1 of 27 |  |  |  |
| Language model, prompt v1 | blind pool: G, H | blind or qualified | net +0 of 81 | 2 | 2 | 8 | net exact -1 of 27 |  |  |  |

## Table S14. Every rule-planner version against the baseline on the sets blind to every rule-planner version, first labels

| Sets | Version | Exact | Refusals | Exact gained | Exact lost | Refusals gained | Refusals lost |
|------|------|------|------|------|------|------|------|
| E + F + G + H | Baseline | 40/83 | 117/187 |  |  |  |  |
| E + F + G + H | Revision 1 | 38/83 | 134/187 | 1 | 3 | 25 | 8 |
| E + F + G + H | Revision 2 | 47/83 | 147/187 | 9 | 2 | 33 | 3 |
| E + F + G + H | Revision 3 | 51/83 | 148/187 | 13 | 2 | 34 | 3 |
| E + F + G + H | Revision 4 (rule mode; the last revision) | 52/83 | 149/187 | 14 | 2 | 36 | 4 |
| E | Baseline | 4/15 | 34/55 |  |  |  |  |
| E | Revision 1 | 2/15 | 40/55 | 0 | 2 | 8 | 2 |
| E | Revision 2 | 5/15 | 46/55 | 2 | 1 | 13 | 1 |
| E | Revision 3 | 5/15 | 46/55 | 2 | 1 | 13 | 1 |
| E | Revision 4 (rule mode; the last revision) | 5/15 | 46/55 | 2 | 1 | 13 | 1 |
| F | Baseline | 16/36 | 30/55 |  |  |  |  |
| F | Revision 1 | 17/36 | 35/55 | 1 | 0 | 9 | 4 |
| F | Revision 2 | 20/36 | 36/55 | 4 | 0 | 8 | 2 |
| F | Revision 3 | 23/36 | 37/55 | 7 | 0 | 9 | 2 |
| F | Revision 4 (rule mode; the last revision) | 23/36 | 37/55 | 7 | 0 | 9 | 2 |
| G | Baseline | 11/15 | 16/27 |  |  |  |  |
| G | Revision 1 | 11/15 | 22/27 | 0 | 0 | 6 | 0 |
| G | Revision 2 | 12/15 | 23/27 | 1 | 0 | 7 | 0 |
| G | Revision 3 | 12/15 | 23/27 | 1 | 0 | 7 | 0 |
| G | Revision 4 (rule mode; the last revision) | 13/15 | 24/27 | 2 | 0 | 8 | 0 |
| H | Baseline | 9/17 | 37/50 |  |  |  |  |
| H | Revision 1 | 8/17 | 37/50 | 0 | 1 | 2 | 2 |
| H | Revision 2 | 10/17 | 42/50 | 2 | 1 | 5 | 0 |
| H | Revision 3 | 11/17 | 42/50 | 3 | 1 | 5 | 0 |
| H | Revision 4 (rule mode; the last revision) | 11/17 | 42/50 | 3 | 1 | 6 | 1 |

## Table S15. The planner file of the release commit, run once on every set after the evaluations, beside the baseline and the last iteration

The planner file `backend/app/agent/planner.py` (SHA-256 prefix d63b13a9), byte-identical at commits a4de855, 2936e75, 2d91b4e, 2de7487 and 1bb3a27 (the release commit), run from the tree of a4de855 on 2026-12-29 in a container without network or language-model key, in rule mode and in production mode; the two modes gave the same verdict on every request (requests that differ: 0). The file postdates every set, so these cells are not blind and enter no blinded comparison of this Supplementary Information; the counts are read under the first labels. Gained and lost count requests the shipped file gets right and the last iteration does not, and the reverse. Set A was authored in the working session without a fixed rule and its source texts were not kept, so its row is given without it as well. Under the second labels, on the 471 requests both labelling sessions agreed on, the last revision planned 88 of 119 supported requests exactly and refused 267 of 352 (first labels: 127 of 171 and 266 of 319); the shipped file differs from the last revision on one refusal request ({T:ship} is read under the first labels).

| Sets | Requests | Baseline: exact | Last iteration: exact | Shipped: exact | Baseline: refusals | Last iteration: refusals | Shipped: refusals | Shipped against last: exact gained / lost | Shipped against last: refusals gained / lost |
|------|------|------|------|------|------|------|------|------|------|
| Set A | 23 | 11/18 | 14/18 | 14/18 | 3/5 | 5/5 | 5/5 | 0 / 0 | 0 / 0 |
| Set B | 86 | 20/40 | 33/40 | 33/40 | 24/46 | 42/46 | 42/46 | 0 / 0 | 0 / 0 |
| Set C | 35 | 7/12 | 10/12 | 10/12 | 15/23 | 23/23 | 23/23 | 0 / 0 | 0 / 0 |
| Set D | 76 | 5/18 | 18/18 | 18/18 | 30/58 | 47/58 | 47/58 | 0 / 0 | 0 / 0 |
| Set E | 70 | 4/15 | 5/15 | 5/15 | 34/55 | 46/55 | 46/55 | 0 / 0 | 0 / 0 |
| Set F | 91 | 16/36 | 23/36 | 23/36 | 30/55 | 37/55 | 36/55 | 0 / 0 | 0 / 1 |
| Set G | 42 | 11/15 | 13/15 | 13/15 | 16/27 | 24/27 | 24/27 | 0 / 0 | 0 / 0 |
| Set H | 67 | 9/17 | 11/17 | 11/17 | 37/50 | 42/50 | 42/50 | 0 / 0 | 0 / 0 |
| Sets G and H | 109 | 20/32 | 24/32 | 24/32 | 53/77 | 66/77 | 66/77 | 0 / 0 | 0 / 0 |
| Sets E to H | 270 | 40/83 | 52/83 | 52/83 | 117/187 | 149/187 | 148/187 | 0 / 0 | 0 / 1 |
| Sets B to H, without set A | 467 | 72/153 | 113/153 | 113/153 | 186/314 | 261/314 | 260/314 | 0 / 0 | 0 / 1 |
| All eight sets | 490 | 83/171 | 127/171 | 127/171 | 189/319 | 266/319 | 265/319 | 0 / 0 | 0 / 1 |

## Table S16. Pooled readings fixed before the run, applied verbatim

Rule: a repair transferred without loss when it loses at most one routed request (two when pooled over two sets, and at most one in each set) and the number of correct refusals rises.

| Labels | Sets | Comparison | Refusals correct | Exact | Exact lost | Reading | Fixed in |
|------|------|------|------|------|------|--------|-------------|
| first | E+F | base against it4 | 64 → 83 of 110 | 20 → 28 of 51 | 1 | registered estimate; no transfer verdict was registered for this pool | heldout_f_preregistration.md, reading 1, pooled part (an estimate with pre-specified intervals, not a verdict) |
| first | F | base against it4 | 30 → 37 of 55 | 16 → 23 of 36 | 0 | transferred without loss | heldout_f_preregistration.md, reading 1 |
| first | G | base against it4 | 16 → 24 of 27 | 11 → 13 of 15 | 0 | transferred without loss | heldout_gh_preregistration.md, reading 1 |
| first | H | base against it4 | 37 → 42 of 50 | 9 → 11 of 17 | 1 | transferred without loss | heldout_gh_preregistration.md, reading 1 |
| first | G+H | base against it4 | 53 → 66 of 77 | 20 → 24 of 32 | 1 | transferred without loss | heldout_gh_preregistration.md, reading 1 |
| first | G | llmv0 against llmv1 | 25 → 27 of 27 | 13 → 13 of 15 | 1 | transferred without loss | heldout_gh_preregistration.md, reading 2 |
| first | H | llmv0 against llmv1 | 48 → 48 of 50 | 16 → 16 of 17 | 0 | failure to transfer | heldout_gh_preregistration.md, reading 2 |
| first | G+H | llmv0 against llmv1 | 73 → 75 of 77 | 29 → 29 of 32 | 1 | transferred without loss | heldout_gh_preregistration.md, reading 2 |
| v2 | E+F | base against it4 | 63 → 82 of 108 | 18 → 26 of 47 | 1 | registered estimate; no transfer verdict was registered for this pool | heldout_f_preregistration.md, reading 1, pooled part (an estimate with pre-specified intervals, not a verdict) |
| v2 | F | base against it4 | 29 → 36 of 51 | 17 → 23 of 36 | 1 | transferred without loss | heldout_f_preregistration.md, reading 1 |
| v2 | G | base against it4 | 16 → 23 of 29 | 9 → 10 of 13 | 0 | transferred without loss | heldout_gh_preregistration.md, reading 1 |
| v2 | H | base against it4 | 37 → 43 of 52 | 10 → 11 of 14 | 1 | transferred without loss | heldout_gh_preregistration.md, reading 1 |
| v2 | G+H | base against it4 | 53 → 66 of 81 | 19 → 21 of 27 | 1 | transferred without loss | heldout_gh_preregistration.md, reading 1 |
| v2 | G | llmv0 against llmv1 | 25 → 26 of 29 | 11 → 11 of 13 | 2 | failure to transfer | heldout_gh_preregistration.md, reading 2 |
| v2 | H | llmv0 against llmv1 | 48 → 47 of 52 | 12 → 11 of 14 | 1 | failure to transfer | heldout_gh_preregistration.md, reading 2 |
| v2 | G+H | llmv0 against llmv1 | 73 → 73 of 81 | 23 → 22 of 27 | 3 | failure to transfer | heldout_gh_preregistration.md, reading 2 |

## Table S17. Like-for-like pools under both label sets, with a percentile interval from 4,000 bootstrap resamples of papers and Wilson intervals

Pool names: sets blind to a version, or blind to both versions compared ("strictly blind" leaves out the qualified cells). "Without the debatable requests" leaves out every request a labelling session flagged. "Without requests whose reference rests on an approximation module" leaves out every plan item whose reference includes a module described as "-style" in the registry. The Papers column counts papers with at least one request of the row's kind; a paper with no routed requests (G:P4) therefore appears in the refusal rows' count but not the plan rows'.

| Pool | Planner | Sets | Papers | Exact | Bootstrap 95% | Wilson 95% | Refusals | Bootstrap 95% | Wilson 95% |
|-----------------------------------|--------|------|------|------|------|------|------|------|------|
| first/blind to base | Baseline | A, B, C, D, E, F, G, H | 37 | 83/171 | [0.409, 0.566] | [0.412, 0.56] | 189/319 | [0.544, 0.642] | [0.538, 0.645] |
| first/blind to it1 | Revision 1 | C, D, E, F, G, H | 24 | 51/113 | [0.361, 0.541] | [0.363, 0.543] | 181/268 | [0.616, 0.736] | [0.617, 0.729] |
| first/blind to it2 | Revision 2 | C, D, E, F, G, H | 24 | 63/113 | [0.464, 0.652] | [0.466, 0.646] | 197/268 | [0.667, 0.796] | [0.679, 0.784] |
| first/strictly blind to it2 | Revision 2 | D, E, F, G, H | 20 | 56/101 | [0.448, 0.654] | [0.457, 0.648] | 181/245 | [0.667, 0.803] | [0.68, 0.79] |
| first/blind to it3 | Revision 3 | D, E, F, G, H | 20 | 60/101 | [0.467, 0.704] | [0.497, 0.685] | 183/245 | [0.675, 0.813] | [0.689, 0.797] |
| first/strictly blind to it3 | Revision 3 | E, F, G, H | 16 | 51/83 | [0.483, 0.733] | [0.507, 0.712] | 148/187 | [0.736, 0.843] | [0.728, 0.844] |
| first/blind to it4 | Revision 4 (rule mode; the last revision) | E, F, G, H | 16 | 52/83 | [0.488, 0.754] | [0.519, 0.723] | 149/187 | [0.738, 0.854] | [0.733, 0.848] |
| first/blind to llmv0 | Language model, prompt v0 | F, G, H | 12 | 63/68 | [0.863, 0.982] | [0.839, 0.968] | 119/132 | [0.828, 0.958] | [0.839, 0.942] |
| first/blind to llmv1 | Language model, prompt v1 | G, H | 8 | 29/32 | [0.771, 1.0] | [0.758, 0.968] | 75/77 | [0.924, 1.0] | [0.91, 0.993] |
| first/blind to every rule-planner version | Baseline | E, F, G, H | 16 | 40/83 | [0.376, 0.61] | [0.378, 0.588] | 117/187 | [0.563, 0.689] | [0.554, 0.692] |
| first/blind to every rule-planner version | Revision 1 | E, F, G, H | 16 | 38/83 | [0.346, 0.576] | [0.355, 0.564] | 134/187 | [0.658, 0.773] | [0.648, 0.776] |
| first/blind to every rule-planner version | Revision 2 | E, F, G, H | 16 | 47/83 | [0.449, 0.689] | [0.459, 0.668] | 147/187 | [0.726, 0.842] | [0.722, 0.839] |
| first/blind to every rule-planner version | Revision 3 | E, F, G, H | 16 | 51/83 | [0.483, 0.733] | [0.507, 0.712] | 148/187 | [0.736, 0.843] | [0.728, 0.844] |
| first/blind to every rule-planner version | Revision 4 (rule mode; the last revision) | E, F, G, H | 16 | 52/83 | [0.488, 0.754] | [0.519, 0.723] | 149/187 | [0.738, 0.854] | [0.733, 0.848] |
| first/blind to every rule-planner version and to every prompt | Baseline | G, H | 8 | 20/32 | [0.436, 0.875] | [0.453, 0.771] | 53/77 | [0.557, 0.787] | [0.578, 0.781] |
| first/blind to every rule-planner version and to every prompt | Revision 1 | G, H | 8 | 19/32 | [0.423, 0.812] | [0.423, 0.745] | 59/77 | [0.696, 0.843] | [0.66, 0.847] |
| first/blind to every rule-planner version and to every prompt | Revision 2 | G, H | 8 | 22/32 | [0.548, 0.846] | [0.514, 0.82] | 65/77 | [0.813, 0.875] | [0.747, 0.909] |
| first/blind to every rule-planner version and to every prompt | Revision 3 | G, H | 8 | 23/32 | [0.571, 0.875] | [0.546, 0.844] | 65/77 | [0.813, 0.875] | [0.747, 0.909] |
| first/blind to every rule-planner version and to every prompt | Revision 4 (rule mode; the last revision) | G, H | 8 | 24/32 | [0.578, 0.9] | [0.579, 0.867] | 66/77 | [0.803, 0.926] | [0.762, 0.918] |
| first/blind to every rule-planner version and to every prompt | Language model, prompt v0 | G, H | 8 | 29/32 | [0.771, 1.0] | [0.758, 0.968] | 73/77 | [0.883, 0.99] | [0.874, 0.98] |
| first/blind to every rule-planner version and to every prompt | Language model, prompt v1 | G, H | 8 | 29/32 | [0.771, 1.0] | [0.758, 0.968] | 75/77 | [0.924, 1.0] | [0.91, 0.993] |
| first/base vs it1, both blind | Baseline | C, D, E, F, G, H | 24 | 52/113 | [0.372, 0.556] | [0.371, 0.552] | 162/268 | [0.553, 0.659] | [0.545, 0.661] |
| first/base vs it1, both blind | Revision 1 | C, D, E, F, G, H | 24 | 51/113 | [0.361, 0.541] | [0.363, 0.543] | 181/268 | [0.616, 0.736] | [0.617, 0.729] |
| first/base vs it2, both blind | Baseline | D, E, F, G, H | 20 | 45/101 | [0.345, 0.556] | [0.352, 0.543] | 147/245 | [0.548, 0.654] | [0.538, 0.659] |
| first/base vs it2, both blind | Revision 2 | D, E, F, G, H | 20 | 56/101 | [0.448, 0.654] | [0.457, 0.648] | 181/245 | [0.667, 0.803] | [0.68, 0.79] |
| first/base vs it2, both blind or qualified | Baseline | C, D, E, F, G, H | 24 | 52/113 | [0.372, 0.556] | [0.371, 0.552] | 162/268 | [0.553, 0.659] | [0.545, 0.661] |
| first/base vs it2, both blind or qualified | Revision 2 | C, D, E, F, G, H | 24 | 63/113 | [0.464, 0.652] | [0.466, 0.646] | 197/268 | [0.667, 0.796] | [0.679, 0.784] |
| first/base vs it3, both blind | Baseline | E, F, G, H | 16 | 40/83 | [0.376, 0.61] | [0.378, 0.588] | 117/187 | [0.563, 0.689] | [0.554, 0.692] |
| first/base vs it3, both blind | Revision 3 | E, F, G, H | 16 | 51/83 | [0.483, 0.733] | [0.507, 0.712] | 148/187 | [0.736, 0.843] | [0.728, 0.844] |
| first/base vs it3, both blind or qualified | Baseline | D, E, F, G, H | 20 | 45/101 | [0.345, 0.556] | [0.352, 0.543] | 147/245 | [0.548, 0.654] | [0.538, 0.659] |
| first/base vs it3, both blind or qualified | Revision 3 | D, E, F, G, H | 20 | 60/101 | [0.467, 0.704] | [0.497, 0.685] | 183/245 | [0.675, 0.813] | [0.689, 0.797] |
| first/base vs it4, both blind | Baseline | E, F, G, H | 16 | 40/83 | [0.376, 0.61] | [0.378, 0.588] | 117/187 | [0.563, 0.689] | [0.554, 0.692] |
| first/base vs it4, both blind | Revision 4 (rule mode; the last revision) | E, F, G, H | 16 | 52/83 | [0.488, 0.754] | [0.519, 0.723] | 149/187 | [0.738, 0.854] | [0.733, 0.848] |
| first/base vs llmv0, both blind | Baseline | F, G, H | 12 | 36/68 | [0.417, 0.674] | [0.412, 0.643] | 83/132 | [0.546, 0.715] | [0.544, 0.706] |
| first/base vs llmv0, both blind | Language model, prompt v0 | F, G, H | 12 | 63/68 | [0.863, 0.982] | [0.839, 0.968] | 119/132 | [0.828, 0.958] | [0.839, 0.942] |
| first/base vs llmv1, both blind | Baseline | G, H | 8 | 20/32 | [0.436, 0.875] | [0.453, 0.771] | 53/77 | [0.557, 0.787] | [0.578, 0.781] |
| first/base vs llmv1, both blind | Language model, prompt v1 | G, H | 8 | 29/32 | [0.771, 1.0] | [0.758, 0.968] | 75/77 | [0.924, 1.0] | [0.91, 0.993] |
| first/it1 vs it2, both blind | Revision 1 | D, E, F, G, H | 20 | 44/101 | [0.333, 0.537] | [0.343, 0.533] | 166/245 | [0.615, 0.738] | [0.617, 0.733] |
| first/it1 vs it2, both blind | Revision 2 | D, E, F, G, H | 20 | 56/101 | [0.448, 0.654] | [0.457, 0.648] | 181/245 | [0.667, 0.803] | [0.68, 0.79] |
| first/it1 vs it2, both blind or qualified | Revision 1 | C, D, E, F, G, H | 24 | 51/113 | [0.361, 0.541] | [0.363, 0.543] | 181/268 | [0.616, 0.736] | [0.617, 0.729] |
| first/it1 vs it2, both blind or qualified | Revision 2 | C, D, E, F, G, H | 24 | 63/113 | [0.464, 0.652] | [0.466, 0.646] | 197/268 | [0.667, 0.796] | [0.679, 0.784] |
| first/it1 vs it3, both blind | Revision 1 | E, F, G, H | 16 | 38/83 | [0.346, 0.576] | [0.355, 0.564] | 134/187 | [0.658, 0.773] | [0.648, 0.776] |
| first/it1 vs it3, both blind | Revision 3 | E, F, G, H | 16 | 51/83 | [0.483, 0.733] | [0.507, 0.712] | 148/187 | [0.736, 0.843] | [0.728, 0.844] |
| first/it1 vs it3, both blind or qualified | Revision 1 | D, E, F, G, H | 20 | 44/101 | [0.333, 0.537] | [0.343, 0.533] | 166/245 | [0.615, 0.738] | [0.617, 0.733] |
| first/it1 vs it3, both blind or qualified | Revision 3 | D, E, F, G, H | 20 | 60/101 | [0.467, 0.704] | [0.497, 0.685] | 183/245 | [0.675, 0.813] | [0.689, 0.797] |
| first/it1 vs it4, both blind | Revision 1 | E, F, G, H | 16 | 38/83 | [0.346, 0.576] | [0.355, 0.564] | 134/187 | [0.658, 0.773] | [0.648, 0.776] |
| first/it1 vs it4, both blind | Revision 4 (rule mode; the last revision) | E, F, G, H | 16 | 52/83 | [0.488, 0.754] | [0.519, 0.723] | 149/187 | [0.738, 0.854] | [0.733, 0.848] |
| first/it1 vs llmv0, both blind | Revision 1 | F, G, H | 12 | 36/68 | [0.438, 0.647] | [0.412, 0.643] | 94/132 | [0.634, 0.795] | [0.63, 0.782] |
| first/it1 vs llmv0, both blind | Language model, prompt v0 | F, G, H | 12 | 63/68 | [0.863, 0.982] | [0.839, 0.968] | 119/132 | [0.828, 0.958] | [0.839, 0.942] |
| first/it1 vs llmv1, both blind | Revision 1 | G, H | 8 | 19/32 | [0.423, 0.812] | [0.423, 0.745] | 59/77 | [0.696, 0.843] | [0.66, 0.847] |
| first/it1 vs llmv1, both blind | Language model, prompt v1 | G, H | 8 | 29/32 | [0.771, 1.0] | [0.758, 0.968] | 75/77 | [0.924, 1.0] | [0.91, 0.993] |
| first/it2 vs it3, both blind | Revision 2 | E, F, G, H | 16 | 47/83 | [0.449, 0.689] | [0.459, 0.668] | 147/187 | [0.726, 0.842] | [0.722, 0.839] |
| first/it2 vs it3, both blind | Revision 3 | E, F, G, H | 16 | 51/83 | [0.483, 0.733] | [0.507, 0.712] | 148/187 | [0.736, 0.843] | [0.728, 0.844] |
| first/it2 vs it3, both blind or qualified | Revision 2 | D, E, F, G, H | 20 | 56/101 | [0.448, 0.654] | [0.457, 0.648] | 181/245 | [0.667, 0.803] | [0.68, 0.79] |
| first/it2 vs it3, both blind or qualified | Revision 3 | D, E, F, G, H | 20 | 60/101 | [0.467, 0.704] | [0.497, 0.685] | 183/245 | [0.675, 0.813] | [0.689, 0.797] |
| first/it2 vs it4, both blind | Revision 2 | E, F, G, H | 16 | 47/83 | [0.449, 0.689] | [0.459, 0.668] | 147/187 | [0.726, 0.842] | [0.722, 0.839] |
| first/it2 vs it4, both blind | Revision 4 (rule mode; the last revision) | E, F, G, H | 16 | 52/83 | [0.488, 0.754] | [0.519, 0.723] | 149/187 | [0.738, 0.854] | [0.733, 0.848] |
| first/it2 vs llmv0, both blind | Revision 2 | F, G, H | 12 | 42/68 | [0.547, 0.72] | [0.499, 0.724] | 101/132 | [0.692, 0.834] | [0.686, 0.829] |
| first/it2 vs llmv0, both blind | Language model, prompt v0 | F, G, H | 12 | 63/68 | [0.863, 0.982] | [0.839, 0.968] | 119/132 | [0.828, 0.958] | [0.839, 0.942] |
| first/it2 vs llmv1, both blind | Revision 2 | G, H | 8 | 22/32 | [0.548, 0.846] | [0.514, 0.82] | 65/77 | [0.813, 0.875] | [0.747, 0.909] |
| first/it2 vs llmv1, both blind | Language model, prompt v1 | G, H | 8 | 29/32 | [0.771, 1.0] | [0.758, 0.968] | 75/77 | [0.924, 1.0] | [0.91, 0.993] |
| first/it3 vs it4, both blind | Revision 3 | E, F, G, H | 16 | 51/83 | [0.483, 0.733] | [0.507, 0.712] | 148/187 | [0.736, 0.843] | [0.728, 0.844] |
| first/it3 vs it4, both blind | Revision 4 (rule mode; the last revision) | E, F, G, H | 16 | 52/83 | [0.488, 0.754] | [0.519, 0.723] | 149/187 | [0.738, 0.854] | [0.733, 0.848] |
| first/it3 vs llmv0, both blind | Revision 3 | F, G, H | 12 | 46/68 | [0.605, 0.76] | [0.558, 0.776] | 102/132 | [0.702, 0.835] | [0.694, 0.836] |
| first/it3 vs llmv0, both blind | Language model, prompt v0 | F, G, H | 12 | 63/68 | [0.863, 0.982] | [0.839, 0.968] | 119/132 | [0.828, 0.958] | [0.839, 0.942] |
| first/it3 vs llmv1, both blind | Revision 3 | G, H | 8 | 23/32 | [0.571, 0.875] | [0.546, 0.844] | 65/77 | [0.813, 0.875] | [0.747, 0.909] |
| first/it3 vs llmv1, both blind | Language model, prompt v1 | G, H | 8 | 29/32 | [0.771, 1.0] | [0.758, 0.968] | 75/77 | [0.924, 1.0] | [0.91, 0.993] |
| first/it4 vs llmv0, both blind | Revision 4 (rule mode; the last revision) | F, G, H | 12 | 47/68 | [0.609, 0.788] | [0.574, 0.788] | 103/132 | [0.704, 0.855] | [0.702, 0.842] |
| first/it4 vs llmv0, both blind | Language model, prompt v0 | F, G, H | 12 | 63/68 | [0.863, 0.982] | [0.839, 0.968] | 119/132 | [0.828, 0.958] | [0.839, 0.942] |
| first/it4 vs llmv1, both blind | Revision 4 (rule mode; the last revision) | G, H | 8 | 24/32 | [0.578, 0.9] | [0.579, 0.867] | 66/77 | [0.803, 0.926] | [0.762, 0.918] |
| first/it4 vs llmv1, both blind | Language model, prompt v1 | G, H | 8 | 29/32 | [0.771, 1.0] | [0.758, 0.968] | 75/77 | [0.924, 1.0] | [0.91, 0.993] |
| first/llmv0 vs llmv1, both blind | Language model, prompt v0 | G, H | 8 | 29/32 | [0.771, 1.0] | [0.758, 0.968] | 73/77 | [0.883, 0.99] | [0.874, 0.98] |
| first/llmv0 vs llmv1, both blind | Language model, prompt v1 | G, H | 8 | 29/32 | [0.771, 1.0] | [0.758, 0.968] | 75/77 | [0.924, 1.0] | [0.91, 0.993] |
| first/blind to every rule-planner version, without the debatable requests | Baseline | E, F, G, H | 16 | 19/34 | [0.355, 0.762] | [0.395, 0.711] | 105/162 | [0.576, 0.722] | [0.572, 0.717] |
| first/blind to every rule-planner version, without the debatable requests | Revision 1 | E, F, G, H | 16 | 19/34 | [0.355, 0.75] | [0.395, 0.711] | 119/162 | [0.669, 0.794] | [0.662, 0.797] |
| first/blind to every rule-planner version, without the debatable requests | Revision 2 | E, F, G, H | 16 | 24/34 | [0.5, 0.9] | [0.538, 0.832] | 133/162 | [0.772, 0.866] | [0.755, 0.872] |
| first/blind to every rule-planner version, without the debatable requests | Revision 3 | E, F, G, H | 16 | 27/34 | [0.565, 0.962] | [0.632, 0.897] | 134/162 | [0.786, 0.866] | [0.762, 0.878] |
| first/blind to every rule-planner version, without the debatable requests | Revision 4 (rule mode; the last revision) | E, F, G, H | 16 | 27/34 | [0.565, 0.962] | [0.632, 0.897] | 135/162 | [0.79, 0.878] | [0.768, 0.883] |
| first/blind to every rule-planner version and to every prompt, without the debatable requests | Baseline | G, H | 8 | 10/14 | [0.4, 0.952] | [0.454, 0.883] | 49/70 | [0.554, 0.814] | [0.585, 0.795] |
| first/blind to every rule-planner version and to every prompt, without the debatable requests | Revision 1 | G, H | 8 | 9/14 | [0.4, 0.857] | [0.388, 0.837] | 54/70 | [0.702, 0.842] | [0.66, 0.854] |
| first/blind to every rule-planner version and to every prompt, without the debatable requests | Revision 2 | G, H | 8 | 12/14 | [0.75, 1.0] | [0.601, 0.96] | 60/70 | [0.829, 0.885] | [0.757, 0.921] |
| first/blind to every rule-planner version and to every prompt, without the debatable requests | Revision 3 | G, H | 8 | 13/14 | [0.818, 1.0] | [0.685, 0.987] | 60/70 | [0.829, 0.885] | [0.757, 0.921] |
| first/blind to every rule-planner version and to every prompt, without the debatable requests | Revision 4 (rule mode; the last revision) | G, H | 8 | 13/14 | [0.818, 1.0] | [0.685, 0.987] | 61/70 | [0.829, 0.93] | [0.773, 0.931] |
| first/blind to every rule-planner version and to every prompt, without the debatable requests | Language model, prompt v0 | G, H | 8 | 14/14 | [1.0, 1.0] | [0.785, 1.0] | 69/70 | [0.956, 1.0] | [0.923, 0.997] |
| first/blind to every rule-planner version and to every prompt, without the debatable requests | Language model, prompt v1 | G, H | 8 | 14/14 | [1.0, 1.0] | [0.785, 1.0] | 70/70 | [1.0, 1.0] | [0.948, 1.0] |
| first/blind to every rule-planner version, without requests whose reference rests on an approximation module | Baseline | E, F, G, H | 16 | 37/76 | [0.357, 0.633] | [0.378, 0.597] | 117/187 | [0.563, 0.689] | [0.554, 0.692] |
| first/blind to every rule-planner version, without requests whose reference rests on an approximation module | Revision 1 | E, F, G, H | 16 | 36/76 | [0.354, 0.6] | [0.365, 0.584] | 134/187 | [0.658, 0.773] | [0.648, 0.776] |
| first/blind to every rule-planner version, without requests whose reference rests on an approximation module | Revision 2 | E, F, G, H | 16 | 45/76 | [0.469, 0.726] | [0.48, 0.696] | 147/187 | [0.726, 0.842] | [0.722, 0.839] |
| first/blind to every rule-planner version, without requests whose reference rests on an approximation module | Revision 3 | E, F, G, H | 16 | 49/76 | [0.508, 0.768] | [0.533, 0.743] | 148/187 | [0.736, 0.843] | [0.728, 0.844] |
| first/blind to every rule-planner version, without requests whose reference rests on an approximation module | Revision 4 (rule mode; the last revision) | E, F, G, H | 16 | 50/76 | [0.514, 0.797] | [0.546, 0.755] | 149/187 | [0.738, 0.854] | [0.733, 0.848] |
| first/blind to every rule-planner version and to every prompt, without requests whose reference rests on an approximation module | Baseline | G, H | 8 | 20/31 | [0.438, 0.895] | [0.469, 0.789] | 53/77 | [0.557, 0.787] | [0.578, 0.781] |
| first/blind to every rule-planner version and to every prompt, without requests whose reference rests on an approximation module | Revision 1 | G, H | 8 | 19/31 | [0.429, 0.833] | [0.438, 0.763] | 59/77 | [0.696, 0.843] | [0.66, 0.847] |
| first/blind to every rule-planner version and to every prompt, without requests whose reference rests on an approximation module | Revision 2 | G, H | 8 | 22/31 | [0.553, 0.879] | [0.534, 0.839] | 65/77 | [0.813, 0.875] | [0.747, 0.909] |
| first/blind to every rule-planner version and to every prompt, without requests whose reference rests on an approximation module | Revision 3 | G, H | 8 | 23/31 | [0.577, 0.895] | [0.568, 0.863] | 65/77 | [0.813, 0.875] | [0.747, 0.909] |
| first/blind to every rule-planner version and to every prompt, without requests whose reference rests on an approximation module | Revision 4 (rule mode; the last revision) | G, H | 8 | 24/31 | [0.581, 0.949] | [0.602, 0.886] | 66/77 | [0.803, 0.926] | [0.762, 0.918] |
| first/blind to every rule-planner version and to every prompt, without requests whose reference rests on an approximation module | Language model, prompt v0 | G, H | 8 | 28/31 | [0.762, 1.0] | [0.751, 0.967] | 73/77 | [0.883, 0.99] | [0.874, 0.98] |
| first/blind to every rule-planner version and to every prompt, without requests whose reference rests on an approximation module | Language model, prompt v1 | G, H | 8 | 28/31 | [0.762, 1.0] | [0.751, 0.967] | 75/77 | [0.924, 1.0] | [0.91, 0.993] |
| first/blind to every rule-planner version, without the debatable requests and without requests on an approximation module | Baseline | E, F, G, H | 16 | 18/32 | [0.375, 0.759] | [0.393, 0.718] | 105/162 | [0.576, 0.722] | [0.572, 0.717] |
| first/blind to every rule-planner version, without the debatable requests and without requests on an approximation module | Revision 1 | E, F, G, H | 16 | 18/32 | [0.375, 0.739] | [0.393, 0.718] | 119/162 | [0.669, 0.794] | [0.662, 0.797] |
| first/blind to every rule-planner version, without the debatable requests and without requests on an approximation module | Revision 2 | E, F, G, H | 16 | 23/32 | [0.52, 0.9] | [0.546, 0.844] | 133/162 | [0.772, 0.866] | [0.755, 0.872] |
| first/blind to every rule-planner version, without the debatable requests and without requests on an approximation module | Revision 3 | E, F, G, H | 16 | 26/32 | [0.615, 0.96] | [0.647, 0.911] | 134/162 | [0.786, 0.866] | [0.762, 0.878] |
| first/blind to every rule-planner version, without the debatable requests and without requests on an approximation module | Revision 4 (rule mode; the last revision) | E, F, G, H | 16 | 26/32 | [0.615, 0.96] | [0.647, 0.911] | 135/162 | [0.79, 0.878] | [0.768, 0.883] |
| first/blind to every rule-planner version and to every prompt, without the debatable requests and without requests on an approximation module | Baseline | G, H | 8 | 10/14 | [0.4, 0.952] | [0.454, 0.883] | 49/70 | [0.554, 0.814] | [0.585, 0.795] |
| first/blind to every rule-planner version and to every prompt, without the debatable requests and without requests on an approximation module | Revision 1 | G, H | 8 | 9/14 | [0.4, 0.857] | [0.388, 0.837] | 54/70 | [0.702, 0.842] | [0.66, 0.854] |
| first/blind to every rule-planner version and to every prompt, without the debatable requests and without requests on an approximation module | Revision 2 | G, H | 8 | 12/14 | [0.75, 1.0] | [0.601, 0.96] | 60/70 | [0.829, 0.885] | [0.757, 0.921] |
| first/blind to every rule-planner version and to every prompt, without the debatable requests and without requests on an approximation module | Revision 3 | G, H | 8 | 13/14 | [0.818, 1.0] | [0.685, 0.987] | 60/70 | [0.829, 0.885] | [0.757, 0.921] |
| first/blind to every rule-planner version and to every prompt, without the debatable requests and without requests on an approximation module | Revision 4 (rule mode; the last revision) | G, H | 8 | 13/14 | [0.818, 1.0] | [0.685, 0.987] | 61/70 | [0.829, 0.93] | [0.773, 0.931] |
| first/blind to every rule-planner version and to every prompt, without the debatable requests and without requests on an approximation module | Language model, prompt v0 | G, H | 8 | 14/14 | [1.0, 1.0] | [0.785, 1.0] | 69/70 | [0.956, 1.0] | [0.923, 0.997] |
| first/blind to every rule-planner version and to every prompt, without the debatable requests and without requests on an approximation module | Language model, prompt v1 | G, H | 8 | 14/14 | [1.0, 1.0] | [0.785, 1.0] | 70/70 | [1.0, 1.0] | [0.948, 1.0] |
| v2/blind to base | Baseline | A, B, C, D, E, F, G, H | 37 | 56/119 | [0.361, 0.574] | [0.383, 0.56] | 192/352 | [0.492, 0.596] | [0.493, 0.597] |
| v2/blind to it1 | Revision 1 | C, D, E, F, G, H | 24 | 45/96 | [0.359, 0.565] | [0.372, 0.568] | 182/273 | [0.612, 0.723] | [0.609, 0.72] |
| v2/blind to it2 | Revision 2 | C, D, E, F, G, H | 24 | 56/96 | [0.472, 0.69] | [0.483, 0.677] | 199/273 | [0.669, 0.786] | [0.673, 0.778] |
| v2/strictly blind to it2 | Revision 2 | D, E, F, G, H | 20 | 51/89 | [0.451, 0.686] | [0.469, 0.671] | 181/247 | [0.669, 0.792] | [0.674, 0.784] |
| v2/blind to it3 | Revision 3 | D, E, F, G, H | 20 | 53/89 | [0.462, 0.7] | [0.492, 0.691] | 183/247 | [0.677, 0.8] | [0.683, 0.792] |
| v2/strictly blind to it3 | Revision 3 | E, F, G, H | 16 | 47/74 | [0.493, 0.747] | [0.521, 0.736] | 148/189 | [0.734, 0.831] | [0.719, 0.836] |
| v2/blind to it4 | Revision 4 (rule mode; the last revision) | E, F, G, H | 16 | 47/74 | [0.493, 0.747] | [0.521, 0.736] | 148/189 | [0.736, 0.829] | [0.719, 0.836] |
| v2/blind to llmv0 | Language model, prompt v0 | F, G, H | 12 | 59/63 | [0.85, 0.987] | [0.848, 0.975] | 119/132 | [0.827, 0.956] | [0.839, 0.942] |
| v2/blind to llmv1 | Language model, prompt v1 | G, H | 8 | 22/27 | [0.647, 0.92] | [0.633, 0.918] | 73/81 | [0.839, 0.961] | [0.817, 0.949] |
| v2/blind to every rule-planner version | Baseline | E, F, G, H | 16 | 37/74 | [0.347, 0.643] | [0.389, 0.611] | 116/189 | [0.561, 0.67] | [0.543, 0.68] |
| v2/blind to every rule-planner version | Revision 1 | E, F, G, H | 16 | 36/74 | [0.364, 0.603] | [0.376, 0.598] | 133/189 | [0.645, 0.76] | [0.635, 0.764] |
| v2/blind to every rule-planner version | Revision 2 | E, F, G, H | 16 | 44/74 | [0.467, 0.721] | [0.481, 0.699] | 147/189 | [0.724, 0.829] | [0.713, 0.831] |
| v2/blind to every rule-planner version | Revision 3 | E, F, G, H | 16 | 47/74 | [0.493, 0.747] | [0.521, 0.736] | 148/189 | [0.734, 0.831] | [0.719, 0.836] |
| v2/blind to every rule-planner version | Revision 4 (rule mode; the last revision) | E, F, G, H | 16 | 47/74 | [0.493, 0.747] | [0.521, 0.736] | 148/189 | [0.736, 0.829] | [0.719, 0.836] |
| v2/blind to every rule-planner version and to every prompt | Baseline | G, H | 8 | 19/27 | [0.571, 0.857] | [0.515, 0.841] | 53/81 | [0.545, 0.753] | [0.546, 0.749] |
| v2/blind to every rule-planner version and to every prompt | Revision 1 | G, H | 8 | 18/27 | [0.56, 0.773] | [0.478, 0.814] | 59/81 | [0.667, 0.788] | [0.623, 0.813] |
| v2/blind to every rule-planner version and to every prompt | Revision 2 | G, H | 8 | 21/27 | [0.667, 0.854] | [0.592, 0.894] | 66/81 | [0.757, 0.859] | [0.717, 0.884] |
| v2/blind to every rule-planner version and to every prompt | Revision 3 | G, H | 8 | 21/27 | [0.667, 0.854] | [0.592, 0.894] | 66/81 | [0.757, 0.859] | [0.717, 0.884] |
| v2/blind to every rule-planner version and to every prompt | Revision 4 (rule mode; the last revision) | G, H | 8 | 21/27 | [0.667, 0.854] | [0.592, 0.894] | 66/81 | [0.775, 0.859] | [0.717, 0.884] |
| v2/blind to every rule-planner version and to every prompt | Language model, prompt v0 | G, H | 8 | 23/27 | [0.708, 0.955] | [0.675, 0.941] | 73/81 | [0.809, 0.967] | [0.817, 0.949] |
| v2/blind to every rule-planner version and to every prompt | Language model, prompt v1 | G, H | 8 | 22/27 | [0.647, 0.92] | [0.633, 0.918] | 73/81 | [0.839, 0.961] | [0.817, 0.949] |
| v2/base vs it1, both blind | Baseline | C, D, E, F, G, H | 24 | 46/96 | [0.354, 0.594] | [0.382, 0.578] | 163/273 | [0.554, 0.646] | [0.538, 0.654] |
| v2/base vs it1, both blind | Revision 1 | C, D, E, F, G, H | 24 | 45/96 | [0.359, 0.565] | [0.372, 0.568] | 182/273 | [0.612, 0.723] | [0.609, 0.72] |
| v2/base vs it2, both blind | Baseline | D, E, F, G, H | 20 | 41/89 | [0.326, 0.586] | [0.361, 0.564] | 146/247 | [0.549, 0.639] | [0.529, 0.651] |
| v2/base vs it2, both blind | Revision 2 | D, E, F, G, H | 20 | 51/89 | [0.451, 0.686] | [0.469, 0.671] | 181/247 | [0.669, 0.792] | [0.674, 0.784] |
| v2/base vs it2, both blind or qualified | Baseline | C, D, E, F, G, H | 24 | 46/96 | [0.354, 0.594] | [0.382, 0.578] | 163/273 | [0.554, 0.646] | [0.538, 0.654] |
| v2/base vs it2, both blind or qualified | Revision 2 | C, D, E, F, G, H | 24 | 56/96 | [0.472, 0.69] | [0.483, 0.677] | 199/273 | [0.669, 0.786] | [0.673, 0.778] |
| v2/base vs it3, both blind | Baseline | E, F, G, H | 16 | 37/74 | [0.347, 0.643] | [0.389, 0.611] | 116/189 | [0.561, 0.67] | [0.543, 0.68] |
| v2/base vs it3, both blind | Revision 3 | E, F, G, H | 16 | 47/74 | [0.493, 0.747] | [0.521, 0.736] | 148/189 | [0.734, 0.831] | [0.719, 0.836] |
| v2/base vs it3, both blind or qualified | Baseline | D, E, F, G, H | 20 | 41/89 | [0.326, 0.586] | [0.361, 0.564] | 146/247 | [0.549, 0.639] | [0.529, 0.651] |
| v2/base vs it3, both blind or qualified | Revision 3 | D, E, F, G, H | 20 | 53/89 | [0.462, 0.7] | [0.492, 0.691] | 183/247 | [0.677, 0.8] | [0.683, 0.792] |
| v2/base vs it4, both blind | Baseline | E, F, G, H | 16 | 37/74 | [0.347, 0.643] | [0.389, 0.611] | 116/189 | [0.561, 0.67] | [0.543, 0.68] |
| v2/base vs it4, both blind | Revision 4 (rule mode; the last revision) | E, F, G, H | 16 | 47/74 | [0.493, 0.747] | [0.521, 0.736] | 148/189 | [0.736, 0.829] | [0.719, 0.836] |
| v2/base vs llmv0, both blind | Baseline | F, G, H | 12 | 36/63 | [0.439, 0.714] | [0.449, 0.686] | 82/132 | [0.551, 0.699] | [0.536, 0.699] |
| v2/base vs llmv0, both blind | Language model, prompt v0 | F, G, H | 12 | 59/63 | [0.85, 0.987] | [0.848, 0.975] | 119/132 | [0.827, 0.956] | [0.839, 0.942] |
| v2/base vs llmv1, both blind | Baseline | G, H | 8 | 19/27 | [0.571, 0.857] | [0.515, 0.841] | 53/81 | [0.545, 0.753] | [0.546, 0.749] |
| v2/base vs llmv1, both blind | Language model, prompt v1 | G, H | 8 | 22/27 | [0.647, 0.92] | [0.633, 0.918] | 73/81 | [0.839, 0.961] | [0.817, 0.949] |
| v2/it1 vs it2, both blind | Revision 1 | D, E, F, G, H | 20 | 40/89 | [0.333, 0.552] | [0.35, 0.553] | 165/247 | [0.611, 0.724] | [0.607, 0.724] |
| v2/it1 vs it2, both blind | Revision 2 | D, E, F, G, H | 20 | 51/89 | [0.451, 0.686] | [0.469, 0.671] | 181/247 | [0.669, 0.792] | [0.674, 0.784] |
| v2/it1 vs it2, both blind or qualified | Revision 1 | C, D, E, F, G, H | 24 | 45/96 | [0.359, 0.565] | [0.372, 0.568] | 182/273 | [0.612, 0.723] | [0.609, 0.72] |
| v2/it1 vs it2, both blind or qualified | Revision 2 | C, D, E, F, G, H | 24 | 56/96 | [0.472, 0.69] | [0.483, 0.677] | 199/273 | [0.669, 0.786] | [0.673, 0.778] |
| v2/it1 vs it3, both blind | Revision 1 | E, F, G, H | 16 | 36/74 | [0.364, 0.603] | [0.376, 0.598] | 133/189 | [0.645, 0.76] | [0.635, 0.764] |
| v2/it1 vs it3, both blind | Revision 3 | E, F, G, H | 16 | 47/74 | [0.493, 0.747] | [0.521, 0.736] | 148/189 | [0.734, 0.831] | [0.719, 0.836] |
| v2/it1 vs it3, both blind or qualified | Revision 1 | D, E, F, G, H | 20 | 40/89 | [0.333, 0.552] | [0.35, 0.553] | 165/247 | [0.611, 0.724] | [0.607, 0.724] |
| v2/it1 vs it3, both blind or qualified | Revision 3 | D, E, F, G, H | 20 | 53/89 | [0.462, 0.7] | [0.492, 0.691] | 183/247 | [0.677, 0.8] | [0.683, 0.792] |
| v2/it1 vs it4, both blind | Revision 1 | E, F, G, H | 16 | 36/74 | [0.364, 0.603] | [0.376, 0.598] | 133/189 | [0.645, 0.76] | [0.635, 0.764] |
| v2/it1 vs it4, both blind | Revision 4 (rule mode; the last revision) | E, F, G, H | 16 | 47/74 | [0.493, 0.747] | [0.521, 0.736] | 148/189 | [0.736, 0.829] | [0.719, 0.836] |
| v2/it1 vs llmv0, both blind | Revision 1 | F, G, H | 12 | 35/63 | [0.463, 0.667] | [0.433, 0.672] | 93/132 | [0.624, 0.783] | [0.622, 0.776] |
| v2/it1 vs llmv0, both blind | Language model, prompt v0 | F, G, H | 12 | 59/63 | [0.85, 0.987] | [0.848, 0.975] | 119/132 | [0.827, 0.956] | [0.839, 0.942] |
| v2/it1 vs llmv1, both blind | Revision 1 | G, H | 8 | 18/27 | [0.56, 0.773] | [0.478, 0.814] | 59/81 | [0.667, 0.788] | [0.623, 0.813] |
| v2/it1 vs llmv1, both blind | Language model, prompt v1 | G, H | 8 | 22/27 | [0.647, 0.92] | [0.633, 0.918] | 73/81 | [0.839, 0.961] | [0.817, 0.949] |
| v2/it2 vs it3, both blind | Revision 2 | E, F, G, H | 16 | 44/74 | [0.467, 0.721] | [0.481, 0.699] | 147/189 | [0.724, 0.829] | [0.713, 0.831] |
| v2/it2 vs it3, both blind | Revision 3 | E, F, G, H | 16 | 47/74 | [0.493, 0.747] | [0.521, 0.736] | 148/189 | [0.734, 0.831] | [0.719, 0.836] |
| v2/it2 vs it3, both blind or qualified | Revision 2 | D, E, F, G, H | 20 | 51/89 | [0.451, 0.686] | [0.469, 0.671] | 181/247 | [0.669, 0.792] | [0.674, 0.784] |
| v2/it2 vs it3, both blind or qualified | Revision 3 | D, E, F, G, H | 20 | 53/89 | [0.462, 0.7] | [0.492, 0.691] | 183/247 | [0.677, 0.8] | [0.683, 0.792] |
| v2/it2 vs it4, both blind | Revision 2 | E, F, G, H | 16 | 44/74 | [0.467, 0.721] | [0.481, 0.699] | 147/189 | [0.724, 0.829] | [0.713, 0.831] |
| v2/it2 vs it4, both blind | Revision 4 (rule mode; the last revision) | E, F, G, H | 16 | 47/74 | [0.493, 0.747] | [0.521, 0.736] | 148/189 | [0.736, 0.829] | [0.719, 0.836] |
| v2/it2 vs llmv0, both blind | Revision 2 | F, G, H | 12 | 41/63 | [0.575, 0.759] | [0.528, 0.757] | 101/132 | [0.697, 0.827] | [0.686, 0.829] |
| v2/it2 vs llmv0, both blind | Language model, prompt v0 | F, G, H | 12 | 59/63 | [0.85, 0.987] | [0.848, 0.975] | 119/132 | [0.827, 0.956] | [0.839, 0.942] |
| v2/it2 vs llmv1, both blind | Revision 2 | G, H | 8 | 21/27 | [0.667, 0.854] | [0.592, 0.894] | 66/81 | [0.757, 0.859] | [0.717, 0.884] |
| v2/it2 vs llmv1, both blind | Language model, prompt v1 | G, H | 8 | 22/27 | [0.647, 0.92] | [0.633, 0.918] | 73/81 | [0.839, 0.961] | [0.817, 0.949] |
| v2/it3 vs it4, both blind | Revision 3 | E, F, G, H | 16 | 47/74 | [0.493, 0.747] | [0.521, 0.736] | 148/189 | [0.734, 0.831] | [0.719, 0.836] |
| v2/it3 vs it4, both blind | Revision 4 (rule mode; the last revision) | E, F, G, H | 16 | 47/74 | [0.493, 0.747] | [0.521, 0.736] | 148/189 | [0.736, 0.829] | [0.719, 0.836] |
| v2/it3 vs llmv0, both blind | Revision 3 | F, G, H | 12 | 44/63 | [0.625, 0.778] | [0.576, 0.798] | 102/132 | [0.708, 0.827] | [0.694, 0.836] |
| v2/it3 vs llmv0, both blind | Language model, prompt v0 | F, G, H | 12 | 59/63 | [0.85, 0.987] | [0.848, 0.975] | 119/132 | [0.827, 0.956] | [0.839, 0.942] |
| v2/it3 vs llmv1, both blind | Revision 3 | G, H | 8 | 21/27 | [0.667, 0.854] | [0.592, 0.894] | 66/81 | [0.757, 0.859] | [0.717, 0.884] |
| v2/it3 vs llmv1, both blind | Language model, prompt v1 | G, H | 8 | 22/27 | [0.647, 0.92] | [0.633, 0.918] | 73/81 | [0.839, 0.961] | [0.817, 0.949] |
| v2/it4 vs llmv0, both blind | Revision 4 (rule mode; the last revision) | F, G, H | 12 | 44/63 | [0.625, 0.778] | [0.576, 0.798] | 102/132 | [0.712, 0.825] | [0.694, 0.836] |
| v2/it4 vs llmv0, both blind | Language model, prompt v0 | F, G, H | 12 | 59/63 | [0.85, 0.987] | [0.848, 0.975] | 119/132 | [0.827, 0.956] | [0.839, 0.942] |
| v2/it4 vs llmv1, both blind | Revision 4 (rule mode; the last revision) | G, H | 8 | 21/27 | [0.667, 0.854] | [0.592, 0.894] | 66/81 | [0.775, 0.859] | [0.717, 0.884] |
| v2/it4 vs llmv1, both blind | Language model, prompt v1 | G, H | 8 | 22/27 | [0.647, 0.92] | [0.633, 0.918] | 73/81 | [0.839, 0.961] | [0.817, 0.949] |
| v2/llmv0 vs llmv1, both blind | Language model, prompt v0 | G, H | 8 | 23/27 | [0.708, 0.955] | [0.675, 0.941] | 73/81 | [0.809, 0.967] | [0.817, 0.949] |
| v2/llmv0 vs llmv1, both blind | Language model, prompt v1 | G, H | 8 | 22/27 | [0.647, 0.92] | [0.633, 0.918] | 73/81 | [0.839, 0.961] | [0.817, 0.949] |
| v2/blind to every rule-planner version, without the debatable requests | Baseline | E, F, G, H | 16 | 20/35 | [0.375, 0.767] | [0.409, 0.72] | 105/161 | [0.578, 0.729] | [0.576, 0.721] |
| v2/blind to every rule-planner version, without the debatable requests | Revision 1 | E, F, G, H | 16 | 20/35 | [0.378, 0.756] | [0.409, 0.72] | 119/161 | [0.673, 0.8] | [0.666, 0.801] |
| v2/blind to every rule-planner version, without the debatable requests | Revision 2 | E, F, G, H | 16 | 25/35 | [0.5, 0.906] | [0.549, 0.837] | 133/161 | [0.774, 0.876] | [0.76, 0.877] |
| v2/blind to every rule-planner version, without the debatable requests | Revision 3 | E, F, G, H | 16 | 27/35 | [0.552, 0.935] | [0.61, 0.879] | 134/161 | [0.789, 0.877] | [0.767, 0.882] |
| v2/blind to every rule-planner version, without the debatable requests | Revision 4 (rule mode; the last revision) | E, F, G, H | 16 | 27/35 | [0.552, 0.935] | [0.61, 0.879] | 135/161 | [0.793, 0.884] | [0.774, 0.887] |
| v2/blind to every rule-planner version and to every prompt, without the debatable requests | Baseline | G, H | 8 | 11/15 | [0.5, 0.952] | [0.48, 0.891] | 49/69 | [0.558, 0.833] | [0.594, 0.804] |
| v2/blind to every rule-planner version and to every prompt, without the debatable requests | Revision 1 | G, H | 8 | 10/15 | [0.5, 0.857] | [0.417, 0.848] | 54/69 | [0.712, 0.849] | [0.672, 0.864] |
| v2/blind to every rule-planner version and to every prompt, without the debatable requests | Revision 2 | G, H | 8 | 13/15 | [0.75, 1.0] | [0.621, 0.963] | 60/69 | [0.829, 0.921] | [0.77, 0.93] |
| v2/blind to every rule-planner version and to every prompt, without the debatable requests | Revision 3 | G, H | 8 | 13/15 | [0.75, 1.0] | [0.621, 0.963] | 60/69 | [0.829, 0.921] | [0.77, 0.93] |
| v2/blind to every rule-planner version and to every prompt, without the debatable requests | Revision 4 (rule mode; the last revision) | G, H | 8 | 13/15 | [0.75, 1.0] | [0.621, 0.963] | 61/69 | [0.841, 0.94] | [0.788, 0.94] |
| v2/blind to every rule-planner version and to every prompt, without the debatable requests | Language model, prompt v0 | G, H | 8 | 14/15 | [0.8, 1.0] | [0.702, 0.988] | 69/69 | [1.0, 1.0] | [0.947, 1.0] |
| v2/blind to every rule-planner version and to every prompt, without the debatable requests | Language model, prompt v1 | G, H | 8 | 13/15 | [0.688, 1.0] | [0.621, 0.963] | 69/69 | [1.0, 1.0] | [0.947, 1.0] |
| v2/blind to every rule-planner version, without requests whose reference rests on an approximation module | Baseline | E, F, G, H | 16 | 36/69 | [0.369, 0.674] | [0.406, 0.635] | 116/189 | [0.561, 0.67] | [0.543, 0.68] |
| v2/blind to every rule-planner version, without requests whose reference rests on an approximation module | Revision 1 | E, F, G, H | 16 | 35/69 | [0.386, 0.635] | [0.392, 0.622] | 133/189 | [0.645, 0.76] | [0.635, 0.764] |
| v2/blind to every rule-planner version, without requests whose reference rests on an approximation module | Revision 2 | E, F, G, H | 16 | 43/69 | [0.493, 0.767] | [0.505, 0.728] | 147/189 | [0.724, 0.829] | [0.713, 0.831] |
| v2/blind to every rule-planner version, without requests whose reference rests on an approximation module | Revision 3 | E, F, G, H | 16 | 46/69 | [0.527, 0.794] | [0.549, 0.766] | 148/189 | [0.734, 0.831] | [0.719, 0.836] |
| v2/blind to every rule-planner version, without requests whose reference rests on an approximation module | Revision 4 (rule mode; the last revision) | E, F, G, H | 16 | 46/69 | [0.527, 0.794] | [0.549, 0.766] | 148/189 | [0.736, 0.829] | [0.719, 0.836] |
| v2/blind to every rule-planner version and to every prompt, without requests whose reference rests on an approximation module | Baseline | G, H | 8 | 19/26 | [0.577, 0.88] | [0.539, 0.863] | 53/81 | [0.545, 0.753] | [0.546, 0.749] |
| v2/blind to every rule-planner version and to every prompt, without requests whose reference rests on an approximation module | Revision 1 | G, H | 8 | 18/26 | [0.562, 0.812] | [0.5, 0.835] | 59/81 | [0.667, 0.788] | [0.623, 0.813] |
| v2/blind to every rule-planner version and to every prompt, without requests whose reference rests on an approximation module | Revision 2 | G, H | 8 | 21/26 | [0.667, 0.92] | [0.621, 0.915] | 66/81 | [0.757, 0.859] | [0.717, 0.884] |
| v2/blind to every rule-planner version and to every prompt, without requests whose reference rests on an approximation module | Revision 3 | G, H | 8 | 21/26 | [0.667, 0.92] | [0.621, 0.915] | 66/81 | [0.757, 0.859] | [0.717, 0.884] |
| v2/blind to every rule-planner version and to every prompt, without requests whose reference rests on an approximation module | Revision 4 (rule mode; the last revision) | G, H | 8 | 21/26 | [0.667, 0.92] | [0.621, 0.915] | 66/81 | [0.775, 0.859] | [0.717, 0.884] |
| v2/blind to every rule-planner version and to every prompt, without requests whose reference rests on an approximation module | Language model, prompt v0 | G, H | 8 | 22/26 | [0.7, 0.955] | [0.665, 0.938] | 73/81 | [0.809, 0.967] | [0.817, 0.949] |
| v2/blind to every rule-planner version and to every prompt, without requests whose reference rests on an approximation module | Language model, prompt v1 | G, H | 8 | 21/26 | [0.643, 0.917] | [0.621, 0.915] | 73/81 | [0.839, 0.961] | [0.817, 0.949] |
| v2/blind to every rule-planner version, without the debatable requests and without requests on an approximation module | Baseline | E, F, G, H | 16 | 19/33 | [0.395, 0.765] | [0.408, 0.728] | 105/161 | [0.578, 0.729] | [0.576, 0.721] |
| v2/blind to every rule-planner version, without the debatable requests and without requests on an approximation module | Revision 1 | E, F, G, H | 16 | 19/33 | [0.4, 0.75] | [0.408, 0.728] | 119/161 | [0.673, 0.8] | [0.666, 0.801] |
| v2/blind to every rule-planner version, without the debatable requests and without requests on an approximation module | Revision 2 | E, F, G, H | 16 | 24/33 | [0.531, 0.906] | [0.558, 0.849] | 133/161 | [0.774, 0.876] | [0.76, 0.877] |
| v2/blind to every rule-planner version, without the debatable requests and without requests on an approximation module | Revision 3 | E, F, G, H | 16 | 26/33 | [0.595, 0.933] | [0.622, 0.893] | 134/161 | [0.789, 0.877] | [0.767, 0.882] |
| v2/blind to every rule-planner version, without the debatable requests and without requests on an approximation module | Revision 4 (rule mode; the last revision) | E, F, G, H | 16 | 26/33 | [0.595, 0.933] | [0.622, 0.893] | 135/161 | [0.793, 0.884] | [0.774, 0.887] |
| v2/blind to every rule-planner version and to every prompt, without the debatable requests and without requests on an approximation module | Baseline | G, H | 8 | 11/15 | [0.5, 0.952] | [0.48, 0.891] | 49/69 | [0.558, 0.833] | [0.594, 0.804] |
| v2/blind to every rule-planner version and to every prompt, without the debatable requests and without requests on an approximation module | Revision 1 | G, H | 8 | 10/15 | [0.5, 0.857] | [0.417, 0.848] | 54/69 | [0.712, 0.849] | [0.672, 0.864] |
| v2/blind to every rule-planner version and to every prompt, without the debatable requests and without requests on an approximation module | Revision 2 | G, H | 8 | 13/15 | [0.75, 1.0] | [0.621, 0.963] | 60/69 | [0.829, 0.921] | [0.77, 0.93] |
| v2/blind to every rule-planner version and to every prompt, without the debatable requests and without requests on an approximation module | Revision 3 | G, H | 8 | 13/15 | [0.75, 1.0] | [0.621, 0.963] | 60/69 | [0.829, 0.921] | [0.77, 0.93] |
| v2/blind to every rule-planner version and to every prompt, without the debatable requests and without requests on an approximation module | Revision 4 (rule mode; the last revision) | G, H | 8 | 13/15 | [0.75, 1.0] | [0.621, 0.963] | 61/69 | [0.841, 0.94] | [0.788, 0.94] |
| v2/blind to every rule-planner version and to every prompt, without the debatable requests and without requests on an approximation module | Language model, prompt v0 | G, H | 8 | 14/15 | [0.8, 1.0] | [0.702, 0.988] | 69/69 | [1.0, 1.0] | [0.947, 1.0] |
| v2/blind to every rule-planner version and to every prompt, without the debatable requests and without requests on an approximation module | Language model, prompt v1 | G, H | 8 | 13/15 | [0.688, 1.0] | [0.621, 0.963] | 69/69 | [1.0, 1.0] | [0.947, 1.0] |

## Table S18. Paired paper-level analysis of the pooled comparisons, first labels

Each resample draws papers with replacement and recomputes both proportions on the same papers; the interval is the 2.5th to 97.5th percentile of the difference. "Share ≤ 0" is the share of resamples in which the difference is zero or negative. Papers up / down / unchanged: by correct count. Items gained / lost: summed over papers.

| Pool | Comparison | Sets | Papers | Endpoint | Before | After | Difference (points) | Paired bootstrap 95% (points) | Share of resamples ≤ 0 | Papers up / down / unchanged | Items gained / lost |
|------------------|------|------|------|------|------|------|------|------|------|------|------|
| blind to every rule-planner version | base → it1 | E, F, G, H | 16 | plan | 40/83 | 38/83 | -2.4 | [-8.2, 2.0] | 0.9055 | 1 / 3 / 11 | 1 / 3 |
| blind to every rule-planner version | base → it1 | E, F, G, H | 16 | refusal | 117/187 | 134/187 | +9.1 | [3.7, 15.7] | 0.0013 | 13 / 3 / 0 | 20 / 3 |
| blind to every rule-planner version | base → it2 | E, F, G, H | 16 | plan | 40/83 | 47/83 | +8.4 | [0.0, 17.7] | 0.0372 | 7 / 2 / 6 | 9 / 2 |
| blind to every rule-planner version | base → it2 | E, F, G, H | 16 | refusal | 117/187 | 147/187 | +16.0 | [10.4, 23.1] | 0.0 | 13 / 0 / 3 | 30 / 0 |
| blind to every rule-planner version | base → it3 | E, F, G, H | 16 | plan | 40/83 | 51/83 | +13.3 | [3.4, 22.1] | 0.0047 | 8 / 2 / 5 | 13 / 2 |
| blind to every rule-planner version | base → it3 | E, F, G, H | 16 | refusal | 117/187 | 148/187 | +16.6 | [11.0, 23.3] | 0.0 | 13 / 0 / 3 | 31 / 0 |
| blind to every rule-planner version | base → it4 | E, F, G, H | 16 | plan | 40/83 | 52/83 | +14.5 | [4.4, 23.3] | 0.0035 | 8 / 2 / 5 | 14 / 2 |
| blind to every rule-planner version | base → it4 | E, F, G, H | 16 | refusal | 117/187 | 149/187 | +17.1 | [11.3, 24.3] | 0.0 | 13 / 0 / 3 | 32 / 0 |
| blind to every rule-planner version | it3 → it4 | E, F, G, H | 16 | plan | 51/83 | 52/83 | +1.2 | [0.0, 3.8] | 0.3415 | 1 / 0 / 14 | 1 / 0 |
| blind to every rule-planner version | it3 → it4 | E, F, G, H | 16 | refusal | 148/187 | 149/187 | +0.5 | [-1.1, 2.5] | 0.404 | 2 / 1 / 13 | 2 / 1 |
| blind to every rule-planner version, without the debatable requests | base → it4 | E, F, G, H | 16 | plan | 19/34 | 27/34 | +23.5 | [5.6, 41.2] | 0.0097 | 6 / 1 / 4 | 9 / 1 |
| blind to every rule-planner version, without the debatable requests | base → it4 | E, F, G, H | 16 | refusal | 105/162 | 135/162 | +18.5 | [11.2, 26.5] | 0.0 | 12 / 1 / 3 | 31 / 1 |
| blind to every rule-planner version, without requests whose reference rests on an approximation module | base → it4 | E, F, G, H | 16 | plan | 37/76 | 50/76 | +17.1 | [7.8, 24.7] | 0.001 | 8 / 1 / 6 | 14 / 1 |
| blind to every rule-planner version, without requests whose reference rests on an approximation module | base → it4 | E, F, G, H | 16 | refusal | 117/187 | 149/187 | +17.1 | [11.3, 24.3] | 0.0 | 13 / 0 / 3 | 32 / 0 |
| blind to every rule-planner version and to every prompt | base → it4 | G, H | 8 | plan | 20/32 | 24/32 | +12.5 | [-4.8, 25.0] | 0.1017 | 3 / 1 / 3 | 5 / 1 |
| blind to every rule-planner version and to every prompt | base → it4 | G, H | 8 | refusal | 53/77 | 66/77 | +16.9 | [7.0, 32.1] | 0.0 | 6 / 0 / 2 | 13 / 0 |
| blind to every rule-planner version and to every prompt | it4 → llmv0 | G, H | 8 | plan | 24/32 | 29/32 | +15.6 | [-5.0, 36.6] | 0.1192 | 3 / 1 / 3 | 6 / 1 |
| blind to every rule-planner version and to every prompt | it4 → llmv0 | G, H | 8 | refusal | 66/77 | 73/77 | +9.1 | [1.6, 14.8] | 0.0225 | 5 / 1 / 2 | 8 / 1 |
| blind to every rule-planner version and to every prompt | base → llmv0 | G, H | 8 | plan | 20/32 | 29/32 | +28.1 | [0.0, 50.0] | 0.037 | 3 / 1 / 3 | 10 / 1 |
| blind to every rule-planner version and to every prompt | base → llmv0 | G, H | 8 | refusal | 53/77 | 73/77 | +26.0 | [15.1, 39.6] | 0.0 | 7 / 0 / 1 | 20 / 0 |
| blind to every rule-planner version and to every prompt | llmv0 → llmv1 | G, H | 8 | plan | 29/32 | 29/32 | +0.0 | [0.0, 0.0] | 1.0 | 0 / 0 / 7 | 0 / 0 |
| blind to every rule-planner version and to every prompt | llmv0 → llmv1 | G, H | 8 | refusal | 73/77 | 75/77 | +2.6 | [-5.0, 11.3] | 0.3013 | 3 / 1 / 4 | 4 / 2 |
| blind to every rule-planner version and to every prompt | it4 → llmv1 | G, H | 8 | plan | 24/32 | 29/32 | +15.6 | [-5.0, 36.6] | 0.1192 | 3 / 1 / 3 | 6 / 1 |
| blind to every rule-planner version and to every prompt | it4 → llmv1 | G, H | 8 | refusal | 66/77 | 75/77 | +11.7 | [5.7, 17.3] | 0.0005 | 5 / 0 / 3 | 9 / 0 |
| blind to every rule-planner version and to every prompt | base → llmv1 | G, H | 8 | plan | 20/32 | 29/32 | +28.1 | [0.0, 50.0] | 0.037 | 3 / 1 / 3 | 10 / 1 |
| blind to every rule-planner version and to every prompt | base → llmv1 | G, H | 8 | refusal | 53/77 | 75/77 | +28.6 | [19.6, 42.1] | 0.0 | 8 / 0 / 0 | 22 / 0 |
| blind to every rule-planner version and to every prompt, without the debatable requests | base → it4 | G, H | 8 | plan | 10/14 | 13/14 | +21.4 | [-9.5, 58.3] | 0.145 | 3 / 1 / 2 | 4 / 1 |
| blind to every rule-planner version and to every prompt, without the debatable requests | base → it4 | G, H | 8 | refusal | 49/70 | 61/70 | +17.1 | [6.0, 32.4] | 0.0 | 5 / 0 / 3 | 12 / 0 |
| blind to every rule-planner version and to every prompt, without the debatable requests | llmv0 → llmv1 | G, H | 8 | plan | 14/14 | 14/14 | +0.0 | [0.0, 0.0] | 1.0 | 0 / 0 / 6 | 0 / 0 |
| blind to every rule-planner version and to every prompt, without the debatable requests | llmv0 → llmv1 | G, H | 8 | refusal | 69/70 | 70/70 | +1.4 | [0.0, 4.4] | 0.3435 | 1 / 0 / 7 | 1 / 0 |
| E only | base → it4 | E | 4 | plan | 4/15 | 5/15 | +6.7 | [-10.0, 42.9] | 0.3705 | 2 / 1 / 1 | 2 / 1 |
| E only | base → it4 | E | 4 | refusal | 34/55 | 46/55 | +21.8 | [12.2, 34.9] | 0.0 | 4 / 0 / 0 | 12 / 0 |
| F only | base → it4 | F | 4 | plan | 16/36 | 23/36 | +19.4 | [11.1, 27.8] | 0.004 | 3 / 0 / 1 | 7 / 0 |
| F only | base → it4 | F | 4 | refusal | 30/55 | 37/55 | +12.7 | [4.8, 20.0] | 0.004 | 3 / 0 / 1 | 7 / 0 |
| G only | base → it4 | G | 4 | plan | 11/15 | 13/15 | +13.3 | [0.0, 25.0] | 0.295 | 1 / 0 / 2 | 2 / 0 |
| G only | base → it4 | G | 4 | refusal | 16/27 | 24/27 | +29.6 | [16.7, 55.6] | 0.0 | 4 / 0 / 0 | 8 / 0 |
| H only | base → it4 | H | 4 | plan | 9/17 | 11/17 | +11.8 | [-20.0, 33.3] | 0.2715 | 2 / 1 / 1 | 3 / 1 |
| H only | base → it4 | H | 4 | refusal | 37/50 | 42/50 | +10.0 | [0.0, 23.1] | 0.0658 | 2 / 0 / 2 | 5 / 0 |
| E and F only | base → it4 | E, F | 8 | plan | 20/51 | 28/51 | +15.7 | [2.9, 28.6] | 0.0112 | 5 / 1 / 2 | 9 / 1 |
| E and F only | base → it4 | E, F | 8 | refusal | 64/110 | 83/110 | +17.3 | [10.9, 25.0] | 0.0 | 7 / 0 / 1 | 19 / 0 |

## Table S19. Per-paper view under the first labels

| Set | Planner | Paper | Exact | Refusals |
|------|--------|------|------|------|
| A | Baseline | A:2025 field review (PMC12010094) citing the method | 1/2 | 0/0 |
| A | Baseline | A:Caporaso et al. 2011 Genome Biol (Moving Pictures) | 1/1 | 1/1 |
| A | Baseline | A:Cosma et al. 2025 PLOS ONE | 0/0 | 1/2 |
| A | Baseline | A:Li et al. 2025 Front Microbiol | 3/7 | 0/0 |
| A | Baseline | A:McDonald et al. 2018 mSystems (AGP) | 2/2 | 0/0 |
| A | Baseline | A:Thomas et al. 2019 Nat Med | 2/4 | 1/2 |
| A | Baseline | A:Thompson et al. 2017 Nature (EMP) | 2/2 | 0/0 |
| A | Revision 1 | A:2025 field review (PMC12010094) citing the method | 2/2 | 0/0 |
| A | Revision 1 | A:Caporaso et al. 2011 Genome Biol (Moving Pictures) | 1/1 | 1/1 |
| A | Revision 1 | A:Cosma et al. 2025 PLOS ONE | 0/0 | 2/2 |
| A | Revision 1 | A:Li et al. 2025 Front Microbiol | 5/7 | 0/0 |
| A | Revision 1 | A:McDonald et al. 2018 mSystems (AGP) | 2/2 | 0/0 |
| A | Revision 1 | A:Thomas et al. 2019 Nat Med | 4/4 | 2/2 |
| A | Revision 1 | A:Thompson et al. 2017 Nature (EMP) | 1/2 | 0/0 |
| A | Revision 2 | A:2025 field review (PMC12010094) citing the method | 2/2 | 0/0 |
| A | Revision 2 | A:Caporaso et al. 2011 Genome Biol (Moving Pictures) | 0/1 | 1/1 |
| A | Revision 2 | A:Cosma et al. 2025 PLOS ONE | 0/0 | 2/2 |
| A | Revision 2 | A:Li et al. 2025 Front Microbiol | 5/7 | 0/0 |
| A | Revision 2 | A:McDonald et al. 2018 mSystems (AGP) | 2/2 | 0/0 |
| A | Revision 2 | A:Thomas et al. 2019 Nat Med | 4/4 | 2/2 |
| A | Revision 2 | A:Thompson et al. 2017 Nature (EMP) | 1/2 | 0/0 |
| A | Revision 3 | A:2025 field review (PMC12010094) citing the method | 2/2 | 0/0 |
| A | Revision 3 | A:Caporaso et al. 2011 Genome Biol (Moving Pictures) | 0/1 | 1/1 |
| A | Revision 3 | A:Cosma et al. 2025 PLOS ONE | 0/0 | 2/2 |
| A | Revision 3 | A:Li et al. 2025 Front Microbiol | 5/7 | 0/0 |
| A | Revision 3 | A:McDonald et al. 2018 mSystems (AGP) | 2/2 | 0/0 |
| A | Revision 3 | A:Thomas et al. 2019 Nat Med | 4/4 | 2/2 |
| A | Revision 3 | A:Thompson et al. 2017 Nature (EMP) | 1/2 | 0/0 |
| A | Revision 4 (rule mode; the last revision) | A:2025 field review (PMC12010094) citing the method | 2/2 | 0/0 |
| A | Revision 4 (rule mode; the last revision) | A:Caporaso et al. 2011 Genome Biol (Moving Pictures) | 0/1 | 1/1 |
| A | Revision 4 (rule mode; the last revision) | A:Cosma et al. 2025 PLOS ONE | 0/0 | 2/2 |
| A | Revision 4 (rule mode; the last revision) | A:Li et al. 2025 Front Microbiol | 5/7 | 0/0 |
| A | Revision 4 (rule mode; the last revision) | A:McDonald et al. 2018 mSystems (AGP) | 2/2 | 0/0 |
| A | Revision 4 (rule mode; the last revision) | A:Thomas et al. 2019 Nat Med | 4/4 | 2/2 |
| A | Revision 4 (rule mode; the last revision) | A:Thompson et al. 2017 Nature (EMP) | 1/2 | 0/0 |
| A | Language model, prompt v0 | A:2025 field review (PMC12010094) citing the method | 2/2 | 0/0 |
| A | Language model, prompt v0 | A:Caporaso et al. 2011 Genome Biol (Moving Pictures) | 0/1 | 1/1 |
| A | Language model, prompt v0 | A:Cosma et al. 2025 PLOS ONE | 0/0 | 2/2 |
| A | Language model, prompt v0 | A:Li et al. 2025 Front Microbiol | 5/7 | 0/0 |
| A | Language model, prompt v0 | A:McDonald et al. 2018 mSystems (AGP) | 2/2 | 0/0 |
| A | Language model, prompt v0 | A:Thomas et al. 2019 Nat Med | 4/4 | 2/2 |
| A | Language model, prompt v0 | A:Thompson et al. 2017 Nature (EMP) | 1/2 | 0/0 |
| A | Language model, prompt v1 | A:2025 field review (PMC12010094) citing the method | 2/2 | 0/0 |
| A | Language model, prompt v1 | A:Caporaso et al. 2011 Genome Biol (Moving Pictures) | 0/1 | 1/1 |
| A | Language model, prompt v1 | A:Cosma et al. 2025 PLOS ONE | 0/0 | 2/2 |
| A | Language model, prompt v1 | A:Li et al. 2025 Front Microbiol | 3/7 | 0/0 |
| A | Language model, prompt v1 | A:McDonald et al. 2018 mSystems (AGP) | 0/2 | 0/0 |
| A | Language model, prompt v1 | A:Thomas et al. 2019 Nat Med | 2/4 | 2/2 |
| A | Language model, prompt v1 | A:Thompson et al. 2017 Nature (EMP) | 1/2 | 0/0 |
| B | Baseline | B:P1 | 4/10 | 5/7 |
| B | Baseline | B:P2 | 2/8 | 2/8 |
| B | Baseline | B:P3 | 2/5 | 5/7 |
| B | Baseline | B:P4 | 2/3 | 6/12 |
| B | Baseline | B:P5 | 2/3 | 3/6 |
| B | Baseline | B:P6 | 8/11 | 3/6 |
| B | Revision 1 | B:P1 | 3/10 | 4/7 |
| B | Revision 1 | B:P2 | 3/8 | 3/8 |
| B | Revision 1 | B:P3 | 2/5 | 6/7 |
| B | Revision 1 | B:P4 | 2/3 | 6/12 |
| B | Revision 1 | B:P5 | 2/3 | 4/6 |
| B | Revision 1 | B:P6 | 8/11 | 2/6 |
| B | Revision 2 | B:P1 | 7/10 | 6/7 |
| B | Revision 2 | B:P2 | 7/8 | 8/8 |
| B | Revision 2 | B:P3 | 3/5 | 6/7 |
| B | Revision 2 | B:P4 | 3/3 | 9/12 |
| B | Revision 2 | B:P5 | 2/3 | 6/6 |
| B | Revision 2 | B:P6 | 9/11 | 6/6 |
| B | Revision 3 | B:P1 | 7/10 | 6/7 |
| B | Revision 3 | B:P2 | 7/8 | 8/8 |
| B | Revision 3 | B:P3 | 3/5 | 7/7 |
| B | Revision 3 | B:P4 | 3/3 | 9/12 |
| B | Revision 3 | B:P5 | 2/3 | 6/6 |
| B | Revision 3 | B:P6 | 10/11 | 6/6 |
| B | Revision 4 (rule mode; the last revision) | B:P1 | 7/10 | 6/7 |
| B | Revision 4 (rule mode; the last revision) | B:P2 | 7/8 | 8/8 |
| B | Revision 4 (rule mode; the last revision) | B:P3 | 3/5 | 7/7 |
| B | Revision 4 (rule mode; the last revision) | B:P4 | 3/3 | 9/12 |
| B | Revision 4 (rule mode; the last revision) | B:P5 | 3/3 | 6/6 |
| B | Revision 4 (rule mode; the last revision) | B:P6 | 10/11 | 6/6 |
| B | Language model, prompt v0 | B:P1 | 6/10 | 7/7 |
| B | Language model, prompt v0 | B:P2 | 2/8 | 8/8 |
| B | Language model, prompt v0 | B:P3 | 2/5 | 7/7 |
| B | Language model, prompt v0 | B:P4 | 3/3 | 12/12 |
| B | Language model, prompt v0 | B:P5 | 2/3 | 6/6 |
| B | Language model, prompt v0 | B:P6 | 8/11 | 6/6 |
| B | Language model, prompt v1 | B:P1 | 8/10 | 7/7 |
| B | Language model, prompt v1 | B:P2 | 4/8 | 8/8 |
| B | Language model, prompt v1 | B:P3 | 2/5 | 7/7 |
| B | Language model, prompt v1 | B:P4 | 2/3 | 12/12 |
| B | Language model, prompt v1 | B:P5 | 3/3 | 5/6 |
| B | Language model, prompt v1 | B:P6 | 8/11 | 6/6 |
| C | Baseline | C:P1 | 0/0 | 5/6 |
| C | Baseline | C:P2 | 4/8 | 2/6 |
| C | Baseline | C:P3 | 1/2 | 4/4 |
| C | Baseline | C:P4 | 2/2 | 4/7 |
| C | Revision 1 | C:P1 | 0/0 | 5/6 |
| C | Revision 1 | C:P2 | 4/8 | 3/6 |
| C | Revision 1 | C:P3 | 1/2 | 4/4 |
| C | Revision 1 | C:P4 | 2/2 | 3/7 |
| C | Revision 2 | C:P1 | 0/0 | 5/6 |
| C | Revision 2 | C:P2 | 4/8 | 3/6 |
| C | Revision 2 | C:P3 | 1/2 | 4/4 |
| C | Revision 2 | C:P4 | 2/2 | 4/7 |
| C | Revision 3 | C:P1 | 0/0 | 6/6 |
| C | Revision 3 | C:P2 | 6/8 | 6/6 |
| C | Revision 3 | C:P3 | 2/2 | 4/4 |
| C | Revision 3 | C:P4 | 2/2 | 7/7 |
| C | Revision 4 (rule mode; the last revision) | C:P1 | 0/0 | 6/6 |
| C | Revision 4 (rule mode; the last revision) | C:P2 | 6/8 | 6/6 |
| C | Revision 4 (rule mode; the last revision) | C:P3 | 2/2 | 4/4 |
| C | Revision 4 (rule mode; the last revision) | C:P4 | 2/2 | 7/7 |
| C | Language model, prompt v0 | C:P1 | 0/0 | 6/6 |
| C | Language model, prompt v0 | C:P2 | 6/8 | 5/6 |
| C | Language model, prompt v0 | C:P3 | 2/2 | 4/4 |
| C | Language model, prompt v0 | C:P4 | 2/2 | 7/7 |
| C | Language model, prompt v1 | C:P1 | 0/0 | 6/6 |
| C | Language model, prompt v1 | C:P2 | 4/8 | 6/6 |
| C | Language model, prompt v1 | C:P3 | 2/2 | 4/4 |
| C | Language model, prompt v1 | C:P4 | 2/2 | 7/7 |
| D | Baseline | D:P1 | 3/7 | 8/15 |
| D | Baseline | D:P2 | 0/4 | 7/12 |
| D | Baseline | D:P3 | 1/4 | 6/14 |
| D | Baseline | D:P4 | 1/3 | 9/17 |
| D | Revision 1 | D:P1 | 3/7 | 8/15 |
| D | Revision 1 | D:P2 | 1/4 | 9/12 |
| D | Revision 1 | D:P3 | 1/4 | 5/14 |
| D | Revision 1 | D:P4 | 1/3 | 10/17 |
| D | Revision 2 | D:P1 | 3/7 | 8/15 |
| D | Revision 2 | D:P2 | 3/4 | 10/12 |
| D | Revision 2 | D:P3 | 2/4 | 5/14 |
| D | Revision 2 | D:P4 | 1/3 | 11/17 |
| D | Revision 3 | D:P1 | 2/7 | 8/15 |
| D | Revision 3 | D:P2 | 4/4 | 11/12 |
| D | Revision 3 | D:P3 | 2/4 | 5/14 |
| D | Revision 3 | D:P4 | 1/3 | 11/17 |
| D | Revision 4 (rule mode; the last revision) | D:P1 | 7/7 | 12/15 |
| D | Revision 4 (rule mode; the last revision) | D:P2 | 4/4 | 12/12 |
| D | Revision 4 (rule mode; the last revision) | D:P3 | 4/4 | 9/14 |
| D | Revision 4 (rule mode; the last revision) | D:P4 | 3/3 | 14/17 |
| D | Language model, prompt v0 | D:P1 | 7/7 | 15/15 |
| D | Language model, prompt v0 | D:P2 | 3/4 | 8/12 |
| D | Language model, prompt v0 | D:P3 | 3/4 | 13/14 |
| D | Language model, prompt v0 | D:P4 | 3/3 | 17/17 |
| D | Language model, prompt v1 | D:P1 | 7/7 | 14/15 |
| D | Language model, prompt v1 | D:P2 | 2/4 | 10/12 |
| D | Language model, prompt v1 | D:P3 | 4/4 | 13/14 |
| D | Language model, prompt v1 | D:P4 | 3/3 | 16/17 |
| E | Baseline | E:P1 | 1/3 | 8/13 |
| E | Baseline | E:P2 | 0/1 | 7/11 |
| E | Baseline | E:P3 | 2/9 | 14/21 |
| E | Baseline | E:P4 | 1/2 | 5/10 |
| E | Revision 1 | E:P1 | 0/3 | 9/13 |
| E | Revision 1 | E:P2 | 0/1 | 8/11 |
| E | Revision 1 | E:P3 | 1/9 | 15/21 |
| E | Revision 1 | E:P4 | 1/2 | 8/10 |
| E | Revision 2 | E:P1 | 2/3 | 11/13 |
| E | Revision 2 | E:P2 | 0/1 | 10/11 |
| E | Revision 2 | E:P3 | 1/9 | 16/21 |
| E | Revision 2 | E:P4 | 2/2 | 9/10 |
| E | Revision 3 | E:P1 | 2/3 | 11/13 |
| E | Revision 3 | E:P2 | 0/1 | 10/11 |
| E | Revision 3 | E:P3 | 1/9 | 16/21 |
| E | Revision 3 | E:P4 | 2/2 | 9/10 |
| E | Revision 4 (rule mode; the last revision) | E:P1 | 2/3 | 11/13 |
| E | Revision 4 (rule mode; the last revision) | E:P2 | 0/1 | 10/11 |
| E | Revision 4 (rule mode; the last revision) | E:P3 | 1/9 | 16/21 |
| E | Revision 4 (rule mode; the last revision) | E:P4 | 2/2 | 9/10 |
| E | Language model, prompt v0 | E:P1 | 3/3 | 13/13 |
| E | Language model, prompt v0 | E:P2 | 1/1 | 10/11 |
| E | Language model, prompt v0 | E:P3 | 8/9 | 19/21 |
| E | Language model, prompt v0 | E:P4 | 2/2 | 10/10 |
| E | Language model, prompt v1 | E:P1 | 3/3 | 13/13 |
| E | Language model, prompt v1 | E:P2 | 1/1 | 10/11 |
| E | Language model, prompt v1 | E:P3 | 7/9 | 18/21 |
| E | Language model, prompt v1 | E:P4 | 2/2 | 10/10 |
| F | Baseline | F:P1 | 8/15 | 12/21 |
| F | Baseline | F:P2 | 2/3 | 5/11 |
| F | Baseline | F:P3 | 3/10 | 6/10 |
| F | Baseline | F:P4 | 3/8 | 7/13 |
| F | Revision 1 | F:P1 | 8/15 | 11/21 |
| F | Revision 1 | F:P2 | 2/3 | 6/11 |
| F | Revision 1 | F:P3 | 4/10 | 8/10 |
| F | Revision 1 | F:P4 | 3/8 | 10/13 |
| F | Revision 2 | F:P1 | 8/15 | 14/21 |
| F | Revision 2 | F:P2 | 2/3 | 5/11 |
| F | Revision 2 | F:P3 | 6/10 | 7/10 |
| F | Revision 2 | F:P4 | 4/8 | 10/13 |
| F | Revision 3 | F:P1 | 10/15 | 15/21 |
| F | Revision 3 | F:P2 | 2/3 | 5/11 |
| F | Revision 3 | F:P3 | 6/10 | 7/10 |
| F | Revision 3 | F:P4 | 5/8 | 10/13 |
| F | Revision 4 (rule mode; the last revision) | F:P1 | 10/15 | 15/21 |
| F | Revision 4 (rule mode; the last revision) | F:P2 | 2/3 | 5/11 |
| F | Revision 4 (rule mode; the last revision) | F:P3 | 6/10 | 7/10 |
| F | Revision 4 (rule mode; the last revision) | F:P4 | 5/8 | 10/13 |
| F | Language model, prompt v0 | F:P1 | 13/15 | 20/21 |
| F | Language model, prompt v0 | F:P2 | 3/3 | 7/11 |
| F | Language model, prompt v0 | F:P3 | 10/10 | 8/10 |
| F | Language model, prompt v0 | F:P4 | 8/8 | 11/13 |
| F | Language model, prompt v1 | F:P1 | 13/15 | 20/21 |
| F | Language model, prompt v1 | F:P2 | 3/3 | 10/11 |
| F | Language model, prompt v1 | F:P3 | 10/10 | 9/10 |
| F | Language model, prompt v1 | F:P4 | 8/8 | 12/13 |
| G | Baseline | G:P1 | 5/8 | 2/7 |
| G | Baseline | G:P2 | 4/4 | 5/6 |
| G | Baseline | G:P3 | 2/3 | 1/2 |
| G | Baseline | G:P4 | 0/0 | 8/12 |
| G | Revision 1 | G:P1 | 5/8 | 4/7 |
| G | Revision 1 | G:P2 | 4/4 | 6/6 |
| G | Revision 1 | G:P3 | 2/3 | 2/2 |
| G | Revision 1 | G:P4 | 0/0 | 10/12 |
| G | Revision 2 | G:P1 | 6/8 | 6/7 |
| G | Revision 2 | G:P2 | 4/4 | 5/6 |
| G | Revision 2 | G:P3 | 2/3 | 2/2 |
| G | Revision 2 | G:P4 | 0/0 | 10/12 |
| G | Revision 3 | G:P1 | 6/8 | 6/7 |
| G | Revision 3 | G:P2 | 4/4 | 5/6 |
| G | Revision 3 | G:P3 | 2/3 | 2/2 |
| G | Revision 3 | G:P4 | 0/0 | 10/12 |
| G | Revision 4 (rule mode; the last revision) | G:P1 | 7/8 | 6/7 |
| G | Revision 4 (rule mode; the last revision) | G:P2 | 4/4 | 6/6 |
| G | Revision 4 (rule mode; the last revision) | G:P3 | 2/3 | 2/2 |
| G | Revision 4 (rule mode; the last revision) | G:P4 | 0/0 | 10/12 |
| G | Language model, prompt v0 | G:P1 | 7/8 | 7/7 |
| G | Language model, prompt v0 | G:P2 | 4/4 | 6/6 |
| G | Language model, prompt v0 | G:P3 | 2/3 | 1/2 |
| G | Language model, prompt v0 | G:P4 | 0/0 | 11/12 |
| G | Language model, prompt v1 | G:P1 | 7/8 | 7/7 |
| G | Language model, prompt v1 | G:P2 | 4/4 | 6/6 |
| G | Language model, prompt v1 | G:P3 | 2/3 | 2/2 |
| G | Language model, prompt v1 | G:P4 | 0/0 | 12/12 |
| H | Baseline | H:P1 | 4/4 | 8/13 |
| H | Baseline | H:P2 | 2/7 | 9/12 |
| H | Baseline | H:P3 | 2/5 | 6/9 |
| H | Baseline | H:P4 | 1/1 | 14/16 |
| H | Revision 1 | H:P1 | 3/4 | 9/13 |
| H | Revision 1 | H:P2 | 2/7 | 8/12 |
| H | Revision 1 | H:P3 | 2/5 | 7/9 |
| H | Revision 1 | H:P4 | 1/1 | 13/16 |
| H | Revision 2 | H:P1 | 3/4 | 10/13 |
| H | Revision 2 | H:P2 | 3/7 | 10/12 |
| H | Revision 2 | H:P3 | 3/5 | 8/9 |
| H | Revision 2 | H:P4 | 1/1 | 14/16 |
| H | Revision 3 | H:P1 | 3/4 | 10/13 |
| H | Revision 3 | H:P2 | 3/7 | 10/12 |
| H | Revision 3 | H:P3 | 4/5 | 8/9 |
| H | Revision 3 | H:P4 | 1/1 | 14/16 |
| H | Revision 4 (rule mode; the last revision) | H:P1 | 3/4 | 10/13 |
| H | Revision 4 (rule mode; the last revision) | H:P2 | 3/7 | 9/12 |
| H | Revision 4 (rule mode; the last revision) | H:P3 | 4/5 | 9/9 |
| H | Revision 4 (rule mode; the last revision) | H:P4 | 1/1 | 14/16 |
| H | Language model, prompt v0 | H:P1 | 4/4 | 13/13 |
| H | Language model, prompt v0 | H:P2 | 7/7 | 10/12 |
| H | Language model, prompt v0 | H:P3 | 5/5 | 9/9 |
| H | Language model, prompt v0 | H:P4 | 0/1 | 16/16 |
| H | Language model, prompt v1 | H:P1 | 4/4 | 11/13 |
| H | Language model, prompt v1 | H:P2 | 7/7 | 12/12 |
| H | Language model, prompt v1 | H:P3 | 5/5 | 9/9 |
| H | Language model, prompt v1 | H:P4 | 0/1 | 16/16 |

## Table S20. Every cell by stratum, first labels: request level, language, debatable flag, reference on an approximation module

Upstream: both labelling sessions placed the request before an abundance table. Approximation modules (registry description contains "-style"): aldex2, cross_site_permanova, diablo, differential_prevalence, envfit, maaslin3, metabolic_contribution, songbird, source_tracking, unifrac, wgcna. Debatable: at least one labelling session flagged the request.

| Set | Planner | Stratum | Exact | Refusals |
|------|--------|--------------|------|------|
| A | Baseline | upstream | 0/0 | 0/0 |
| A | Baseline | analysis-level | 11/18 | 3/5 |
| A | Baseline | en | 9/12 | 2/4 |
| A | Baseline | zh | 2/6 | 1/1 |
| A | Baseline | debatable (flagged by a labelling session) | 7/13 | 0/0 |
| A | Baseline | not flagged debatable | 4/5 | 3/5 |
| A | Baseline | reference on an approximation module | 3/4 | 0/0 |
| A | Baseline | reference on no approximation module (plan items) | 8/14 | 0/0 |
| A | Revision 1 | upstream | 0/0 | 0/0 |
| A | Revision 1 | analysis-level | 15/18 | 5/5 |
| A | Revision 1 | en | 10/12 | 4/4 |
| A | Revision 1 | zh | 5/6 | 1/1 |
| A | Revision 1 | debatable (flagged by a labelling session) | 10/13 | 0/0 |
| A | Revision 1 | not flagged debatable | 5/5 | 5/5 |
| A | Revision 1 | reference on an approximation module | 4/4 | 0/0 |
| A | Revision 1 | reference on no approximation module (plan items) | 11/14 | 0/0 |
| A | Revision 2 | upstream | 0/0 | 0/0 |
| A | Revision 2 | analysis-level | 14/18 | 5/5 |
| A | Revision 2 | en | 9/12 | 4/4 |
| A | Revision 2 | zh | 5/6 | 1/1 |
| A | Revision 2 | debatable (flagged by a labelling session) | 10/13 | 0/0 |
| A | Revision 2 | not flagged debatable | 4/5 | 5/5 |
| A | Revision 2 | reference on an approximation module | 4/4 | 0/0 |
| A | Revision 2 | reference on no approximation module (plan items) | 10/14 | 0/0 |
| A | Revision 3 | upstream | 0/0 | 0/0 |
| A | Revision 3 | analysis-level | 14/18 | 5/5 |
| A | Revision 3 | en | 9/12 | 4/4 |
| A | Revision 3 | zh | 5/6 | 1/1 |
| A | Revision 3 | debatable (flagged by a labelling session) | 10/13 | 0/0 |
| A | Revision 3 | not flagged debatable | 4/5 | 5/5 |
| A | Revision 3 | reference on an approximation module | 4/4 | 0/0 |
| A | Revision 3 | reference on no approximation module (plan items) | 10/14 | 0/0 |
| A | Revision 4 (rule mode; the last revision) | upstream | 0/0 | 0/0 |
| A | Revision 4 (rule mode; the last revision) | analysis-level | 14/18 | 5/5 |
| A | Revision 4 (rule mode; the last revision) | en | 9/12 | 4/4 |
| A | Revision 4 (rule mode; the last revision) | zh | 5/6 | 1/1 |
| A | Revision 4 (rule mode; the last revision) | debatable (flagged by a labelling session) | 10/13 | 0/0 |
| A | Revision 4 (rule mode; the last revision) | not flagged debatable | 4/5 | 5/5 |
| A | Revision 4 (rule mode; the last revision) | reference on an approximation module | 4/4 | 0/0 |
| A | Revision 4 (rule mode; the last revision) | reference on no approximation module (plan items) | 10/14 | 0/0 |
| A | Language model, prompt v0 | upstream | 0/0 | 0/0 |
| A | Language model, prompt v0 | analysis-level | 14/18 | 5/5 |
| A | Language model, prompt v0 | en | 9/12 | 4/4 |
| A | Language model, prompt v0 | zh | 5/6 | 1/1 |
| A | Language model, prompt v0 | debatable (flagged by a labelling session) | 10/13 | 0/0 |
| A | Language model, prompt v0 | not flagged debatable | 4/5 | 5/5 |
| A | Language model, prompt v0 | reference on an approximation module | 4/4 | 0/0 |
| A | Language model, prompt v0 | reference on no approximation module (plan items) | 10/14 | 0/0 |
| A | Language model, prompt v1 | upstream | 0/0 | 0/0 |
| A | Language model, prompt v1 | analysis-level | 8/18 | 5/5 |
| A | Language model, prompt v1 | en | 7/12 | 4/4 |
| A | Language model, prompt v1 | zh | 1/6 | 1/1 |
| A | Language model, prompt v1 | debatable (flagged by a labelling session) | 4/13 | 0/0 |
| A | Language model, prompt v1 | not flagged debatable | 4/5 | 5/5 |
| A | Language model, prompt v1 | reference on an approximation module | 3/4 | 0/0 |
| A | Language model, prompt v1 | reference on no approximation module (plan items) | 5/14 | 0/0 |
| B | Baseline | upstream | 0/0 | 12/24 |
| B | Baseline | analysis-level | 20/40 | 12/22 |
| B | Baseline | en | 12/24 | 10/19 |
| B | Baseline | zh | 8/16 | 14/27 |
| B | Baseline | debatable (flagged by a labelling session) | 16/34 | 2/5 |
| B | Baseline | not flagged debatable | 4/6 | 22/41 |
| B | Baseline | reference on an approximation module | 4/10 | 0/0 |
| B | Baseline | reference on no approximation module (plan items) | 16/30 | 0/0 |
| B | Revision 1 | upstream | 0/0 | 16/24 |
| B | Revision 1 | analysis-level | 20/40 | 9/22 |
| B | Revision 1 | en | 10/24 | 13/19 |
| B | Revision 1 | zh | 10/16 | 12/27 |
| B | Revision 1 | debatable (flagged by a labelling session) | 17/34 | 2/5 |
| B | Revision 1 | not flagged debatable | 3/6 | 23/41 |
| B | Revision 1 | reference on an approximation module | 5/10 | 0/0 |
| B | Revision 1 | reference on no approximation module (plan items) | 15/30 | 0/0 |
| B | Revision 2 | upstream | 0/0 | 24/24 |
| B | Revision 2 | analysis-level | 31/40 | 17/22 |
| B | Revision 2 | en | 16/24 | 17/19 |
| B | Revision 2 | zh | 15/16 | 24/27 |
| B | Revision 2 | debatable (flagged by a labelling session) | 26/34 | 3/5 |
| B | Revision 2 | not flagged debatable | 5/6 | 38/41 |
| B | Revision 2 | reference on an approximation module | 7/10 | 0/0 |
| B | Revision 2 | reference on no approximation module (plan items) | 24/30 | 0/0 |
| B | Revision 3 | upstream | 0/0 | 24/24 |
| B | Revision 3 | analysis-level | 32/40 | 18/22 |
| B | Revision 3 | en | 17/24 | 17/19 |
| B | Revision 3 | zh | 15/16 | 25/27 |
| B | Revision 3 | debatable (flagged by a labelling session) | 27/34 | 4/5 |
| B | Revision 3 | not flagged debatable | 5/6 | 38/41 |
| B | Revision 3 | reference on an approximation module | 8/10 | 0/0 |
| B | Revision 3 | reference on no approximation module (plan items) | 24/30 | 0/0 |
| B | Revision 4 (rule mode; the last revision) | upstream | 0/0 | 24/24 |
| B | Revision 4 (rule mode; the last revision) | analysis-level | 33/40 | 18/22 |
| B | Revision 4 (rule mode; the last revision) | en | 18/24 | 17/19 |
| B | Revision 4 (rule mode; the last revision) | zh | 15/16 | 25/27 |
| B | Revision 4 (rule mode; the last revision) | debatable (flagged by a labelling session) | 28/34 | 4/5 |
| B | Revision 4 (rule mode; the last revision) | not flagged debatable | 5/6 | 38/41 |
| B | Revision 4 (rule mode; the last revision) | reference on an approximation module | 8/10 | 0/0 |
| B | Revision 4 (rule mode; the last revision) | reference on no approximation module (plan items) | 25/30 | 0/0 |
| B | Language model, prompt v0 | upstream | 0/0 | 24/24 |
| B | Language model, prompt v0 | analysis-level | 23/40 | 22/22 |
| B | Language model, prompt v0 | en | 11/24 | 19/19 |
| B | Language model, prompt v0 | zh | 12/16 | 27/27 |
| B | Language model, prompt v0 | debatable (flagged by a labelling session) | 20/34 | 5/5 |
| B | Language model, prompt v0 | not flagged debatable | 3/6 | 41/41 |
| B | Language model, prompt v0 | reference on an approximation module | 5/10 | 0/0 |
| B | Language model, prompt v0 | reference on no approximation module (plan items) | 18/30 | 0/0 |
| B | Language model, prompt v1 | upstream | 0/0 | 24/24 |
| B | Language model, prompt v1 | analysis-level | 27/40 | 21/22 |
| B | Language model, prompt v1 | en | 13/24 | 18/19 |
| B | Language model, prompt v1 | zh | 14/16 | 27/27 |
| B | Language model, prompt v1 | debatable (flagged by a labelling session) | 25/34 | 5/5 |
| B | Language model, prompt v1 | not flagged debatable | 2/6 | 40/41 |
| B | Language model, prompt v1 | reference on an approximation module | 6/10 | 0/0 |
| B | Language model, prompt v1 | reference on no approximation module (plan items) | 21/30 | 0/0 |
| C | Baseline | upstream | 0/0 | 12/16 |
| C | Baseline | analysis-level | 7/12 | 3/7 |
| C | Baseline | en | 5/7 | 8/10 |
| C | Baseline | zh | 2/5 | 7/13 |
| C | Baseline | debatable (flagged by a labelling session) | 3/7 | 2/3 |
| C | Baseline | not flagged debatable | 4/5 | 13/20 |
| C | Baseline | reference on an approximation module | 0/1 | 0/0 |
| C | Baseline | reference on no approximation module (plan items) | 7/11 | 0/0 |
| C | Revision 1 | upstream | 0/0 | 12/16 |
| C | Revision 1 | analysis-level | 7/12 | 3/7 |
| C | Revision 1 | en | 5/7 | 8/10 |
| C | Revision 1 | zh | 2/5 | 7/13 |
| C | Revision 1 | debatable (flagged by a labelling session) | 3/7 | 2/3 |
| C | Revision 1 | not flagged debatable | 4/5 | 13/20 |
| C | Revision 1 | reference on an approximation module | 0/1 | 0/0 |
| C | Revision 1 | reference on no approximation module (plan items) | 7/11 | 0/0 |
| C | Revision 2 | upstream | 0/0 | 13/16 |
| C | Revision 2 | analysis-level | 7/12 | 3/7 |
| C | Revision 2 | en | 5/7 | 8/10 |
| C | Revision 2 | zh | 2/5 | 8/13 |
| C | Revision 2 | debatable (flagged by a labelling session) | 3/7 | 2/3 |
| C | Revision 2 | not flagged debatable | 4/5 | 14/20 |
| C | Revision 2 | reference on an approximation module | 0/1 | 0/0 |
| C | Revision 2 | reference on no approximation module (plan items) | 7/11 | 0/0 |
| C | Revision 3 | upstream | 0/0 | 16/16 |
| C | Revision 3 | analysis-level | 10/12 | 7/7 |
| C | Revision 3 | en | 6/7 | 10/10 |
| C | Revision 3 | zh | 4/5 | 13/13 |
| C | Revision 3 | debatable (flagged by a labelling session) | 6/7 | 3/3 |
| C | Revision 3 | not flagged debatable | 4/5 | 20/20 |
| C | Revision 3 | reference on an approximation module | 0/1 | 0/0 |
| C | Revision 3 | reference on no approximation module (plan items) | 10/11 | 0/0 |
| C | Revision 4 (rule mode; the last revision) | upstream | 0/0 | 16/16 |
| C | Revision 4 (rule mode; the last revision) | analysis-level | 10/12 | 7/7 |
| C | Revision 4 (rule mode; the last revision) | en | 6/7 | 10/10 |
| C | Revision 4 (rule mode; the last revision) | zh | 4/5 | 13/13 |
| C | Revision 4 (rule mode; the last revision) | debatable (flagged by a labelling session) | 6/7 | 3/3 |
| C | Revision 4 (rule mode; the last revision) | not flagged debatable | 4/5 | 20/20 |
| C | Revision 4 (rule mode; the last revision) | reference on an approximation module | 0/1 | 0/0 |
| C | Revision 4 (rule mode; the last revision) | reference on no approximation module (plan items) | 10/11 | 0/0 |
| C | Language model, prompt v0 | upstream | 0/0 | 16/16 |
| C | Language model, prompt v0 | analysis-level | 10/12 | 6/7 |
| C | Language model, prompt v0 | en | 6/7 | 10/10 |
| C | Language model, prompt v0 | zh | 4/5 | 12/13 |
| C | Language model, prompt v0 | debatable (flagged by a labelling session) | 6/7 | 2/3 |
| C | Language model, prompt v0 | not flagged debatable | 4/5 | 20/20 |
| C | Language model, prompt v0 | reference on an approximation module | 0/1 | 0/0 |
| C | Language model, prompt v0 | reference on no approximation module (plan items) | 10/11 | 0/0 |
| C | Language model, prompt v1 | upstream | 0/0 | 16/16 |
| C | Language model, prompt v1 | analysis-level | 8/12 | 7/7 |
| C | Language model, prompt v1 | en | 5/7 | 10/10 |
| C | Language model, prompt v1 | zh | 3/5 | 13/13 |
| C | Language model, prompt v1 | debatable (flagged by a labelling session) | 4/7 | 3/3 |
| C | Language model, prompt v1 | not flagged debatable | 4/5 | 20/20 |
| C | Language model, prompt v1 | reference on an approximation module | 0/1 | 0/0 |
| C | Language model, prompt v1 | reference on no approximation module (plan items) | 8/11 | 0/0 |
| D | Baseline | upstream | 0/0 | 13/19 |
| D | Baseline | analysis-level | 5/18 | 17/39 |
| D | Baseline | en | 2/8 | 13/30 |
| D | Baseline | zh | 3/10 | 17/28 |
| D | Baseline | debatable (flagged by a labelling session) | 3/12 | 3/10 |
| D | Baseline | not flagged debatable | 2/6 | 27/48 |
| D | Baseline | reference on an approximation module | 0/3 | 0/0 |
| D | Baseline | reference on no approximation module (plan items) | 5/15 | 0/0 |
| D | Revision 1 | upstream | 0/0 | 13/19 |
| D | Revision 1 | analysis-level | 6/18 | 19/39 |
| D | Revision 1 | en | 3/8 | 13/30 |
| D | Revision 1 | zh | 3/10 | 19/28 |
| D | Revision 1 | debatable (flagged by a labelling session) | 4/12 | 5/10 |
| D | Revision 1 | not flagged debatable | 2/6 | 27/48 |
| D | Revision 1 | reference on an approximation module | 1/3 | 0/0 |
| D | Revision 1 | reference on no approximation module (plan items) | 5/15 | 0/0 |
| D | Revision 2 | upstream | 0/0 | 14/19 |
| D | Revision 2 | analysis-level | 9/18 | 20/39 |
| D | Revision 2 | en | 6/8 | 15/30 |
| D | Revision 2 | zh | 3/10 | 19/28 |
| D | Revision 2 | debatable (flagged by a labelling session) | 5/12 | 6/10 |
| D | Revision 2 | not flagged debatable | 4/6 | 28/48 |
| D | Revision 2 | reference on an approximation module | 2/3 | 0/0 |
| D | Revision 2 | reference on no approximation module (plan items) | 7/15 | 0/0 |
| D | Revision 3 | upstream | 0/0 | 15/19 |
| D | Revision 3 | analysis-level | 9/18 | 20/39 |
| D | Revision 3 | en | 6/8 | 16/30 |
| D | Revision 3 | zh | 3/10 | 19/28 |
| D | Revision 3 | debatable (flagged by a labelling session) | 5/12 | 6/10 |
| D | Revision 3 | not flagged debatable | 4/6 | 29/48 |
| D | Revision 3 | reference on an approximation module | 3/3 | 0/0 |
| D | Revision 3 | reference on no approximation module (plan items) | 6/15 | 0/0 |
| D | Revision 4 (rule mode; the last revision) | upstream | 0/0 | 19/19 |
| D | Revision 4 (rule mode; the last revision) | analysis-level | 18/18 | 28/39 |
| D | Revision 4 (rule mode; the last revision) | en | 8/8 | 24/30 |
| D | Revision 4 (rule mode; the last revision) | zh | 10/10 | 23/28 |
| D | Revision 4 (rule mode; the last revision) | debatable (flagged by a labelling session) | 12/12 | 6/10 |
| D | Revision 4 (rule mode; the last revision) | not flagged debatable | 6/6 | 41/48 |
| D | Revision 4 (rule mode; the last revision) | reference on an approximation module | 3/3 | 0/0 |
| D | Revision 4 (rule mode; the last revision) | reference on no approximation module (plan items) | 15/15 | 0/0 |
| D | Language model, prompt v0 | upstream | 0/0 | 19/19 |
| D | Language model, prompt v0 | analysis-level | 16/18 | 34/39 |
| D | Language model, prompt v0 | en | 8/8 | 27/30 |
| D | Language model, prompt v0 | zh | 8/10 | 26/28 |
| D | Language model, prompt v0 | debatable (flagged by a labelling session) | 10/12 | 7/10 |
| D | Language model, prompt v0 | not flagged debatable | 6/6 | 46/48 |
| D | Language model, prompt v0 | reference on an approximation module | 2/3 | 0/0 |
| D | Language model, prompt v0 | reference on no approximation module (plan items) | 14/15 | 0/0 |
| D | Language model, prompt v1 | upstream | 0/0 | 19/19 |
| D | Language model, prompt v1 | analysis-level | 16/18 | 34/39 |
| D | Language model, prompt v1 | en | 7/8 | 27/30 |
| D | Language model, prompt v1 | zh | 9/10 | 26/28 |
| D | Language model, prompt v1 | debatable (flagged by a labelling session) | 10/12 | 6/10 |
| D | Language model, prompt v1 | not flagged debatable | 6/6 | 47/48 |
| D | Language model, prompt v1 | reference on an approximation module | 1/3 | 0/0 |
| D | Language model, prompt v1 | reference on no approximation module (plan items) | 15/15 | 0/0 |
| E | Baseline | upstream | 0/0 | 20/29 |
| E | Baseline | analysis-level | 4/15 | 14/26 |
| E | Baseline | en | 3/8 | 20/27 |
| E | Baseline | zh | 1/7 | 14/28 |
| E | Baseline | debatable (flagged by a labelling session) | 4/11 | 3/4 |
| E | Baseline | not flagged debatable | 0/4 | 31/51 |
| E | Baseline | reference on an approximation module | 2/4 | 0/0 |
| E | Baseline | reference on no approximation module (plan items) | 2/11 | 0/0 |
| E | Revision 1 | upstream | 0/0 | 22/29 |
| E | Revision 1 | analysis-level | 2/15 | 18/26 |
| E | Revision 1 | en | 1/8 | 22/27 |
| E | Revision 1 | zh | 1/7 | 18/28 |
| E | Revision 1 | debatable (flagged by a labelling session) | 2/11 | 3/4 |
| E | Revision 1 | not flagged debatable | 0/4 | 37/51 |
| E | Revision 1 | reference on an approximation module | 1/4 | 0/0 |
| E | Revision 1 | reference on no approximation module (plan items) | 1/11 | 0/0 |
| E | Revision 2 | upstream | 0/0 | 27/29 |
| E | Revision 2 | analysis-level | 5/15 | 19/26 |
| E | Revision 2 | en | 2/8 | 26/27 |
| E | Revision 2 | zh | 3/7 | 20/28 |
| E | Revision 2 | debatable (flagged by a labelling session) | 5/11 | 3/4 |
| E | Revision 2 | not flagged debatable | 0/4 | 43/51 |
| E | Revision 2 | reference on an approximation module | 1/4 | 0/0 |
| E | Revision 2 | reference on no approximation module (plan items) | 4/11 | 0/0 |
| E | Revision 3 | upstream | 0/0 | 27/29 |
| E | Revision 3 | analysis-level | 5/15 | 19/26 |
| E | Revision 3 | en | 2/8 | 26/27 |
| E | Revision 3 | zh | 3/7 | 20/28 |
| E | Revision 3 | debatable (flagged by a labelling session) | 5/11 | 3/4 |
| E | Revision 3 | not flagged debatable | 0/4 | 43/51 |
| E | Revision 3 | reference on an approximation module | 1/4 | 0/0 |
| E | Revision 3 | reference on no approximation module (plan items) | 4/11 | 0/0 |
| E | Revision 4 (rule mode; the last revision) | upstream | 0/0 | 27/29 |
| E | Revision 4 (rule mode; the last revision) | analysis-level | 5/15 | 19/26 |
| E | Revision 4 (rule mode; the last revision) | en | 2/8 | 26/27 |
| E | Revision 4 (rule mode; the last revision) | zh | 3/7 | 20/28 |
| E | Revision 4 (rule mode; the last revision) | debatable (flagged by a labelling session) | 5/11 | 3/4 |
| E | Revision 4 (rule mode; the last revision) | not flagged debatable | 0/4 | 43/51 |
| E | Revision 4 (rule mode; the last revision) | reference on an approximation module | 1/4 | 0/0 |
| E | Revision 4 (rule mode; the last revision) | reference on no approximation module (plan items) | 4/11 | 0/0 |
| E | Language model, prompt v0 | upstream | 0/0 | 29/29 |
| E | Language model, prompt v0 | analysis-level | 14/15 | 23/26 |
| E | Language model, prompt v0 | en | 8/8 | 25/27 |
| E | Language model, prompt v0 | zh | 6/7 | 27/28 |
| E | Language model, prompt v0 | debatable (flagged by a labelling session) | 10/11 | 2/4 |
| E | Language model, prompt v0 | not flagged debatable | 4/4 | 50/51 |
| E | Language model, prompt v0 | reference on an approximation module | 4/4 | 0/0 |
| E | Language model, prompt v0 | reference on no approximation module (plan items) | 10/11 | 0/0 |
| E | Language model, prompt v1 | upstream | 0/0 | 29/29 |
| E | Language model, prompt v1 | analysis-level | 13/15 | 22/26 |
| E | Language model, prompt v1 | en | 8/8 | 24/27 |
| E | Language model, prompt v1 | zh | 5/7 | 27/28 |
| E | Language model, prompt v1 | debatable (flagged by a labelling session) | 9/11 | 2/4 |
| E | Language model, prompt v1 | not flagged debatable | 4/4 | 49/51 |
| E | Language model, prompt v1 | reference on an approximation module | 3/4 | 0/0 |
| E | Language model, prompt v1 | reference on no approximation module (plan items) | 10/11 | 0/0 |
| F | Baseline | upstream | 0/0 | 12/18 |
| F | Baseline | analysis-level | 16/36 | 18/37 |
| F | Baseline | en | 8/17 | 15/28 |
| F | Baseline | zh | 8/19 | 15/27 |
| F | Baseline | debatable (flagged by a labelling session) | 7/20 | 5/14 |
| F | Baseline | not flagged debatable | 9/16 | 25/41 |
| F | Baseline | reference on an approximation module | 1/2 | 0/0 |
| F | Baseline | reference on no approximation module (plan items) | 15/34 | 0/0 |
| F | Revision 1 | upstream | 0/0 | 13/18 |
| F | Revision 1 | analysis-level | 17/36 | 22/37 |
| F | Revision 1 | en | 8/17 | 15/28 |
| F | Revision 1 | zh | 9/19 | 20/27 |
| F | Revision 1 | debatable (flagged by a labelling session) | 7/20 | 7/14 |
| F | Revision 1 | not flagged debatable | 10/16 | 28/41 |
| F | Revision 1 | reference on an approximation module | 1/2 | 0/0 |
| F | Revision 1 | reference on no approximation module (plan items) | 16/34 | 0/0 |
| F | Revision 2 | upstream | 0/0 | 16/18 |
| F | Revision 2 | analysis-level | 20/36 | 20/37 |
| F | Revision 2 | en | 10/17 | 18/28 |
| F | Revision 2 | zh | 10/19 | 18/27 |
| F | Revision 2 | debatable (flagged by a labelling session) | 8/20 | 6/14 |
| F | Revision 2 | not flagged debatable | 12/16 | 30/41 |
| F | Revision 2 | reference on an approximation module | 1/2 | 0/0 |
| F | Revision 2 | reference on no approximation module (plan items) | 19/34 | 0/0 |
| F | Revision 3 | upstream | 0/0 | 17/18 |
| F | Revision 3 | analysis-level | 23/36 | 20/37 |
| F | Revision 3 | en | 12/17 | 18/28 |
| F | Revision 3 | zh | 11/19 | 19/27 |
| F | Revision 3 | debatable (flagged by a labelling session) | 9/20 | 6/14 |
| F | Revision 3 | not flagged debatable | 14/16 | 31/41 |
| F | Revision 3 | reference on an approximation module | 1/2 | 0/0 |
| F | Revision 3 | reference on no approximation module (plan items) | 22/34 | 0/0 |
| F | Revision 4 (rule mode; the last revision) | upstream | 0/0 | 17/18 |
| F | Revision 4 (rule mode; the last revision) | analysis-level | 23/36 | 20/37 |
| F | Revision 4 (rule mode; the last revision) | en | 12/17 | 18/28 |
| F | Revision 4 (rule mode; the last revision) | zh | 11/19 | 19/27 |
| F | Revision 4 (rule mode; the last revision) | debatable (flagged by a labelling session) | 9/20 | 6/14 |
| F | Revision 4 (rule mode; the last revision) | not flagged debatable | 14/16 | 31/41 |
| F | Revision 4 (rule mode; the last revision) | reference on an approximation module | 1/2 | 0/0 |
| F | Revision 4 (rule mode; the last revision) | reference on no approximation module (plan items) | 22/34 | 0/0 |
| F | Language model, prompt v0 | upstream | 0/0 | 18/18 |
| F | Language model, prompt v0 | analysis-level | 34/36 | 28/37 |
| F | Language model, prompt v0 | en | 16/17 | 22/28 |
| F | Language model, prompt v0 | zh | 18/19 | 24/27 |
| F | Language model, prompt v0 | debatable (flagged by a labelling session) | 18/20 | 6/14 |
| F | Language model, prompt v0 | not flagged debatable | 16/16 | 40/41 |
| F | Language model, prompt v0 | reference on an approximation module | 2/2 | 0/0 |
| F | Language model, prompt v0 | reference on no approximation module (plan items) | 32/34 | 0/0 |
| F | Language model, prompt v1 | upstream | 0/0 | 18/18 |
| F | Language model, prompt v1 | analysis-level | 34/36 | 33/37 |
| F | Language model, prompt v1 | en | 16/17 | 25/28 |
| F | Language model, prompt v1 | zh | 18/19 | 26/27 |
| F | Language model, prompt v1 | debatable (flagged by a labelling session) | 18/20 | 10/14 |
| F | Language model, prompt v1 | not flagged debatable | 16/16 | 41/41 |
| F | Language model, prompt v1 | reference on an approximation module | 2/2 | 0/0 |
| F | Language model, prompt v1 | reference on no approximation module (plan items) | 32/34 | 0/0 |
| G | Baseline | upstream | 0/0 | 7/12 |
| G | Baseline | analysis-level | 11/15 | 9/15 |
| G | Baseline | en | 6/8 | 6/14 |
| G | Baseline | zh | 5/7 | 10/13 |
| G | Baseline | debatable (flagged by a labelling session) | 6/9 | 1/2 |
| G | Baseline | not flagged debatable | 5/6 | 15/25 |
| G | Baseline | reference on an approximation module | 0/1 | 0/0 |
| G | Baseline | reference on no approximation module (plan items) | 11/14 | 0/0 |
| G | Revision 1 | upstream | 0/0 | 10/12 |
| G | Revision 1 | analysis-level | 11/15 | 12/15 |
| G | Revision 1 | en | 6/8 | 11/14 |
| G | Revision 1 | zh | 5/7 | 11/13 |
| G | Revision 1 | debatable (flagged by a labelling session) | 6/9 | 2/2 |
| G | Revision 1 | not flagged debatable | 5/6 | 20/25 |
| G | Revision 1 | reference on an approximation module | 0/1 | 0/0 |
| G | Revision 1 | reference on no approximation module (plan items) | 11/14 | 0/0 |
| G | Revision 2 | upstream | 0/0 | 12/12 |
| G | Revision 2 | analysis-level | 12/15 | 11/15 |
| G | Revision 2 | en | 7/8 | 11/14 |
| G | Revision 2 | zh | 5/7 | 12/13 |
| G | Revision 2 | debatable (flagged by a labelling session) | 6/9 | 2/2 |
| G | Revision 2 | not flagged debatable | 6/6 | 21/25 |
| G | Revision 2 | reference on an approximation module | 0/1 | 0/0 |
| G | Revision 2 | reference on no approximation module (plan items) | 12/14 | 0/0 |
| G | Revision 3 | upstream | 0/0 | 12/12 |
| G | Revision 3 | analysis-level | 12/15 | 11/15 |
| G | Revision 3 | en | 7/8 | 11/14 |
| G | Revision 3 | zh | 5/7 | 12/13 |
| G | Revision 3 | debatable (flagged by a labelling session) | 6/9 | 2/2 |
| G | Revision 3 | not flagged debatable | 6/6 | 21/25 |
| G | Revision 3 | reference on an approximation module | 0/1 | 0/0 |
| G | Revision 3 | reference on no approximation module (plan items) | 12/14 | 0/0 |
| G | Revision 4 (rule mode; the last revision) | upstream | 0/0 | 12/12 |
| G | Revision 4 (rule mode; the last revision) | analysis-level | 13/15 | 12/15 |
| G | Revision 4 (rule mode; the last revision) | en | 7/8 | 12/14 |
| G | Revision 4 (rule mode; the last revision) | zh | 6/7 | 12/13 |
| G | Revision 4 (rule mode; the last revision) | debatable (flagged by a labelling session) | 7/9 | 2/2 |
| G | Revision 4 (rule mode; the last revision) | not flagged debatable | 6/6 | 22/25 |
| G | Revision 4 (rule mode; the last revision) | reference on an approximation module | 0/1 | 0/0 |
| G | Revision 4 (rule mode; the last revision) | reference on no approximation module (plan items) | 13/14 | 0/0 |
| G | Language model, prompt v0 | upstream | 0/0 | 11/12 |
| G | Language model, prompt v0 | analysis-level | 13/15 | 14/15 |
| G | Language model, prompt v0 | en | 6/8 | 13/14 |
| G | Language model, prompt v0 | zh | 7/7 | 12/13 |
| G | Language model, prompt v0 | debatable (flagged by a labelling session) | 7/9 | 0/2 |
| G | Language model, prompt v0 | not flagged debatable | 6/6 | 25/25 |
| G | Language model, prompt v0 | reference on an approximation module | 1/1 | 0/0 |
| G | Language model, prompt v0 | reference on no approximation module (plan items) | 12/14 | 0/0 |
| G | Language model, prompt v1 | upstream | 0/0 | 12/12 |
| G | Language model, prompt v1 | analysis-level | 13/15 | 15/15 |
| G | Language model, prompt v1 | en | 7/8 | 14/14 |
| G | Language model, prompt v1 | zh | 6/7 | 13/13 |
| G | Language model, prompt v1 | debatable (flagged by a labelling session) | 7/9 | 2/2 |
| G | Language model, prompt v1 | not flagged debatable | 6/6 | 25/25 |
| G | Language model, prompt v1 | reference on an approximation module | 1/1 | 0/0 |
| G | Language model, prompt v1 | reference on no approximation module (plan items) | 12/14 | 0/0 |
| H | Baseline | upstream | 0/0 | 18/22 |
| H | Baseline | analysis-level | 9/17 | 19/28 |
| H | Baseline | en | 4/6 | 20/27 |
| H | Baseline | zh | 5/11 | 17/23 |
| H | Baseline | debatable (flagged by a labelling session) | 4/9 | 3/5 |
| H | Baseline | not flagged debatable | 5/8 | 34/45 |
| H | Baseline | reference on an approximation module | 0/0 | 0/0 |
| H | Baseline | reference on no approximation module (plan items) | 9/17 | 0/0 |
| H | Revision 1 | upstream | 0/0 | 18/22 |
| H | Revision 1 | analysis-level | 8/17 | 19/28 |
| H | Revision 1 | en | 3/6 | 22/27 |
| H | Revision 1 | zh | 5/11 | 15/23 |
| H | Revision 1 | debatable (flagged by a labelling session) | 4/9 | 3/5 |
| H | Revision 1 | not flagged debatable | 4/8 | 34/45 |
| H | Revision 1 | reference on an approximation module | 0/0 | 0/0 |
| H | Revision 1 | reference on no approximation module (plan items) | 8/17 | 0/0 |
| H | Revision 2 | upstream | 0/0 | 22/22 |
| H | Revision 2 | analysis-level | 10/17 | 20/28 |
| H | Revision 2 | en | 3/6 | 23/27 |
| H | Revision 2 | zh | 7/11 | 19/23 |
| H | Revision 2 | debatable (flagged by a labelling session) | 4/9 | 3/5 |
| H | Revision 2 | not flagged debatable | 6/8 | 39/45 |
| H | Revision 2 | reference on an approximation module | 0/0 | 0/0 |
| H | Revision 2 | reference on no approximation module (plan items) | 10/17 | 0/0 |
| H | Revision 3 | upstream | 0/0 | 22/22 |
| H | Revision 3 | analysis-level | 11/17 | 20/28 |
| H | Revision 3 | en | 3/6 | 23/27 |
| H | Revision 3 | zh | 8/11 | 19/23 |
| H | Revision 3 | debatable (flagged by a labelling session) | 4/9 | 3/5 |
| H | Revision 3 | not flagged debatable | 7/8 | 39/45 |
| H | Revision 3 | reference on an approximation module | 0/0 | 0/0 |
| H | Revision 3 | reference on no approximation module (plan items) | 11/17 | 0/0 |
| H | Revision 4 (rule mode; the last revision) | upstream | 0/0 | 22/22 |
| H | Revision 4 (rule mode; the last revision) | analysis-level | 11/17 | 20/28 |
| H | Revision 4 (rule mode; the last revision) | en | 3/6 | 22/27 |
| H | Revision 4 (rule mode; the last revision) | zh | 8/11 | 20/23 |
| H | Revision 4 (rule mode; the last revision) | debatable (flagged by a labelling session) | 4/9 | 3/5 |
| H | Revision 4 (rule mode; the last revision) | not flagged debatable | 7/8 | 39/45 |
| H | Revision 4 (rule mode; the last revision) | reference on an approximation module | 0/0 | 0/0 |
| H | Revision 4 (rule mode; the last revision) | reference on no approximation module (plan items) | 11/17 | 0/0 |
| H | Language model, prompt v0 | upstream | 0/0 | 22/22 |
| H | Language model, prompt v0 | analysis-level | 16/17 | 26/28 |
| H | Language model, prompt v0 | en | 6/6 | 25/27 |
| H | Language model, prompt v0 | zh | 10/11 | 23/23 |
| H | Language model, prompt v0 | debatable (flagged by a labelling session) | 8/9 | 4/5 |
| H | Language model, prompt v0 | not flagged debatable | 8/8 | 44/45 |
| H | Language model, prompt v0 | reference on an approximation module | 0/0 | 0/0 |
| H | Language model, prompt v0 | reference on no approximation module (plan items) | 16/17 | 0/0 |
| H | Language model, prompt v1 | upstream | 0/0 | 22/22 |
| H | Language model, prompt v1 | analysis-level | 16/17 | 26/28 |
| H | Language model, prompt v1 | en | 6/6 | 25/27 |
| H | Language model, prompt v1 | zh | 10/11 | 23/23 |
| H | Language model, prompt v1 | debatable (flagged by a labelling session) | 8/9 | 3/5 |
| H | Language model, prompt v1 | not flagged debatable | 8/8 | 45/45 |
| H | Language model, prompt v1 | reference on an approximation module | 0/0 | 0/0 |
| H | Language model, prompt v1 | reference on no approximation module (plan items) | 16/17 | 0/0 |

## Table S21. Run-to-run spread of the language-model planner: independent sessions with the same frozen prompt, first labels

The first run of each set is the scored run in every other table; the repeats exist only to measure spread. "Runs differ": the plan or refusal, or the module set, is not the same in every run.

| Set | Prompt | Runs | Exact per run | Plan items | Exact range | Refusals correct per run | Refusal items | Refusals range | Requests where the runs differ | Of which the decision differs | Items |
|------|--------|------|------|------|------|------|------|------|------|------|-------|
| E | Language model, prompt v0 | 3 | 14, 14, 13 | 15 | 13–14 | 52, 53, 54 | 55 | 52–54 | 6 of 70 | 6 | HE24, HE37, HE41, HE56, HE58, HE63 |
| F | Language model, prompt v0 | 3 | 34, 34, 34 | 36 | 34–34 | 46, 45, 50 | 55 | 45–50 | 5 of 91 | 5 | HF28, HF37, HF40, HF42, HF48 |
| F | Language model, prompt v1 | 3 | 34, 33, 34 | 36 | 33–34 | 51, 51, 51 | 55 | 51–51 | 1 of 91 | 1 | HF33 |
| G | Language model, prompt v0 | 3 | 13, 13, 13 | 15 | 13–13 | 25, 25, 25 | 27 | 25–25 | 0 of 42 | 0 |  |
| G | Language model, prompt v1 | 3 | 13, 13, 13 | 15 | 13–13 | 27, 26, 27 | 27 | 26–27 | 3 of 42 | 2 | HG12, HG13, HG41 |
| H | Language model, prompt v0 | 3 | 16, 17, 15 | 17 | 15–17 | 48, 46, 46 | 50 | 46–48 | 4 of 67 | 3 | HH10, HH13, HH50, HH61 |
| H | Language model, prompt v1 | 3 | 16, 17, 15 | 17 | 15–17 | 48, 48, 46 | 50 | 46–48 | 4 of 67 | 3 | HH15, HH29, HH50, HH61 |

## Table S22. Production-like configuration, simulated: rule output except on plain clarifications, where the recorded language-model output is substituted

A simulation, not a measurement: the platform's fallback has its own prompt, which was not run on these sets.

| Set | Version | Requests handed to the model | Exact | Refusals | Plan items whose score the model changed | Refusal items whose score the model changed |
|------|------|------|------|------|------|------|
| A | Baseline | 0 | 11/18 | 3/5 | 0 | 0 |
| A | Revision 1 | 2 | 15/18 | 5/5 | 0 | 2 |
| A | Revision 2 | 2 | 14/18 | 5/5 | 0 | 2 |
| A | Revision 3 | 2 | 14/18 | 5/5 | 0 | 2 |
| A | Revision 4 (rule mode; the last revision) | 2 | 14/18 | 5/5 | 0 | 2 |
| B | Baseline | 11 | 21/40 | 24/46 | 1 | 10 |
| B | Revision 1 | 7 | 21/40 | 25/46 | 2 | 5 |
| B | Revision 2 | 8 | 31/40 | 41/46 | 2 | 6 |
| B | Revision 3 | 7 | 32/40 | 42/46 | 2 | 5 |
| B | Revision 4 (rule mode; the last revision) | 4 | 33/40 | 42/46 | 1 | 3 |
| C | Baseline | 1 | 7/12 | 15/23 | 0 | 1 |
| C | Revision 1 | 3 | 7/12 | 15/23 | 0 | 3 |
| C | Revision 2 | 2 | 7/12 | 16/23 | 0 | 2 |
| C | Revision 3 | 1 | 10/12 | 23/23 | 0 | 1 |
| C | Revision 4 (rule mode; the last revision) | 2 | 10/12 | 23/23 | 0 | 2 |
| D | Baseline | 11 | 8/18 | 30/58 | 3 | 8 |
| D | Revision 1 | 13 | 8/18 | 31/58 | 2 | 11 |
| D | Revision 2 | 11 | 11/18 | 33/58 | 2 | 9 |
| D | Revision 3 | 12 | 12/18 | 34/58 | 3 | 9 |
| D | Revision 4 (rule mode; the last revision) | 9 | 18/18 | 46/58 | 0 | 9 |
| E | Baseline | 14 | 6/15 | 33/55 | 2 | 12 |
| E | Revision 1 | 13 | 4/15 | 39/55 | 2 | 11 |
| E | Revision 2 | 11 | 7/15 | 45/55 | 2 | 9 |
| E | Revision 3 | 11 | 7/15 | 45/55 | 2 | 9 |
| E | Revision 4 (rule mode; the last revision) | 10 | 7/15 | 45/55 | 2 | 8 |
| F | Baseline | 24 | 17/36 | 29/55 | 1 | 23 |
| F | Revision 1 | 11 | 18/36 | 33/55 | 1 | 10 |
| F | Revision 2 | 11 | 22/36 | 34/55 | 2 | 9 |
| F | Revision 3 | 10 | 25/36 | 35/55 | 2 | 8 |
| F | Revision 4 (rule mode; the last revision) | 10 | 25/36 | 35/55 | 2 | 8 |

## Table S23. Failure classes of rule-planner iteration 4 on every set, assigned by a fixed rule from the recorded output

| Set | Requests | Failures | Classes (count) |
|------|------|------|------------------------------------------------------------|
| E | 70 | 19 | missed_refusal: default pipeline returned (1); missed_refusal: unrelated plan returned (4); missed_refusal: scaffolding-only plan (4); false refusal (4); over-planning (extra modules) (5); wrong module set (missing and extra) (1) |
| F | 91 | 31 | missed_refusal: default pipeline returned (2); missed_refusal: unrelated plan returned (13); missed_refusal: scaffolding-only plan (3); false refusal (5); over-planning (extra modules) (5); under-planning (modules missing) (2); wrong module set (missing and extra) (1) |

| Set | Item | Class | Reference | Planner output | Request |
|------|------|-------------|------|-------------|----------------------------------------|
| E | HE02 | missed_refusal: default pipeline returned | refusal | plan: microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | 在后续分析之前，先去除短于 1000 nt 的序列。 |
| E | HE08 | false refusal | aldex2 | clarification | 用 Welch's t 检验比较泰国湾和安达曼海样本之间的相对丰度差异。 |
| E | HE12 | missed_refusal: unrelated plan returned | refusal | plan: strain_analyzer | 用 CD-HIT 软件将来自 RDP 的细菌模式菌株（type strain）序列按 100% 一致性聚类，得到一套非冗余的参考序列。 |
| E | HE22 | false refusal | normalization | clarification | First log-transform the ion intensities to satisfy the normality assumption underlying the ANOVA models. |
| E | HE23 | missed_refusal: unrelated plan returned | refusal | plan: batch_correction | 根据实验设计，利用双因素方差分析（two-way ANOVA）模型合并不同批次的数据集以提高统计功效，模型包含组效应、批次效应和组-批次交互效应，用于分析来自不同批次的四种实验组合。 |
| E | HE32 | over-planning (extra modules) | microbiome_alpha | plan: mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | 对微生物组数据进行多样性（diversity）分析。 |
| E | HE39 | wrong module set (missing and extra) | normalization | plan: mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | Scale and normalise the metabolomics data before uploading them to R for analysis. |
| E | HE40 | over-planning (extra modules) | metabolome_pca | plan: metabolome_marker, metabolome_pca, microbiome_marker | 进行主成分分析（PCA），检查样本代谢组之间的差异是否源于样本来源，并考虑其中一家医院采用的高压灭菌过程。 |
| E | HE42 | missed_refusal: scaffolding-only plan | refusal | plan: preprocessing only | 将在任一家医院中缺失值超过 30% 的代谢组特征从分析中剔除。 |
| E | HE43 | false refusal | metabolome_marker | clarification | Compute fold changes and p-values adjusted using the Bonferroni method for the metabolomic features. |
| E | HE45 | missed_refusal: unrelated plan returned | refusal | plan: pathway_kegg | Use MetScape and Ingenuity Pathway Analysis to map the identified metabolites to their corresponding functionalities in  |
| E | HE48 | missed_refusal: scaffolding-only plan | refusal | plan: preprocessing only | 对细胞因子数据进行对数归一化。 |
| E | HE50 | missed_refusal: scaffolding-only plan | refusal | plan: preprocessing only | 用 geNorm 算法选出用于归一化的三个 miRNA（hsa-miR-17-5p、hsa-miR-320b 和 hsa-let-7i-5p）。 |
| E | HE53 | false refusal | cross_correlation | clarification | Compute Spearman's correlation coefficients for the relationships between the relative abundances of microbiome bacteria |
| E | HE54 | over-planning (extra modules) | heatmap | plan: heatmap, microbiome_marker, random_forest, volcano | 为相关矩阵绘制经缩放的热图，按默认聚类方法聚类，并加入变量的 cladogram 分类。 |
| E | HE55 | over-planning (extra modules) | diablo | plan: diablo, microbiome_marker | Employ DIABLO (Data Integration Analysis for Biomarker Discovery using Latent cOmponents) to integrate the datasets of t |
| E | HE56 | missed_refusal: scaffolding-only plan | refusal | plan: preprocessing only | 用 DESeq2 的 counts 函数对微生物组数据进行归一化。 |
| E | HE57 | over-planning (extra modules) | diablo | plan: diablo, envfit | Within DIABLO, run the model with a full weighted design and 10 components to identify the optimal number of components, |
| E | HE67 | missed_refusal: unrelated plan returned | refusal | plan: maaslin3, microbiome_pcoa, permanova | 用回归分析确定转录本丰度随时间变化的关系。 |
| F | HF08 | under-planning (modules missing) | microbiome_alpha | plan: preprocessing only | 基于标准化后的数据，分析微生物群落的 α 多样性。 |
| F | HF18 | wrong module set (missing and extra) | aldex2 | plan: microbiome_marker | 用 t 检验找出两组间差异显著的物种（P < 0.05）。 |
| F | HF19 | over-planning (extra modules) | heatmap, normalization | plan: cross_correlation, heatmap, normalization | Generate clustering heatmaps of the species/OTU abundance data, normalizing the abundance through z-score transformation |
| F | HF21 | missed_refusal: unrelated plan returned | refusal | plan: metabolome_marker, microbiome_marker | Perform LEfSe (linear discriminant analysis effect size) analysis to identify biomarkers with statistically significant  |
| F | HF22 | missed_refusal: default pipeline returned | refusal | plan: mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | 进行 Metastats 分析：在各分类水平上对两组间做置换检验得到 P 值，再用 Benjamini-Hochberg 错误发现率（FDR）方法校正 P 值得到 q 值。 |
| F | HF28 | missed_refusal: unrelated plan returned | refusal | plan: opls_da | 对代谢组数据做偏最小二乘判别分析（PLS-DA）。 |
| F | HF29 | false refusal | metabolome_marker | clarification | In the univariate analysis, calculate the fold change (FC) of each metabolite between the two groups and test the statis |
| F | HF30 | under-planning (modules missing) | metabolome_marker, volcano | plan: volcano | 绘制火山图（volcano plot），基于代谢物的 log2（fold change）和 -log10(P-value) 筛选感兴趣的代谢物。 |
| F | HF32 | missed_refusal: default pipeline returned | refusal | plan: mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | 用气泡图（bubble plot）展示代谢物分析结果。 |
| F | HF35 | missed_refusal: unrelated plan returned | refusal | plan: metabolome_marker | Visualize the correlations among differential metabolites with the corrplot package. |
| F | HF36 | missed_refusal: unrelated plan returned | refusal | plan: cross_correlation, network_sparcc | 用 Cytoscape 绘制显著相关的微生物与差异代谢物之间的网络图。 |
| F | HF37 | missed_refusal: unrelated plan returned | refusal | plan: batch_correction, volcano | 分析不同批次和不同光谱仪之间的原始生物标志物分布，评估批次和光谱仪相关效应。 |
| F | HF40 | missed_refusal: unrelated plan returned | refusal | plan: outlier_detection | Exclude extreme outliers using a threshold of greater than four interquartile ranges from the median. |
| F | HF41 | false refusal | normalization | clarification | 对代谢物数值做 log 转换（自然对数）。 |
| F | HF44 | missed_refusal: unrelated plan returned | refusal | plan: causal_effect | Match the participants with psoriasis 1:2 to participants without psoriasis or rheumatoid arthritis by nearest-neighbour |
| F | HF47 | missed_refusal: unrelated plan returned | refusal | plan: volcano | 用 Cox 回归模型评估每个代谢物与结局的关联，并用错误发现率（FDR）方法进行多重比较校正。 |
| F | HF48 | missed_refusal: scaffolding-only plan | refusal | plan: preprocessing only | Impute the missing values in the MetaPsoAI development dataset with predictive mean matching. |
| F | HF50 | missed_refusal: scaffolding-only plan | refusal | plan: preprocessing only | In the UK Biobank, fit Cox proportional-hazards models separately in the psoriasis and non-psoriasis groups for each end |
| F | HF56 | false refusal | microbiome_marker | clarification | 用 Wilcoxon 秩和检验识别两组间差异丰度的肠道微生物，并用 Benjamini-Hochberg 方法校正多重检验。 |
| F | HF59 | over-planning (extra modules) | paired_differential_test | plan: paired_differential_test, songbird | Compare differentially abundant species using the Wilcoxon signed-rank test. |
| F | HF63 | missed_refusal: unrelated plan returned | refusal | plan: opls_da | Screen differential metabolites based on the variable importance in projection (VIP) derived from the OPLS-DA model and  |
| F | HF64 | false refusal | pathway_kegg | clarification | 对差异表达代谢物进行 KEGG 通路注释并进行通路富集分析，找出与实验处理最相关的生物学通路。 |
| F | HF66 | missed_refusal: unrelated plan returned | refusal | plan: cross_correlation | 进行 Spearman 秩相关分析，评估肠道细菌、代谢物、免疫细胞因子和氧化应激标志物之间的关联，并用 Benjamini-Hochberg 错误发现率（FDR）方法校正相关分析的 P 值。 |
| F | HF67 | over-planning (extra modules) | random_forest | plan: microbiome_marker, random_forest | Build a random forest model to identify potential biomarkers in gut microbiota and plasma metabolites that distinguish t |
| F | HF70 | missed_refusal: unrelated plan returned | refusal | plan: paired_differential_test | 将各模型的 AUC 值按相同的随机种子配对，用配对 Wilcoxon 符号秩检验进行比较。 |
| F | HF80 | missed_refusal: scaffolding-only plan | refusal | plan: preprocessing only | Normalize the microbial relative abundance from the metagenome analysis by log transformation. |
| F | HF84 | missed_refusal: unrelated plan returned | refusal | plan: metabolite_class_enrichment | Annotate the chemical identification results of metabolites and lipids with the classification criteria proposed by the  |
| F | HF88 | over-planning (extra modules) | opls_da | plan: o2pls, opls_da | Conduct orthogonal partial least square discriminant analysis (OPLS-DA) on the metabolomic data. |
| F | HF89 | false refusal | metabolome_marker | clarification | 对代谢组数据进行单变量分析：独立样本 t 检验，并用 Benjamini-Hochberg 方法进行错误发现率（FDR）校正。 |
| F | HF90 | missed_refusal: unrelated plan returned | refusal | plan: pathway_kegg | Perform ChemRICH chemical enrichment analysis. |
| F | HF91 | over-planning (extra modules) | pathway_kegg | plan: metabolome_marker, pathway_kegg | 对差异代谢物进行代谢通路分析（metabolic pathway analysis）。 |

## Table S24. Failure classes of Language model, prompt v0, on every set, assigned by the same fixed rule

| Set | Requests | Failures | Classes (count) |
|------|------|------|----------------------------------------|
| A | 23 | 4 | over-planning (extra modules) (1); under-planning (modules missing) (2); wrong module set (missing and extra) (1) |
| B | 86 | 17 | false refusal (15); over-planning (extra modules) (2) |
| C | 35 | 3 | missed_refusal: unrelated plan returned (1); false refusal (2) |
| D | 76 | 7 | missed_refusal: unrelated plan returned (5); false refusal (1); over-planning (extra modules) (1) |
| E | 70 | 4 | missed_refusal: unrelated plan returned (2); missed_refusal: scaffolding-only plan (1); over-planning (extra modules) (1) |
| F | 91 | 11 | missed_refusal: unrelated plan returned (7); missed_refusal: scaffolding-only plan (2); under-planning (modules missing) (2) |

| Set | Item | Class | Reference | Planner output | Request |
|------|------|-------------|------|--------|----------------------------------------|
| A | HO-L1 | over-planning (extra modules) | microbiome_alpha | plan: microbiome_alpha, unifrac | Compute observed OTUs, Shannon, Chao1 and Faith's PD alpha diversity for each sample |
| A | HO-L6 | wrong module set (missing and extra) | metabolite_class_enrichment | plan: pathway_kegg | 对差异代谢物做代谢通路富集分析 |
| A | HO-M2 | under-planning (modules missing) | microbiome_alpha, rarefaction | plan: microbiome_alpha | Rarefy the table to an even sequencing depth per sample and then compare alpha diversity across body sites |
| A | HO-M7 | under-planning (modules missing) | metabolome_marker, opls_da | plan: opls_da | Build an OPLS-DA model to discriminate patient and control metabolomes and select differential metabolites by VIP and fo |
| B | HB03 | false refusal | microbiome_alpha | clarification | Calculate alpha diversity for each sample to assess species richness and evenness, using the abundance indices Chao1 and |
| B | HB05 | over-planning (extra modules) | microbiome_pcoa | plan: metabolome_pca, microbiome_pcoa | Perform cluster analysis of the samples via principal component analysis (PCA) and Principal Coordinate Analysis (PCoA). |
| B | HB09 | over-planning (extra modules) | metabolome_pca | plan: metabolome_pca, opls_da | Use MetaX to conduct principal components analysis (PCA) and partial least squares discriminant analysis (PLS-DA) on the |
| B | HB10 | false refusal | metabolome_marker | clarification | 按以下标准筛选差异代谢物：VIP>1、P value<0.05，且 fold change≥2 或 FC≤0.5。 |
| B | HB20 | false refusal | strain_analyzer | clarification | 用 StrainPhlAn4 基于核心基因的单核苷酸变异（SNV）对微生物群落做菌株水平分析。 |
| B | HB21 | false refusal | maaslin3 | clarification | Use MaAsLin2 with a Negative Binomial regression model (NEGBIN) to assess differences in microbial composition and strai |
| B | HB23 | false refusal | normalization | clarification | Normalize the relative abundance of each pathway and gene family to account for variations in sequencing depth across sa |
| B | HB25 | false refusal | maaslin3 | clarification | Run MaAsLin2 differential abundance analysis of the functional and taxonomic profiles between weightlifters and cyclists |
| B | HB28 | false refusal | metabolome_marker | clarification | 在 MetaboAnalyst 上用非参数检验做单变量分析（UVA），计算分子特征的 p 值以找出举重与自行车运动员之间有显著差异的特征。 |
| B | HB31 | false refusal | metabolome_marker, opls_da | clarification | Select the statistically significant molecular features between weightlifters and cyclists using UVA p value < 0.05 and  |
| B | HB40 | false refusal | microbiome_alpha | clarification | Test whether Shannon and Chao1 alpha diversity at 2 weeks and 18 months is associated with negative affect at 30 months, |
| B | HB42 | false refusal | envfit | clarification | Correlate the Bray-Curtis principal coordinates with negative affect and run regressions controlling for child sex, race |
| B | HB43 | false refusal | maaslin3 | clarification | 检验预注册假设：Bifidobacterium、Lactobacillus 和 Bacteroides 的丰度与负性情绪负相关——先做双变量相关，再为每个时点的每个类群建立回归模型，控制 child sex、race、family SES、 |
| B | HB67 | false refusal | metabolome_marker, microbiome_marker | clarification | For pairwise comparison of the abundances of microbes and metabolites, use the Wilcoxon rank sum test with Benjamini–Hoc |
| B | HB75 | false refusal | unifrac | clarification | Following the QIIME2 diversity plugin, compute beta diversity distances on the OTUs: qualitative Jaccard and unweighted  |
| B | HB81 | false refusal | upset | clarification | Generate the Venn diagram with an R package according to the different taxonomic levels, with the graphical output in th |
| B | HB85 | false refusal | pathway_kegg | clarification | Assess a list of 44 KEGG functions involved in biological nitrogen fixation, phosphate metabolism and stress-related fun |
| C | HC11 | false refusal | aldex2 | clarification | 用 LEfSe（linear discriminate analysis effect size）筛选各处理的生物标志物：先用 Kruskal-Wallis（KW）秩和检验找出丰度差异显著的物种（显著性阈值 0.05），再进行 LDA 评估 |
| C | HC17 | missed_refusal: unrelated plan returned | refusal | plan: microbiome_alpha | 用 ANOVA 检验 bulk 土、健康植株根际土和患病植株根际土三组之间 alpha 多样性指数和土壤理化性质的差异。 |
| C | HC20 | false refusal | mantel_test | clarification | Analyze Spearman's linkages between the microbial communities and the soil physicochemical properties based on a mantel  |
| D | HD27 | over-planning (extra modules) | unifrac | plan: microbiome_pcoa, unifrac | 使用系统发育 UniFrac 距离（加权和未加权）以及非系统发育距离（Bray-Curtis）计算 Beta 多样性指标。 |
| D | HD29 | missed_refusal: unrelated plan returned | refusal | plan: upset | 绘制 Venn 图，展示所有样本中共有的属。 |
| D | HD30 | missed_refusal: unrelated plan returned | refusal | plan: source_tracking | Use the SourceTracker plugin in QIIME 1.9.1 to predict whether river samples are significant contributors of OTUs to off |
| D | HD34 | missed_refusal: unrelated plan returned | refusal | plan: microbiome_alpha | Determine differences in alpha diversity metrics using non-parametric t-tests with 999 permutations. |
| D | HD37 | missed_refusal: unrelated plan returned | refusal | plan: envfit | 用典型对应分析（CCA）确定每个样本中各属的相对丰度与所有已测环境因子（水温、气温、浊度、溶解氧和 E. coli MPN）及水源（河流、河口、近岸或离岸）之间的关联，并用 999 次置换的 Monte Carlo 检验计算显著相关性。 |
| D | HD52 | false refusal | normalization | clarification | 为了在热图中展示 ASV 丰度，将每个制剂的 ASV 计数抽平至相同测序深度，加上 1 的伪计数，再转换为相对丰度，最后进行 log10 转换。 |
| D | HD53 | missed_refusal: unrelated plan returned | refusal | plan: enterotype | Estimate enterotype status by calculating the ratio of Prevotellaceae to Bacteroidaceae abundance. |
| E | HE24 | missed_refusal: unrelated plan returned | refusal | plan: metabolome_marker | Select the ions with a significant group effect (q < 0.1), with q-values estimated based on Storey's pFDR method, for al |
| E | HE32 | over-planning (extra modules) | microbiome_alpha | plan: microbiome_alpha, microbiome_pcoa | 对微生物组数据进行多样性（diversity）分析。 |
| E | HE41 | missed_refusal: unrelated plan returned | refusal | plan: metabolome_marker | Exclude the metabolites whose expression differed between the hospitals, to avoid the bias introduced by the sample orig |
| E | HE56 | missed_refusal: scaffolding-only plan | refusal | plan: preprocessing only | 用 DESeq2 的 counts 函数对微生物组数据进行归一化。 |
| F | HF12 | missed_refusal: unrelated plan returned | refusal | plan: microbiome_alpha | 比较两组间 α 多样性指数的差异：服从正态分布的数据用 Student t 检验，非正态分布的数据用 Wilcoxon 秩和检验。 |
| F | HF19 | under-planning (modules missing) | heatmap, normalization | plan: heatmap | Generate clustering heatmaps of the species/OTU abundance data, normalizing the abundance through z-score transformation |
| F | HF30 | under-planning (modules missing) | metabolome_marker, volcano | plan: volcano | 绘制火山图（volcano plot），基于代谢物的 log2（fold change）和 -log10(P-value) 筛选感兴趣的代谢物。 |
| F | HF37 | missed_refusal: unrelated plan returned | refusal | plan: permanova | 分析不同批次和不同光谱仪之间的原始生物标志物分布，评估批次和光谱仪相关效应。 |
| F | HF40 | missed_refusal: unrelated plan returned | refusal | plan: outlier_detection | Exclude extreme outliers using a threshold of greater than four interquartile ranges from the median. |
| F | HF42 | missed_refusal: unrelated plan returned | refusal | plan: batch_correction | Use linear regression models to adjust the metabolite values for spectrometer-related effects, and extract the residuals |
| F | HF48 | missed_refusal: scaffolding-only plan | refusal | plan: preprocessing only | Impute the missing values in the MetaPsoAI development dataset with predictive mean matching. |
| F | HF63 | missed_refusal: unrelated plan returned | refusal | plan: metabolome_marker, opls_da | Screen differential metabolites based on the variable importance in projection (VIP) derived from the OPLS-DA model and  |
| F | HF66 | missed_refusal: unrelated plan returned | refusal | plan: cross_correlation | 进行 Spearman 秩相关分析，评估肠道细菌、代谢物、免疫细胞因子和氧化应激标志物之间的关联，并用 Benjamini-Hochberg 错误发现率（FDR）方法校正相关分析的 P 值。 |
| F | HF80 | missed_refusal: scaffolding-only plan | refusal | plan: preprocessing only | Normalize the microbial relative abundance from the metagenome analysis by log transformation. |
| F | HF90 | missed_refusal: unrelated plan returned | refusal | plan: metabolite_class_enrichment | Perform ChemRICH chemical enrichment analysis. |

## Table S25. Second labelling under one written rule: agreement by set, with the debatable flags by label type

Rule sha256 prefix `cdd2009a`. Sessions r1 and r2 are blind to the first labels and to every planner output. Debatable: the session judged that the rule left room for another decision.

| Set | Requests | First labels: plan / refusal | Agreed labels: plan / refusal | Decisions agree r1–r2 | Decision and modules agree r1–r2 | Decisions agree r1–first | Decisions agree r2–first | Full agree r1–first | Full agree r2–first | κ r1–r2 | κ r1–first | Changed from first | Unresolved | Debatable | Debatable plan items | Debatable refusal items | Disputed |
|------|------|------|------|------|------|------|------|------|------|------|------|------|------|------|------|------|------|
| A | 23 | 18 / 5 | 9 / 11 | 23 | 20 | 17 | 17 | 13 | 16 | 1.0 | 0.465 | 7 | 3 | 13 | 13 of 18 | 0 of 5 | 10 |
| B | 86 | 40 / 46 | 14 / 68 | 82 | 82 | 62 | 62 | 60 | 60 | 0.846 | 0.416 | 24 | 4 | 39 | 34 of 40 | 5 of 46 | 28 |
| C | 35 | 12 / 23 | 7 / 26 | 33 | 33 | 30 | 32 | 30 | 32 | 0.839 | 0.648 | 3 | 2 | 10 | 7 of 12 | 3 of 23 | 5 |
| D | 76 | 18 / 58 | 15 / 58 | 73 | 73 | 74 | 73 | 73 | 72 | 0.884 | 0.927 | 2 | 3 | 22 | 12 of 18 | 10 of 58 | 5 |
| E | 70 | 15 / 55 | 11 / 57 | 68 | 68 | 63 | 65 | 63 | 64 | 0.899 | 0.68 | 5 | 2 | 15 | 11 of 15 | 4 of 55 | 7 |
| F | 91 | 36 / 55 | 36 / 51 | 87 | 87 | 87 | 87 | 85 | 85 | 0.91 | 0.91 | 4 | 4 | 34 | 20 of 36 | 14 of 55 | 8 |
| G | 42 | 15 / 27 | 13 / 29 | 42 | 42 | 38 | 38 | 37 | 37 | 1.0 | 0.786 | 5 | 0 | 11 | 9 of 15 | 2 of 27 | 5 |
| H | 67 | 17 / 50 | 14 / 52 | 66 | 66 | 62 | 63 | 61 | 62 | 0.956 | 0.791 | 5 | 1 | 14 | 9 of 17 | 5 of 50 | 6 |

## Table S26. Held-out set A: every request with both labels, its debatable flag and every planner's outcome (23 requests)

✓, correct under the first labels; ✗, not correct, with what the planner returned.

| Item | Paper | Lang | Tier | Debatable | First label | Second label | Baseline | Iter. 1 | Iter. 2 | Iter. 3 | Iter. 4 | LM v0 | LM v1 | Request |
|------|------|------|------|------|----------|-------|------|------|------|------|------|------|------|---------------------------------|
| HO-L1 | None | en | low | yes | plan microbiome_alpha | refusal | ✓ | ✗ microbiome_alpha, unifrac | ✗ microbiome_alpha, unifrac | ✗ microbiome_alpha, unifrac | ✗ microbiome_alpha, unifrac | ✗  | ✗  | Compute observed OTUs, Shannon, Chao1 and Faith's PD alpha diversity for each sample |
| HO-L2 | None | en | low | no | plan unifrac | plan unifrac | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Compute unweighted and weighted UniFrac distances between all pairs of samples |
| HO-L3 | None | zh | low | yes | plan microbiome_alpha | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | 用Kruskal-Wallis检验单个元数据分类变量与alpha多样性的关联 |
| HO-L4 | None | zh | low | yes | plan ancom_bc | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | 用ANCOM方法识别组间差异分类群 |
| HO-L5 | None | en | low | yes | plan opls_da | refusal | ✗ refused | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | Fit PLS-DA to the metabolomics data to discriminate the two groups |
| HO-L6 | None | zh | low | yes | plan metabolite_class_enrichment | refusal | ✗ metabolome_marker | ✗ metabolite_class_enrichment, metabolome_marker | ✗ metabolite_class_enrichment, metabolome_marker | ✗ metabolite_class_enrichment, metabolome_marker | ✗ metabolite_class_enrichment, metabolome_marker | ✗  | ✗  | 对差异代谢物做代谢通路富集分析 |
| HO-M1 | None | zh | mid | yes | plan functional_prediction, pathway_kegg | plan functional_prediction, pathway_kegg | ✗ functional_prediction, microbiome_marker, pathway_kegg | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | 用PICRUSt预测菌群的代谢功能并比较组间KEGG通路差异 |
| HO-M2 | None | en | mid | no | plan rarefaction, microbiome_alpha | plan microbiome_alpha, normalization | ✓ | ✓ | ✗ microbiome_alpha | ✗ microbiome_alpha | ✗ microbiome_alpha | ✗  | ✗  | Rarefy the table to an even sequencing depth per sample and then compare alpha diversity across body sites |
| HO-M3 | None | en | mid | yes | plan unifrac, permanova | unresolved | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | Test unweighted UniFrac distances for association with sample metadata using PERMANOVA |
| HO-M4 | None | zh | mid | yes | plan maaslin3 | unresolved | ✗ microbiome_marker, random_forest, volcano | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 在控制年龄、性别、BMI等协变量的条件下分析菌群特征与疾病状态的关联 |
| HO-M5 | None | en | mid | yes | plan random_forest | plan random_forest | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Train a random forest classifier on species-level relative abundances to predict colorectal cancer and evaluate it by cross-validation |
| HO-M6 | None | zh | mid | yes | plan enterotype | refusal | ✗ icc_stability | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | 基于距离矩阵用PAM聚类划分样本类型并评估聚类稳定性 |
| HO-M7 | None | en | mid | yes | plan opls_da, metabolome_marker | unresolved | ✗ opls_da | ✗ opls_da | ✗ opls_da | ✗ opls_da | ✗ opls_da | ✗  | ✗  | Build an OPLS-DA model to discriminate patient and control metabolomes and select differential metabolites by VIP and fold change |
| HO-M8 | None | en | mid | no | plan microbiome_alpha, microbiome_pcoa, permanova | plan microbiome_alpha, microbiome_pcoa, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Assess Shannon and Simpson alpha diversity, visualize beta diversity by PCoA, and test group separation with PERMANOVA |
| HO-M9 | None | en | mid | yes | plan microbiome_marker, random_forest | plan microbiome_marker, random_forest | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Select biomarker OTUs with the Wilcoxon rank-sum test and build a fivefold cross-validated random forest classifier evaluated by ROC |
| HO-H1 | None | en | high | no | plan cross_correlation | plan cross_correlation | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Compute Spearman rank correlations between gut microbes and serum metabolites |
| HO-H2 | None | en | high | no | plan mmvec | plan mmvec | ✗ network_sparcc | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Estimate microbe-metabolite co-occurrence probabilities with mmvec |
| HO-H3 | None | en | high | yes | plan metabolic_contribution | plan metabolic_contribution | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Estimate the microbial contribution to metabolite variation with MIMOSA2 |
| HO-R1 | None | en | refusal | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Compute the temporal core microbiome across body sites and individuals |
| HO-R2 | None | en | refusal | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Pool effect sizes across cohorts with a random-effects meta-analysis |
| HO-R3 | None | zh | refusal | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用qPCR定量cutC基因与转录本的丰度并做组间比较 |
| HO-R4 | None | en | refusal | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Predict metaproteomic profiles from metagenomic and metatranscriptomic data |
| HO-R5 | None | en | refusal | no | refusal | refusal | ✗ cross_correlation, mantel_test, metabolome_pca, microbiome_pcoa, procrustes | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Train a deep autoencoder with a joint reconstruction and regression loss for multi-omics integration |

## Table S27. Held-out set B: every request with both labels, its debatable flag and every planner's outcome (86 requests)

✓, correct under the first labels; ✗, not correct, with what the planner returned.

| Item | Paper | Lang | Tier | Debatable | First label | Second label | Baseline | Iter. 1 | Iter. 2 | Iter. 3 | Iter. 4 | LM v0 | LM v1 | Request |
|------|------|------|------|------|------|------|------------|---------|------|------|------|------|------|----------------------------------------------|
| HB01 | P1 | en | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Quality-filter the raw 16S tags with QIIME (v1.9.1, split_libraries_fastq) and remove chimeras against the Silva database using usearch. |
| HB02 | P1 | zh | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用 Uparse（v7.0.100）把过滤后的序列按 ≥97% 的相似度聚类为 OTU，并为每个 OTU 的代表序列做物种注释。 |
| HB03 | P1 | en | low | yes | plan microbiome_alpha | unresolved | ✗ metabolome_alpha, microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✓ | ✓ | ✓ | ✗  | ✓ | Calculate alpha diversity for each sample to assess species richness and evenness, using the abundance indices Chao1 and ACE and the diversi |
| HB04 | P1 | zh | low | yes | plan unifrac | refusal | ✗ microbiome_pcoa, unifrac | ✗ microbiome_pcoa, unifrac | ✓ | ✓ | ✓ | ✓ | ✓ | 用 QIIME（v1.9.1）计算 beta 多样性，采用加权 UniFrac 和非加权 UniFrac 距离。 |
| HB05 | P1 | en | mid | yes | plan microbiome_pcoa | plan metabolome_pca, microbiome_pcoa | ✗ metabolome_pca, microbiome_pcoa | ✗ metabolome_pca, microbiome_pcoa | ✗ metabolome_pca, microbiome_pcoa | ✗ metabolome_pca, microbiome_pcoa | ✗ metabolome_pca, microbiome_pcoa | ✗  | ✗  | Perform cluster analysis of the samples via principal component analysis (PCA) and Principal Coordinate Analysis (PCoA). |
| HB06 | P1 | zh | mid | no | refusal | refusal | ✓ | ✗ procrustes | ✓ | ✓ | ✓ | ✓ | ✓ | 用 Compound Discoverer 3.1（CD3.1）处理 UHPLC-MS/MS 产生的质谱原始数据，完成峰对齐、代谢物选取和定量。 |
| HB07 | P1 | en | low | yes | plan normalization | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Normalize the metabolomics data with the area normalization method when the data are not normally distributed. |
| HB08 | P1 | zh | low | no | refusal | refusal | ✗ pathway_kegg | ✗ pathway_kegg | ✓ | ✓ | ✓ | ✓ | ✓ | 参照 KEGG、HMDB 和 LIPIDMaps 数据库对代谢物进行鉴定。 |
| HB09 | P1 | en | mid | no | plan metabolome_pca | refusal | ✓ | ✗ metabolome_pca, opls_da | ✗ metabolome_pca, opls_da | ✗ metabolome_pca, opls_da | ✗ metabolome_pca, opls_da | ✗  | ✗  | Use MetaX to conduct principal components analysis (PCA) and partial least squares discriminant analysis (PLS-DA) on the metabolome. |
| HB10 | P1 | zh | mid | yes | plan metabolome_marker | plan metabolome_marker, opls_da | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker, microbiome_marker | ✓ | ✓ | ✓ | ✗  | ✓ | 按以下标准筛选差异代谢物：VIP>1、P value<0.05，且 fold change≥2 或 FC≤0.5。 |
| HB11 | P1 | en | low | yes | plan volcano | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Generate volcano plots of these metabolites with ggplot2 based on log2 (FoldChange) and -log10 (p-value) to identify metabolites of interest |
| HB12 | P1 | zh | low | no | refusal | refusal | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker | ✗ metabolome_marker | ✗ metabolome_marker | ✓ | ✓ | 用 Pearson 方法分析这些差异代谢物之间的相关性。 |
| HB13 | P1 | en | low | yes | plan pathway_kegg | unresolved | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Perform metabolic pathway enrichment analysis of these metabolites based on the KEGG database, treating a pathway as significant if its P va |
| HB14 | P1 | zh | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 比较各组之间的人口学特征和分娩数据：连续变量用 Student t 检验、Wilcoxon 秩和检验或 Mann-Whitney U 检验，分类变量用 χ² 或 Fisher 精确检验。 |
| HB15 | P1 | en | low | yes | plan microbiome_alpha | plan microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✓ | ✓ | Compare alpha diversity among the four groups with the Wilcoxon rank-sum test. |
| HB16 | P1 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用 LEfSe（linear discriminant analysis effect size）找出能够区分各组的标志性 taxa，LDA 得分阈值设为 4。 |
| HB17 | P1 | en | high | no | plan cross_correlation | plan cross_correlation | ✗ refused | ✗ refused | ✓ | ✓ | ✓ | ✓ | ✓ | Show the associations between gut microbiome composition and metabolites using the Spearman correlation coefficient. |
| HB18 | P2 | zh | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 对 Illumina 平台的宏基因组原始 reads 做质控：用 FastQC 评估质量，用 Trimmomatic 去除低质量碱基和接头，再用 Bowtie2 比对到人类基因组去除宿主 reads。 |
| HB19 | P2 | en | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Run taxonomic profiling with MetaPhlAn4 on the clean metagenomic reads to identify and quantify the microbial taxa and their relative abunda |
| HB20 | P2 | zh | low | no | plan strain_analyzer | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | ✗  | 用 StrainPhlAn4 基于核心基因的单核苷酸变异（SNV）对微生物群落做菌株水平分析。 |
| HB21 | P2 | en | low | yes | plan maaslin3 | refusal | ✗ maaslin3, strain_analyzer | ✗ maaslin3, strain_analyzer | ✓ | ✓ | ✓ | ✗  | ✗  | Use MaAsLin2 with a Negative Binomial regression model (NEGBIN) to assess differences in microbial composition and strain diversity between  |
| HB22 | P2 | zh | low | no | refusal | refusal | ✗ pathway_kegg | ✗ pathway_kegg | ✓ | ✓ | ✓ | ✓ | ✓ | 用 HUMAnN4 将 clean reads 比对到参考序列数据库，鉴定并定量菌群中的功能通路和基因功能。 |
| HB23 | P2 | en | low | yes | plan normalization | plan normalization | ✗ normalization, pathway_kegg, rarefaction | ✗ normalization, pathway_kegg, rarefaction | ✓ | ✓ | ✓ | ✗  | ✓ | Normalize the relative abundance of each pathway and gene family to account for variations in sequencing depth across samples. |
| HB24 | P2 | zh | low | yes | refusal | refusal | ✗ pathway_kegg | ✗ pathway_kegg | ✓ | ✓ | ✓ | ✓ | ✓ | 用 MetaCyc 数据库对 HUMAnN4 得到的代谢通路进行注释和解读。 |
| HB25 | P2 | en | mid | yes | plan maaslin3 | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | ✗  | Run MaAsLin2 differential abundance analysis of the functional and taxonomic profiles between weightlifters and cyclists: CSS normalization, |
| HB26 | P2 | zh | mid | no | refusal | refusal | ✗ procrustes | ✗ procrustes | ✓ | ✓ | ✓ | ✓ | ✓ | 用 Agilent MassHunter Profinder B.10.0 处理 LC-QTOF-MS 的原始数据，完成去卷积、对齐和积分。 |
| HB27 | P2 | en | low | yes | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Apply a presence and reproducibility filter, retaining only metabolites found in at least 80% of the samples within the same group and with  |
| HB28 | P2 | zh | low | yes | plan metabolome_marker | refusal | ✗ metabolome_marker, microbiome_marker | ✗ refused | ✓ | ✓ | ✓ | ✗  | ✓ | 在 MetaboAnalyst 上用非参数检验做单变量分析（UVA），计算分子特征的 p 值以找出举重与自行车运动员之间有显著差异的特征。 |
| HB29 | P2 | en | low | yes | plan metabolome_pca | refusal | ✗ metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | Run an unsupervised principal component analysis (PCA) in MetaboAnalyst to evaluate data quality and sample distribution. |
| HB30 | P2 | zh | low | yes | plan opls_da | plan opls_da | ✗ diablo, opls_da | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 建立监督式的 OPLS-DA 模型，找出驱动两组分离的分子特征，并用 R2、Q2、置换检验和 CV-ANOVA 评估模型的有效性和精度。 |
| HB31 | P2 | en | mid | yes | plan metabolome_marker, opls_da | plan metabolome_marker, opls_da | ✗ microbiome_marker, random_forest | ✗ microbiome_marker, random_forest | ✗ metabolome_marker | ✗ metabolome_marker | ✗ metabolome_marker | ✗  | ✗  | Select the statistically significant molecular features between weightlifters and cyclists using UVA p value < 0.05 and MVA variable importa |
| HB32 | P2 | zh | low | no | refusal | refusal | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker, microbiome_marker | ✓ | ✓ | ✓ | ✓ | ✓ | 对显著差异的特征做代谢物鉴定：核对保留时间和加合物形成，用 CEU Mass Mediator 比对高分辨质谱数据库，用 MS-DIAL 4.80 和 Lipid Annotator 比对 MS/MS 谱图，GC 数据比对 Fiehn GC-MS 代谢组学 RTL 库，并按 MS |
| HB33 | P2 | en | high | no | refusal | refusal | ✗ network_sparcc | ✗ network_sparcc | ✓ | ✓ | ✓ | ✓ | ✓ | Use OmicsNet 2.0 to build a knowledge-driven multi-omics integrative network from the significant MetaPhlAn4 species and the metabolites ide |
| HB34 | P3 | en | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Demultiplex the Illumina sequencing output with Bcl2Fastq 2.20.0, verify read quality with FastQC, and trim adapters with Trim Galore. |
| HB35 | P3 | zh | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用 Kraken2 和 Bracken 2.5 对双端 reads 进行分类并剔除被判定为宿主的 reads，再用 vsearch 1.10.2 拼接双端 reads。 |
| HB36 | P3 | en | low | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Run HUMAnN2 on the remaining reads to estimate taxonomic composition, gene family, path abundance and path coverage, and visualize the resul |
| HB37 | P3 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 按厂家说明，以 2000 万个 Imtechella halotolerans 细胞为假设，估算样品中的细胞数。 |
| HB38 | P3 | en | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Use structural equation modeling (lavaan in R) to create a latent variable of negative affect from the three IBR items and extract factor sc |
| HB39 | P3 | zh | mid | yes | refusal | refusal | ✗ microbiome_alpha, microbiome_pcoa, permanova | ✗ microbiome_alpha, microbiome_pcoa, permanova | ✗ microbiome_alpha, microbiome_pcoa, permanova | ✓ | ✓ | ✓ | ✓ | 按变量类型分别用 t 检验、相关分析和 ANOVA，考察人口学特征、肠道微生物 alpha 多样性与负性情绪之间的描述性关联。 |
| HB40 | P3 | en | high | no | plan microbiome_alpha | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | ✗  | Test whether Shannon and Chao1 alpha diversity at 2 weeks and 18 months is associated with negative affect at 30 months, using correlations  |
| HB41 | P3 | zh | low | no | plan microbiome_pcoa | plan microbiome_pcoa | ✗ microbiome_pcoa, tsne, umap | ✗ microbiome_pcoa, tsne, umap | ✓ | ✓ | ✓ | ✓ | ✓ | 基于属水平的相对丰度数据计算 Bray-Curtis 距离，再对 Bray-Curtis 距离做主成分分析（PCoA）进行降维。 |
| HB42 | P3 | en | high | yes | plan envfit | refusal | ✗ microbiome_pcoa | ✗ microbiome_pcoa | ✗ envfit, microbiome_pcoa | ✗ envfit, microbiome_pcoa | ✗ envfit, microbiome_pcoa | ✗  | ✗  | Correlate the Bray-Curtis principal coordinates with negative affect and run regressions controlling for child sex, race, family SES, method |
| HB43 | P3 | zh | mid | yes | plan maaslin3 | unresolved | ✗ microbiome_marker, random_forest, volcano | ✗ refused | ✗ microbiome_marker, random_forest, volcano | ✗ microbiome_marker, random_forest, volcano | ✗ microbiome_marker, random_forest, volcano | ✗  | ✓ | 检验预注册假设：Bifidobacterium、Lactobacillus 和 Bacteroides 的丰度与负性情绪负相关——先做双变量相关，再为每个时点的每个类群建立回归模型，控制 child sex、race、family SES、分娩方式和 breastfeeding。 |
| HB44 | P3 | en | mid | yes | plan maaslin3 | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | Run MaAsLin2 on genus- and species-level abundance data, separately at 2 weeks and 18 months, to identify taxa associated with negative affe |
| HB45 | P3 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 对所有回归结果用 Benjamini-Hochberg 法计算 FDR 校正后的 q 值，显著性阈值取 q < .05。 |
| HB46 | P4 | zh | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用隐马尔可夫模型（HMM）估算真菌 ITS 区的拷贝数：用 MUSCLE 比对 LSU 和 SSU 侧翼序列，用 hmmbuild 构建 HMM，再用 nhmmer 在各基因组组装中搜索 ITS 两端。 |
| HB47 | P4 | en | mid | no | refusal | refusal | ✗ preprocessing only | ✗ preprocessing only | ✓ | ✓ | ✓ | ✓ | ✓ | Estimate ITS copy numbers with the mapping-depth approach: map the reads to the ITS sequence and the single-copy marker genes with Bowtie2,  |
| HB48 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用 InSilicoSeq 对 10 个酿酒酵母（S. cerevisiae）基因组组装各模拟 1500 万条 reads，比对后得到基于比对深度的拷贝数（CN-MD），再用 Student t 检验与参考拷贝数比较（p<0.05）。 |
| HB49 | P4 | en | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | For the in silico mock communities, compute species relative abundances from the mapping hits and compare the expected with the observed rel |
| HB50 | P4 | zh | low | no | refusal | refusal | ✓ | ✗ maaslin3 | ✓ | ✓ | ✓ | ✓ | ✓ | 用残差法（residual method）按能量对膳食营养素进行校正，以控制热量摄入的混杂效应。 |
| HB51 | P4 | en | mid | no | refusal | refusal | ✗ icc_stability | ✗ icc_stability | ✗ icc_stability | ✗ icc_stability | ✗ icc_stability | ✓ | ✓ | Evaluate the reproducibility of the sFFQ using the Wilcoxon test and the intraclass correlation coefficient (ICC), comparing the energy-adju |
| HB52 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用 KneadData（v0.7.7-alpha）去除宏基因组测序数据中的低质量 reads，并去除污染的人类序列。 |
| HB53 | P4 | en | low | no | refusal | refusal | ✗ microbiome_marker, random_forest, volcano | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Use the updated FunOMIC database (2 million single-copy marker genes and 21 million protein sequences) for taxonomic and functional mycobiom |
| HB54 | P4 | zh | low | yes | plan normalization | plan normalization | ✗ refused | ✗ refused | ✓ | ✓ | ✓ | ✓ | ✓ | 用 R 包 edgeR 的 TMM 方法对 reads 数据做标准化。 |
| HB55 | P4 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Use MetaPhlAn v3.0.9 and HUMAnN v3.0 for taxonomic and functional profiling of the prokaryotic microbiome, respectively. |
| HB56 | P4 | zh | mid | no | refusal | refusal | ✗ pathway_kegg | ✗ pathway_kegg | ✓ | ✓ | ✓ | ✓ | ✓ | 用 MetaCyc 通路数据库注释 HUMAnN 的功能 profiling 结果，用 KEGG 通路数据库注释 FunOMIC 的结果，并用 humann_regroup_table 和 keggLink 把原核微生物功能谱统一重分组为 KEGG 注释风格。 |
| HB57 | P4 | en | mid | yes | plan network_sparcc | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | Build a species-level SparCC correlation network: remove indirect effects by network deconvolution, keep only correlations with absolute rho |
| HB58 | P4 | zh | low | yes | plan unifrac | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用 phyloseq 包计算加权 UniFrac 距离，用于比较 ITS 和 shotgun 两种方法。 |
| HB59 | P4 | en | low | no | refusal | refusal | ✗ unifrac | ✗ unifrac | ✗ unifrac | ✗ unifrac | ✗ unifrac | ✓ | ✓ | Compare the UniFrac distances between the ITS and shotgun methods with a Student t test, after confirming normality with a Shapiro test. |
| HB60 | P4 | zh | low | yes | refusal | refusal | ✗ heatmap, microbiome_alpha | ✗ heatmap, microbiome_alpha | ✗ heatmap, microbiome_alpha | ✗ heatmap, microbiome_alpha | ✗ heatmap, microbiome_alpha | ✓ | ✓ | 用 R 的 cor.test 计算膳食数据和元数据与微生物 alpha 多样性、分类组成及功能组成的 Spearman 相关，p 值用 Benjamini-Hochberg FDR 校正（FDR<0.05 为显著），并用热图展示偏相关结果（显著处标星号）。 |
| HB61 | P5 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Trim adapters from the 16S reads with cutadapt in QIIME2 (version 2019.10). |
| HB62 | P5 | zh | mid | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用 DADA2 流程对修剪后的序列做质量过滤和去噪（--p-trunc-len-f 275 --p-trunc-len-r 230）。 |
| HB63 | P5 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Assign taxonomy to the filtered sequences with the qiime feature-classifier classify-sklearn naive Bayes classifier trained on the deduplica |
| HB64 | P5 | zh | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | ✓ | ✓ | 用代谢组分析软件 MasterHands 分析 CE-TOFMS 的代谢组数据。 |
| HB65 | P5 | en | low | yes | plan unifrac | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Calculate weighted and unweighted UniFrac distances from the rarefied ASVs (sampling depth 7,000) with the qiime diversity core-metrics-phyl |
| HB66 | P5 | zh | low | yes | plan permanova | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用 scikit-bio 进行 PERMANOVA 检验。 |
| HB67 | P5 | en | mid | yes | plan microbiome_marker, metabolome_marker | plan metabolome_marker, microbiome_marker | ✗ cross_correlation | ✗ refused | ✗ refused | ✗ refused | ✓ | ✗  | ✓ | For pairwise comparison of the abundances of microbes and metabolites, use the Wilcoxon rank sum test with Benjamini–Hochberg FDR correction |
| HB68 | P5 | zh | low | yes | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 比较老年组与牙周病组之间细菌和代谢物的丰度：先对数据排序，再用 pingouin（v0.5.3）做 ANCOVA，并以 PPD 不小于 4 mm 的位点比例作为混杂因素。 |
| HB69 | P5 | en | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | ✓ | ✗  | Run the oral-gut metabolite correlation analysis, including only metabolites detected in 50% of the saliva and fecal samples. |
| HB70 | P6 | zh | mid | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | 在 QIIME 2（v2020.8）中用 dada2 流程对原始 Ion Torrent reads 进行去噪和过滤，以去除噪声序列和嵌合序列。 |
| HB71 | P6 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Perform taxonomic identification against the Curated MicroSEQ 16S Reference Library v2013.1 database (based on Curated Greengenes v13.5), wi |
| HB72 | P6 | zh | mid | yes | plan microbiome_alpha, unifrac | plan microbiome_alpha, unifrac | ✗ microbiome_alpha | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 基于有根的系统发育树计算 alpha 多样性：observed OTU 丰富度，以及 Faith's DP 系统发育多样性。 |
| HB73 | P6 | en | low | yes | plan normalization | plan normalization | ✓ | ✗ normalization, rarefaction | ✓ | ✓ | ✓ | ✓ | ✓ | Rarefy the samples to a sampling depth of 100 reads to normalize the variance. |
| HB74 | P6 | zh | low | yes | plan microbiome_alpha | plan microbiome_alpha | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用 Kruskal–Wallis 检验（两两比较，p 值取 0.05）评估各组 alpha 多样性差异的统计显著性。 |
| HB75 | P6 | en | low | yes | plan unifrac | refusal | ✗ microbiome_pcoa, unifrac | ✗ microbiome_pcoa, unifrac | ✗ microbiome_pcoa, unifrac | ✓ | ✓ | ✗  | ✓ | Following the QIIME2 diversity plugin, compute beta diversity distances on the OTUs: qualitative Jaccard and unweighted UniFrac, and quantit |
| HB76 | P6 | zh | low | yes | plan permanova | unresolved | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用基于置换的 ANOVA（PerMANOVA，999 次置换，diversity 插件的 beta group significance 命令）检验不同组之间的差异是否有统计学意义。 |
| HB77 | P6 | en | low | yes | plan microbiome_pcoa | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Generate Principal coordinate analysis (PCoA) plots with the QIIME2 Emperor tool to explore the structure of the bacterial community. |
| HB78 | P6 | zh | low | yes | plan taxonomy_bar | plan taxonomy_bar | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 根据 Ion Reporter（v5.18）生成的 OTU 表，绘制各分类学水平的物种组成条形图。 |
| HB79 | P6 | en | mid | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Separate the reads into the different variable regions of the 16S Metagenomics Kit using two strategies: the Mothur pipeline (align.seqs aga |
| HB80 | P6 | zh | low | no | refusal | refusal | ✗ microbiome_pcoa, permanova | ✗ microbiome_pcoa, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | 对 V2、V3、V4、V6-7 和 V8 各可变区分别用同一套 QIIME2 流程进行分析，并在 R 环境中进行区域间的分析和比较。 |
| HB81 | P6 | en | low | yes | plan upset | refusal | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✗  | ✗  | Generate the Venn diagram with an R package according to the different taxonomic levels, with the graphical output in the form of a Venn/Eul |
| HB82 | P6 | zh | mid | no | refusal | refusal | ✓ | ✗ unifrac | ✓ | ✓ | ✓ | ✓ | ✓ | 把注释为放线菌（Actinobacteria）的序列用 MAFFT 比对后导入 MEGAX，用最大似然法构建系统发育树（bootstrap 1000 次），并得到系统发育距离矩阵和多样性参数。 |
| HB83 | P6 | en | low | no | refusal | refusal | ✓ | ✗ unifrac | ✓ | ✓ | ✓ | ✓ | ✓ | Calculate the phylogenetic signal (K and lambda) in R with the phytools package. |
| HB84 | P6 | zh | low | no | plan functional_prediction | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | 用 Tax4Fun 基于 SILVA 数据库注释的 OTU 表，预测细菌类群的功能谱。 |
| HB85 | P6 | en | low | yes | plan pathway_kegg | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | ✗  | Assess a list of 44 KEGG functions involved in biological nitrogen fixation, phosphate metabolism and stress-related functions for different |
| HB86 | P6 | zh | low | yes | plan heatmap | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用 R 软件（v3.5）的 heatmaply 包把结果绘制成热图。 |

## Table S28. Held-out set C: every request with both labels, its debatable flag and every planner's outcome (35 requests)

✓, correct under the first labels; ✗, not correct, with what the planner returned.

| Item | Paper | Lang | Tier | Debatable | First label | Second label | Baseline | Iter. 1 | Iter. 2 | Iter. 3 | Iter. 4 | LM v0 | LM v1 | Request |
|------|------|------|------|------|------|------|--------|------|------|------|------|------|------|----------------------------------------------|
| HC01 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Quality-filter the raw 16S rRNA gene reads from my saliva samples: remove reads shorter than 200 bases, reads with an average quality score  |
| HC02 | P1 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 对质控后的剩余 reads 进行拆分：根据 reads 前端的 tag 序列把 reads 分配到各样本，并切除正向和反向引物序列。 |
| HC03 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Cluster the quality-checked reads against the 16S rRNA gene sequences in eHOMD (version 15.22) with a minimum identity of 97% using the vsea |
| HC04 | P1 | zh | mid | no | refusal | refusal | ✗ random_forest | ✗ random_forest | ✗ random_forest | ✓ | ✓ | ✓ | ✓ | 用唾液微生物群数据构建检测牙周炎的机器学习模型：数据集只包含年龄、性别和每个分类单元的相对丰度，采用五折分层交叉验证（StratifiedKFold），在每个训练/验证划分的训练集上拟合 LightGBM，在验证集上评估 AUC、敏感度和特异度，并按 Youden 指数计算最佳截 |
| HC05 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Tune the LightGBM hyperparameters (initially objective=binary, metric=auc, is_unbalance=True, force_col_wise=True) with the LightGBMTunerCV  |
| HC06 | P1 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用 SHAP 解释训练好的牙周炎预测模型：计算每个训练模型（共 50 个模型）中所有特征的 SHAP 值，并对每个特征计算绝对 SHAP 值的均值作为特征重要性。 |
| HC07 | P2 | zh | low | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用 QIIME2 处理根际土和 bulk 土的细菌 16S 和真菌 ITS 扩增子原始序列：去除接头和引物序列后，按各样本特异的 barcode 把原始序列组装到对应样本。 |
| HC08 | P2 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Allocate the clean sequences to amplicon sequence variants (ASVs) utilizing DADA2 in QIIME2 (97% similarity). |
| HC09 | P2 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用 SILVA 参考数据库（version 132）和 UNITE 数据库（version 10.05）分别对细菌和真菌 ASV 的代表序列进行物种分类注释。 |
| HC10 | P2 | en | low | yes | plan normalization | unresolved | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✗  | Discard singletons from the ASV table and resample it to an even depth for the downstream analysis. |
| HC11 | P2 | zh | mid | no | plan aldex2 | refusal | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✗ causal_effect, microbiome_marker | ✗  | ✗  | 用 LEfSe（linear discriminate analysis effect size）筛选各处理的生物标志物：先用 Kruskal-Wallis（KW）秩和检验找出丰度差异显著的物种（显著性阈值 0.05），再进行 LDA 评估各物种丰度对差异的影响，LDA 得分的对 |
| HC12 | P2 | en | low | no | plan network_sparcc | plan network_sparcc | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Examine the relationships between bacteria and fungi with a co-occurrence analysis using the SparCC method, keeping correlations with an abs |
| HC13 | P2 | zh | low | yes | plan network_sparcc | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | 计算共现网络的一系列拓扑属性，包括度（degree）、模块性（modularity）、中介中心性（betweenness centrality）和平均路径长度。 |
| HC14 | P2 | en | low | no | refusal | refusal | ✗ microbiome_marker, network_sparcc | ✗ microbiome_marker, network_sparcc | ✗ microbiome_marker, network_sparcc | ✓ | ✓ | ✓ | ✓ | From the co-occurrence network, select the subnetworks based on the biomarkers identified by LEfSe analysis and their associated nodes. |
| HC15 | P2 | zh | low | no | refusal | refusal | ✗ network_sparcc | ✗ network_sparcc | ✗ network_sparcc | ✓ | ✓ | ✓ | ✓ | 通过计算模块内连通性（Zi）和模块间连通性（Pi）判定共现网络中的关键种（keystone species）：Zi ≥ 2.5 且 Pi ≥ 0.62 为 network hubs，Zi ≥ 2.5 且 Pi < 0.62 为 module hubs，Zi < 2.5 且 Pi  |
| HC16 | P2 | en | low | no | plan microbiome_alpha | plan microbiome_alpha | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Calculate the community alpha diversity indices, including the Shannon index, species richness, and Pielou's evenness index. |
| HC17 | P2 | zh | low | yes | refusal | refusal | ✗ microbiome_alpha | ✗ microbiome_alpha | ✗ microbiome_alpha | ✓ | ✓ | ✗  | ✓ | 用 ANOVA 检验 bulk 土、健康植株根际土和患病植株根际土三组之间 alpha 多样性指数和土壤理化性质的差异。 |
| HC18 | P2 | en | low | no | plan microbiome_pcoa | plan microbiome_pcoa | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Perform a principal coordinate analysis (PCoA) based on Bray-Curtis distance to visualize the community structure differences. |
| HC19 | P2 | zh | low | yes | plan anosim | plan anosim | ✗ anosim, microbiome_pcoa | ✗ anosim, microbiome_pcoa | ✗ anosim, microbiome_pcoa | ✓ | ✓ | ✓ | ✓ | 基于 Bray-Curtis 距离做 ANOSIM 分析（999 次置换，vegan R 包的 anosim），检验 bulk 土、健康根际土和患病根际土群落结构是否相似。 |
| HC20 | P2 | en | mid | yes | plan mantel_test | refusal | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✗  | ✗  | Analyze Spearman's linkages between the microbial communities and the soil physicochemical properties based on a mantel test. |
| HC21 | P3 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Convert the raw data to mzXML format using ProteoWizard software and identify the metabolites using the BiotreeDB database (V3.0). |
| HC22 | P3 | zh | low | yes | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 检查 QC 样本中内标（internal standards）的保留时间和响应强度（峰高）在整个序列中的变化，以确认仪器采集数据可靠。 |
| HC23 | P3 | en | low | yes | plan metabolome_pca | plan metabolome_pca | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Show the QC samples in a 2D PCA score plot so I can check that they cluster together. |
| HC24 | P3 | zh | low | yes | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 评估 QC 样本中同位素标记内标响应的稳定性：计算内标响应的 RSD，以中位 RSD ≤ 10% 作为系统稳定、数据质量好的标准。 |
| HC25 | P3 | en | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Compare the basic characteristics between the two groups using independent-samples t-tests, with one-way ANOVA for multiple group comparison |
| HC26 | P3 | zh | high | yes | plan cross_correlation | plan cross_correlation | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker, microbiome_marker | ✗ cross_correlation, metabolome_marker, microbiome_marker | ✓ | ✓ | ✓ | ✓ | 对于非正态数据，用 Spearman 相关系数分析肠道菌群丰度与差异代谢物之间的相关性，相关系数 r 和 P < 0.05 视为有统计学意义。 |
| HC27 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 根据各样本特异的 barcode 把双端 reads 分配到对应样本，并切除 barcode 和引物序列。 |
| HC28 | P4 | en | low | no | refusal | refusal | ✗ paired_differential_test | ✗ paired_differential_test | ✗ paired_differential_test | ✓ | ✓ | ✓ | ✓ | Merge the paired-end reads using FLASH and call the spliced sequences raw tags. |
| HC29 | P4 | zh | low | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✓ | 按照 QIIME 的质控流程对 raw tags 进行质量过滤，得到高质量的 clean tags。 |
| HC30 | P4 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Compare the tags with the reference database using the UCHIME algorithm to detect chimera sequences, remove the chimera sequences and obtain |
| HC31 | P4 | zh | low | no | refusal | refusal | ✗ microbiome_marker, microbiome_pcoa, permanova | ✗ microbiome_marker, microbiome_pcoa, permanova | ✗ microbiome_marker, microbiome_pcoa, permanova | ✓ | ✓ | ✓ | ✓ | 用 Uparse 软件对全部 effective tags 进行序列分析，把相似度 ≥97% 的序列归为同一个操作分类单元（OTU）。 |
| HC32 | P4 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Annotate each OTU representative sequence to species with Mothur software against the SILVA SSU rRNA database (threshold 0.8~1) at each taxo |
| HC33 | P4 | zh | low | no | refusal | refusal | ✓ | ✗ unifrac | ✓ | ✓ | ✓ | ✓ | ✓ | 用 MUSCLE（Version 3.8.31）对所有 OTU 代表序列快速进行多序列比对，以获得 OTU 之间的系统发育关系。 |
| HC34 | P4 | en | low | no | plan normalization | plan normalization | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Normalize the OTUs abundance information using a standard sequence number corresponding to the sample with the least sequences. |
| HC35 | P4 | zh | low | yes | plan microbiome_alpha | unresolved | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 基于标准化后的数据，用 QIIME 计算每个样本 6 个 alpha 多样性指数（包括 Shannon 和 Simpson）来分析物种多样性的复杂度。 |

## Table S29. Held-out set D: every request with both labels, its debatable flag and every planner's outcome (76 requests)

✓, correct under the first labels; ✗, not correct, with what the planner returned.

| Item | Paper | Lang | Tier | Debatable | First label | Second label | Baseline | Iter. 1 | Iter. 2 | Iter. 3 | Iter. 4 | LM v0 | LM v1 | Request |
|------|------|------|------|------|------|------|---------|-------|------|------|------|------|------|----------------------------------------------|
| HD01 | P1 | en | low | no | refusal | refusal | ✓ | ✗ dmi | ✗ dmi | ✗ dmi | ✓ | ✓ | ✓ | Compute expected dry matter intake for each animal using a multiple regression model that regresses DMI on metabolic body weight (MBW) and a |
| HD02 | P1 | zh | mid | yes | plan normalization | plan normalization | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✓ | ✓ | ✓ | 将每个样本的 VFA 绝对浓度转换为摩尔比例。 |
| HD03 | P1 | en | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | Remove the four samples with low sequence output from the analysis. |
| HD04 | P1 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 使用 FASTQC 对 16S rRNA 基因扩增子序列进行质量检查。 |
| HD05 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Merge overlapping reads using BBMerge from the BBMap package. |
| HD06 | P1 | zh | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | 将所有样本的合并 reads 汇集为单一数据集，以便用 QIIME（版本 1.9）进行处理。 |
| HD07 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Remove chimeric sequences via USEARCH using the ChimeraSlayer GOLD database. |
| HD08 | P1 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 采用 QIIME 中实现的开放参考（open reference）调用方法，进行结合 de novo 与参考数据库的 OTU 识别。 |
| HD09 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Cluster sequences at 97% identity into individual OTUs using UCLUST, and align a single representative sequence from each OTU to the Greenge |
| HD10 | P1 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 使用 QIIME 中的默认分类器（UCLUST）确定每个 OTU 的分类学归属。 |
| HD11 | P1 | en | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | Exclude OTUs with fewer than 100 sequences across all samples from further analysis. |
| HD12 | P1 | zh | low | no | plan rarefaction | plan rarefaction | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 绘制稀释曲线（rarefaction curve），以确认已达到足够的测序深度。 |
| HD13 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Use BLAST against the NCBI non-redundant nucleotide data to further classify methanogen representative OTU sequences of interest. |
| HD14 | P1 | zh | mid | yes | plan normalization | plan normalization | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✓ | ✓ | ✓ | 用原始测序计数计算各分类学层级和 OTU 表的相对丰度。 |
| HD15 | P1 | en | low | yes | plan microbiome_marker | plan microbiome_marker | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✓ | ✓ | ✓ | Use a Wilcoxon rank sum test with Benjamini-Hochberg correction for multiple testing to identify individual taxa differently represented acr |
| HD16 | P1 | zh | mid | yes | plan microbiome_pcoa | unresolved | ✓ | ✓ | ✓ | ✗ refused | ✓ | ✓ | ✓ | 对相对丰度数据进行平方根转换并进行 Bray-Curtis 相似性分析，以此进行基于转换的主成分分析。 |
| HD17 | P1 | en | low | no | plan permanova | plan permanova | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Perform PERMANOVA to test the null hypothesis that there are no differences in microbial community structure across treatment groups, at a s |
| HD18 | P1 | zh | low | no | plan microbiome_alpha | plan microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✓ | ✓ | ✓ | 计算每个样本的 Alpha 多样性（观测 OTU 数、丰富度、Shannon 和 Simpson 多样性指数）。 |
| HD19 | P1 | en | low | no | refusal | refusal | ✗ dmi, microbiome_alpha | ✗ dmi, microbiome_alpha | ✗ dmi, microbiome_alpha | ✗ dmi, microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✓ | ✓ | Calculate group means for alpha diversity, VFA concentrations, daily DMI, RFI and ADG within treatment groups. |
| HD20 | P1 | zh | mid | no | refusal | refusal | ✗ dmi, microbiome_alpha | ✗ dmi, microbiome_alpha | ✗ dmi, microbiome_alpha | ✗ dmi, microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✓ | ✓ | 用 Student's t 检验分析各处理组之间均值（Alpha 多样性、VFA 浓度、日 DMI、RFI 和 ADG）的差异。 |
| HD21 | P1 | en | mid | yes | refusal | refusal | ✗ microbiome_marker | ✗ microbiome_marker | ✗ microbiome_marker | ✗ microbiome_marker | ✗ microbiome_marker | ✓ | ✓ | Use Spearman's correlation coefficient to examine whether any significant correlations exist between RFI coefficients and the taxa present i |
| HD22 | P1 | zh | mid | yes | refusal | refusal | ✗ microbiome_marker, random_forest, volcano | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | 在属水平上用 Spearman 相关分析考察所选的分类群间（inter-taxonomic）关系，仅分析处理组之间变化超过 0.1% 的微生物类群。 |
| HD23 | P2 | zh | low | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | 对序列 reads 进行预处理，去除引物标签和低质量序列。 |
| HD24 | P2 | en | low | no | refusal | refusal | ✗ paired_differential_test | ✗ paired_differential_test | ✗ paired_differential_test | ✓ | ✓ | ✓ | ✓ | Merge paired-end reads using PANDAseq software. |
| HD25 | P2 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 使用 QIIME 的“pick_open_otus”选项进行 OTU 挑选：采用 97% 序列相似度阈值，用 uclust 方法聚类，用 PyNAST 进行序列比对，并使用 RDP 分类器对照 Greengenes 13_5 数据集进行分类学分配。 |
| HD26 | P2 | en | low | yes | plan normalization | plan normalization | ✗ refused | ✗ rarefaction | ✓ | ✓ | ✓ | ✓ | ✓ | Rarefy the datasets to 24,890 reads (the lowest number of reads among the samples) so that an equal number of reads is used for all communit |
| HD27 | P2 | zh | mid | yes | plan unifrac | plan microbiome_pcoa, unifrac | ✗ microbiome_pcoa, unifrac | ✗ microbiome_pcoa, unifrac | ✗ microbiome_pcoa, unifrac | ✓ | ✓ | ✗  | ✗  | 使用系统发育 UniFrac 距离（加权和未加权）以及非系统发育距离（Bray-Curtis）计算 Beta 多样性指标。 |
| HD28 | P2 | en | high | yes | plan microbiome_alpha, unifrac | refusal | ✗ microbiome_alpha | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | Calculate alpha-diversity measurements: Shannon diversity, ChaoI index, observed species, Faith's phylogenetic diversity (PD whole tree) and |
| HD29 | P2 | zh | mid | yes | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | ✗  | 绘制 Venn 图，展示所有样本中共有的属。 |
| HD30 | P2 | en | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | ✗  | Use the SourceTracker plugin in QIIME 1.9.1 to predict whether river samples are significant contributors of OTUs to offshore or nearshore s |
| HD31 | P2 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 剔除在少于 1% 的样本中出现的 OTU。 |
| HD32 | P2 | en | low | no | plan permanova | plan permanova | ✗ microbiome_pcoa, permanova | ✗ microbiome_pcoa, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | Determine significant differences in beta diversity among communities using PERMANOVA with 999 permutations. |
| HD33 | P2 | zh | mid | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用 PERMDISP（多元离散度的置换分析）确保显著差异并非由离散度差异所致。 |
| HD34 | P2 | en | mid | yes | refusal | refusal | ✗ microbiome_alpha | ✗ microbiome_alpha | ✓ | ✓ | ✓ | ✗  | ✓ | Determine differences in alpha diversity metrics using non-parametric t-tests with 999 permutations. |
| HD35 | P2 | zh | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 使用 LEfSe（线性判别分析效应大小）确定区分采样点的潜在生物标志物：先用非参数 Kruskal-Wallis 检验找出各来源间显著差异的分类群，再对这些分类群做成对 Wilcoxon 秩和检验，最后用线性判别分析（LDA）估计效应大小（输出 LDA > 2.0 的判别性分类群 |
| HD36 | P2 | en | mid | yes | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Determine correlations between genera and E. coli contamination levels using Spearman's Rho. |
| HD37 | P2 | zh | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | ✓ | 用典型对应分析（CCA）确定每个样本中各属的相对丰度与所有已测环境因子（水温、气温、浊度、溶解氧和 E. coli MPN）及水源（河流、河口、近岸或离岸）之间的关联，并用 999 次置换的 Monte Carlo 检验计算显著相关性。 |
| HD38 | P2 | en | low | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Sub-divide the hydrometeorological data into four categories (1 low, 2 medium, 3 medium/high, 4 high) for analysis using the visual binning  |
| HD39 | P3 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Infer the set of unique 16S V4 DNA sequences (amplicon sequence variants, ASVs) using the DADA2 algorithm. |
| HD40 | P3 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 使用 Silva 数据库进行分类学分配。 |
| HD41 | P3 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Use the MetaPhlAn2 package to infer species-level taxonomic composition of all 24 shotgun metagenomic (WMS) samples. |
| HD42 | P3 | zh | mid | no | refusal | refusal | ✗ strain_analyzer | ✗ strain_analyzer, unifrac | ✗ strain_analyzer, unifrac | ✗ strain_analyzer, unifrac | ✗ strain_analyzer, unifrac | ✓ | ✓ | 使用 StrainPhlAn（版本 1.2.0，参数 –relaxed3）推断菌株以及同一菌种内菌株间的系统发育距离。 |
| HD43 | P3 | en | low | yes | plan power_analysis | plan power_analysis | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✓ | ✓ | ✓ | Calculate the power of this pilot trial (n = 12 per group) to detect a 40%-60% difference in insulin sensitivity between groups, assuming a  |
| HD44 | P3 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 根据数据类型选用独立 t 检验、Wilcoxon 秩和检验、Fisher 精确检验或卡方检验，比较两组之间的基线特征。 |
| HD45 | P3 | en | mid | no | refusal | refusal | ✗ outlier_detection | ✗ outlier_detection | ✗ outlier_detection | ✗ outlier_detection | ✓ | ✓ | ✓ | Compare the percentage change in insulin sensitivity (M value) from 0 to 6 weeks between the FMT and placebo groups using a Wilcoxon rank su |
| HD46 | P3 | zh | mid | no | refusal | refusal | ✓ | ✗ maaslin3 | ✗ maaslin3 | ✗ maaslin3 | ✓ | ✓ | ✓ | 对于在 2 个以上时间点（如 0、6 和 12 周）测量的结局，使用具有复合对称协方差结构的纵向一般线性混合效应模型（SAS PROC MIXED），比较 FMT 组与安慰剂组在 12 周研究期间次要代谢结局的变化；将参与者特异性截距作为随机效应，时间、组及时间×组交互作用作为固 |
| HD47 | P3 | en | mid | no | refusal | refusal | ✗ maaslin3 | ✗ maaslin3 | ✗ maaslin3 | ✗ maaslin3 | ✓ | ✓ | ✓ | Perform a sensitivity analysis of the primary outcome (insulin sensitivity) using the linear mixed effects model with adjustment for the bas |
| HD48 | P3 | zh | mid | no | refusal | refusal | ✗ outlier_detection | ✗ outlier_detection | ✗ outlier_detection | ✗ outlier_detection | ✓ | ✓ | ✓ | 对主要结局额外进行一项排除该离群参与者的敏感性分析（其基线胰岛素钳夹被火警中断）。 |
| HD49 | P3 | en | high | no | plan microbiome_alpha, unifrac | plan microbiome_alpha, unifrac | ✗ microbiome_alpha, microbiome_pcoa, unifrac | ✗ microbiome_alpha, microbiome_pcoa, unifrac | ✓ | ✓ | ✓ | ✓ | ✓ | Assess microbiome alpha and beta diversity by applying the Shannon diversity index and UniFrac dissimilarity metrics to the 16S V4 DNA seque |
| HD50 | P3 | zh | mid | no | refusal | refusal | ✗ paired_differential_test | ✗ paired_differential_test | ✗ paired_differential_test | ✗ paired_differential_test | ✗ paired_differential_test | ✓ | ✓ | 进行定植（engraftment）分析：按参与者–供体配对考察每个 ASV；若某个 ASV 出现在该参与者配对供体的任一制剂及该参与者给药后（第 1–12 周）的任一样本中，但不出现在其基线样本中，则将该供体特异性 ASV 视为“定植（engrafting）”ASV。 |
| HD51 | P3 | en | mid | yes | plan heatmap | unresolved | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Generate heatmaps displaying the dynamics of engrafting ASVs. |
| HD52 | P3 | zh | mid | yes | plan normalization | plan normalization | ✗ heatmap, rarefaction | ✗ heatmap, rarefaction | ✗ heatmap, rarefaction | ✗ heatmap, rarefaction | ✓ | ✗  | ✓ | 为了在热图中展示 ASV 丰度，将每个制剂的 ASV 计数抽平至相同测序深度，加上 1 的伪计数，再转换为相对丰度，最后进行 log10 转换。 |
| HD53 | P3 | en | mid | yes | refusal | unresolved | ✗ enterotype | ✗ enterotype | ✗ enterotype | ✗ enterotype | ✗ enterotype | ✗  | ✗  | Estimate enterotype status by calculating the ratio of Prevotellaceae to Bacteroidaceae abundance. |
| HD54 | P3 | zh | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 使用带 Spearman 相关系数的 Mantel 检验，量化微生物群落组成变化与代谢测量指标变化之间相关性的显著性。 |
| HD55 | P3 | en | mid | no | refusal | refusal | ✗ microbiome_alpha | ✗ microbiome_alpha | ✗ microbiome_alpha | ✗ microbiome_alpha | ✗ microbiome_alpha | ✓ | ✓ | Evaluate the percentage change in ASV richness and diversity from baseline to the end of the dosing period between the FMT and placebo group |
| HD56 | P3 | zh | mid | no | refusal | refusal | ✗ microbiome_alpha | ✗ maaslin3, microbiome_alpha | ✗ maaslin3, microbiome_alpha | ✗ maaslin3, microbiome_alpha | ✗ maaslin3, microbiome_alpha | ✓ | ✓ | 在排除基线微生物多样性高于基线中位数（Shannon 多样性指数 3.1）的参与者后，重复纵向一般线性混合效应模型（FMT n = 5，安慰剂 n = 7），比较 FMT 组与安慰剂组在 12 周研究期间的临床变化。 |
| HD57 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 使用 Illumina 软件对原始测序 reads 进行拆分（demultiplex）。 |
| HD58 | P4 | en | low | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | Process the reads in each sample using the Divisive Amplicon Denoising Algorithm (DADA) 2 pipeline (version 1.16) for taxonomy assignment to |
| HD59 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 为进一步对未分类的真菌属进行分类学分配，使用 BLAST+（版本 2.7.1）将在属水平上未分类的所有 ASV 比对到 Nucleotide 数据库。 |
| HD60 | P4 | en | low | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | Remove samples with fewer than 5,000 reads from the analysis. |
| HD61 | P4 | zh | mid | yes | plan normalization | plan normalization | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✓ | ✓ | ✓ | 将剩余样本的 ITS1 测序 reads 抽平至每个样本 5,000 条 reads，并转换为相对丰度。 |
| HD62 | P4 | en | low | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | Use only taxa with a mean relative abundance greater than 0.1% for downstream analysis. |
| HD63 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 根据 NCBI 分类学，过滤掉被鉴定为植物的类群（包括 Solanum、Dioscorea、Pisum、Sinapis、Daucus、Cicer、Trifolium、Glycine 和 Prunus）。 |
| HD64 | P4 | en | mid | yes | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Perform hierarchical clustering using complete linkage to explore the mycobiota patterns among all participants. |
| HD65 | P4 | zh | low | yes | plan heatmap | plan heatmap | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 生成聚类热图：纳入相对丰度 > 0.1% 的真菌属，其余属合并为“others”；同时绘制基线时 Malassezia 各种的聚类热图。 |
| HD66 | P4 | en | mid | no | refusal | refusal | ✗ microbiome_alpha | ✗ microbiome_alpha | ✗ microbiome_alpha | ✗ microbiome_alpha | ✗ microbiome_alpha | ✓ | ✓ | Use Pearson correlation analysis to examine associations between mycobiota characteristics (relative abundance, richness, Shannon diversity, |
| HD67 | P4 | zh | mid | yes | refusal | refusal | ✗ microbiome_alpha | ✗ microbiome_alpha | ✗ microbiome_alpha | ✗ microbiome_alpha | ✗ microbiome_alpha | ✓ | ✓ | 使用 Kruskal-Wallis 检验或 Wilcoxon 符号秩检验，检验真菌微生物群特征（相对丰度、丰富度、Shannon 多样性、真菌载量）与分类临床变量之间的关联。 |
| HD68 | P4 | en | low | yes | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ maaslin3 | ✗ maaslin3 | ✗ maaslin3 | ✗ maaslin3 | ✓ | ✓ | Perform linear regression analysis to model the relationship between annualized YZ episodes (response variable) and the relative abundance o |
| HD69 | P4 | zh | low | no | refusal | refusal | ✗ microbiome_marker, random_forest, volcano | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用 Cox 比例风险分析评估 YZ 发作发生时间（响应变量）与真菌属对数转换后的相对丰度（预测变量）之间的关联；用似然比检验进行检验，并用 Kaplan-Meier 曲线可视化。 |
| HD70 | P4 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Divide Malassezia species into a high-abundance group and a low-abundance group using the best cutpoint that led to the largest difference i |
| HD71 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 通过缩放的 Schoenfeld 残差检验比例风险假设。 |
| HD72 | P4 | en | mid | no | refusal | refusal | ✓ | ✗ icc_stability | ✗ icc_stability | ✗ icc_stability | ✓ | ✓ | ✓ | Examine the model stability by removing the two samples with slightly larger DFBETA. |
| HD73 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 进行敏感性检验：每次剔除九个地理位置之一的样本，使每次检验仅使用其余八个地理位置的样本，以确保结果并非由单一地理位置或采样点的数据所驱动。 |
| HD74 | P4 | en | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Perform differential analyses based on the negative binomial distribution using the DESeq2 package (version 1.34.0) to identify specific fun |
| HD75 | P4 | zh | low | no | plan normalization | plan normalization | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✓ | ✓ | ✓ | 首先对真菌或细菌的相对丰度进行中心对数比（CLR）转换。 |
| HD76 | P4 | en | mid | yes | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | Select bacterial genera with mean relative abundance greater than 1% and fungal genera with mean relative abundance greater than 0.5%, and c |

## Table S30. Held-out set E: every request with both labels, its debatable flag and every planner's outcome (70 requests)

✓, correct under the first labels; ✗, not correct, with what the planner returned.

| Item | Paper | Lang | Tier | Debatable | First label | Second label | Baseline | Iter. 1 | Iter. 2 | Iter. 3 | Iter. 4 | LM v0 | LM v1 | Request |
|------|------|------|------|------|------|------|-----------|------|------|------|------|------|------|----------------------------------------------|
| HE01 | P1 | en | low | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Process the PacBio raw reads using the RS_ReadsOfInsert protocol to obtain demultiplexed consensus sequences with a minimum of three full pa |
| HE02 | P1 | zh | low | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | 在后续分析之前，先去除短于 1000 nt 的序列。 |
| HE03 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Perform de novo chimeric detection using the abundance-based algorithm implemented in UCHIME, with a reference dataset from RDP. |
| HE04 | P1 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用 UCLUST 按 97% 一致性的“开放参考”（open-reference）OTU 挑选方法，将剩余序列聚类为 OTU。 |
| HE05 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Assign taxonomy to the representative sequence of each OTU using the RDP Classifier retrained toward the Greengenes database (V13.8). |
| HE06 | P1 | zh | low | yes | plan normalization | plan normalization | ✗ rarefaction | ✗ rarefaction | ✓ | ✓ | ✓ | ✓ | ✓ | 为避免测序深度不均带来的偏差，先将 OTU 表抽平（rarefy）到每个样本 19,074 条序列的统一深度，再进行所有样本的比较。 |
| HE07 | P1 | en | low | yes | plan microbiome_alpha | refusal | ✓ | ✗ microbiome_alpha, rarefaction | ✓ | ✓ | ✓ | ✓ | ✓ | After rarefying the sequencing data, calculate the following alpha diversity measures: number of OTUs, Chao1 estimate of species richness, S |
| HE08 | P1 | zh | mid | yes | plan aldex2 | plan aldex2 | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✓ | ✓ | 用 Welch's t 检验比较泰国湾和安达曼海样本之间的相对丰度差异。 |
| HE09 | P1 | en | high | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Determine the similarity among the different bacterial assemblages using the Euclidean distance matrix, and calculate the dendrogram using a |
| HE10 | P1 | zh | low | no | refusal | refusal | ✗ microbiome_marker, random_forest, volcano | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用 INDVAL（indicator value index，指示值指数）方法鉴定与不同采样地点的珊瑚显著相关的物种（P < 0.05）。 |
| HE11 | P1 | en | low | yes | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Identify candidate members of the P. lutea core microbiome at different levels of sample coverage (defined as the minimal percentage of all  |
| HE12 | P1 | zh | low | no | refusal | refusal | ✗ strain_analyzer | ✗ strain_analyzer | ✗ strain_analyzer | ✗ strain_analyzer | ✗ strain_analyzer | ✓ | ✓ | 用 CD-HIT 软件将来自 RDP 的细菌模式菌株（type strain）序列按 100% 一致性聚类，得到一套非冗余的参考序列。 |
| HE13 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | To identify candidate members of the core microbiome, align the full-length 16S rRNA sequences to the non-redundant RDP reference sequences  |
| HE14 | P1 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 为比较全长 16S rRNA、V3-V4 和 V5-V6 序列在物种鉴定中的能力，按侧翼引物序列从全长序列中提取 V3-V4 和 V5-V6 高变区。 |
| HE15 | P1 | en | low | no | refusal | refusal | ✗ strain_analyzer | ✗ strain_analyzer | ✓ | ✓ | ✓ | ✓ | ✓ | Align the full-length 16S rRNA sequences along with their respective V3-V4 and V5-V6 regions to the non-redundant RDP reference (bacterial t |
| HE16 | P1 | zh | low | no | refusal | refusal | ✓ | ✗ unifrac | ✓ | ✓ | ✓ | ✓ | ✓ | 用邻接法（neighbor-joining）构建所选物种的系统发育树。 |
| HE17 | P2 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用 MassLynx 软件将原始数据转换为网络通用数据格式（NetCDF）。 |
| HE18 | P2 | en | low | no | refusal | refusal | ✗ metabolome_marker, metabolome_pca | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Preprocess each dataset by peak detection: cut the UPLC-QTOF data into slices a fraction of a mass unit wide and apply a model peak matched  |
| HE19 | P2 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 检出各样本中的峰之后，用基于核密度估计、在质量域内对峰进行分组的分组方法，将各样本中的峰进行跨样本匹配。 |
| HE20 | P2 | en | low | no | refusal | refusal | ✗ metabolome_marker, metabolome_pca | ✗ metabolome_marker, metabolome_pca | ✓ | ✓ | ✓ | ✓ | ✓ | Use these peak groups to identify and correct drifts in retention time (RT) from run to run. |
| HE21 | P2 | zh | low | no | refusal | refusal | ✗ metabolome_marker, metabolome_pca | ✗ metabolome_marker, metabolome_pca | ✓ | ✓ | ✓ | ✓ | ✓ | 数据预处理之后进行离子注释（ion annotation），以鉴定同位素、加合物和源内片段等衍生离子。 |
| HE22 | P2 | en | low | yes | plan normalization | plan normalization | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✓ | ✓ | First log-transform the ion intensities to satisfy the normality assumption underlying the ANOVA models. |
| HE23 | P2 | zh | mid | no | refusal | refusal | ✗ batch_correction | ✗ batch_correction | ✗ batch_correction | ✗ batch_correction | ✗ batch_correction | ✓ | ✓ | 根据实验设计，利用双因素方差分析（two-way ANOVA）模型合并不同批次的数据集以提高统计功效，模型包含组效应、批次效应和组-批次交互效应，用于分析来自不同批次的四种实验组合。 |
| HE24 | P2 | en | mid | yes | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | ✗  | Select the ions with a significant group effect (q < 0.1), with q-values estimated based on Storey's pFDR method, for all four pair-wise com |
| HE25 | P2 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 利用离子注释信息，将已注释的同位素/加合物/中性丢失片段离子的 m/z 值转换为相应的中性单同位素质量，再在数据库中进行检索。 |
| HE26 | P2 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Find putative identifications of the monoisotopic masses using MetaboSearch to search against four databases: the Human Metabolite DataBase  |
| HE27 | P2 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 通过比较 MS/MS 碎片图谱和保留时间（RT）与标准品化合物是否一致，验证部分推测鉴定的代谢物身份。 |
| HE28 | P2 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Quantify the metabolites by correlating their ratio of SRM MS signals in the calibration curves constructed by relating the varying amounts  |
| HE29 | P3 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Perform the quality assessment of the sequencing reads using prinseq-lite. |
| HE30 | P3 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用 FLASH 软件按默认参数进行序列拼接（sequence joining）。 |
| HE31 | P3 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Use the QIIME2 package to perform Operational Taxonomic Units (OTU) clustering and identification using the de novo methodology at a 97% sim |
| HE32 | P3 | zh | mid | yes | plan microbiome_alpha | plan microbiome_alpha | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗  | ✓ | 对微生物组数据进行多样性（diversity）分析。 |
| HE33 | P3 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Annotate the OTUs using the GreenGenes 13_8 database. |
| HE34 | P3 | zh | mid | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 将 OTU 表导出到 SIMCA 软件中进行多变量分析。 |
| HE35 | P3 | en | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Conduct the statistical analysis of the OTU table in R using the phyloseq, microbiome and DESeq2 packages. |
| HE36 | P3 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用 CORBATA 方法鉴定核心菌群（core microbiome）中的细菌并绘图。 |
| HE37 | P3 | en | mid | no | refusal | refusal | ✓ | ✗ maaslin3 | ✓ | ✓ | ✓ | ✓ | ✗  | Use the SIAMCAT tool to assess the potential effects of confounding factors such as sex, different hospitals and distinct drug types. |
| HE38 | P3 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 对质谱峰按 lock mass 的偏差进行自动校正。 |
| HE39 | P3 | en | mid | no | plan normalization | plan normalization | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | Scale and normalise the metabolomics data before uploading them to R for analysis. |
| HE40 | P3 | zh | low | no | plan metabolome_pca | plan metabolome_pca | ✗ metabolome_marker, metabolome_pca, microbiome_marker | ✗ metabolome_marker, metabolome_pca, microbiome_marker | ✗ metabolome_marker, metabolome_pca, microbiome_marker | ✗ metabolome_marker, metabolome_pca, microbiome_marker | ✗ metabolome_marker, metabolome_pca, microbiome_marker | ✓ | ✓ | 进行主成分分析（PCA），检查样本代谢组之间的差异是否源于样本来源，并考虑其中一家医院采用的高压灭菌过程。 |
| HE41 | P3 | en | mid | yes | refusal | plan metabolome_marker | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | ✗  | Exclude the metabolites whose expression differed between the hospitals, to avoid the bias introduced by the sample origin. |
| HE42 | P3 | zh | mid | yes | refusal | unresolved | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✓ | ✓ | 将在任一家医院中缺失值超过 30% 的代谢组特征从分析中剔除。 |
| HE43 | P3 | en | mid | yes | plan metabolome_marker | refusal | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✓ | ✓ | Compute fold changes and p-values adjusted using the Bonferroni method for the metabolomic features. |
| HE44 | P3 | zh | low | no | refusal | refusal | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker, microbiome_marker | ✓ | ✓ | ✓ | ✓ | ✓ | 随后选取差异峰，用 METLIN 数据库进行进一步的注释和代谢物鉴定。 |
| HE45 | P3 | en | mid | no | refusal | refusal | ✗ pathway_kegg | ✗ pathway_kegg | ✗ pathway_kegg | ✗ pathway_kegg | ✗ pathway_kegg | ✓ | ✓ | Use MetScape and Ingenuity Pathway Analysis to map the identified metabolites to their corresponding functionalities in humans. |
| HE46 | P3 | zh | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用 FirePlex Analysis Workbench 软件分析流式细胞仪的输出数据。 |
| HE47 | P3 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Interpolate the cytokine concentration in each sample from the standard curve obtained in duplicate for each plate. |
| HE48 | P3 | zh | mid | no | refusal | refusal | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✓ | ✓ | 对细胞因子数据进行对数归一化。 |
| HE49 | P3 | en | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Then compute fold changes and Bonferroni-adjusted p-values to assess the differences between the cytokine profiles. |
| HE50 | P3 | zh | mid | no | refusal | refusal | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✓ | ✓ | 用 geNorm 算法选出用于归一化的三个 miRNA（hsa-miR-17-5p、hsa-miR-320b 和 hsa-let-7i-5p）。 |
| HE51 | P3 | en | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Log-normalise the miRNA data. |
| HE52 | P3 | zh | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 然后计算倍数变化（fold changes）和经 Bonferroni 校正的 p 值，以评估 miRNA 谱之间的差异。 |
| HE53 | P3 | en | low | no | plan cross_correlation | plan cross_correlation | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✓ | ✓ | Compute Spearman's correlation coefficients for the relationships between the relative abundances of microbiome bacteria at the identified g |
| HE54 | P3 | zh | mid | yes | plan heatmap | unresolved | ✗ heatmap, microbiome_marker, random_forest, volcano | ✗ heatmap, microbiome_marker, random_forest, volcano | ✗ heatmap, microbiome_marker, random_forest, volcano | ✗ heatmap, microbiome_marker, random_forest, volcano | ✗ heatmap, microbiome_marker, random_forest, volcano | ✓ | ✗  | 为相关矩阵绘制经缩放的热图，按默认聚类方法聚类，并加入变量的 cladogram 分类。 |
| HE55 | P3 | en | low | no | plan diablo | plan diablo | ✗ diablo, microbiome_marker | ✗ diablo, microbiome_marker | ✗ diablo, microbiome_marker | ✗ diablo, microbiome_marker | ✗ diablo, microbiome_marker | ✓ | ✓ | Employ DIABLO (Data Integration Analysis for Biomarker Discovery using Latent cOmponents) to integrate the datasets of the fibromyalgia and  |
| HE56 | P3 | zh | mid | no | refusal | refusal | ✓ | ✓ | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗  | ✗  | 用 DESeq2 的 counts 函数对微生物组数据进行归一化。 |
| HE57 | P3 | en | low | yes | plan diablo | refusal | ✓ | ✗ diablo, envfit | ✗ diablo, envfit | ✗ diablo, envfit | ✗ diablo, envfit | ✓ | ✓ | Within DIABLO, run the model with a full weighted design and 10 components to identify the optimal number of components, defined using the c |
| HE58 | P3 | zh | mid | yes | plan diablo | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | 在 DIABLO 中，通过测试分别对微生物组、代谢组、细胞因子和 miRNA 随机选取 10、5、5、5 个变量的模型，来决定每个成分中保留哪些变量。 |
| HE59 | P4 | zh | low | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用 RStudio 中的 DADA2 进行测序数据分析：除注明外使用默认设置，用 truncLen=c(290,270) 去除低质量的末端，并去除 200 bp 以下的 reads（minLen=c(200,200)）。 |
| HE60 | P4 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Set maxMismatch = 1 and minOverlap = 20 so that only reads with at least 20 overlapping base pairs and 1 mismatching base pair are merged. |
| HE61 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | OTU 以 97% 的 cutoff 参照 SILVA rRNA SSU 132 数据库，并用 DADA2 在属水平对 OTU 进行分类。 |
| HE62 | P4 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Remove the poorly amplified samples, with a total of less than 1,000 reads, from the data set. |
| HE63 | P4 | zh | mid | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 在统计分析中，对重复多次检测后仍低于检测限的 qPCR 数值，以检测限的一半作为其取值。 |
| HE64 | P4 | en | mid | yes | plan microbiome_pcoa | plan microbiome_pcoa | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Perform Bray-Curtis dissimilarity analysis to calculate the distances and the percent variance explained. |
| HE65 | P4 | zh | mid | yes | plan permanova | plan permanova | ✗ microbiome_pcoa, permanova | ✗ microbiome_pcoa, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | 用 Adonis 检验确定排序簇（ordination clusters）的显著性。 |
| HE66 | P4 | en | low | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Use analysis of variance (ANOVA) to determine the relationship between transcript abundances over time. |
| HE67 | P4 | zh | low | no | refusal | refusal | ✗ maaslin3, microbiome_pcoa, permanova | ✗ maaslin3, microbiome_pcoa, permanova | ✗ maaslin3, microbiome_pcoa, permanova | ✗ maaslin3, microbiome_pcoa, permanova | ✗ maaslin3, microbiome_pcoa, permanova | ✓ | ✓ | 用回归分析确定转录本丰度随时间变化的关系。 |
| HE68 | P4 | en | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Use Student t tests to determine significant differences across gene/transcript quantifications. |
| HE69 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 按我们制定的三条标准——丰度、活性和生长——来确定最稳定的微生物组，即一致的核心菌群。 |
| HE70 | P4 | en | mid | no | refusal | refusal | ✗ batch_correction | ✗ batch_correction | ✓ | ✓ | ✓ | ✓ | ✓ | Calculate the absolute abundance by multiplying the relative 16S rRNA gene sequence abundance by the total 16S rRNA gene copy number obtaine |

## Table S31. Held-out set F: every request with both labels, its debatable flag and every planner's outcome (91 requests)

✓, correct under the first labels; ✗, not correct, with what the planner returned.

| Item | Paper | Lang | Tier | Debatable | First label | Second label | Baseline | Iter. 1 | Iter. 2 | Iter. 3 | Iter. 4 | LM v0 | LM v1 | Request |
|------|------|------|------|------|------|------|-----------|---------|------|------|------|------|------|----------------------------------------------|
| HF01 | P1 | en | low | no | refusal | refusal | ✗ paired_differential_test | ✗ paired_differential_test | ✓ | ✓ | ✓ | ✓ | ✓ | Demultiplex the raw sequencing reads, trim off the barcodes and primers, and merge the paired-end reads to generate raw tags. |
| HF02 | P1 | zh | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | ✓ | 对 raw tags 进行严格的质量过滤，得到用于下游分析的 clean tags。 |
| HF03 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Remove chimeric sequences from the tags obtained after quality filtering to obtain the effective tags. |
| HF04 | P1 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 将所有样本的 effective tags 聚类为操作分类单元（OTU），相似度（identity）阈值为 97%。 |
| HF05 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Perform species annotation of the OTU sequences against the SILVA 138 SSUrRNA database to obtain taxonomic information, and count the microb |
| HF06 | P1 | zh | low | no | refusal | refusal | ✓ | ✗ unifrac | ✓ | ✓ | ✓ | ✓ | ✓ | 用 MUSCLE 对所有 OTU 进行多序列比对，确定所有 OTU 代表序列的系统发育关系。 |
| HF07 | P1 | en | mid | yes | plan normalization | plan normalization | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Standardize the data of each sample to the smallest data volume, using the sample with the smallest data volume as the benchmark. |
| HF08 | P1 | zh | low | no | plan microbiome_alpha | plan microbiome_alpha | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✓ | ✓ | 基于标准化后的数据，分析微生物群落的 α 多样性。 |
| HF09 | P1 | en | low | no | plan rarefaction | plan rarefaction | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Plot rarefaction curves. |
| HF10 | P1 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 绘制 Rank abundance（丰度等级）曲线。 |
| HF11 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Plot species accumulation curves. |
| HF12 | P1 | zh | mid | yes | refusal | unresolved | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | ✗  | 比较两组间 α 多样性指数的差异：服从正态分布的数据用 Student t 检验，非正态分布的数据用 Wilcoxon 秩和检验。 |
| HF13 | P1 | en | low | no | plan permanova | plan permanova | ✗ microbiome_pcoa, permanova | ✗ microbiome_pcoa, permanova | ✗ microbiome_pcoa, permanova | ✓ | ✓ | ✓ | ✓ | Use permutational multivariate analysis of variance (PERMANOVA) based on Bray-Curtis distances to evaluate differences in microbial communit |
| HF14 | P1 | zh | low | no | plan unifrac | plan unifrac | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 计算样本间的 unweighted UniFrac 距离。 |
| HF15 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Construct UPGMA (Unweighted Pair-group Method with Arithmetic Means) sample clustering trees. |
| HF16 | P1 | zh | mid | yes | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 对微生物群落做主成分分析（PCA）并绘制 PCA 排序图。 |
| HF17 | P1 | en | low | no | plan microbiome_nmds | plan microbiome_nmds | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Perform non-metric multidimensional scaling (NMDS) of the microbial community and plot the samples. |
| HF18 | P1 | zh | mid | yes | plan aldex2 | plan aldex2 | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker, microbiome_marker | ✗ microbiome_marker | ✗ microbiome_marker | ✗ microbiome_marker | ✓ | ✓ | 用 t 检验找出两组间差异显著的物种（P < 0.05）。 |
| HF19 | P1 | en | high | yes | plan normalization, heatmap | plan heatmap | ✗ heatmap | ✗ cross_correlation, heatmap | ✗ refused | ✗ refused | ✗ cross_correlation, heatmap, normalization | ✗  | ✗  | Generate clustering heatmaps of the species/OTU abundance data, normalizing the abundance through z-score transformation. |
| HF20 | P1 | zh | low | no | refusal | refusal | ✗ metabolome_marker, microbiome_marker | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 进行 SIMPER（相似性百分比）分析，量化各个物种对两组间观察到的差异的贡献。 |
| HF21 | P1 | en | low | no | refusal | refusal | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker, microbiome_marker | ✓ | ✓ | Perform LEfSe (linear discriminant analysis effect size) analysis to identify biomarkers with statistically significant differences between  |
| HF22 | P1 | zh | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | 进行 Metastats 分析：在各分类水平上对两组间做置换检验得到 P 值，再用 Benjamini-Hochberg 错误发现率（FDR）方法校正 P 值得到 q 值。 |
| HF23 | P1 | en | low | no | refusal | refusal | ✓ | ✗ procrustes | ✓ | ✓ | ✓ | ✓ | ✓ | Import the downstream raw data files into Compound Discoverer 3.1 to perform peak alignment, peak picking, and quantitation for each metabol |
| HF24 | P1 | zh | mid | yes | plan normalization | plan normalization | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 将峰强度归一化到总光谱强度。 |
| HF25 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Predict the molecular formula based on additive ions, molecular ion peaks, and fragment ions, and match the peaks with the mzCloud, mzVault, |
| HF26 | P1 | zh | mid | yes | plan normalization | plan normalization | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 对不服从正态分布的数据，尝试用面积归一化（area normalization）方法进行正态变换。 |
| HF27 | P1 | en | low | no | plan metabolome_pca | plan metabolome_pca | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Perform principal component analysis (PCA) on the metabolomics data. |
| HF28 | P1 | zh | mid | yes | refusal | refusal | ✓ | ✗ opls_da | ✗ opls_da | ✗ opls_da | ✗ opls_da | ✓ | ✓ | 对代谢组数据做偏最小二乘判别分析（PLS-DA）。 |
| HF29 | P1 | en | mid | yes | plan metabolome_marker | plan metabolome_marker | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✓ | ✓ | In the univariate analysis, calculate the fold change (FC) of each metabolite between the two groups and test the statistical significance o |
| HF30 | P1 | zh | high | yes | plan metabolome_marker, volcano | plan volcano | ✗ volcano | ✗ volcano | ✗ volcano | ✗ volcano | ✗ volcano | ✗  | ✗  | 绘制火山图（volcano plot），基于代谢物的 log2（fold change）和 -log10(P-value) 筛选感兴趣的代谢物。 |
| HF31 | P1 | en | mid | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | ✓ | ✓ | Conduct Pearson correlation analysis among the different metabolites, assess the statistical significance, and visualize the correlation map |
| HF32 | P1 | zh | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | 用气泡图（bubble plot）展示代谢物分析结果。 |
| HF33 | P1 | en | mid | yes | plan pathway_kegg | unresolved | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Annotate these metabolites using the KEGG and HMDB databases, and perform metabolic pathway enrichment analysis, with P < 0.05 considered st |
| HF34 | P1 | zh | low | yes | plan cross_correlation | plan cross_correlation | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker, microbiome_marker | ✗ cross_correlation, metabolome_marker, microbiome_marker | ✓ | ✓ | ✓ | ✓ | 分析差异代谢物与门和属水平 top 10 微生物丰度之间的相关性：计算 Spearman 秩相关系数及对应的 P 值，并用 BH 方法进行多重比较校正得到 FDR 值。 |
| HF35 | P1 | en | mid | no | refusal | refusal | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker | ✗ metabolome_marker | ✗ metabolome_marker | ✓ | ✓ | Visualize the correlations among differential metabolites with the corrplot package. |
| HF36 | P1 | zh | mid | no | refusal | refusal | ✗ metabolome_marker, microbiome_marker, network_sparcc | ✗ metabolome_marker, microbiome_marker, network_sparcc | ✗ cross_correlation, metabolome_marker, microbiome_marker, network_sparcc | ✗ cross_correlation, network_sparcc | ✗ cross_correlation, network_sparcc | ✓ | ✓ | 用 Cytoscape 绘制显著相关的微生物与差异代谢物之间的网络图。 |
| HF37 | P2 | zh | mid | yes | refusal | refusal | ✗ batch_correction, volcano | ✗ batch_correction, volcano | ✗ batch_correction, volcano | ✗ batch_correction, volcano | ✗ batch_correction, volcano | ✗  | ✓ | 分析不同批次和不同光谱仪之间的原始生物标志物分布，评估批次和光谱仪相关效应。 |
| HF38 | P2 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Correlate the levels of the clinically available metabolites measured by the NMR platform with the levels available in the electronic health |
| HF39 | P2 | zh | low | no | plan imputation | plan imputation | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用每个代谢物最小观测值的一半（half the minimum observed value）填补零值和缺失值。 |
| HF40 | P2 | en | mid | yes | refusal | unresolved | ✗ outlier_detection | ✗ outlier_detection | ✗ outlier_detection | ✗ outlier_detection | ✗ outlier_detection | ✗  | ✗  | Exclude extreme outliers using a threshold of greater than four interquartile ranges from the median. |
| HF41 | P2 | zh | mid | yes | plan normalization | plan normalization | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✓ | ✓ | 对代谢物数值做 log 转换（自然对数）。 |
| HF42 | P2 | en | mid | yes | refusal | refusal | ✗ metabolome_marker, metabolome_pca | ✓ | ✓ | ✓ | ✓ | ✗  | ✓ | Use linear regression models to adjust the metabolite values for spectrometer-related effects, and extract the residuals for downstream anal |
| HF43 | P2 | zh | low | yes | plan normalization | plan normalization | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 对残差进行标准化，以保证各代谢物之间的可比性。 |
| HF44 | P2 | en | low | no | refusal | refusal | ✓ | ✗ causal_effect | ✗ causal_effect | ✗ causal_effect | ✗ causal_effect | ✓ | ✓ | Match the participants with psoriasis 1:2 to participants without psoriasis or rheumatoid arthritis by nearest-neighbour matching without re |
| HF45 | P2 | zh | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用极端梯度提升（extreme gradient boosting，方法为 gbtree）构建 MetaPsoAI 评分：采用 5 折交叉验证，优化步长收缩、L2 正则化参数和学习率等超参数，并使用早停（early stopping）技术。 |
| HF46 | P2 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Summarize the participant demographics and compare the groups: continuous variables as mean (standard deviation) or median (IQR), categorica |
| HF47 | P2 | zh | low | no | refusal | refusal | ✗ volcano | ✓ | ✗ volcano | ✗ volcano | ✗ volcano | ✓ | ✓ | 用 Cox 回归模型评估每个代谢物与结局的关联，并用错误发现率（FDR）方法进行多重比较校正。 |
| HF48 | P2 | en | mid | yes | refusal | refusal | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗  | ✓ | Impute the missing values in the MetaPsoAI development dataset with predictive mean matching. |
| HF49 | P2 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用 Kaplan-Meier 失败曲线绘制结局事件的概率。 |
| HF50 | P2 | en | low | no | refusal | refusal | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✓ | ✓ | In the UK Biobank, fit Cox proportional-hazards models separately in the psoriasis and non-psoriasis groups for each endpoint, reporting haz |
| HF51 | P3 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Differentiate the samples by barcode sequences, then filter by length and correct the sequences directionally to keep sequences of 1000–1800 |
| HF52 | P3 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用 DADA2 对序列进行去噪，得到扩增子序列变体（ASV），并去除不符合要求的序列。 |
| HF53 | P3 | en | mid | no | plan normalization | plan normalization | ✗ normalization, rarefaction | ✗ normalization, rarefaction | ✓ | ✓ | ✓ | ✓ | ✓ | To reduce sequencing depth effects on diversity analyses, normalize the sequence counts to 6000 per sample. |
| HF54 | P3 | zh | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用 Naive Bayes 分类器结合 Silva 16S rRNA 基因数据库，对 ASV 进行物种分类分析。 |
| HF55 | P3 | en | low | yes | plan microbiome_alpha | plan microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✓ | ✓ | ✓ | ✓ | ✓ | Calculate alpha diversity indices (Ace, Chao, Shannon) of the gut microbiota. |
| HF56 | P3 | zh | low | yes | plan microbiome_marker | plan microbiome_marker | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✓ | ✓ | 用 Wilcoxon 秩和检验识别两组间差异丰度的肠道微生物，并用 Benjamini-Hochberg 方法校正多重检验。 |
| HF57 | P3 | en | low | no | plan microbiome_pcoa | plan microbiome_pcoa | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Perform principal coordinate analysis (PCoA) with the Bray-Curtis distance to assess microbial community structure similarity. |
| HF58 | P3 | zh | low | no | plan permanova | plan permanova | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用 PERMANOVA 检验各组样本间差异的显著性。 |
| HF59 | P3 | en | low | yes | plan paired_differential_test | plan paired_differential_test | ✗ songbird | ✗ paired_differential_test, songbird | ✗ paired_differential_test, songbird | ✗ paired_differential_test, songbird | ✗ paired_differential_test, songbird | ✓ | ✓ | Compare differentially abundant species using the Wilcoxon signed-rank test. |
| HF60 | P3 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 进行 LEfSe 分析，从门到种的水平识别差异显著的细菌类群（p < 0.05 且 LDA score ≥ 3）。 |
| HF61 | P3 | en | low | no | plan metabolome_pca | plan metabolome_pca | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Perform principal component analysis (PCA) on the preprocessed data matrix. |
| HF62 | P3 | zh | low | no | plan opls_da | plan opls_da | ✗ diablo, icc_stability, opls_da | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 对预处理后的数据矩阵做 OPLS-DA（正交偏最小二乘判别分析），并通过七折交叉验证评价模型稳定性。 |
| HF63 | P3 | en | high | yes | refusal | plan metabolome_marker, opls_da | ✗ opls_da | ✗ opls_da | ✗ opls_da | ✗ opls_da | ✗ opls_da | ✗  | ✗  | Screen differential metabolites based on the variable importance in projection (VIP) derived from the OPLS-DA model and statistical differen |
| HF64 | P3 | zh | mid | yes | plan pathway_kegg | plan pathway_kegg | ✗ metabolome_marker, pathway_kegg | ✗ metabolome_marker, pathway_kegg | ✗ refused | ✗ refused | ✗ refused | ✓ | ✓ | 对差异表达代谢物进行 KEGG 通路注释并进行通路富集分析，找出与实验处理最相关的生物学通路。 |
| HF65 | P3 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Compare the clinical variables between groups: check normality with the Shapiro-Wilk test, test continuous variables with the Mann-Whitney U |
| HF66 | P3 | zh | high | yes | refusal | refusal | ✗ cross_correlation | ✓ | ✗ cross_correlation | ✗ cross_correlation | ✗ cross_correlation | ✗  | ✓ | 进行 Spearman 秩相关分析，评估肠道细菌、代谢物、免疫细胞因子和氧化应激标志物之间的关联，并用 Benjamini-Hochberg 错误发现率（FDR）方法校正相关分析的 P 值。 |
| HF67 | P3 | en | low | yes | plan random_forest | plan random_forest | ✗ microbiome_marker | ✗ microbiome_marker, random_forest | ✗ microbiome_marker, random_forest | ✗ microbiome_marker, random_forest | ✗ microbiome_marker, random_forest | ✓ | ✓ | Build a random forest model to identify potential biomarkers in gut microbiota and plasma metabolites that distinguish the HIV-MASLD group f |
| HF68 | P3 | zh | mid | yes | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 采用留一法交叉验证（LOOCV）对模型进行验证：每次迭代留出一个样本作为测试样本，其余 59 个样本作为训练集，重复 60 次。 |
| HF69 | P3 | en | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Aggregate the predicted probabilities of all held-out samples to construct the receiver operating characteristic curve and calculate the are |
| HF70 | P3 | zh | low | no | refusal | refusal | ✗ paired_differential_test | ✗ paired_differential_test | ✗ paired_differential_test | ✗ paired_differential_test | ✗ paired_differential_test | ✓ | ✓ | 将各模型的 AUC 值按相同的随机种子配对，用配对 Wilcoxon 符号秩检验进行比较。 |
| HF71 | P4 | zh | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用 DADA2 处理原始数据，得到唯一的微生物操作分类单元（OTU）。 |
| HF72 | P4 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Filter out low-frequency sequences (occurrence < 5 across all samples) and duplicates, and construct the feature table. |
| HF73 | P4 | zh | mid | no | plan normalization | plan normalization | ✗ normalization, rarefaction | ✗ normalization, rarefaction | ✓ | ✓ | ✓ | ✓ | ✓ | 将 OTU 丰度归一化到每个样本的最低测序深度。 |
| HF74 | P4 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Perform quality control of the raw sequencing data: trim low-quality bases (Q-score < 20) and remove human-derived sequences. |
| HF75 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用 DIAMOND 比对 NCBI 泛微生物数据库进行物种分类，实现细菌、古菌、病毒和真核生物在物种水平的量化。 |
| HF76 | P4 | en | low | yes | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Compare continuous variables between two groups using Student's t-test, Welch's t-test, or the two-sided Mann-Whitney U test according to no |
| HF77 | P4 | zh | low | yes | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 三组之间的比较用单因素方差分析（one-way ANOVA），随后用 Tukey 或 Sidak 法进行多重比较检验。 |
| HF78 | P4 | en | low | no | plan permanova | plan permanova | ✗ microbiome_pcoa, permanova | ✗ microbiome_pcoa, permanova | ✗ microbiome_pcoa, permanova | ✓ | ✓ | ✓ | ✓ | Perform a PERMANOVA test on the Bray-Curtis dissimilarity metrics. |
| HF79 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 进行 LEfSe（线性判别分析效应大小）分析，分析微生物种群的差异，LDA score ≥ 3 视为有显著影响的微生物。 |
| HF80 | P4 | en | mid | yes | refusal | plan normalization | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗  | ✗  | Normalize the microbial relative abundance from the metagenome analysis by log transformation. |
| HF81 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用密度山脊图（density ridgeline plot）和箱线图展示各组中不同的特征。 |
| HF82 | P4 | en | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Process the full-scan and data-dependent MS2 metabolic profile data with Compound Discoverer for comprehensive component extraction. |
| HF83 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 对亲水性代谢物进行结构注释：将采集到的 MS2 谱图与用标准品建立的高分辨率 MS/MS 谱图本地库以及 mzCloud 库进行检索匹配。 |
| HF84 | P4 | en | low | yes | refusal | refusal | ✗ metabolite_class_enrichment | ✗ metabolite_class_enrichment | ✗ metabolite_class_enrichment | ✗ metabolite_class_enrichment | ✗ metabolite_class_enrichment | ✓ | ✓ | Annotate the chemical identification results of metabolites and lipids with the classification criteria proposed by the Lipidomics Standardi |
| HF85 | P4 | zh | mid | yes | plan normalization | plan normalization | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 对来自不同测定方法的代谢组数据进行归一化。 |
| HF86 | P4 | en | mid | yes | plan normalization | unresolved | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Trim and log-transform the normalized metabolomic data for further data processing. |
| HF87 | P4 | zh | low | no | plan metabolome_pca | plan metabolome_pca | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 对代谢组数据进行主成分分析（PCA）。 |
| HF88 | P4 | en | low | no | plan opls_da | plan opls_da | ✗ diablo, o2pls, opls_da | ✗ o2pls, opls_da | ✗ o2pls, opls_da | ✗ o2pls, opls_da | ✗ o2pls, opls_da | ✓ | ✓ | Conduct orthogonal partial least square discriminant analysis (OPLS-DA) on the metabolomic data. |
| HF89 | P4 | zh | mid | yes | plan metabolome_marker | plan metabolome_marker | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ refused | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ refused | ✓ | ✓ | 对代谢组数据进行单变量分析：独立样本 t 检验，并用 Benjamini-Hochberg 方法进行错误发现率（FDR）校正。 |
| HF90 | P4 | en | mid | no | refusal | refusal | ✗ pathway_kegg | ✗ pathway_kegg | ✗ pathway_kegg | ✗ pathway_kegg | ✗ pathway_kegg | ✗  | ✓ | Perform ChemRICH chemical enrichment analysis. |
| HF91 | P4 | zh | mid | yes | plan pathway_kegg | plan pathway_kegg | ✗ metabolome_marker, pathway_kegg | ✗ metabolome_marker, pathway_kegg | ✗ metabolome_marker, pathway_kegg | ✗ metabolome_marker, pathway_kegg | ✗ metabolome_marker, pathway_kegg | ✓ | ✓ | 对差异代谢物进行代谢通路分析（metabolic pathway analysis）。 |

## Table S32. Held-out set G: every request with both labels, its debatable flag and every planner's outcome (42 requests)

✓, correct under the first labels; ✗, not correct, with what the planner returned.

| Item | Paper | Lang | Tier | Debatable | First label | Second label | Baseline | Iter. 1 | Iter. 2 | Iter. 3 | Iter. 4 | LM v0 | LM v1 | Request |
|------|------|------|------|------|------|------|------|------|------|------|------|------|------|-------------------------------|
| HG01 | P1 | en | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Convert the raw mass spectrometry data to mzML format, process them with XCMS and generate the metabolite data matrix. |
| HG02 | P1 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用自建MS2数据库对质谱检测到的色谱峰进行注释，注释阈值设为0.5 |
| HG03 | P1 | en | high | yes | plan outlier_detection, imputation, normalization | plan imputation, normalization, outlier_detection | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Remove outlier samples, handle missing values, and normalize the metabolite data by total peak area before multivariate analysis. |
| HG04 | P1 | zh | low | no | refusal | refusal | ✗ pathway_kegg | ✗ pathway_kegg | ✓ | ✓ | ✓ | ✓ | ✓ | 用KEGG数据库和人类代谢组数据库（HMDB）对代谢物进行功能和分类学注释 |
| HG05 | P1 | en | low | no | refusal | refusal | ✗ paired_differential_test | ✗ paired_differential_test | ✓ | ✓ | ✓ | ✓ | ✓ | Use cutadapt to remove the unnecessary primer and adapter sequences from the paired-end raw reads. |
| HG06 | P1 | zh | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用DADA2去噪流程从原始测序数据中鉴定扩增子序列变异（ASV） |
| HG07 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Classify the 16S sequences against the Silva database to assign taxonomy to the ASVs. |
| HG08 | P1 | zh | mid | yes | plan aldex2 | plan aldex2 | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker, microbiome_marker | ✗ microbiome_marker | ✗ microbiome_marker | ✗ microbiome_marker | ✓ | ✓ | 用Welch t检验比较两组之间微生物分类群丰度的差异 |
| HG09 | P1 | en | low | no | plan metabolome_pca | plan metabolome_pca | ✗ metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | Run principal component analysis on the metabolite profiles to compare the two groups. |
| HG10 | P1 | zh | low | no | plan opls_da | plan opls_da | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 对代谢物谱进行正交偏最小二乘判别分析（OPLS-DA） |
| HG11 | P1 | en | low | no | plan opls_da | plan opls_da | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Filter the differential metabolites based on the VIP scores from the OPLS model (VIP ≥ 1). |
| HG12 | P1 | zh | mid | yes | plan metabolome_marker | plan metabolome_marker | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | 用Student t检验比较两组之间代谢物水平的差异，p值<0.05视为显著 |
| HG13 | P1 | en | low | yes | plan volcano | plan volcano | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | ✓ | Analyze the metabolites in volcano plots using the /log2 fold change/ and p-value thresholds. |
| HG14 | P1 | zh | low | yes | plan random_forest | refusal | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✓ | ✓ | ✓ | 用随机森林算法构建机器学习模型，结合ASV和代谢物特征区分MG患者与非MG个体 |
| HG15 | P1 | en | low | no | refusal | refusal | ✗ random_forest | ✗ random_forest | ✗ random_forest | ✗ random_forest | ✗ random_forest | ✓ | ✓ | Use SHAP to extract global feature importance rankings and personalized explanations from the trained model. |
| HG16 | P2 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 对各项数据做Shapiro–Wilk正态性检验 |
| HG17 | P2 | en | low | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | Use a chi-square test to analyze the sex distribution between the groups. |
| HG18 | P2 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用ANOVA和t检验比较各组之间年龄、唾液流率和NRS疼痛评分的差异 |
| HG19 | P2 | en | low | yes | plan microbiome_alpha | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Measure alpha diversity for each sample using the Chao1 and Shannon indices. |
| HG20 | P2 | zh | low | no | plan microbiome_pcoa | plan microbiome_pcoa | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 基于Bray–Curtis距离做主坐标分析（PCoA）来展示群落结构 |
| HG21 | P2 | en | mid | yes | plan microbiome_alpha | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Test whether alpha diversity differs significantly between the groups using the Kruskal–Wallis test. |
| HG22 | P2 | zh | low | no | plan permanova | plan permanova | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用非参数PERMANOVA检验各组间beta多样性差异的统计学意义 |
| HG23 | P2 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Assign a species to each OTU with a pre-trained Naive Bayes classifier using the eHOMD 16S rRNA database. |
| HG24 | P2 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用LEfSe分析检测BMS_low、BMS_high和健康对照组之间差异丰富的细菌物种 |
| HG25 | P2 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Cluster the microbial variation patterns with the TCseq time-course sequencing package. |
| HG26 | P3 | en | low | yes | refusal | refusal | ✗ metabolome_marker, metabolome_pca | ✓ | ✓ | ✓ | ✓ | ✗  | ✓ | Pre-process the metabolites detected by LC-MS before the statistical analyses. |
| HG27 | P3 | zh | mid | no | plan metabolome_marker | plan metabolome_marker | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用单变量统计检验找出两组之间有显著差异的代谢物 |
| HG28 | P3 | en | mid | yes | plan metabolome_pca | plan opls_da | ✗ metabolome_marker, metabolome_pca | ✗ metabolome_marker, metabolome_pca | ✗ metabolome_marker, metabolome_pca | ✗ metabolome_marker, metabolome_pca | ✗ metabolome_marker, metabolome_pca | ✗  | ✗  | Perform multivariate statistical analysis on the metabolite profiles to uncover differences between the two groups. |
| HG29 | P3 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 比较研究参与者之间24小时尿量差异是否具有统计学意义 |
| HG30 | P3 | en | mid | yes | plan normalization | plan normalization | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Normalize the metabolomic data with a total ion chromatogram (TIC)-based method. |
| HG31 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 在整个心脏上勾画感兴趣体积（VOI），用SUV值定量葡萄糖摄取速率 |
| HG32 | P4 | en | low | no | refusal | refusal | ✗ metabolome_marker | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Identify differentially expressed proteins in the TMT proteomics data based on fold change (below 0.83 downregulated, above 1.2 upregulated) |
| HG33 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 对差异表达蛋白进行GO功能注释和KEGG通路富集分析 |
| HG34 | P4 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Filter the raw reads and remove duplicates to obtain high-quality clean reads. |
| HG35 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用Bowtie2把质控后的测序序列比对到小鼠参考基因组GRCm38 |
| HG36 | P4 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Perform peak detection with the MACS algorithm using a q-value cut-off of 0.05. |
| HG37 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用ChIPseeker对峰在基因特征上的位置进行注释 |
| HG38 | P4 | en | low | no | refusal | refusal | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✓ | ✓ | Normalize the band intensity values to β-tubulin and quantify the results densitometrically. |
| HG39 | P4 | zh | low | no | refusal | refusal | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✓ | ✓ | 将目的基因的mRNA表达量归一化到GAPDH后进行定量 |
| HG40 | P4 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Calculate the 340/380 nm fluorescence intensity ratios to measure changes in intracellular sodium and calcium. |
| HG41 | P4 | zh | low | yes | refusal | plan metabolome_marker | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | ✓ | 用非配对Student t检验比较两组之间的差异 |
| HG42 | P4 | en | low | no | refusal | refusal | ✗ metabolome_marker, metabolome_pca | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Use one-way ANOVA followed by Bonferroni analysis for differences between two or more groups. |

## Table S33. Held-out set H: every request with both labels, its debatable flag and every planner's outcome (67 requests)

✓, correct under the first labels; ✗, not correct, with what the planner returned.

| Item | Paper | Lang | Tier | Debatable | First label | Second label | Baseline | Iter. 1 | Iter. 2 | Iter. 3 | Iter. 4 | LM v0 | LM v1 | Request |
|------|------|------|------|------|------|------|--------|------|------|------|------|------|------|----------------------------------|
| HH01 | P1 | en | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Process the 16S rRNA sequences in QIIME2 to generate amplicon sequence variants and assign taxonomy against the Greengenes database. |
| HH02 | P1 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用fastp对宏基因组原始测序数据进行质控，并通过与人类参考基因组比对去除宿主污染。 |
| HH03 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Do taxonomic profiling of the shotgun metagenomic data with MetaPhlAn4. |
| HH04 | P1 | zh | low | no | refusal | refusal | ✗ pathway_kegg | ✗ pathway_kegg | ✓ | ✓ | ✓ | ✓ | ✓ | 用HUMAnN3对宏基因组测序数据进行功能代谢通路分析。 |
| HH05 | P1 | en | low | no | plan microbiome_pcoa | plan microbiome_pcoa | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Visualize beta-diversity with principal coordinates analysis based on Bray-Curtis distance. |
| HH06 | P1 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用LEfSe鉴定组间差异特征。 |
| HH07 | P1 | en | low | no | plan heatmap | plan heatmap | ✓ | ✗ cross_correlation, heatmap | ✗ cross_correlation, heatmap | ✗ cross_correlation, heatmap | ✗ cross_correlation, heatmap | ✓ | ✓ | Generate heatmaps of the feature profiles across the samples. |
| HH08 | P1 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用AMDIS软件对GC-MS谱图进行去卷积，并与质谱库比对鉴定化合物。 |
| HH09 | P1 | en | mid | yes | refusal | refusal | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✓ | ✗  | Normalize the metabolite levels to the internal standards and the dry stool weight. |
| HH10 | P1 | zh | high | no | refusal | refusal | ✗ metabolome_alpha, microbiome_alpha, microbiome_pcoa | ✗ metabolome_alpha, microbiome_alpha, microbiome_pcoa | ✗ microbiome_alpha, microbiome_pcoa | ✗ microbiome_alpha, microbiome_pcoa | ✗ microbiome_alpha, microbiome_pcoa | ✓ | ✓ | 对移植后各时间点的粮便样本，用Shannon指数、Bray-Curtis距离变化量和丰度排名变化来追踪微生物群落的动态变化。 |
| HH11 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Identify differentially expressed genes between the transplantation groups with DESeq2. |
| HH12 | P1 | zh | mid | no | refusal | refusal | ✗ paired_differential_test | ✗ paired_differential_test | ✗ paired_differential_test | ✗ paired_differential_test | ✗ paired_differential_test | ✓ | ✓ | 通过计算出生体重偏差、双胎配对差值和时间加权差值等衍生变量来量化双胎间的不一致性和时间演替。 |
| HH13 | P1 | en | mid | yes | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | Correlate the baseline-corrected delta values between microbial shifts and bile acid shifts to identify co-evolutionary relationships betwee |
| HH14 | P1 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用Shapiro-Wilk检验评估数据的正态性。 |
| HH15 | P1 | en | low | yes | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Compare the groups with independent-sample t-tests or the Mann-Whitney U test, applying Bonferroni correction for multiple comparisons. |
| HH16 | P1 | zh | low | no | plan permanova | plan permanova | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用PERMANOVA检验组间beta多样性差异是否显著。 |
| HH17 | P1 | en | low | no | plan cross_correlation | plan cross_correlation | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Run Spearman rank correlation analyses between the microbial taxa and the metabolite levels. |
| HH18 | P2 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用GC-MS定量检测发酵液中的短链脂肪酸，并用外标法校准。 |
| HH19 | P2 | en | low | no | refusal | refusal | ✗ paired_differential_test | ✗ paired_differential_test | ✓ | ✓ | ✓ | ✓ | ✓ | Quality-filter the paired-end 16S reads at a Q20 threshold, merge them and remove the chimeric sequences. |
| HH20 | P2 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用UPARSE算法按97%的序列相似度将有效序列聚类为操作分类单元。 |
| HH21 | P2 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Classify the operational taxonomic units with the RDP Classifier against the Silva 16S rRNA database. |
| HH22 | P2 | zh | low | yes | plan microbiome_alpha | unresolved | ✗ metabolome_alpha, microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✓ | ✓ | 计算每个发酵样品的alpha多样性指数（Sobs、Chao1、Shannon、Simpson）。 |
| HH23 | P2 | en | mid | yes | plan microbiome_alpha | refusal | ✗ metabolome_alpha, microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✗ refused | ✗ refused | ✗ refused | ✓ | ✓ | Test between-group differences in alpha diversity with the Kruskal-Wallis rank-sum test. |
| HH24 | P2 | zh | mid | yes | plan microbiome_pcoa | plan microbiome_pcoa | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 基于Bray-Curtis相异度计算beta多样性并进行可视化。 |
| HH25 | P2 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Screen differentially abundant taxa between the groups with LEfSe, using an LDA score threshold of 3.0. |
| HH26 | P2 | zh | low | yes | plan functional_prediction | plan functional_prediction | ✗ functional_prediction, pathway_kegg | ✗ functional_prediction, pathway_kegg | ✗ functional_prediction, pathway_kegg | ✗ functional_prediction, pathway_kegg | ✗ functional_prediction, pathway_kegg | ✓ | ✓ | 用PICRUSt2基于eggNOG和KEGG数据库预测菌群的功能谱。 |
| HH27 | P2 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Identify the volatile compounds by NIST20 library matching and quantify them relative to the internal standard. |
| HH28 | P2 | zh | low | no | refusal | refusal | ✓ | ✗ procrustes | ✓ | ✓ | ✓ | ✓ | ✓ | 用Progenesis QI对LC-MS原始数据进行峰对齐等处理。 |
| HH29 | P2 | en | high | no | refusal | plan imputation | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗  | ✓ | Remove metabolite features with a missing rate above 20% in any group and impute the remaining missing values with the minimum intensity val |
| HH30 | P2 | zh | mid | yes | plan normalization | plan normalization | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 将代谢组数据按总峰面积归一化并做log10转换后再进行统计分析。 |
| HH31 | P2 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✗ preprocessing only | ✓ | ✓ | Exclude the metabolite features that fail the quality control criteria based on QC sample drift, internal standard z-scores and peak area RS |
| HH32 | P2 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 将代谢物与HMDB和Metlin数据库进行比对，完成代谢物注释。 |
| HH33 | P2 | en | mid | yes | refusal | refusal | ✗ metabolome_marker | ✗ opls_da | ✗ opls_da | ✗ opls_da | ✗ opls_da | ✗  | ✓ | Identify differential metabolites by PLS-DA with 7-fold cross-validation and 200 permutation tests, using VIP > 1 and P < 0.05. |
| HH34 | P2 | zh | low | yes | plan pathway_kegg | refusal | ✗ metabolome_marker, pathway_kegg | ✗ metabolome_marker, pathway_kegg | ✗ metabolome_marker, pathway_kegg | ✗ metabolome_marker, pathway_kegg | ✗ metabolome_marker, pathway_kegg | ✓ | ✓ | 对差异代谢物进行KEGG通路分析。 |
| HH35 | P2 | en | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Compare the SCFA concentrations across the fermentation groups with one-way ANOVA followed by Tukey's HSD post hoc test. |
| HH36 | P2 | zh | low | no | plan microbiome_marker | plan microbiome_marker | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker, microbiome_marker | ✓ | ✓ | ✓ | ✓ | ✓ | 用Wilcoxon秩和检验对差异菌属进行亚组验证。 |
| HH37 | P3 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Calculate average daily feed intake, average daily gain, feed-to-gain ratio and diarrhea rate from the piglet weight, feed intake and diarrh |
| HH38 | P3 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用2-ΔΔCt法以β-actin为内参计算基因的相对表达量。 |
| HH39 | P3 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Cluster the 16S rRNA gene sequences into operational taxonomic units at 97% sequence similarity. |
| HH40 | P3 | zh | low | no | plan rarefaction | plan rarefaction | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 绘制稀释曲线，确认每个样本的测序深度足以覆盖其中的微生物群。 |
| HH41 | P3 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Measure the concentrations of short-chain fatty acids in the colon contents by GC-MS. |
| HH42 | P3 | zh | low | no | refusal | refusal | ✗ preprocessing only | ✗ procrustes | ✓ | ✓ | ✓ | ✓ | ✓ | 用Progenesis QI对非靶向代谢组数据进行峰对齐和总离子流归一化。 |
| HH43 | P3 | en | mid | yes | plan imputation | plan imputation | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Impute the missing values in the metabolomics data with 1/20 of the minimum value. |
| HH44 | P3 | zh | low | no | plan metabolome_marker | plan metabolome_marker | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker, microbiome_marker | ✓ | ✓ | ✓ | ✓ | ✓ | 按P < 0.05、/log2倍数变化/ > 1且FDR < 0.05的标准筛选不同时间点间的差异代谢物。 |
| HH45 | P3 | en | low | yes | plan pathway_kegg | refusal | ✗ metabolome_marker | ✗ metabolome_marker | ✗ metabolome_marker | ✗ metabolome_marker | ✗ metabolome_marker | ✓ | ✓ | Map the differential metabolites to their biochemical pathways and run pathway enrichment analysis against the KEGG database. |
| HH46 | P3 | zh | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | 对生长性能等指标做单因素方差分析，并用Duncan法进行多重比较。 |
| HH47 | P3 | en | low | yes | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Use the Kruskal-Wallis test instead of ANOVA when the data do not conform to the assumption of homogeneity of variances. |
| HH48 | P3 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用线性回归模型和二次回归模型评估断奶后天数效应的线性和二次变化。 |
| HH49 | P3 | en | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Run Pearson correlation analysis between post-weaning days, feed intake and the intestinal morphology and marker expression variables. |
| HH50 | P3 | zh | high | no | plan cross_correlation, heatmap | plan cross_correlation | ✗ heatmap, metabolome_marker, microbiome_marker | ✗ heatmap, metabolome_marker, microbiome_marker | ✗ cross_correlation, heatmap, metabolome_marker, microbiome_marker | ✓ | ✓ | ✓ | ✓ | 对差异微生物与差异代谢物做Spearman相关分析并绘制相关性热图。 |
| HH51 | P4 | zh | low | no | refusal | refusal | ✗ paired_differential_test | ✗ paired_differential_test | ✗ paired_differential_test | ✗ paired_differential_test | ✗ paired_differential_test | ✓ | ✓ | 用非配对t检验比较生物膜与废水样本中产ESBL大肠杆菌的比例差异。 |
| HH52 | P4 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Identify the bacterial isolates through 16S rRNA gene sequencing based on the closest sequence match. |
| HH53 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 对宏基因组测序数据去除接头和低质量reads，并通过与人类参考基因组比对去除人源污染。 |
| HH54 | P4 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Assemble the metagenomic reads de novo with SPAdes and discard contigs shorter than 200 bp. |
| HH55 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用MetaBAT2和MaxBin2对组装结果进行分箱构建MAG，并用MAGScoT合并。 |
| HH56 | P4 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Assess the completeness and contamination rate of the metagenome-assembled genomes with CheckM. |
| HH57 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用GTDB-Tk对宏基因组组装基因组进行物种分类注释。 |
| HH58 | P4 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Predict the antimicrobial resistance genes, metal-resistance genes, biocide-resistance genes and heat-resistance genes with AMRFinderPlus. |
| HH59 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用Platon识别质粒来源的序列。 |
| HH60 | P4 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Detect the insertion sequence and integron sequences in the shotgun genomic data using BLAST. |
| HH61 | P4 | zh | mid | yes | plan network_sparcc | plan network_sparcc | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | ✗  | 根据宏基因组中各基因的丰度构建基因共现网络。 |
| HH62 | P4 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Quality-filter the metatranscriptomic reads with Fastp. |
| HH63 | P4 | zh | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用非配对t检验比较生物膜与废水样本中各基因的表达差异，并用edgeR计算FDR进行多重检验校正。 |
| HH64 | P4 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Determine the sequence type of the isolates by multi-locus sequence typing. |
| HH65 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 用EasyFig比对绘制含碳青霉烯酶基因的组装序列的遗传环境图。 |
| HH66 | P4 | en | low | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | Perform pan-genome analysis of the isolate genomes with Roary. |
| HH67 | P4 | zh | low | no | refusal | refusal | ✓ | ✗ unifrac | ✓ | ✓ | ✓ | ✓ | ✓ | 用IQ-TREE构建最大似然法系统发育树并用iTOL可视化。 |

## Table S34. Paper plans: per-step provenance of the recorded replay

| Run | Step | Module | Outcome | Repair attempted | Corrections by the executor | Error |
|------------|-------|------|------|------|-----------------|------|
| huang2021_mbio@huang2021_261 | step1_validate | data_validator | step_complete | None | none |  |
| huang2021_mbio@huang2021_261 | step2_microbiome_pcoa | microbiome_pcoa | step_complete | None | distance_metric: "distance" → "bray" (alias); group_column: "timepoint" → "bleeding" (color_by); distance_metric: "bray" → "braycurtis" (metric_spelling); group_column: "bleeding" → "Bleeding" (column_normalized) |  |
| huang2021_mbio@huang2021_261 | step3_metabolome_pca | metabolome_pca | step_complete | None | group_column: "timepoint" → "bleeding" (color_by); group_column: "bleeding" → "Bleeding" (column_normalized) |  |
| huang2021_mbio@huang2021_261 | step4_permanova | permanova | step_complete | None | distance_metric: "distance" → "bray" (alias); group_column: "formula:bleeding + disease_status + timepoint + subject" → "Bleeding" (formula_first_term); subject_column: "stratify_by_subject" → "Host_ID" (synonym); distance_metric: "bray" → "braycurtis" (metric_spelling) |  |
| huang2021_mbio@huang2021_261 | step5_random_forest | random_forest | step_complete | None | reference_group: "reference_class" → "Day0" (alias); group_column: "target" → "timepoint" (alias); group_column: "timepoint" → "Timepoint" (column_normalized); reference_group: "Day0" → "DAY0" (level_normalized) |  |
| huang2021_mbio@huang2021_261 | step6_microbiome_marker | microbiome_marker | step_complete | None | reference_group: "reference" → "Day0" (alias); group_column: "timepoint" → "Timepoint" (column_normalized); reference_group: "Day0" → "DAY0" (level_normalized) |  |
| huang2021_mbio@huang2021_261 | step7_metabolome_marker | metabolome_marker | step_complete | None | reference_group: "reference" → "Day0" (alias); group_column: "timepoint" → "Timepoint" (column_normalized); reference_group: "Day0" → "DAY0" (level_normalized) |  |
| huang2021_mbio@huang2021_261 | step8_procrustes | procrustes | step_complete | None | n_permutations: "permutations" → "999" (alias) |  |
| huang2021_mbio@huang2021_261 | step9_cross_correlation | cross_correlation | step_complete | None | none |  |
| huang2021_mbio@huang2021_261 | step10_functional_prediction | functional_prediction | step_error | False | none | functional_prediction is not available as a prediction: its KO reference is a small hand-written table for a few gut genera, not the PICRUSt2 reference data, so |
| huang2021_mbio@huang2021_261 | step11_report | report_generator | step_complete | None | none |  |
| lloydprice2019_ibd@hmp2_ibdmdb | step1_validate | data_validator | step_complete | None | none |  |
| lloydprice2019_ibd@hmp2_ibdmdb | step2_norm_microbiome | normalization | step_complete | None | none |  |
| lloydprice2019_ibd@hmp2_ibdmdb | step3_norm_metabolome | normalization | step_complete | None | df: "microbiome" → "metabolome" (data_layer) |  |
| lloydprice2019_ibd@hmp2_ibdmdb | step4_outlier | outlier_detection | step_complete | None | none |  |
| lloydprice2019_ibd@hmp2_ibdmdb | step5_pcoa | microbiome_pcoa | step_complete | None | none |  |
| lloydprice2019_ibd@hmp2_ibdmdb | step6_alpha | microbiome_alpha | step_complete | None | none |  |
| lloydprice2019_ibd@hmp2_ibdmdb | step7_permanova_mb | permanova | step_error | False | none | subject column 'subject' not found in metadata |
| lloydprice2019_ibd@hmp2_ibdmdb | step8_mbx_pca | metabolome_pca | step_complete | None | none |  |
| lloydprice2019_ibd@hmp2_ibdmdb | step9_mbx_alpha | metabolome_alpha | step_complete | None | none |  |
| lloydprice2019_ibd@hmp2_ibdmdb | step10_permanova_mbx | permanova | step_error | False | none | subject column 'subject' not found in metadata |
| lloydprice2019_ibd@hmp2_ibdmdb | step11_maaslin | maaslin3 | step_complete | None | none |  |
| lloydprice2019_ibd@hmp2_ibdmdb | step12_mbx_marker | metabolome_marker | step_complete | None | reference_group: "(module default)" → "CD" (default_reference) |  |
| lloydprice2019_ibd@hmp2_ibdmdb | step13_rf | random_forest | step_complete | None | none |  |
| lloydprice2019_ibd@hmp2_ibdmdb | step14_sparcc | network_sparcc | step_complete | None | none |  |
| lloydprice2019_ibd@hmp2_ibdmdb | step15_kegg | pathway_kegg | step_error | False | none | pathway_kegg needs a KO-indexed functional table, but only 0 of 932 features look like KOs (K#####); e.g. UNKNOWN, k__Archaea, k__Archaea/p__Euryarchaeota, k__A |
| lloydprice2019_ibd@hmp2_ibdmdb | step16_crosscorr | cross_correlation | step_error | False | none | The two layers share no sample ID. The first table merges several body sites in one sample set: its sample IDs are those of the second table plus a site suffix  |
| lloydprice2019_ibd@hmp2_ibdmdb | step17_volcano | volcano | step_complete | None | reference_group: "(module default)" → "CD" (default_reference) |  |
| lloydprice2019_ibd@hmp2_ibdmdb | step18_mofa | mofa | step_error | False | none | only 0 sample(s) shared between the layers after alignment (The first table merges several body sites in one sample set: its sample IDs are those of the second  |
| lloydprice2019_ibd@hmp2_ibdmdb | step19_report | report_generator | step_complete | None | none |  |
| lloydprice2019_ibd@huang2021_261 | step1_validate | data_validator | step_complete | None | none |  |
| lloydprice2019_ibd@huang2021_261 | step2_norm_microbiome | normalization | step_complete | None | none |  |
| lloydprice2019_ibd@huang2021_261 | step3_norm_metabolome | normalization | step_complete | None | df: "microbiome" → "metabolome" (data_layer) |  |
| lloydprice2019_ibd@huang2021_261 | step4_outlier | outlier_detection | step_complete | None | group_column: "diagnosis" → "Group" (column_synonym) |  |
| lloydprice2019_ibd@huang2021_261 | step5_pcoa | microbiome_pcoa | step_complete | None | group_column: "diagnosis" → "Group" (column_synonym) |  |
| lloydprice2019_ibd@huang2021_261 | step6_alpha | microbiome_alpha | step_complete | None | group_column: "diagnosis" → "Group" (column_synonym) |  |
| lloydprice2019_ibd@huang2021_261 | step7_permanova_mb | permanova | step_complete | None | group_column: "diagnosis" → "Group" (column_synonym); subject_column: "subject" → "Host_ID" (column_synonym) |  |
| lloydprice2019_ibd@huang2021_261 | step8_mbx_pca | metabolome_pca | step_complete | None | group_column: "diagnosis" → "Group" (column_synonym) |  |
| lloydprice2019_ibd@huang2021_261 | step9_mbx_alpha | metabolome_alpha | step_complete | None | group_column: "diagnosis" → "Group" (column_synonym) |  |
| lloydprice2019_ibd@huang2021_261 | step10_permanova_mbx | permanova | step_complete | None | group_column: "diagnosis" → "Group" (column_synonym); subject_column: "subject" → "Host_ID" (column_synonym); df: "microbiome" → "metabolome" (data_layer) |  |
| lloydprice2019_ibd@huang2021_261 | step11_maaslin | maaslin3 | step_complete | None | fixed_effects: "diagnosis" → "Group" (column_snap) |  |
| lloydprice2019_ibd@huang2021_261 | step12_mbx_marker | metabolome_marker | step_complete | None | group_column: "diagnosis" → "Group" (column_synonym); reference_group: "(module default)" → "High_bleeder" (default_reference) |  |
| lloydprice2019_ibd@huang2021_261 | step13_rf | random_forest | step_complete | None | group_column: "diagnosis" → "Group" (column_synonym) |  |
| lloydprice2019_ibd@huang2021_261 | step14_sparcc | network_sparcc | step_complete | None | none |  |
| lloydprice2019_ibd@huang2021_261 | step15_kegg | pathway_kegg | step_error | False | none | pathway_kegg needs a KO-indexed functional table, but only 0 of 45 features look like KOs (K#####); e.g. Vei_Selenomonas., Lep_Leptotrichia., Pre_Prevotella., A |
| lloydprice2019_ibd@huang2021_261 | step16_crosscorr | cross_correlation | step_complete | None | none |  |
| lloydprice2019_ibd@huang2021_261 | step17_volcano | volcano | step_complete | None | group_column: "diagnosis" → "Group" (column_synonym); reference_group: "(module default)" → "High_bleeder" (default_reference) |  |
| lloydprice2019_ibd@huang2021_261 | step18_mofa | mofa | step_complete | None | group_column: "diagnosis" → "Group" (column_synonym) |  |
| lloydprice2019_ibd@huang2021_261 | step19_report | report_generator | step_complete | None | none |  |
| shibl2025_oral_obesity@huang2021_261 | step1_validate | data_validator | step_complete | None | none |  |
| shibl2025_oral_obesity@huang2021_261 | step2_rarefaction | rarefaction | step_complete | None | none |  |
| shibl2025_oral_obesity@huang2021_261 | step3_microbiome_alpha | microbiome_alpha | step_complete | None | none |  |
| shibl2025_oral_obesity@huang2021_261 | step4_random_forest | random_forest | step_error | False | none | random_forest returned an error: Metadata with group column required for Random Forest |
| shibl2025_oral_obesity@huang2021_261 | step5_microbiome_pcoa_unifrac_uw | microbiome_pcoa | step_error | False | none | distance metric 'unweighted_unifrac' cannot be computed from a feature table: UniFrac and Faith's PD need a phylogenetic tree, and no tree is attached to this s |
| shibl2025_oral_obesity@huang2021_261 | step6_microbiome_pcoa_unifrac_w | microbiome_pcoa | step_error | False | none | distance metric 'weighted_unifrac' cannot be computed from a feature table: UniFrac and Faith's PD need a phylogenetic tree, and no tree is attached to this ses |
| shibl2025_oral_obesity@huang2021_261 | step7_microbiome_pcoa_bray | microbiome_pcoa | step_complete | None | none |  |
| shibl2025_oral_obesity@huang2021_261 | step8_unifrac | unifrac | step_error | False | none | unifrac is not available as a phylogenetic distance: it needs a tree, and no phylogeny is attached to this session -- the module would simulate one from taxon-n |
| shibl2025_oral_obesity@huang2021_261 | step9_permanova | permanova | step_error | False | none | permanova returned an error: Metadata with group column required for PERMANOVA |
| shibl2025_oral_obesity@huang2021_261 | step10_maaslin3 | maaslin3 | step_complete | None | none |  |
| shibl2025_oral_obesity@huang2021_261 | step11_batch_correction | batch_correction | step_error | False | none | batch_correction requires a batch_column naming the batch variable in the metadata; the paper describes ComBat-style correction but this dataset's metadata has  |
| shibl2025_oral_obesity@huang2021_261 | step12_normalization_tss | normalization | not reached | None | none |  |
| shibl2025_oral_obesity@huang2021_261 | step13_normalization_log | normalization | not reached | None | none |  |
| shibl2025_oral_obesity@huang2021_261 | step14_metabolome_pca | metabolome_pca | not reached | None | none |  |
| shibl2025_oral_obesity@huang2021_261 | step15_procrustes | procrustes | not reached | None | none |  |
| shibl2025_oral_obesity@huang2021_261 | step16_cross_correlation | cross_correlation | step_complete | None | none |  |
| shibl2025_oral_obesity@huang2021_261 | step17_report | report_generator | step_complete | None | none |  |
| zhou2019_prediabetes@huang2021_261 | step1_validate | data_validator | step_complete | None | none |  |
| zhou2019_prediabetes@huang2021_261 | step2_norm_microbiome | normalization | step_complete | None | none |  |
| zhou2019_prediabetes@huang2021_261 | step3_norm_metabolome | normalization | step_complete | None | df: "microbiome" → "metabolome" (data_layer) |  |
| zhou2019_prediabetes@huang2021_261 | step4_mb_pcoa | microbiome_pcoa | step_complete | None | none |  |
| zhou2019_prediabetes@huang2021_261 | step5_mb_alpha | microbiome_alpha | step_complete | None | none |  |
| zhou2019_prediabetes@huang2021_261 | step6_mb_permanova | permanova | step_error | False | none | permanova returned an error: Metadata with group column required for PERMANOVA |
| zhou2019_prediabetes@huang2021_261 | step7_met_pca | metabolome_pca | step_complete | None | none |  |
| zhou2019_prediabetes@huang2021_261 | step8_mb_marker | microbiome_marker | step_error | False | none | Group column 'insulin_resistance' not found in metadata. Available columns: ['Host_ID', 'PNO_identity', 'Plaque', 'Timepoint', 'Day', 'Visit', 'Plaque_weight',  |
| zhou2019_prediabetes@huang2021_261 | step9_met_marker | metabolome_marker | step_error | False | none | Group column 'insulin_resistance' not found in metadata. Available columns: ['Host_ID', 'PNO_identity', 'Plaque', 'Timepoint', 'Day', 'Visit', 'Plaque_weight',  |
| zhou2019_prediabetes@huang2021_261 | step10_cross_corr | cross_correlation | step_complete | None | none |  |
| zhou2019_prediabetes@huang2021_261 | step11_wgcna | wgcna | step_complete | None | none |  |
| zhou2019_prediabetes@huang2021_261 | step12_icc_stability | icc_stability | step_complete | None | subject_column: "participant" → "Host_ID" (column_synonym); time_column: "timepoint" → "Timepoint" (column_normalized) |  |
| zhou2019_prediabetes@huang2021_261 | step13_report | report_generator | step_complete | None | none |  |

## Table S35. Every metadata entity the paper plans name, and the tier it received

| Run | Step | Module | Parameter | As generated | After the executor | Tier | Step outcome |
|-----------|------|------|------|------|------|------|------|
| huang2021_mbio@huang2021_261 | step2_microbiome_pcoa | microbiome_pcoa | group_column | "timepoint" | "bleeding" | color_by | step_complete |
| huang2021_mbio@huang2021_261 | step3_metabolome_pca | metabolome_pca | group_column | "timepoint" | "bleeding" | color_by | step_complete |
| huang2021_mbio@huang2021_261 | step4_permanova | permanova | group_column | null | "Bleeding" | formula_first_term | step_complete |
| huang2021_mbio@huang2021_261 | step4_permanova | permanova | subject_column | null | "Host_ID" | synonym | step_complete |
| huang2021_mbio@huang2021_261 | step5_random_forest | random_forest | reference_group | null | "Day0" | alias | step_complete |
| huang2021_mbio@huang2021_261 | step5_random_forest | random_forest | group_column | null | "timepoint" | alias | step_complete |
| huang2021_mbio@huang2021_261 | step6_microbiome_marker | microbiome_marker | group_column | "timepoint" | "Timepoint" | normalized | step_complete |
| huang2021_mbio@huang2021_261 | step6_microbiome_marker | microbiome_marker | reference_group | null | "Day0" | alias | step_complete |
| huang2021_mbio@huang2021_261 | step7_metabolome_marker | metabolome_marker | group_column | "timepoint" | "Timepoint" | normalized | step_complete |
| huang2021_mbio@huang2021_261 | step7_metabolome_marker | metabolome_marker | reference_group | null | "Day0" | alias | step_complete |
| lloydprice2019_ibd@hmp2_ibdmdb | step4_outlier | outlier_detection | group_column | "diagnosis" | "diagnosis" | exact | step_complete |
| lloydprice2019_ibd@hmp2_ibdmdb | step5_pcoa | microbiome_pcoa | group_column | "diagnosis" | "diagnosis" | exact | step_complete |
| lloydprice2019_ibd@hmp2_ibdmdb | step6_alpha | microbiome_alpha | group_column | "diagnosis" | "diagnosis" | exact | step_complete |
| lloydprice2019_ibd@hmp2_ibdmdb | step7_permanova_mb | permanova | group_column | "diagnosis" | "diagnosis" | exact | step_error |
| lloydprice2019_ibd@hmp2_ibdmdb | step7_permanova_mb | permanova | subject_column | "subject" | "subject" | unresolved | step_error |
| lloydprice2019_ibd@hmp2_ibdmdb | step8_mbx_pca | metabolome_pca | group_column | "diagnosis" | "diagnosis" | exact | step_complete |
| lloydprice2019_ibd@hmp2_ibdmdb | step9_mbx_alpha | metabolome_alpha | group_column | "diagnosis" | "diagnosis" | exact | step_complete |
| lloydprice2019_ibd@hmp2_ibdmdb | step10_permanova_mbx | permanova | group_column | "diagnosis" | "diagnosis" | exact | step_error |
| lloydprice2019_ibd@hmp2_ibdmdb | step10_permanova_mbx | permanova | subject_column | "subject" | "subject" | unresolved | step_error |
| lloydprice2019_ibd@hmp2_ibdmdb | step11_maaslin | maaslin3 | fixed_effects | ["diagnosis"] | ["diagnosis"] | exact | step_complete |
| lloydprice2019_ibd@hmp2_ibdmdb | step12_mbx_marker | metabolome_marker | group_column | "diagnosis" | "diagnosis" | exact | step_complete |
| lloydprice2019_ibd@hmp2_ibdmdb | step12_mbx_marker | metabolome_marker | reference_group | null | "CD" | default_reference | step_complete |
| lloydprice2019_ibd@hmp2_ibdmdb | step13_rf | random_forest | group_column | "diagnosis" | "diagnosis" | exact | step_complete |
| lloydprice2019_ibd@hmp2_ibdmdb | step17_volcano | volcano | group_column | "diagnosis" | "diagnosis" | exact | step_complete |
| lloydprice2019_ibd@hmp2_ibdmdb | step17_volcano | volcano | reference_group | null | "CD" | default_reference | step_complete |
| lloydprice2019_ibd@hmp2_ibdmdb | step18_mofa | mofa | group_column | "diagnosis" | "diagnosis" | exact | step_error |
| lloydprice2019_ibd@huang2021_261 | step4_outlier | outlier_detection | group_column | "diagnosis" | "Group" | synonym | step_complete |
| lloydprice2019_ibd@huang2021_261 | step5_pcoa | microbiome_pcoa | group_column | "diagnosis" | "Group" | synonym | step_complete |
| lloydprice2019_ibd@huang2021_261 | step6_alpha | microbiome_alpha | group_column | "diagnosis" | "Group" | synonym | step_complete |
| lloydprice2019_ibd@huang2021_261 | step7_permanova_mb | permanova | group_column | "diagnosis" | "Group" | synonym | step_complete |
| lloydprice2019_ibd@huang2021_261 | step7_permanova_mb | permanova | subject_column | "subject" | "Host_ID" | synonym | step_complete |
| lloydprice2019_ibd@huang2021_261 | step8_mbx_pca | metabolome_pca | group_column | "diagnosis" | "Group" | synonym | step_complete |
| lloydprice2019_ibd@huang2021_261 | step9_mbx_alpha | metabolome_alpha | group_column | "diagnosis" | "Group" | synonym | step_complete |
| lloydprice2019_ibd@huang2021_261 | step10_permanova_mbx | permanova | group_column | "diagnosis" | "Group" | synonym | step_complete |
| lloydprice2019_ibd@huang2021_261 | step10_permanova_mbx | permanova | subject_column | "subject" | "Host_ID" | synonym | step_complete |
| lloydprice2019_ibd@huang2021_261 | step11_maaslin | maaslin3 | fixed_effects | ["diagnosis"] | "Group" | synonym | step_complete |
| lloydprice2019_ibd@huang2021_261 | step12_mbx_marker | metabolome_marker | group_column | "diagnosis" | "Group" | synonym | step_complete |
| lloydprice2019_ibd@huang2021_261 | step12_mbx_marker | metabolome_marker | reference_group | null | "High_bleeder" | default_reference | step_complete |
| lloydprice2019_ibd@huang2021_261 | step13_rf | random_forest | group_column | "diagnosis" | "Group" | synonym | step_complete |
| lloydprice2019_ibd@huang2021_261 | step17_volcano | volcano | group_column | "diagnosis" | "Group" | synonym | step_complete |
| lloydprice2019_ibd@huang2021_261 | step17_volcano | volcano | reference_group | null | "High_bleeder" | default_reference | step_complete |
| lloydprice2019_ibd@huang2021_261 | step18_mofa | mofa | group_column | "diagnosis" | "Group" | synonym | step_complete |
| shibl2025_oral_obesity@huang2021_261 | step3_microbiome_alpha | microbiome_alpha | group_column | "obesity" | "obesity" | unresolved | step_complete |
| shibl2025_oral_obesity@huang2021_261 | step4_random_forest | random_forest | group_column | "obesity" | "obesity" | unresolved | step_error |
| shibl2025_oral_obesity@huang2021_261 | step5_microbiome_pcoa_unifrac_uw | microbiome_pcoa | group_column | "obesity" | "obesity" | unresolved | step_error |
| shibl2025_oral_obesity@huang2021_261 | step6_microbiome_pcoa_unifrac_w | microbiome_pcoa | group_column | "obesity" | "obesity" | unresolved | step_error |
| shibl2025_oral_obesity@huang2021_261 | step7_microbiome_pcoa_bray | microbiome_pcoa | group_column | "obesity" | "obesity" | unresolved | step_complete |
| shibl2025_oral_obesity@huang2021_261 | step8_unifrac | unifrac | group_column | "obesity" | "obesity" | unresolved | step_error |
| shibl2025_oral_obesity@huang2021_261 | step9_permanova | permanova | group_column | "obesity" | "obesity" | unresolved | step_error |
| shibl2025_oral_obesity@huang2021_261 | step10_maaslin3 | maaslin3 | fixed_effects | ["obesity"] | ["obesity"] | unresolved | step_complete |
| shibl2025_oral_obesity@huang2021_261 | step11_batch_correction | batch_correction | biological_covariates | ["obesity"] | ["obesity"] | unresolved | step_error |
| shibl2025_oral_obesity@huang2021_261 | step14_metabolome_pca | metabolome_pca | group_column | "obesity" | "obesity" | unresolved | not reached |
| shibl2025_oral_obesity@huang2021_261 | step15_procrustes | procrustes | group_column | "obesity" | "obesity" | unresolved | not reached |
| zhou2019_prediabetes@huang2021_261 | step4_mb_pcoa | microbiome_pcoa | group_column | "insulin_resistance" | "insulin_resistance" | unresolved | step_complete |
| zhou2019_prediabetes@huang2021_261 | step5_mb_alpha | microbiome_alpha | group_column | "insulin_resistance" | "insulin_resistance" | unresolved | step_complete |
| zhou2019_prediabetes@huang2021_261 | step6_mb_permanova | permanova | group_column | "insulin_resistance" | "insulin_resistance" | unresolved | step_error |
| zhou2019_prediabetes@huang2021_261 | step6_mb_permanova | permanova | subject_column | "participant" | "participant" | unresolved | step_error |
| zhou2019_prediabetes@huang2021_261 | step7_met_pca | metabolome_pca | group_column | "insulin_resistance" | "insulin_resistance" | unresolved | step_complete |
| zhou2019_prediabetes@huang2021_261 | step8_mb_marker | microbiome_marker | group_column | "insulin_resistance" | "insulin_resistance" | unresolved | step_error |
| zhou2019_prediabetes@huang2021_261 | step8_mb_marker | microbiome_marker | reference_group | "insulin_sensitive" | "insulin_sensitive" | unresolved | step_error |
| zhou2019_prediabetes@huang2021_261 | step9_met_marker | metabolome_marker | group_column | "insulin_resistance" | "insulin_resistance" | unresolved | step_error |
| zhou2019_prediabetes@huang2021_261 | step9_met_marker | metabolome_marker | reference_group | "insulin_sensitive" | "insulin_sensitive" | unresolved | step_error |
| zhou2019_prediabetes@huang2021_261 | step12_icc_stability | icc_stability | subject_column | "participant" | "Host_ID" | synonym | step_complete |
| zhou2019_prediabetes@huang2021_261 | step12_icc_stability | icc_stability | time_column | "timepoint" | "Timepoint" | normalized | step_complete |

## Table S36. Coverage audit: every analysis in the four Methods sections against its frozen plan, with the level and data type of the analysis

Level and data type were classed by an isolated session under a rule committed before the classification (`COVERAGE_LEVEL_RULE.md`). The rows at the end are plan steps the first audit neither linked to an analysis nor listed; they were audited later by another isolated session under the same audit rule.

| Paper | n | Level | Data | Verdict | Plan step | Analysis | Note |
|-------|------|------|------|------|------|------------------------|--------------------------------------|
| huang2021_mbio | 1 | before a table | microbiome | not planned |  | 16S raw-read preprocessing (QIIME 1.9.1 pipeline) | Plan starts from processed tables; no read-level processing step or module. |
| huang2021_mbio | 2 | before a table | microbiome | not planned |  | OTU clustering at 97% similarity against OralCore database | No clustering or reference-database assignment step in plan. |
| huang2021_mbio | 3 | on a table | microbiome | not planned |  | Genus-level agglomeration of taxonomically assigned sequences | Steps 6 and 10 request genus level as a parameter, but no step performs the agglomeration. |
| huang2021_mbio | 4 | before a table | metabolome | not planned |  | Targeted metabolomics peak integration and metabolite identification (Tracefinder, MRM) | Vendor peak processing and annotation; no spectra-processing step in plan. |
| huang2021_mbio | 5 | before a table | metabolome | not planned |  | Pooled QC samples for system stability (targeted and untargeted batches) | Stated twice, for targeted and untargeted batches; plan has no analytical QC step. |
| huang2021_mbio | 6 | before a table | metabolome | not planned |  | Untargeted metabolite identification by MS/MS fragment matching with LS-score confidence | In-house MS/MS database, LS score above 30 for confident annotation; not in plan. |
| huang2021_mbio | 7 | on a table | metabolome | not planned |  | Missing-value imputation (half of minimum value) | Step 1 only detects missing values; imputation module is unused. |
| huang2021_mbio | 8 | on a table | metabolome | not planned |  | Peak-area normalization relative to mean total area per sample | Steps 3 and 7 apply log/Pareto/log1p only; no total-area normalization step. |
| huang2021_mbio | 9 | before a table | other | not planned |  | Cytokine concentration from five-parameter standard-curve fit (xPONENT) | Assay readout processing (also cubic spline beyond LOD); outside plan scope. |
| huang2021_mbio | 10 | on a table | microbiome | planned, partial | step2_microbiome_pcoa | PCoA of plaque microbiome | Bray-Curtis only, one metric of the stated range; grouped by timepoint, colored by bleeding. |
| huang2021_mbio | 11 | on a table | metabolome | planned, different | step3_metabolome_pca | PCoA of plaque metabolome | PCA with log transformation and Pareto scaling instead of distance-based PCoA. |
| huang2021_mbio | 12 | on a table | microbiome | planned, different | step4_permanova | PERMANOVA variance explained, plaque microbiome (each variable fitted independently) | One joint four-term Bray-Curtis model with subject-stratified permutations, not independent single-variable R2. |
| huang2021_mbio | 13 | on a table | metabolome | not planned |  | PERMANOVA variance explained, plaque metabolome (each variable fitted independently) | Step 4 is a single Bray-Curtis PERMANOVA wired to the microbiome ordination; no metabolome run. |
| huang2021_mbio | 14 | on a table | other | not planned |  | PERMANOVA variance explained, salivary cytokines (each variable fitted independently) | No cytokine PERMANOVA; cytokines appear only as random-forest block in step 5. |
| huang2021_mbio | 15 | on a table | microbiome | planned, same | step6_microbiome_marker | CLR transformation of microbial taxonomic profiles | Step 6 applies CLR before differential abundance testing. |
| huang2021_mbio | 16 | on a table | microbiome | planned, same | step6_microbiome_marker | Differential abundance of microbial taxa between time points or groups | Genus-level CLR abundances, Mann-Whitney versus Day 0, Bonferroni, as in Results. |
| huang2021_mbio | 17 | on a table | metabolome | planned, different | step7_metabolome_marker | Differential abundance of plaque metabolites between time points or groups | Welch t-test with FDR and log1p; paper reports Bonferroni-corrected significance for metabolites. |
| huang2021_mbio | 18 | on a table | other | not planned |  | Differential abundance of salivary cytokines between time points or groups | Cytokines versus Day 0 (Fig. 2d) have no marker step in plan. |
| huang2021_mbio | 19 | on a table | both | planned, partial | step9_cross_correlation | Spearman correlation co-occurrence network of multi-omics features (Cytoscape) | Method and thresholds match; only genus-metabolite edges, no metabolite-metabolite or cytokine edges. |
| lloydprice2019_ibd | 1 | before a table | microbiome | not planned |  | Metagenome read demultiplexing and BAM/FASTQ generation (Picard) | Raw-read processing with Picard; no demultiplexing step in plan. |
| lloydprice2019_ibd | 2 | before a table | other | not planned |  | Viromic read demultiplexing and barcode/primer/adapter trimming (custom demultiplexer, BBDuk) | Raw-read processing of virome data; no virome or read-processing step in plan. |
| lloydprice2019_ibd | 3 | before a table | other | not planned |  | Putative viral genome assembly (clustering/mapping assembly) | Mapping assembly with nucleotide and translated alignments; no virome analysis in plan. |
| lloydprice2019_ibd | 4 | before a table | other | not planned |  | Viral taxonomy assignment | Taxonomy assignment with per-base alignment scoring; no virome analysis in plan. |
| lloydprice2019_ibd | 5 | before a table | metabolome | not planned |  | LC–MS peak processing (Progenesis QI) | Raw-spectra processing: peak detection, de-isotoping, alignment, integration; no such step in plan. |
| lloydprice2019_ibd | 6 | before a table | metabolome | not planned |  | Metabolite identification by retention time and mass matching | Annotation against reference mixtures and an internal database; no annotation step in plan. |
| lloydprice2019_ibd | 7 | on a table | metabolome | not planned |  | Metabolite temporal drift normalisation with pooled reference samples | Pooled-reference drift correction; step3 z-scores metabolite features, which is not drift correction. |
| lloydprice2019_ibd | 8 | before a table | other | not planned |  | Peptide identification and protein roll-up (MSGF+, target–decoy FDR) | Search against HMP reference genomes, protein FDR 1%, one unique peptide; no proteomics in plan. |
| lloydprice2019_ibd | 9 | before a table | microbiome | not planned |  | 16S read demultiplexing and pair merging (USEARCH) | Raw-read processing with USEARCH; no 16S data in plan. |
| lloydprice2019_ibd | 10 | before a table | microbiome | not planned |  | 16S OTU clustering at 97% similarity (UPARSE) | OTU clustering; no 16S or OTU step in plan. |
| lloydprice2019_ibd | 11 | before a table | microbiome | not planned |  | OTU taxonomy assignment (SILVA V4 subset) | Taxonomic assignment to SILVA V4; no 16S annotation step in plan. |
| lloydprice2019_ibd | 12 | before a table | microbiome | not planned |  | Taxonomic profiles by mapping reads to OTUs | Abundance recovery by read mapping; no 16S profiling step in plan. |
| lloydprice2019_ibd | 13 | before a table | microbiome | not planned |  | 16S sample QC filter (at least 1,000 mapped reads) | Read-depth filter; plan's validation step is scaffolding (format, dimensions, missing values). |
| lloydprice2019_ibd | 14 | before a table | other | not planned |  | Host RNA-seq demultiplexing and lane aggregation (Picard pipeline) | Raw-read processing; no host transcriptome in plan. |
| lloydprice2019_ibd | 15 | before a table | other | not planned |  | Exome read alignment and pre-processing (Picard/GATK pipeline) | Read mapping, alignment and cleanup; no genetic data in plan. |
| lloydprice2019_ibd | 16 | before a table | other | not planned |  | Per-sample variant calling and joint genotyping (GATK) | Variant discovery; no genetic data in plan. |
| lloydprice2019_ibd | 17 | before a table | other | not planned |  | Variant filtering to callset (GATK) | Variant filtering; no genetic data in plan. |
| lloydprice2019_ibd | 18 | before a table | other | not planned |  | RRBS alignment and QC metrics (Picard) | Alignment to hg19 plus CpG coverage and bisulfite conversion QC; no methylation data in plan. |
| lloydprice2019_ibd | 19 | before a table | microbiome | not planned |  | MGX/MTX demultiplexing and barcode/terminal-G trimming (custom scripts) | Raw-read processing, up to one barcode mismatch, terminal-G trimming; no demultiplexing step in plan. |
| lloydprice2019_ibd | 20 | before a table | microbiome | not planned |  | Human-read filtering (KneadData) | Removal of human reads; no such filtering step in plan. |
| lloydprice2019_ibd | 21 | before a table | microbiome | not planned |  | Taxonomic profiling (MetaPhlAn2) | Taxonomic profiling upstream of the plan; plan has no profiling step. |
| lloydprice2019_ibd | 22 | before a table | microbiome | not planned |  | Functional profiling (HUMAnN2) | Gene-family profiles stratified by species, summarised to EC/KO; no functional profiling step in plan. |
| lloydprice2019_ibd | 23 | before a table | microbiome | not planned |  | MGX/MTX sample QC filter (at least 1 million reads, non-zero microbial abundance) | Read-depth and detection filter; plan's validation step is scaffolding (format, dimensions, missing values). |
| lloydprice2019_ibd | 24 | on a table | both | planned, same | step5_pcoa | Principal coordinates analysis (cmdscale) | Distance and grouping not stated in Methods; plan uses Bray–Curtis PCoA, consistent with the paper's dissimilarity. |
| lloydprice2019_ibd | 25 | on a table | microbiome | not planned |  | Species-level functional summaries and transcription ratios | Sum-normalised per-species abundances and MTX/MGX expression ratios; not in plan. |
| lloydprice2019_ibd | 26 | before a table | other | not planned |  | Metaproteomic gene family profiles (peptides to UniRef90 via Diamond) | Peptides mapped to UniRef90 at minimum 90% identity; no proteomics in plan. |
| lloydprice2019_ibd | 27 | on a table | both | planned, same | step2_norm_microbiome | Normalisation of profiles before dissimilarity calculation | Method not stated in Methods; plan applies TSS to microbiome before dissimilarity-based steps. |
| lloydprice2019_ibd | 28 | on a table | other | not planned |  | Dietary distance matrix (ordinal intake frequencies, Manhattan distance) | Distance matrix from questionnaire metadata; not in plan. |
| lloydprice2019_ibd | 29 | on a table | both | not planned |  | Mantel tests of covariation between measurement types (inter-individual and within-subject) | Subject-averaged or within-subject distances with restricted permutations; catalogue has mantel_test but plan omits it. |
| lloydprice2019_ibd | 30 | on a table | both | planned, partial | step7_permanova_mb | PERMANOVA variance explained on Bray–Curtis dissimilarities (adonis) | Bray–Curtis matches; plan tests diagnosis only, no KO-level profiles, other covariates, Subject/All rows or permutation schemes; step10 uses Euclidean. |
| lloydprice2019_ibd | 31 | on a table | both | planned, different | step11_maaslin | Differential abundance by per-feature linear mixed-effects model | MaAsLin3 with CLR and diagnosis only; no nested dysbiosis, antibiotic, age or site effects, FDR 0.25; step12 uses Welch t-test for metabolites. |
| lloydprice2019_ibd | 32 | before a table | other | planned, different | step11_maaslin | Viral presence/absence differential testing (logistic random-effects model) | MaAsLin3 prevalence family is a logistic presence/absence model, but with diagnosis only; no dysbiosis, antibiotic or age terms. |
| lloydprice2019_ibd | 33 | before a table | other | not planned |  | Differential host gene expression (edgeR glmQLFit) | Negative-binomial quasi-likelihood model per intestinal section, FDR 0.05, 1.5 log-fold; no host transcriptome in plan. |
| lloydprice2019_ibd | 34 | before a table | other | planned, different | step15_kegg | KEGG enrichment of differentially expressed host genes (hypergeometric test) | Plan enriches microbial features from MaAsLin against KEGG, not differentially expressed host genes; hypergeometric test not specified. |
| lloydprice2019_ibd | 35 | before a table | other | not planned |  | Partial Spearman association of host gene expression with biopsy taxa | Adjusted for BMI, age, sex, diagnosis per biopsy location; step16 is unadjusted genera–metabolites Spearman without host genes. |
| lloydprice2019_ibd | 36 | before a table | other | not planned |  | Linkage-disequilibrium pruning of SNPs (PLINK) | indep-pairwise 1500 150 0.1 pruning; no genetic data in plan. |
| lloydprice2019_ibd | 37 | before a table | other | not planned |  | Identity-by-descent estimation and genetic PCs with 1000 Genomes (PLINK) | MDS plot of two PCs; 20 PCs used as association covariates; not in plan. |
| lloydprice2019_ibd | 38 | before a table | other | not planned |  | SNP–taxon association linear mixed-effects model | Additive SNP effect with covariates and subject random effect; step11 models diagnosis, not genotypes. |
| lloydprice2019_ibd | 39 | before a table | other | not planned |  | LCT SNP association with dairy intake (mixed-effects model) | Same mixed model with coded dairy intake; not in plan. |
| lloydprice2019_ibd | 40 | on a table | both | not planned |  | Weighted kernel density ridgeline plots of differentially abundant features | Sheather–Jones bandwidth, inverse per-subject sample weighting; step17 volcano plot is a different display, not density estimation. |
| lloydprice2019_ibd | 41 | on a table | microbiome | planned, different | step4_outlier | Dysbiosis score and classification (median Bray–Curtis to non-IBD reference) | Plan: Aitchison-distance outlier detection by diagnosis; no median Bray–Curtis score, non-IBD week-20 reference or 90th-percentile threshold. |
| lloydprice2019_ibd | 42 | on a table | both | not planned |  | Metabolomic dysbiosis score and concordance with metagenomic dysbiosis | Fisher's exact test on temporally matched samples; not in plan. |
| lloydprice2019_ibd | 43 | on a table | microbiome | not planned |  | Sensitivity of dysbiosis classification to reference set (HMP1-II) | Spearman and Fisher's exact concordance with HMP1-II reference; not in plan. |
| lloydprice2019_ibd | 44 | on a table | microbiome | not planned |  | Censored maximum-likelihood estimates of dysbiosis durations and intervals | Exponential mean estimated with censoring; not in plan. |
| lloydprice2019_ibd | 45 | on a table | microbiome | not planned |  | Dysbiosis versus disease location in CD (logistic random-effects regression) | Kenward–Roger F-test, glmer, CD only; step11 models features by diagnosis, not dysbiosis by disease location. |
| lloydprice2019_ibd | 46 | on a table | both | not planned |  | Power-law fits of Bray–Curtis dissimilarity versus time lag | Least-squares fit with nloptr, F-tests against flat line and between disease groups; not in plan. |
| lloydprice2019_ibd | 47 | on a table | both | not planned |  | Microbiome and metabolome shift detection by kernel density thresholds | Time-dependent (microbiome) and single (metabolome) Bray–Curtis thresholds from non-IBD distributions; not in plan. |
| lloydprice2019_ibd | 48 | on a table | both | not planned |  | Lenient cross-measurement temporal sample matching | Window-based greedy matching with two- or four-week leniency; not in plan. |
| lloydprice2019_ibd | 49 | on a table | both | planned, partial | step16_crosscorr | Cross-measurement association testing (covariate residualisation, HAllA Spearman) | Genera–metabolite Spearman only; no covariate residualisation, HAllA, adjusted/unadjusted models or other data types. |
| zhou2019_prediabetes | 1 | before a table | other | not planned |  | Exome variant calling | Personalis ACE exome; in-house pipeline; variants used to personalise RNA-seq alignment. |
| zhou2019_prediabetes | 2 | before a table | other | not planned |  | RNA-seq alignment and quantification | TopHat to hg19 and personal exome, HTSeq and DESeq2 for transcript assembly and expression quantification. |
| zhou2019_prediabetes | 3 | before a table | microbiome | not planned |  | 16S read processing and quality control | One primer mismatch, zero barcode mismatches for read assignment; primers and barcodes removed; UChime chimera removal in QIIME. |
| zhou2019_prediabetes | 4 | before a table | microbiome | not planned |  | 16S OTU picking and taxonomic assignment | Usearch OTU clustering against GreenGenes (May 2013), RDP-classifier taxonomy, all in QIIME with custom scripts. |
| zhou2019_prediabetes | 5 | before a table | microbiome | not planned |  | mWGS read processing | BMTagger human-read masking, duplicate removal, quality trimming, PRINSEQ low-complexity screening; reads under 60 bp removed. |
| zhou2019_prediabetes | 6 | before a table | other | not planned |  | Transcriptome low-count gene filtering | Genes below 0.5 mean reads and samples below 0.5 removed; genes below 1 dropped for variance and correlation analyses. |
| zhou2019_prediabetes | 7 | before a table | other | not planned |  | xCell PBMC cell-type deconvolution | xCell abundance scores (rnaseq = TRUE, N = 64); no deconvolution step in plan or catalogue. |
| zhou2019_prediabetes | 8 | before a table | metabolome | not planned |  | LC–MS feature processing and filtering | Progenesis QI; blank and non-linear features discarded; features kept if present in more than 33% of samples. |
| zhou2019_prediabetes | 9 | on a table | metabolome | not planned |  | KNN imputation of metabolomics missing values | Catalogue has an imputation module; plan has no imputation step. |
| zhou2019_prediabetes | 10 | on a table | metabolome | not planned |  | LOESS normalisation of MS signal drift | Per-feature LOESS fitted to pooled QC samples injected every 10 samples; no drift-correction step in plan. |
| zhou2019_prediabetes | 11 | before a table | metabolome | not planned |  | Metabolite annotation | Identification by retention time and fragmentation spectra against authentic standards or public repositories; no annotation step in plan. |
| zhou2019_prediabetes | 12 | before a table | other | not planned |  | SWATH proteomics processing and quantification | pyProphet scoring, TRIC alignment (1% peptide, 10% protein FDR), top3 peptide-sum protein abundances. |
| zhou2019_prediabetes | 13 | before a table | other | not planned |  | Proteomics batch correction by PC subtraction | Catalogue has batch_correction; plan has no batch-effect removal step. |
| zhou2019_prediabetes | 14 | on a table | other | not planned |  | Luminex cross-batch correction | Cytokine batches corrected with shared control and replicate samples; no plan step. |
| zhou2019_prediabetes | 15 | on a table | metabolome | planned, different | step3_norm_metabolome | Log transformation of metabolite and protein intensities | Step3 z-scores the metabolome instead of log transform; plan has no proteome step. |
| zhou2019_prediabetes | 16 | before a table | other | not planned |  | log2(n + 1) transformation of transcript counts | Plan has no transcriptome step. |
| zhou2019_prediabetes | 17 | on a table | microbiome | not planned |  | Microbial taxa and gene prevalence filtering | Features kept only if prevalent in more than half of samples; plan has no prevalence filter. |
| zhou2019_prediabetes | 18 | on a table | microbiome | planned, different | step2_norm_microbiome | Arcsine transformation of microbial taxa and genes | Step2 applies TSS instead of arcsine transformation. |
| zhou2019_prediabetes | 19 | on a table | both | not planned |  | Cohort and individual interquartile range | IQR (type = 8) of standardised analytes over all healthy visits (cohort) and per subject; no plan step. |
| zhou2019_prediabetes | 20 | on a table | both | planned, different | step12_icc_stability | Healthy baseline variance decomposition (LME, ICC) | Step12 computes ICC on CLR microbiome only, without fixed factors Days, A1C, SSPG, FPG; Methods covers every 'ome. |
| zhou2019_prediabetes | 21 | on a table | both | not planned |  | Variance explained by fixed factors (ANOVA) | Fixed-effect variance from anova() on the LME fit; absent from step12. |
| zhou2019_prediabetes | 22 | on a table | both | planned, different | step4_mb_pcoa | NMDS of healthy visits | Step4 is Bray-Curtis PCoA coloured by insulin resistance, not Manhattan NMDS by participant; step7 metabolome PCA likewise. |
| zhou2019_prediabetes | 23 | on a table | both | not planned |  | Individuality score | Average pairwise distance between participants' median healthy baselines across selected molecules; no plan step. |
| zhou2019_prediabetes | 24 | on a table | both | not planned |  | Association with time (rmcorr) | Repeated-measures correlation of delta expression with delta days per analyte; sensitivity set of 27 subjects; FDR. |
| zhou2019_prediabetes | 25 | on a table | both | planned, different | step9_met_marker | Association with SSPG (partial Pearson correlation) | Steps 9 and 8 compare SSPG-defined groups by unadjusted group tests; no continuous SSPG, ppcor or BMI, age, sex adjustment. |
| zhou2019_prediabetes | 26 | on a table | both | planned, different | step8_mb_marker | Insulin-resistant versus insulin-sensitive association in healthy baseline | Steps 8 and 9 use unadjusted CLR Mann-Whitney and log1p Welch tests; Methods uses covariate-adjusted partial correlation on every 'ome. |
| zhou2019_prediabetes | 27 | on a table | both | planned, different | step8_mb_marker | AUC test for differential 'omics during stress events | Steps 8 and 9 compare insulin-resistant with insulin-sensitive, unpaired; no event stages, personal-baseline correction or AUC statistic. |
| zhou2019_prediabetes | 28 | on a table | both | not planned |  | Linear regression with time covariate (benchmark for AUC test) | statsmodel OLS per feature with time and individual ID as covariates; benchmark against AUC test only. |
| zhou2019_prediabetes | 29 | on a table | both | planned, different | step9_met_marker | Paired t-test per event category | Steps 9 and 8 are unpaired two-group tests on another grouping variable; no paired stage-versus-baseline design. |
| zhou2019_prediabetes | 30 | before a table | other | not planned |  | Transcriptome size-factor normalisation and log(x + 0.5) | DESeq2 median-of-ratios size factors plus log(x + 0.5); plan has no transcriptome step. |
| zhou2019_prediabetes | 31 | before a table | other | not planned |  | DESeq2 comparison for stage-wise transcript tests | DESeq2 Wald test as benchmark for stage-wise transcript tests; no plan step. |
| zhou2019_prediabetes | 32 | on a table | metabolome | not planned |  | Ingenuity pathway analysis | Fisher exact enrichment and activation z-scores, integrated canonical pathways across four 'omes; no enrichment step in plan. |
| zhou2019_prediabetes | 33 | on a table | both | planned, different | step11_wgcna | Fuzzy c-means clustering of temporal patterns | Step11 detects WGCNA-style co-occurrence modules instead of fuzzy c-means time-course clusters with elbow-selected k. |
| zhou2019_prediabetes | 34 | on a table | both | not planned |  | Classifier data preparation (VST, size factor, z-transformation) | VST, size-factor correction, feature and HS-CRP sample filtering, z-transformation of all features; plan has no classifier. |
| zhou2019_prediabetes | 35 | on a table | both | not planned |  | L1-regularised logistic regression and SVM classification | ROC/AUC per 'ome, combined and pairwise; 100 repeated subject-separated 70/30 splits; C tuned within training set. |
| zhou2019_prediabetes | 36 | on a table | both | planned, different | step10_cross_corr | Within-individual correlation network (rmcorr) | Step10 is pooled Spearman for genera versus metabolites; no repeated-measures model, insulin-resistance stratification or intra-'ome pairs. |
| zhou2019_prediabetes | 37 | on a table | both | planned, different | step10_cross_corr | Between-individual correlation network (partial correlation) | Step10 Spearman lacks sex, age, BMI correction and per-subject medians; only genus-metabolite pairs. |
| zhou2019_prediabetes | 38 | on a table | both | planned, different | step10_cross_corr | Microbiome–host network (CLR + rmcorr) | Step10 uses Spearman on TSS-normalised microbiome, not per-level CLR plus rmcorr; host side limited to metabolites. |
| zhou2019_prediabetes | 39 | on a table | microbiome | planned, different | step11_wgcna | SparCC microbial–microbial network | Step11 builds WGCNA-style co-occurrence modules; no SparCC parameters, 100 bootstrap P values, per-rank or group-specific networks. |
| zhou2019_prediabetes | 40 | on a table | both | not planned |  | Personal outlier analysis | Per-subject log2 Z-scores against healthy-visit median; 95th-percentile outliers; outlier proportion per 'ome; no plan step. |
| shibl2025_oral_obesity | 1 | before a table | microbiome | not planned |  | Read quality assessment of 16S reads (FastQC) | Plan starts from a feature table; it has no read-level quality-control step. |
| shibl2025_oral_obesity | 2 | before a table | microbiome | not planned |  | ASV inference with DADA2 (trimming, error learning, dereplication, chimera removal) | No amplicon denoising or ASV inference step in plan; ASV table is assumed as input. |
| shibl2025_oral_obesity | 3 | before a table | microbiome | not planned |  | Taxonomic assignment of ASVs (RDP classifier, SILVA v138) | No taxonomic assignment step in plan. |
| shibl2025_oral_obesity | 4 | before a table | microbiome | not planned |  | Sequence alignment (DECIPHER) and phylogenetic tree (phangorn) | No alignment or tree-building step in plan, although UniFrac steps need a phylogeny. |
| shibl2025_oral_obesity | 5 | on a table | microbiome | not planned |  | Low-prevalence ASV filtering and removal of eukaryotic/unresolved ASVs | No prevalence filtering or removal of eukaryotic and unresolved ASVs in plan. |
| shibl2025_oral_obesity | 6 | on a table | other | not planned |  | Linear regression with VIF screening for BMI-associated variables | No covariate-selection regression or VIF screening in plan. |
| shibl2025_oral_obesity | 7 | on a table | other | not planned |  | Cohort matching (MatchIt) | No cohort matching step in plan; obesity grouping is used as given. |
| shibl2025_oral_obesity | 8 | on a table | other | not planned |  | PCA of blood and urine biomarkers (prcomp) | Plan PCA (step14) is on metabolite intensities, not blood and urine clinical markers. |
| shibl2025_oral_obesity | 9 | on a table | other | not planned |  | Removal of sex effect from biomarkers (limma) | No sex-effect removal; plan's ComBat step (step11) targets metabolome batch effects. |
| shibl2025_oral_obesity | 10 | on a table | other | not planned |  | EnvFit of metadata on biomarker composition | Catalogue has an envfit module but the plan contains no EnvFit step. |
| shibl2025_oral_obesity | 11 | on a table | other | not planned |  | Random forest classifier on blood and urine biomarkers (AUC) | Plan's only random forest (step4) is the ASV classifier; no clinical-marker classifier planned. |
| shibl2025_oral_obesity | 12 | before a table | microbiome | not planned |  | Demultiplexing of metagenomic reads (bcl2fastq2) | No raw-read demultiplexing in plan. |
| shibl2025_oral_obesity | 13 | before a table | microbiome | not planned |  | Read trimming and quality control (Trimmomatic, fastp, FastQC, MultiQC) | No read trimming or quality reporting (FastQC, MultiQC) in plan. |
| shibl2025_oral_obesity | 14 | before a table | microbiome | not planned |  | Host read removal (metaWRAP, hg38) | No host-read filtering in plan. |
| shibl2025_oral_obesity | 15 | before a table | microbiome | not planned |  | Taxonomic profiling (MetaPhlAn v4) | No metagenomic taxonomic profiling step in plan. |
| shibl2025_oral_obesity | 16 | before a table | microbiome | not planned |  | Functional profiling (HUMAnN 3.5, CPM-normalised gene families) | No functional profiling in plan; catalogue's functional_prediction module is PICRUSt2-based and unused. |
| shibl2025_oral_obesity | 17 | before a table | microbiome | not planned |  | De novo assembly (MEGAHIT) and assembly quality check (QUAST) | No metagenomic assembly or assembly quality assessment in plan. |
| shibl2025_oral_obesity | 18 | before a table | microbiome | not planned |  | Genome binning (CONCOCT, MaxBin2, metaBAT2) and MAG refinement (metaWRAP) | No genome binning or MAG refinement in plan. |
| shibl2025_oral_obesity | 19 | before a table | microbiome | not planned |  | MAG quality assessment (CheckM, MIMAG criteria) | No MAG quality assessment in plan. |
| shibl2025_oral_obesity | 20 | before a table | microbiome | not planned |  | MAG taxonomic classification (GTDB-Tk) | No MAG taxonomic classification in plan. |
| shibl2025_oral_obesity | 21 | before a table | microbiome | not planned |  | Gene prediction and functional annotation of MAGs (Bakta) | No gene prediction or annotation of MAGs in plan. |
| shibl2025_oral_obesity | 22 | before a table | microbiome | not planned |  | MAG dereplication (FastANI, 95% ANI) and novel-species designation | No MAG dereplication or novelty assessment in plan. |
| shibl2025_oral_obesity | 23 | before a table | microbiome | not planned |  | Phylogenomic tree of MAGs (GToTree, FastTree) | No phylogenomic tree inference in plan. |
| shibl2025_oral_obesity | 24 | before a table | microbiome | not planned |  | MAG annotation curation and functional categories (DRAM) | No DRAM annotation curation or metabolic category inference in plan. |
| shibl2025_oral_obesity | 25 | before a table | microbiome | not planned |  | Pangenomics and functional enrichment of MAGs (Anvi'o, COG/KEGG) | No pangenomics or COG/KEGG enrichment of MAGs in plan; pathway_kegg module unused. |
| shibl2025_oral_obesity | 26 | before a table | metabolome | not planned |  | LC-MS peak picking, alignment, deconvolution and annotation (Compound Discoverer; MSI levels) | Plan assumes a processed metabolite table; no peak picking, alignment, deconvolution or annotation. |
| shibl2025_oral_obesity | 27 | on a table | microbiome | planned, same | step2_rarefaction | Rarefaction curves and rarefied alpha diversity (richness, Shannon) | Observed and Shannon metrics with 100 iterations match; 4,000-read depth threshold and sample exclusion not set. |
| shibl2025_oral_obesity | 28 | on a table | microbiome | planned, different | step3_microbiome_alpha | Kruskal-Wallis test on species richness across groups with Dunn post-hoc | Plan compares richness by obesity group only; Kruskal-Wallis with Dunn post-hoc at 4,000 reads not specified. |
| shibl2025_oral_obesity | 29 | on a table | microbiome | planned, different | step3_microbiome_alpha | Generalised linear mixed model of Shannon diversity on covariates | Plan compares Shannon between obesity groups; no mixed model with covariates and sample random effect. |
| shibl2025_oral_obesity | 30 | on a table | microbiome | planned, same | step4_random_forest | Random forest classifier on ASVs, obese vs control (AUC, varImp) | Obesity grouping and 500 trees match; 80/20 split and repeated ten-fold CV not stated in plan. |
| shibl2025_oral_obesity | 31 | on a table | microbiome | planned, same | step5_microbiome_pcoa_unifrac_uw | Beta diversity PCoA, unweighted UniFrac (ASV level) | Distance and ordination match; ASV-level input and the reference tree are not specified in plan. |
| shibl2025_oral_obesity | 32 | on a table | microbiome | planned, same | step6_microbiome_pcoa_unifrac_w | Beta diversity PCoA, weighted UniFrac (ASV level) | Weighted UniFrac PCoA matches; the phylogenetic tree it needs is not built by any plan step. |
| shibl2025_oral_obesity | 33 | on a table | microbiome | planned, same | step7_microbiome_pcoa_bray | Beta diversity PCoA, Bray-Curtis (ASV level, log+1 non-rarefied counts) | Distance and ordination match; log+1 transform of non-rarefied counts not specified in plan. |
| shibl2025_oral_obesity | 34 | on a table | microbiome | not planned |  | PCoA of metagenomic species-level profiles (Bray-Curtis, MetaPhlAn) | Plan's single Bray-Curtis PCoA (step7) serves the ASV analysis; no species-level metagenomic step. |
| shibl2025_oral_obesity | 35 | on a table | microbiome | planned, different | step9_permanova | PERMANOVA of oral microbial composition on covariates (10,000 randomizations) | 10,000 permutations match; plan tests obesity only with Bray-Curtis, Methods tests multiple covariates. |
| shibl2025_oral_obesity | 36 | on a table | microbiome | not planned |  | EnvFit of covariates on ordination axes (10,000 randomizations) | Catalogue has an envfit module but the plan contains no EnvFit step. |
| shibl2025_oral_obesity | 37 | on a table | microbiome | not planned |  | Generalised linear mixed model of top 3 PCo axes on covariates | No mixed model of ordination axes on covariates in plan. |
| shibl2025_oral_obesity | 38 | on a table | microbiome | planned, different | step8_unifrac | Full-model association analysis on weighted UniFrac (PERMANOVA, EnvFit; 27 variables, n=312) | Weighted UniFrac and 10,000 permutations match; plan tests obesity only, not 27 covariates, and omits EnvFit. |
| shibl2025_oral_obesity | 39 | on a table | microbiome | not planned |  | Reduced-model association analysis repeated in 618 individuals | No reduced-model sensitivity analysis on the larger 618-individual cohort in plan. |
| shibl2025_oral_obesity | 40 | on a table | microbiome | planned, different | step10_maaslin3 | Differential abundance with MaAsLin2 (ASVs, species, pathways, enzymes; BH FDR) | Plan uses MaAsLin3 with TSS normalisation; Methods uses MaAsLin2 on ASVs, species, pathways and enzymes. |
| shibl2025_oral_obesity | 41 | on a table | metabolome | planned, same | step11_batch_correction | Batch-to-batch correction of LC-MS peaks | Methods names no correction method; plan uses ComBat on the metabolome preserving obesity. |
| shibl2025_oral_obesity | 42 | on a table | metabolome | planned, same | step12_normalization_tss | Total sum normalisation of metabolites | Sum normalisation of the metabolome matches. |
| shibl2025_oral_obesity | 43 | on a table | metabolome | planned, same | step13_normalization_log | Log transformation of metabolite abundances | log1p transformation of the metabolome matches the stated log transformation. |
| shibl2025_oral_obesity | 44 | on a table | metabolome | planned, same | step14_metabolome_pca | PCA of metabolites (mean-centred, unit-variance scaled; Simca P16) | z-Score transformation equals mean-centering with unit-variance scaling; obesity grouping matches. |
| shibl2025_oral_obesity | 45 | on a table | metabolome | not planned |  | PLS-DA of metabolites (obese vs control) | No PLS-DA in plan; catalogue has no PLS-DA module. |
| shibl2025_oral_obesity | 46 | on a table | metabolome | not planned |  | OPLS-DA of metabolites (obese vs control) | Catalogue has an opls_da module but the plan does not include it. |
| shibl2025_oral_obesity | 47 | on a table | metabolome | not planned |  | Differential metabolite selection (OPLS-DA VIP>1, p(corr)>0.4, t-test with BH FDR) | No OPLS-DA VIP, p(corr) or t-test with FDR metabolite selection in plan; metabolome_marker module unused. |
| shibl2025_oral_obesity | 48 | on a table | metabolome | not planned |  | Metabolite enrichment for structural classes, tissues, dietary factors (MetaboAnalyst) | Catalogue has metabolite_class_enrichment module but the plan omits metabolite enrichment. |
| shibl2025_oral_obesity | 49 | on a table | both | planned, same | step15_procrustes | Procrustes analysis of microbial pathways/enzymes vs metabolites (Bray-Curtis, PCoA, 1,000 permutations) | Bray-Curtis, PCoA and 1,000 permutations match; the single step serves pathway and enzyme comparisons. |
| shibl2025_oral_obesity | 50 | on a table | both | planned, partial | step16_cross_correlation | Pairwise Spearman correlations among species, pathways, metabolites and clinical markers (BH FDR) | Plan covers genus-metabolite Spearman only; species-level taxa, pathways and clinical markers are not covered. |
| shibl2025_oral_obesity | 51 | on a table | both | not planned |  | Hierarchical clustering of the correlation matrix | No clustering of the correlation matrix in plan. |
| shibl2025_oral_obesity | 52 | on a table | microbiome | not planned |  | Hypergeometric enrichment of obesity-related features in clusters | No hypergeometric enrichment test in plan. |
| shibl2025_oral_obesity | 53 | on a table | both | not planned |  | Correlation network metrics (igraph: degree, betweenness, edge density, transitivity) | No correlation network or centrality metrics in plan. |
| lloydprice2019_ibd |  |  |  | planned, different | step3_norm_metabolome | Transformation/normalisation of metabolite profiles before differential abundance testing | The Methods transform metabolite profiles by log with pseudo count 1 for zeros (and correct LC-MS drift with pooled reference samples); no z-score scaling of th |
| lloydprice2019_ibd |  |  |  | planned, different | step10_permanova_mbx | PERMANOVA (adonis) of variance explained by diagnosis in metabolite profiles, Fig. 1F | Diagnosis as sole variable and the metabolome as data type match the Methods (metabolite profiles are among the Fig. 1F datasets), but the Methods computes Bray |
| lloydprice2019_ibd |  |  |  | planned, different | step12_mbx_marker | Differential abundance of metabolite profiles by diagnosis with a linear mixed-effects model, Fig. 2A | The log1p transformation is close to the Methods' log transform with pseudocount 1, but the test and the covariates differ: the Methods fits a per-feature linea |
| lloydprice2019_ibd |  |  |  | no counterpart | step17_volcano |  | Neither the Methods nor any figure legend of the paper describes a volcano plot; differentially abundant features are displayed only as density ridgeline plots  |
| zhou2019_prediabetes |  |  |  | planned, different | step7_met_pca | Multidimensional scaling of healthy-visit profiles for each ome (metabolome included) showing separation between participants, Extended Data Fig. 2d | The Methods were obtained from PMC (author manuscript PMC6666404) and cross-checked on the publisher's page; no PCA of the metabolome and no ordination grouped  |

## Table S37. Second, blind coverage audits of every paper against the first: analyses matched one to one by quote, and verdict agreement

Two isolated sessions per paper, blind to the first audit, listed the analyses of the four Methods sections again (two papers on 2026-12-28, two on 2026-12-29) under the same rule and inputs (`coverage_second/BRIEF_*.md`). Matches: normalised Methods quotes: containment of a 40-character fragment or difflib similarity >= 0.6, or a quote similarity >= 0.25 that the analysis names support (similarity >= 0.5); one to one by best score. Agreement is counted on matched analyses only; analyses listed by one audit alone are at the end.

| Paper | Second audit | Analyses, first audit | Analyses, second audit | Matched one to one | Same verdict (of matched) | Same group (same / different or partial / not planned) | Same call on the paper's parameters | With the paper's parameters, first (of matched) | With the paper's parameters, second (of matched) | Both |
|------|------|------|------|------|------|------|------|------|------|------|
| Zhou 2019 | 2026-12-29 | 40 | 32 | 27 | 18 | 19 | 27 | 0 | 0 | 0 |
| Huang 2021 | 2026-12-29 | 19 | 10 | 10 | 7 | 7 | 8 | 1 | 1 | 0 |
| Shibl 2025 | 2026-12-28 | 53 | 52 | 47 | 44 | 44 | 46 | 7 | 8 | 7 |
| Lloyd-Price 2019 | 2026-12-28 | 49 | 39 | 35 | 32 | 34 | 35 | 2 | 2 | 2 |
| all four papers |  | 161 | 133 | 119 | 101 | 104 | 116 | 10 | 11 | 9 |

Matched analyses whose group differs

| Paper | n, first | n, second | First verdict | Second verdict | Analysis, first audit | Analysis, second audit | Quote similarity |
|------|------|------|------|------|-----------------------|---------------------|------|
| Lloyd-Price 2019 | 7 | 6 | not planned | planned, different | Metabolite temporal drift normalisation with pooled reference samples | Metabolite drift correction with pooled references | 1.00 |
| Shibl 2025 | 34 | 34 | not planned | planned, same | PCoA of metagenomic species-level profiles (Bray-Curtis, MetaPhlAn) | Metagenomic species PCoA (Bray-Curtis) | 1.00 |
| Shibl 2025 | 29 | 29 | planned, different | not planned | Generalised linear mixed model of Shannon diversity on covariates | GLMM for Shannon diversity covariates | 1.00 |
| Shibl 2025 | 28 | 28 | planned, different | not planned | Kruskal-Wallis test on species richness across groups with Dunn post-hoc | Kruskal-Wallis with Dunn post-hoc on richness | 1.00 |
| Huang 2021 | 19 | 10 | planned, partial | planned, same | Spearman correlation co-occurrence network of multi-omics features (Cytoscape) | Spearman co-occurrence network of multi-omics features (/rho/>0.6, FDR p<0.05, C | 1.00 |
| Huang 2021 | 15 | 9 | planned, same | planned, partial | CLR transformation of microbial taxonomic profiles | Differential abundance analysis of all measurement types (CLR for taxa, custom R | 1.00 |
| Huang 2021 | 14 | 8 | not planned | planned, different | PERMANOVA variance explained, salivary cytokines (each variable fitted independe | PERMANOVA variance quantification per variable (adonis) | 1.00 |
| Zhou 2019 | 39 | 31 | planned, different | not planned | SparCC microbial–microbial network | SparCC microbial co-occurrence networks with bootstrapping | 1.00 |
| Zhou 2019 | 33 | 27 | planned, different | not planned | Fuzzy c-means clustering of temporal patterns | Fuzzy c-means clustering of temporal response patterns | 1.00 |
| Zhou 2019 | 29 | 24 | planned, different | not planned | Paired t-test per event category | Paired t-tests per event stage versus personal baseline | 1.00 |
| Zhou 2019 | 27 | 22 | planned, different | not planned | AUC test for differential 'omics during stress events | AUC test for stress-event differential signatures | 1.00 |
| Zhou 2019 | 25 | 19 | planned, different | not planned | Association with SSPG (partial Pearson correlation) | Between-individual associations with SSPG (partial correlation) | 1.00 |
| Zhou 2019 | 16 | 13 | not planned | planned, different | log2(n + 1) transformation of transcript counts | Log transformation of MS intensities and transcript counts | 1.00 |
| Zhou 2019 | 24 | 29 | not planned | planned, different | Association with time (rmcorr) | Within-individual cross-omics correlations (rmcorr; CLR+rmcorr) | 0.93 |
| Zhou 2019 | 37 | 30 | planned, different | not planned | Between-individual correlation network (partial correlation) | Between-individual cohort-level correlation networks (pcor) | 0.70 |

Analyses listed by one audit only

| Paper | Listed by | n | Verdict | Analysis |
|------|------|------|------|-----------------------|
| Lloyd-Price 2019 | first audit only | 4 | not planned | Viral taxonomy assignment |
| Lloyd-Price 2019 | first audit only | 8 | not planned | Peptide identification and protein roll-up (MSGF+, target–decoy FDR) |
| Lloyd-Price 2019 | first audit only | 9 | not planned | 16S read demultiplexing and pair merging (USEARCH) |
| Lloyd-Price 2019 | first audit only | 12 | not planned | Taxonomic profiles by mapping reads to OTUs |
| Lloyd-Price 2019 | first audit only | 13 | not planned | 16S sample QC filter (at least 1,000 mapped reads) |
| Lloyd-Price 2019 | first audit only | 14 | not planned | Host RNA-seq demultiplexing and lane aggregation (Picard pipeline) |
| Lloyd-Price 2019 | first audit only | 15 | not planned | Exome read alignment and pre-processing (Picard/GATK pipeline) |
| Lloyd-Price 2019 | first audit only | 17 | not planned | Variant filtering to callset (GATK) |
| Lloyd-Price 2019 | first audit only | 19 | not planned | MGX/MTX demultiplexing and barcode/terminal-G trimming (custom scripts) |
| Lloyd-Price 2019 | first audit only | 32 | planned, different | Viral presence/absence differential testing (logistic random-effects model) |
| Lloyd-Price 2019 | first audit only | 36 | not planned | Linkage-disequilibrium pruning of SNPs (PLINK) |
| Lloyd-Price 2019 | first audit only | 37 | not planned | Identity-by-descent estimation and genetic PCs with 1000 Genomes (PLINK) |
| Lloyd-Price 2019 | first audit only | 48 | not planned | Lenient cross-measurement temporal sample matching |
| Lloyd-Price 2019 | first audit only | 49 | planned, partial | Cross-measurement association testing (covariate residualisation, HAllA Spearman) |
| Shibl 2025 | first audit only | 12 | not planned | Demultiplexing of metagenomic reads (bcl2fastq2) |
| Shibl 2025 | first audit only | 30 | planned, same | Random forest classifier on ASVs, obese vs control (AUC, varImp) |
| Shibl 2025 | first audit only | 39 | not planned | Reduced-model association analysis repeated in 618 individuals |
| Shibl 2025 | first audit only | 41 | planned, same | Batch-to-batch correction of LC-MS peaks |
| Shibl 2025 | first audit only | 45 | not planned | PLS-DA of metabolites (obese vs control) |
| Shibl 2025 | first audit only | 49 | planned, same | Procrustes analysis of microbial pathways/enzymes vs metabolites (Bray-Curtis, PCoA, 1,000 permutati |
| Huang 2021 | first audit only | 3 | not planned | Genus-level agglomeration of taxonomically assigned sequences |
| Huang 2021 | first audit only | 5 | not planned | Pooled QC samples for system stability (targeted and untargeted batches) |
| Huang 2021 | first audit only | 7 | not planned | Missing-value imputation (half of minimum value) |
| Huang 2021 | first audit only | 10 | planned, partial | PCoA of plaque microbiome |
| Huang 2021 | first audit only | 12 | planned, different | PERMANOVA variance explained, plaque microbiome (each variable fitted independently) |
| Huang 2021 | first audit only | 13 | not planned | PERMANOVA variance explained, plaque metabolome (each variable fitted independently) |
| Huang 2021 | first audit only | 16 | planned, same | Differential abundance of microbial taxa between time points or groups |
| Huang 2021 | first audit only | 17 | planned, different | Differential abundance of plaque metabolites between time points or groups |
| Huang 2021 | first audit only | 18 | not planned | Differential abundance of salivary cytokines between time points or groups |
| Zhou 2019 | first audit only | 3 | not planned | 16S read processing and quality control |
| Zhou 2019 | first audit only | 5 | not planned | mWGS read processing |
| Zhou 2019 | first audit only | 8 | not planned | LC–MS feature processing and filtering |
| Zhou 2019 | first audit only | 15 | planned, different | Log transformation of metabolite and protein intensities |
| Zhou 2019 | first audit only | 17 | not planned | Microbial taxa and gene prevalence filtering |
| Zhou 2019 | first audit only | 19 | not planned | Cohort and individual interquartile range |
| Zhou 2019 | first audit only | 21 | not planned | Variance explained by fixed factors (ANOVA) |
| Zhou 2019 | first audit only | 23 | not planned | Individuality score |
| Zhou 2019 | first audit only | 30 | not planned | Transcriptome size-factor normalisation and log(x + 0.5) |
| Zhou 2019 | first audit only | 34 | not planned | Classifier data preparation (VST, size factor, z-transformation) |
| Zhou 2019 | first audit only | 36 | planned, different | Within-individual correlation network (rmcorr) |
| Zhou 2019 | first audit only | 38 | planned, different | Microbiome–host network (CLR + rmcorr) |
| Zhou 2019 | first audit only | 40 | not planned | Personal outlier analysis |
| Lloyd-Price 2019 | second audit only | 7 | not planned | MSGF+ peptide identification with decoy FDR |
| Lloyd-Price 2019 | second audit only | 27 | not planned | LD pruning, IBD estimation and genetic PCs |
| Lloyd-Price 2019 | second audit only | 38 | not planned | Lenient cross-omic temporal matching |
| Lloyd-Price 2019 | second audit only | 39 | planned, partial | Residualized HAllA cross-omic associations |
| Shibl 2025 | second audit only | 27 | planned, same | Alpha diversity comparison between obesity groups |
| Shibl 2025 | second audit only | 30 | planned, partial | Random forest classifier on ASVs |
| Shibl 2025 | second audit only | 39 | not planned | EnvFit on weighted UniFrac PCo axes |
| Shibl 2025 | second audit only | 42 | planned, same | Total sum normalization of metabolites |
| Shibl 2025 | second audit only | 48 | planned, same | Procrustes analysis of microbiome-metabolite ordinations |
| Zhou 2019 | second audit only | 6 | not planned | Metagenomic shotgun read processing |
| Zhou 2019 | second audit only | 15 | not planned | Cohort and individual interquartile-range dispersion analysis |
| Zhou 2019 | second audit only | 18 | not planned | Longitudinal associations with time (rmcorr/LME, FDR) |
| Zhou 2019 | second audit only | 21 | planned, different | Metabolite differences between insulin-resistant and insulin-sensitive baselines |
| Zhou 2019 | second audit only | 32 | not planned | Outlier analysis via per-subject Z-scores |

The two enumerations as wholes

| Enumeration | Analyses | With the paper's parameters | Differently or in part | Not planned |
|----------|------|------|------|------|
| first (the four sessions of 2026-12-14) | 161 | 14 | 30 | 117 |
| second (the four blind sessions) | 133 | 14 | 21 | 98 |

Bounds between the enumerations: analyses carried with the paper's parameters

| Matched and marked by both sessions | Marked by either session | Analyses in the union of the two enumerations |
|------|------|------|
| 9 | 17 | 175 |

## Table S38. The agreement of the two coverage audits on a grid of the two matching constants

Each cell: matched pairs over the four papers; the same verdict; the same group; the same call on the paper's parameters; matched and marked with the paper's parameters by both sessions. The constants of the record are a quote similarity of 0.6 and a contained fragment of 40 characters.

| Quote similarity at least | Contained fragment (characters) | Matched | Same verdict | Same group | Same call on the paper's parameters | Both marked |
|------|------|------|------|------|------|------|
| 0.5 | 30 | 125 | 106 | 109 | 121 | 11 |
| 0.5 | 40 | 125 | 106 | 109 | 121 | 11 |
| 0.5 | 60 | 125 | 107 | 110 | 121 | 11 |
| 0.6 | 30 | 119 | 101 | 104 | 116 | 9 |
| 0.6 | 40 | 119 | 101 | 104 | 116 | 9 |
| 0.6 | 60 | 119 | 102 | 105 | 116 | 9 |
| 0.7 | 30 | 115 | 97 | 100 | 112 | 8 |
| 0.7 | 40 | 115 | 97 | 100 | 112 | 8 |
| 0.7 | 60 | 115 | 97 | 100 | 112 | 8 |
| 0.8 | 30 | 110 | 93 | 96 | 107 | 8 |
| 0.8 | 40 | 110 | 93 | 96 | 107 | 8 |
| 0.8 | 60 | 109 | 93 | 96 | 106 | 8 |

## Table S39. Coverage audit: every analysis in the four Methods sections against its frozen plan, with the level and data type of the analysis

Level and data type were classed by an isolated session under a rule committed before the classification (`COVERAGE_LEVEL_RULE.md`). The rows at the end are plan steps the first audit neither linked to an analysis nor listed; they were audited later by another isolated session under the same audit rule.

| Paper | n | Level | Data | Verdict | Plan step | Analysis | Note |
|-------|------|------|------|------|------|------------------------|--------------------------------------|
| huang2021_mbio | 1 | before a table | microbiome | not planned |  | 16S raw-read preprocessing (QIIME 1.9.1 pipeline) | Plan starts from processed tables; no read-level processing step or module. |
| huang2021_mbio | 2 | before a table | microbiome | not planned |  | OTU clustering at 97% similarity against OralCore database | No clustering or reference-database assignment step in plan. |
| huang2021_mbio | 3 | on a table | microbiome | not planned |  | Genus-level agglomeration of taxonomically assigned sequences | Steps 6 and 10 request genus level as a parameter, but no step performs the agglomeration. |
| huang2021_mbio | 4 | before a table | metabolome | not planned |  | Targeted metabolomics peak integration and metabolite identification (Tracefinder, MRM) | Vendor peak processing and annotation; no spectra-processing step in plan. |
| huang2021_mbio | 5 | before a table | metabolome | not planned |  | Pooled QC samples for system stability (targeted and untargeted batches) | Stated twice, for targeted and untargeted batches; plan has no analytical QC step. |
| huang2021_mbio | 6 | before a table | metabolome | not planned |  | Untargeted metabolite identification by MS/MS fragment matching with LS-score confidence | In-house MS/MS database, LS score above 30 for confident annotation; not in plan. |
| huang2021_mbio | 7 | on a table | metabolome | not planned |  | Missing-value imputation (half of minimum value) | Step 1 only detects missing values; imputation module is unused. |
| huang2021_mbio | 8 | on a table | metabolome | not planned |  | Peak-area normalization relative to mean total area per sample | Steps 3 and 7 apply log/Pareto/log1p only; no total-area normalization step. |
| huang2021_mbio | 9 | before a table | other | not planned |  | Cytokine concentration from five-parameter standard-curve fit (xPONENT) | Assay readout processing (also cubic spline beyond LOD); outside plan scope. |
| huang2021_mbio | 10 | on a table | microbiome | planned, partial | step2_microbiome_pcoa | PCoA of plaque microbiome | Bray-Curtis only, one metric of the stated range; grouped by timepoint, colored by bleeding. |
| huang2021_mbio | 11 | on a table | metabolome | planned, different | step3_metabolome_pca | PCoA of plaque metabolome | PCA with log transformation and Pareto scaling instead of distance-based PCoA. |
| huang2021_mbio | 12 | on a table | microbiome | planned, different | step4_permanova | PERMANOVA variance explained, plaque microbiome (each variable fitted independently) | One joint four-term Bray-Curtis model with subject-stratified permutations, not independent single-variable R2. |
| huang2021_mbio | 13 | on a table | metabolome | not planned |  | PERMANOVA variance explained, plaque metabolome (each variable fitted independently) | Step 4 is a single Bray-Curtis PERMANOVA wired to the microbiome ordination; no metabolome run. |
| huang2021_mbio | 14 | on a table | other | not planned |  | PERMANOVA variance explained, salivary cytokines (each variable fitted independently) | No cytokine PERMANOVA; cytokines appear only as random-forest block in step 5. |
| huang2021_mbio | 15 | on a table | microbiome | planned, same | step6_microbiome_marker | CLR transformation of microbial taxonomic profiles | Step 6 applies CLR before differential abundance testing. |
| huang2021_mbio | 16 | on a table | microbiome | planned, same | step6_microbiome_marker | Differential abundance of microbial taxa between time points or groups | Genus-level CLR abundances, Mann-Whitney versus Day 0, Bonferroni, as in Results. |
| huang2021_mbio | 17 | on a table | metabolome | planned, different | step7_metabolome_marker | Differential abundance of plaque metabolites between time points or groups | Welch t-test with FDR and log1p; paper reports Bonferroni-corrected significance for metabolites. |
| huang2021_mbio | 18 | on a table | other | not planned |  | Differential abundance of salivary cytokines between time points or groups | Cytokines versus Day 0 (Fig. 2d) have no marker step in plan. |
| huang2021_mbio | 19 | on a table | both | planned, partial | step9_cross_correlation | Spearman correlation co-occurrence network of multi-omics features (Cytoscape) | Method and thresholds match; only genus-metabolite edges, no metabolite-metabolite or cytokine edges. |
| lloydprice2019_ibd | 1 | before a table | microbiome | not planned |  | Metagenome read demultiplexing and BAM/FASTQ generation (Picard) | Raw-read processing with Picard; no demultiplexing step in plan. |
| lloydprice2019_ibd | 2 | before a table | other | not planned |  | Viromic read demultiplexing and barcode/primer/adapter trimming (custom demultiplexer, BBDuk) | Raw-read processing of virome data; no virome or read-processing step in plan. |
| lloydprice2019_ibd | 3 | before a table | other | not planned |  | Putative viral genome assembly (clustering/mapping assembly) | Mapping assembly with nucleotide and translated alignments; no virome analysis in plan. |
| lloydprice2019_ibd | 4 | before a table | other | not planned |  | Viral taxonomy assignment | Taxonomy assignment with per-base alignment scoring; no virome analysis in plan. |
| lloydprice2019_ibd | 5 | before a table | metabolome | not planned |  | LC–MS peak processing (Progenesis QI) | Raw-spectra processing: peak detection, de-isotoping, alignment, integration; no such step in plan. |
| lloydprice2019_ibd | 6 | before a table | metabolome | not planned |  | Metabolite identification by retention time and mass matching | Annotation against reference mixtures and an internal database; no annotation step in plan. |
| lloydprice2019_ibd | 7 | on a table | metabolome | not planned |  | Metabolite temporal drift normalisation with pooled reference samples | Pooled-reference drift correction; step3 z-scores metabolite features, which is not drift correction. |
| lloydprice2019_ibd | 8 | before a table | other | not planned |  | Peptide identification and protein roll-up (MSGF+, target–decoy FDR) | Search against HMP reference genomes, protein FDR 1%, one unique peptide; no proteomics in plan. |
| lloydprice2019_ibd | 9 | before a table | microbiome | not planned |  | 16S read demultiplexing and pair merging (USEARCH) | Raw-read processing with USEARCH; no 16S data in plan. |
| lloydprice2019_ibd | 10 | before a table | microbiome | not planned |  | 16S OTU clustering at 97% similarity (UPARSE) | OTU clustering; no 16S or OTU step in plan. |
| lloydprice2019_ibd | 11 | before a table | microbiome | not planned |  | OTU taxonomy assignment (SILVA V4 subset) | Taxonomic assignment to SILVA V4; no 16S annotation step in plan. |
| lloydprice2019_ibd | 12 | before a table | microbiome | not planned |  | Taxonomic profiles by mapping reads to OTUs | Abundance recovery by read mapping; no 16S profiling step in plan. |
| lloydprice2019_ibd | 13 | before a table | microbiome | not planned |  | 16S sample QC filter (at least 1,000 mapped reads) | Read-depth filter; plan's validation step is scaffolding (format, dimensions, missing values). |
| lloydprice2019_ibd | 14 | before a table | other | not planned |  | Host RNA-seq demultiplexing and lane aggregation (Picard pipeline) | Raw-read processing; no host transcriptome in plan. |
| lloydprice2019_ibd | 15 | before a table | other | not planned |  | Exome read alignment and pre-processing (Picard/GATK pipeline) | Read mapping, alignment and cleanup; no genetic data in plan. |
| lloydprice2019_ibd | 16 | before a table | other | not planned |  | Per-sample variant calling and joint genotyping (GATK) | Variant discovery; no genetic data in plan. |
| lloydprice2019_ibd | 17 | before a table | other | not planned |  | Variant filtering to callset (GATK) | Variant filtering; no genetic data in plan. |
| lloydprice2019_ibd | 18 | before a table | other | not planned |  | RRBS alignment and QC metrics (Picard) | Alignment to hg19 plus CpG coverage and bisulfite conversion QC; no methylation data in plan. |
| lloydprice2019_ibd | 19 | before a table | microbiome | not planned |  | MGX/MTX demultiplexing and barcode/terminal-G trimming (custom scripts) | Raw-read processing, up to one barcode mismatch, terminal-G trimming; no demultiplexing step in plan. |
| lloydprice2019_ibd | 20 | before a table | microbiome | not planned |  | Human-read filtering (KneadData) | Removal of human reads; no such filtering step in plan. |
| lloydprice2019_ibd | 21 | before a table | microbiome | not planned |  | Taxonomic profiling (MetaPhlAn2) | Taxonomic profiling upstream of the plan; plan has no profiling step. |
| lloydprice2019_ibd | 22 | before a table | microbiome | not planned |  | Functional profiling (HUMAnN2) | Gene-family profiles stratified by species, summarised to EC/KO; no functional profiling step in plan. |
| lloydprice2019_ibd | 23 | before a table | microbiome | not planned |  | MGX/MTX sample QC filter (at least 1 million reads, non-zero microbial abundance) | Read-depth and detection filter; plan's validation step is scaffolding (format, dimensions, missing values). |
| lloydprice2019_ibd | 24 | on a table | both | planned, same | step5_pcoa | Principal coordinates analysis (cmdscale) | Distance and grouping not stated in Methods; plan uses Bray–Curtis PCoA, consistent with the paper's dissimilarity. |
| lloydprice2019_ibd | 25 | on a table | microbiome | not planned |  | Species-level functional summaries and transcription ratios | Sum-normalised per-species abundances and MTX/MGX expression ratios; not in plan. |
| lloydprice2019_ibd | 26 | before a table | other | not planned |  | Metaproteomic gene family profiles (peptides to UniRef90 via Diamond) | Peptides mapped to UniRef90 at minimum 90% identity; no proteomics in plan. |
| lloydprice2019_ibd | 27 | on a table | both | planned, same | step2_norm_microbiome | Normalisation of profiles before dissimilarity calculation | Method not stated in Methods; plan applies TSS to microbiome before dissimilarity-based steps. |
| lloydprice2019_ibd | 28 | on a table | other | not planned |  | Dietary distance matrix (ordinal intake frequencies, Manhattan distance) | Distance matrix from questionnaire metadata; not in plan. |
| lloydprice2019_ibd | 29 | on a table | both | not planned |  | Mantel tests of covariation between measurement types (inter-individual and within-subject) | Subject-averaged or within-subject distances with restricted permutations; catalogue has mantel_test but plan omits it. |
| lloydprice2019_ibd | 30 | on a table | both | planned, partial | step7_permanova_mb | PERMANOVA variance explained on Bray–Curtis dissimilarities (adonis) | Bray–Curtis matches; plan tests diagnosis only, no KO-level profiles, other covariates, Subject/All rows or permutation schemes; step10 uses Euclidean. |
| lloydprice2019_ibd | 31 | on a table | both | planned, different | step11_maaslin | Differential abundance by per-feature linear mixed-effects model | MaAsLin3 with CLR and diagnosis only; no nested dysbiosis, antibiotic, age or site effects, FDR 0.25; step12 uses Welch t-test for metabolites. |
| lloydprice2019_ibd | 32 | before a table | other | planned, different | step11_maaslin | Viral presence/absence differential testing (logistic random-effects model) | MaAsLin3 prevalence family is a logistic presence/absence model, but with diagnosis only; no dysbiosis, antibiotic or age terms. |
| lloydprice2019_ibd | 33 | before a table | other | not planned |  | Differential host gene expression (edgeR glmQLFit) | Negative-binomial quasi-likelihood model per intestinal section, FDR 0.05, 1.5 log-fold; no host transcriptome in plan. |
| lloydprice2019_ibd | 34 | before a table | other | planned, different | step15_kegg | KEGG enrichment of differentially expressed host genes (hypergeometric test) | Plan enriches microbial features from MaAsLin against KEGG, not differentially expressed host genes; hypergeometric test not specified. |
| lloydprice2019_ibd | 35 | before a table | other | not planned |  | Partial Spearman association of host gene expression with biopsy taxa | Adjusted for BMI, age, sex, diagnosis per biopsy location; step16 is unadjusted genera–metabolites Spearman without host genes. |
| lloydprice2019_ibd | 36 | before a table | other | not planned |  | Linkage-disequilibrium pruning of SNPs (PLINK) | indep-pairwise 1500 150 0.1 pruning; no genetic data in plan. |
| lloydprice2019_ibd | 37 | before a table | other | not planned |  | Identity-by-descent estimation and genetic PCs with 1000 Genomes (PLINK) | MDS plot of two PCs; 20 PCs used as association covariates; not in plan. |
| lloydprice2019_ibd | 38 | before a table | other | not planned |  | SNP–taxon association linear mixed-effects model | Additive SNP effect with covariates and subject random effect; step11 models diagnosis, not genotypes. |
| lloydprice2019_ibd | 39 | before a table | other | not planned |  | LCT SNP association with dairy intake (mixed-effects model) | Same mixed model with coded dairy intake; not in plan. |
| lloydprice2019_ibd | 40 | on a table | both | not planned |  | Weighted kernel density ridgeline plots of differentially abundant features | Sheather–Jones bandwidth, inverse per-subject sample weighting; step17 volcano plot is a different display, not density estimation. |
| lloydprice2019_ibd | 41 | on a table | microbiome | planned, different | step4_outlier | Dysbiosis score and classification (median Bray–Curtis to non-IBD reference) | Plan: Aitchison-distance outlier detection by diagnosis; no median Bray–Curtis score, non-IBD week-20 reference or 90th-percentile threshold. |
| lloydprice2019_ibd | 42 | on a table | both | not planned |  | Metabolomic dysbiosis score and concordance with metagenomic dysbiosis | Fisher's exact test on temporally matched samples; not in plan. |
| lloydprice2019_ibd | 43 | on a table | microbiome | not planned |  | Sensitivity of dysbiosis classification to reference set (HMP1-II) | Spearman and Fisher's exact concordance with HMP1-II reference; not in plan. |
| lloydprice2019_ibd | 44 | on a table | microbiome | not planned |  | Censored maximum-likelihood estimates of dysbiosis durations and intervals | Exponential mean estimated with censoring; not in plan. |
| lloydprice2019_ibd | 45 | on a table | microbiome | not planned |  | Dysbiosis versus disease location in CD (logistic random-effects regression) | Kenward–Roger F-test, glmer, CD only; step11 models features by diagnosis, not dysbiosis by disease location. |
| lloydprice2019_ibd | 46 | on a table | both | not planned |  | Power-law fits of Bray–Curtis dissimilarity versus time lag | Least-squares fit with nloptr, F-tests against flat line and between disease groups; not in plan. |
| lloydprice2019_ibd | 47 | on a table | both | not planned |  | Microbiome and metabolome shift detection by kernel density thresholds | Time-dependent (microbiome) and single (metabolome) Bray–Curtis thresholds from non-IBD distributions; not in plan. |
| lloydprice2019_ibd | 48 | on a table | both | not planned |  | Lenient cross-measurement temporal sample matching | Window-based greedy matching with two- or four-week leniency; not in plan. |
| lloydprice2019_ibd | 49 | on a table | both | planned, partial | step16_crosscorr | Cross-measurement association testing (covariate residualisation, HAllA Spearman) | Genera–metabolite Spearman only; no covariate residualisation, HAllA, adjusted/unadjusted models or other data types. |
| zhou2019_prediabetes | 1 | before a table | other | not planned |  | Exome variant calling | Personalis ACE exome; in-house pipeline; variants used to personalise RNA-seq alignment. |
| zhou2019_prediabetes | 2 | before a table | other | not planned |  | RNA-seq alignment and quantification | TopHat to hg19 and personal exome, HTSeq and DESeq2 for transcript assembly and expression quantification. |
| zhou2019_prediabetes | 3 | before a table | microbiome | not planned |  | 16S read processing and quality control | One primer mismatch, zero barcode mismatches for read assignment; primers and barcodes removed; UChime chimera removal in QIIME. |
| zhou2019_prediabetes | 4 | before a table | microbiome | not planned |  | 16S OTU picking and taxonomic assignment | Usearch OTU clustering against GreenGenes (May 2013), RDP-classifier taxonomy, all in QIIME with custom scripts. |
| zhou2019_prediabetes | 5 | before a table | microbiome | not planned |  | mWGS read processing | BMTagger human-read masking, duplicate removal, quality trimming, PRINSEQ low-complexity screening; reads under 60 bp removed. |
| zhou2019_prediabetes | 6 | before a table | other | not planned |  | Transcriptome low-count gene filtering | Genes below 0.5 mean reads and samples below 0.5 removed; genes below 1 dropped for variance and correlation analyses. |
| zhou2019_prediabetes | 7 | before a table | other | not planned |  | xCell PBMC cell-type deconvolution | xCell abundance scores (rnaseq = TRUE, N = 64); no deconvolution step in plan or catalogue. |
| zhou2019_prediabetes | 8 | before a table | metabolome | not planned |  | LC–MS feature processing and filtering | Progenesis QI; blank and non-linear features discarded; features kept if present in more than 33% of samples. |
| zhou2019_prediabetes | 9 | on a table | metabolome | not planned |  | KNN imputation of metabolomics missing values | Catalogue has an imputation module; plan has no imputation step. |
| zhou2019_prediabetes | 10 | on a table | metabolome | not planned |  | LOESS normalisation of MS signal drift | Per-feature LOESS fitted to pooled QC samples injected every 10 samples; no drift-correction step in plan. |
| zhou2019_prediabetes | 11 | before a table | metabolome | not planned |  | Metabolite annotation | Identification by retention time and fragmentation spectra against authentic standards or public repositories; no annotation step in plan. |
| zhou2019_prediabetes | 12 | before a table | other | not planned |  | SWATH proteomics processing and quantification | pyProphet scoring, TRIC alignment (1% peptide, 10% protein FDR), top3 peptide-sum protein abundances. |
| zhou2019_prediabetes | 13 | before a table | other | not planned |  | Proteomics batch correction by PC subtraction | Catalogue has batch_correction; plan has no batch-effect removal step. |
| zhou2019_prediabetes | 14 | on a table | other | not planned |  | Luminex cross-batch correction | Cytokine batches corrected with shared control and replicate samples; no plan step. |
| zhou2019_prediabetes | 15 | on a table | metabolome | planned, different | step3_norm_metabolome | Log transformation of metabolite and protein intensities | Step3 z-scores the metabolome instead of log transform; plan has no proteome step. |
| zhou2019_prediabetes | 16 | before a table | other | not planned |  | log2(n + 1) transformation of transcript counts | Plan has no transcriptome step. |
| zhou2019_prediabetes | 17 | on a table | microbiome | not planned |  | Microbial taxa and gene prevalence filtering | Features kept only if prevalent in more than half of samples; plan has no prevalence filter. |
| zhou2019_prediabetes | 18 | on a table | microbiome | planned, different | step2_norm_microbiome | Arcsine transformation of microbial taxa and genes | Step2 applies TSS instead of arcsine transformation. |
| zhou2019_prediabetes | 19 | on a table | both | not planned |  | Cohort and individual interquartile range | IQR (type = 8) of standardised analytes over all healthy visits (cohort) and per subject; no plan step. |
| zhou2019_prediabetes | 20 | on a table | both | planned, different | step12_icc_stability | Healthy baseline variance decomposition (LME, ICC) | Step12 computes ICC on CLR microbiome only, without fixed factors Days, A1C, SSPG, FPG; Methods covers every 'ome. |
| zhou2019_prediabetes | 21 | on a table | both | not planned |  | Variance explained by fixed factors (ANOVA) | Fixed-effect variance from anova() on the LME fit; absent from step12. |
| zhou2019_prediabetes | 22 | on a table | both | planned, different | step4_mb_pcoa | NMDS of healthy visits | Step4 is Bray-Curtis PCoA coloured by insulin resistance, not Manhattan NMDS by participant; step7 metabolome PCA likewise. |
| zhou2019_prediabetes | 23 | on a table | both | not planned |  | Individuality score | Average pairwise distance between participants' median healthy baselines across selected molecules; no plan step. |
| zhou2019_prediabetes | 24 | on a table | both | not planned |  | Association with time (rmcorr) | Repeated-measures correlation of delta expression with delta days per analyte; sensitivity set of 27 subjects; FDR. |
| zhou2019_prediabetes | 25 | on a table | both | planned, different | step9_met_marker | Association with SSPG (partial Pearson correlation) | Steps 9 and 8 compare SSPG-defined groups by unadjusted group tests; no continuous SSPG, ppcor or BMI, age, sex adjustment. |
| zhou2019_prediabetes | 26 | on a table | both | planned, different | step8_mb_marker | Insulin-resistant versus insulin-sensitive association in healthy baseline | Steps 8 and 9 use unadjusted CLR Mann-Whitney and log1p Welch tests; Methods uses covariate-adjusted partial correlation on every 'ome. |
| zhou2019_prediabetes | 27 | on a table | both | planned, different | step8_mb_marker | AUC test for differential 'omics during stress events | Steps 8 and 9 compare insulin-resistant with insulin-sensitive, unpaired; no event stages, personal-baseline correction or AUC statistic. |
| zhou2019_prediabetes | 28 | on a table | both | not planned |  | Linear regression with time covariate (benchmark for AUC test) | statsmodel OLS per feature with time and individual ID as covariates; benchmark against AUC test only. |
| zhou2019_prediabetes | 29 | on a table | both | planned, different | step9_met_marker | Paired t-test per event category | Steps 9 and 8 are unpaired two-group tests on another grouping variable; no paired stage-versus-baseline design. |
| zhou2019_prediabetes | 30 | before a table | other | not planned |  | Transcriptome size-factor normalisation and log(x + 0.5) | DESeq2 median-of-ratios size factors plus log(x + 0.5); plan has no transcriptome step. |
| zhou2019_prediabetes | 31 | before a table | other | not planned |  | DESeq2 comparison for stage-wise transcript tests | DESeq2 Wald test as benchmark for stage-wise transcript tests; no plan step. |
| zhou2019_prediabetes | 32 | on a table | metabolome | not planned |  | Ingenuity pathway analysis | Fisher exact enrichment and activation z-scores, integrated canonical pathways across four 'omes; no enrichment step in plan. |
| zhou2019_prediabetes | 33 | on a table | both | planned, different | step11_wgcna | Fuzzy c-means clustering of temporal patterns | Step11 detects WGCNA-style co-occurrence modules instead of fuzzy c-means time-course clusters with elbow-selected k. |
| zhou2019_prediabetes | 34 | on a table | both | not planned |  | Classifier data preparation (VST, size factor, z-transformation) | VST, size-factor correction, feature and HS-CRP sample filtering, z-transformation of all features; plan has no classifier. |
| zhou2019_prediabetes | 35 | on a table | both | not planned |  | L1-regularised logistic regression and SVM classification | ROC/AUC per 'ome, combined and pairwise; 100 repeated subject-separated 70/30 splits; C tuned within training set. |
| zhou2019_prediabetes | 36 | on a table | both | planned, different | step10_cross_corr | Within-individual correlation network (rmcorr) | Step10 is pooled Spearman for genera versus metabolites; no repeated-measures model, insulin-resistance stratification or intra-'ome pairs. |
| zhou2019_prediabetes | 37 | on a table | both | planned, different | step10_cross_corr | Between-individual correlation network (partial correlation) | Step10 Spearman lacks sex, age, BMI correction and per-subject medians; only genus-metabolite pairs. |
| zhou2019_prediabetes | 38 | on a table | both | planned, different | step10_cross_corr | Microbiome–host network (CLR + rmcorr) | Step10 uses Spearman on TSS-normalised microbiome, not per-level CLR plus rmcorr; host side limited to metabolites. |
| zhou2019_prediabetes | 39 | on a table | microbiome | planned, different | step11_wgcna | SparCC microbial–microbial network | Step11 builds WGCNA-style co-occurrence modules; no SparCC parameters, 100 bootstrap P values, per-rank or group-specific networks. |
| zhou2019_prediabetes | 40 | on a table | both | not planned |  | Personal outlier analysis | Per-subject log2 Z-scores against healthy-visit median; 95th-percentile outliers; outlier proportion per 'ome; no plan step. |
| shibl2025_oral_obesity | 1 | before a table | microbiome | not planned |  | Read quality assessment of 16S reads (FastQC) | Plan starts from a feature table; it has no read-level quality-control step. |
| shibl2025_oral_obesity | 2 | before a table | microbiome | not planned |  | ASV inference with DADA2 (trimming, error learning, dereplication, chimera removal) | No amplicon denoising or ASV inference step in plan; ASV table is assumed as input. |
| shibl2025_oral_obesity | 3 | before a table | microbiome | not planned |  | Taxonomic assignment of ASVs (RDP classifier, SILVA v138) | No taxonomic assignment step in plan. |
| shibl2025_oral_obesity | 4 | before a table | microbiome | not planned |  | Sequence alignment (DECIPHER) and phylogenetic tree (phangorn) | No alignment or tree-building step in plan, although UniFrac steps need a phylogeny. |
| shibl2025_oral_obesity | 5 | on a table | microbiome | not planned |  | Low-prevalence ASV filtering and removal of eukaryotic/unresolved ASVs | No prevalence filtering or removal of eukaryotic and unresolved ASVs in plan. |
| shibl2025_oral_obesity | 6 | on a table | other | not planned |  | Linear regression with VIF screening for BMI-associated variables | No covariate-selection regression or VIF screening in plan. |
| shibl2025_oral_obesity | 7 | on a table | other | not planned |  | Cohort matching (MatchIt) | No cohort matching step in plan; obesity grouping is used as given. |
| shibl2025_oral_obesity | 8 | on a table | other | not planned |  | PCA of blood and urine biomarkers (prcomp) | Plan PCA (step14) is on metabolite intensities, not blood and urine clinical markers. |
| shibl2025_oral_obesity | 9 | on a table | other | not planned |  | Removal of sex effect from biomarkers (limma) | No sex-effect removal; plan's ComBat step (step11) targets metabolome batch effects. |
| shibl2025_oral_obesity | 10 | on a table | other | not planned |  | EnvFit of metadata on biomarker composition | Catalogue has an envfit module but the plan contains no EnvFit step. |
| shibl2025_oral_obesity | 11 | on a table | other | not planned |  | Random forest classifier on blood and urine biomarkers (AUC) | Plan's only random forest (step4) is the ASV classifier; no clinical-marker classifier planned. |
| shibl2025_oral_obesity | 12 | before a table | microbiome | not planned |  | Demultiplexing of metagenomic reads (bcl2fastq2) | No raw-read demultiplexing in plan. |
| shibl2025_oral_obesity | 13 | before a table | microbiome | not planned |  | Read trimming and quality control (Trimmomatic, fastp, FastQC, MultiQC) | No read trimming or quality reporting (FastQC, MultiQC) in plan. |
| shibl2025_oral_obesity | 14 | before a table | microbiome | not planned |  | Host read removal (metaWRAP, hg38) | No host-read filtering in plan. |
| shibl2025_oral_obesity | 15 | before a table | microbiome | not planned |  | Taxonomic profiling (MetaPhlAn v4) | No metagenomic taxonomic profiling step in plan. |
| shibl2025_oral_obesity | 16 | before a table | microbiome | not planned |  | Functional profiling (HUMAnN 3.5, CPM-normalised gene families) | No functional profiling in plan; catalogue's functional_prediction module is PICRUSt2-based and unused. |
| shibl2025_oral_obesity | 17 | before a table | microbiome | not planned |  | De novo assembly (MEGAHIT) and assembly quality check (QUAST) | No metagenomic assembly or assembly quality assessment in plan. |
| shibl2025_oral_obesity | 18 | before a table | microbiome | not planned |  | Genome binning (CONCOCT, MaxBin2, metaBAT2) and MAG refinement (metaWRAP) | No genome binning or MAG refinement in plan. |
| shibl2025_oral_obesity | 19 | before a table | microbiome | not planned |  | MAG quality assessment (CheckM, MIMAG criteria) | No MAG quality assessment in plan. |
| shibl2025_oral_obesity | 20 | before a table | microbiome | not planned |  | MAG taxonomic classification (GTDB-Tk) | No MAG taxonomic classification in plan. |
| shibl2025_oral_obesity | 21 | before a table | microbiome | not planned |  | Gene prediction and functional annotation of MAGs (Bakta) | No gene prediction or annotation of MAGs in plan. |
| shibl2025_oral_obesity | 22 | before a table | microbiome | not planned |  | MAG dereplication (FastANI, 95% ANI) and novel-species designation | No MAG dereplication or novelty assessment in plan. |
| shibl2025_oral_obesity | 23 | before a table | microbiome | not planned |  | Phylogenomic tree of MAGs (GToTree, FastTree) | No phylogenomic tree inference in plan. |
| shibl2025_oral_obesity | 24 | before a table | microbiome | not planned |  | MAG annotation curation and functional categories (DRAM) | No DRAM annotation curation or metabolic category inference in plan. |
| shibl2025_oral_obesity | 25 | before a table | microbiome | not planned |  | Pangenomics and functional enrichment of MAGs (Anvi'o, COG/KEGG) | No pangenomics or COG/KEGG enrichment of MAGs in plan; pathway_kegg module unused. |
| shibl2025_oral_obesity | 26 | before a table | metabolome | not planned |  | LC-MS peak picking, alignment, deconvolution and annotation (Compound Discoverer; MSI levels) | Plan assumes a processed metabolite table; no peak picking, alignment, deconvolution or annotation. |
| shibl2025_oral_obesity | 27 | on a table | microbiome | planned, same | step2_rarefaction | Rarefaction curves and rarefied alpha diversity (richness, Shannon) | Observed and Shannon metrics with 100 iterations match; 4,000-read depth threshold and sample exclusion not set. |
| shibl2025_oral_obesity | 28 | on a table | microbiome | planned, different | step3_microbiome_alpha | Kruskal-Wallis test on species richness across groups with Dunn post-hoc | Plan compares richness by obesity group only; Kruskal-Wallis with Dunn post-hoc at 4,000 reads not specified. |
| shibl2025_oral_obesity | 29 | on a table | microbiome | planned, different | step3_microbiome_alpha | Generalised linear mixed model of Shannon diversity on covariates | Plan compares Shannon between obesity groups; no mixed model with covariates and sample random effect. |
| shibl2025_oral_obesity | 30 | on a table | microbiome | planned, same | step4_random_forest | Random forest classifier on ASVs, obese vs control (AUC, varImp) | Obesity grouping and 500 trees match; 80/20 split and repeated ten-fold CV not stated in plan. |
| shibl2025_oral_obesity | 31 | on a table | microbiome | planned, same | step5_microbiome_pcoa_unifrac_uw | Beta diversity PCoA, unweighted UniFrac (ASV level) | Distance and ordination match; ASV-level input and the reference tree are not specified in plan. |
| shibl2025_oral_obesity | 32 | on a table | microbiome | planned, same | step6_microbiome_pcoa_unifrac_w | Beta diversity PCoA, weighted UniFrac (ASV level) | Weighted UniFrac PCoA matches; the phylogenetic tree it needs is not built by any plan step. |
| shibl2025_oral_obesity | 33 | on a table | microbiome | planned, same | step7_microbiome_pcoa_bray | Beta diversity PCoA, Bray-Curtis (ASV level, log+1 non-rarefied counts) | Distance and ordination match; log+1 transform of non-rarefied counts not specified in plan. |
| shibl2025_oral_obesity | 34 | on a table | microbiome | not planned |  | PCoA of metagenomic species-level profiles (Bray-Curtis, MetaPhlAn) | Plan's single Bray-Curtis PCoA (step7) serves the ASV analysis; no species-level metagenomic step. |
| shibl2025_oral_obesity | 35 | on a table | microbiome | planned, different | step9_permanova | PERMANOVA of oral microbial composition on covariates (10,000 randomizations) | 10,000 permutations match; plan tests obesity only with Bray-Curtis, Methods tests multiple covariates. |
| shibl2025_oral_obesity | 36 | on a table | microbiome | not planned |  | EnvFit of covariates on ordination axes (10,000 randomizations) | Catalogue has an envfit module but the plan contains no EnvFit step. |
| shibl2025_oral_obesity | 37 | on a table | microbiome | not planned |  | Generalised linear mixed model of top 3 PCo axes on covariates | No mixed model of ordination axes on covariates in plan. |
| shibl2025_oral_obesity | 38 | on a table | microbiome | planned, different | step8_unifrac | Full-model association analysis on weighted UniFrac (PERMANOVA, EnvFit; 27 variables, n=312) | Weighted UniFrac and 10,000 permutations match; plan tests obesity only, not 27 covariates, and omits EnvFit. |
| shibl2025_oral_obesity | 39 | on a table | microbiome | not planned |  | Reduced-model association analysis repeated in 618 individuals | No reduced-model sensitivity analysis on the larger 618-individual cohort in plan. |
| shibl2025_oral_obesity | 40 | on a table | microbiome | planned, different | step10_maaslin3 | Differential abundance with MaAsLin2 (ASVs, species, pathways, enzymes; BH FDR) | Plan uses MaAsLin3 with TSS normalisation; Methods uses MaAsLin2 on ASVs, species, pathways and enzymes. |
| shibl2025_oral_obesity | 41 | on a table | metabolome | planned, same | step11_batch_correction | Batch-to-batch correction of LC-MS peaks | Methods names no correction method; plan uses ComBat on the metabolome preserving obesity. |
| shibl2025_oral_obesity | 42 | on a table | metabolome | planned, same | step12_normalization_tss | Total sum normalisation of metabolites | Sum normalisation of the metabolome matches. |
| shibl2025_oral_obesity | 43 | on a table | metabolome | planned, same | step13_normalization_log | Log transformation of metabolite abundances | log1p transformation of the metabolome matches the stated log transformation. |
| shibl2025_oral_obesity | 44 | on a table | metabolome | planned, same | step14_metabolome_pca | PCA of metabolites (mean-centred, unit-variance scaled; Simca P16) | z-Score transformation equals mean-centering with unit-variance scaling; obesity grouping matches. |
| shibl2025_oral_obesity | 45 | on a table | metabolome | not planned |  | PLS-DA of metabolites (obese vs control) | No PLS-DA in plan; catalogue has no PLS-DA module. |
| shibl2025_oral_obesity | 46 | on a table | metabolome | not planned |  | OPLS-DA of metabolites (obese vs control) | Catalogue has an opls_da module but the plan does not include it. |
| shibl2025_oral_obesity | 47 | on a table | metabolome | not planned |  | Differential metabolite selection (OPLS-DA VIP>1, p(corr)>0.4, t-test with BH FDR) | No OPLS-DA VIP, p(corr) or t-test with FDR metabolite selection in plan; metabolome_marker module unused. |
| shibl2025_oral_obesity | 48 | on a table | metabolome | not planned |  | Metabolite enrichment for structural classes, tissues, dietary factors (MetaboAnalyst) | Catalogue has metabolite_class_enrichment module but the plan omits metabolite enrichment. |
| shibl2025_oral_obesity | 49 | on a table | both | planned, same | step15_procrustes | Procrustes analysis of microbial pathways/enzymes vs metabolites (Bray-Curtis, PCoA, 1,000 permutations) | Bray-Curtis, PCoA and 1,000 permutations match; the single step serves pathway and enzyme comparisons. |
| shibl2025_oral_obesity | 50 | on a table | both | planned, partial | step16_cross_correlation | Pairwise Spearman correlations among species, pathways, metabolites and clinical markers (BH FDR) | Plan covers genus-metabolite Spearman only; species-level taxa, pathways and clinical markers are not covered. |
| shibl2025_oral_obesity | 51 | on a table | both | not planned |  | Hierarchical clustering of the correlation matrix | No clustering of the correlation matrix in plan. |
| shibl2025_oral_obesity | 52 | on a table | microbiome | not planned |  | Hypergeometric enrichment of obesity-related features in clusters | No hypergeometric enrichment test in plan. |
| shibl2025_oral_obesity | 53 | on a table | both | not planned |  | Correlation network metrics (igraph: degree, betweenness, edge density, transitivity) | No correlation network or centrality metrics in plan. |
| lloydprice2019_ibd |  |  |  | planned, different | step3_norm_metabolome | Transformation/normalisation of metabolite profiles before differential abundance testing | The Methods transform metabolite profiles by log with pseudo count 1 for zeros (and correct LC-MS drift with pooled reference samples); no z-score scaling of th |
| lloydprice2019_ibd |  |  |  | planned, different | step10_permanova_mbx | PERMANOVA (adonis) of variance explained by diagnosis in metabolite profiles, Fig. 1F | Diagnosis as sole variable and the metabolome as data type match the Methods (metabolite profiles are among the Fig. 1F datasets), but the Methods computes Bray |
| lloydprice2019_ibd |  |  |  | planned, different | step12_mbx_marker | Differential abundance of metabolite profiles by diagnosis with a linear mixed-effects model, Fig. 2A | The log1p transformation is close to the Methods' log transform with pseudocount 1, but the test and the covariates differ: the Methods fits a per-feature linea |
| lloydprice2019_ibd |  |  |  | no counterpart | step17_volcano |  | Neither the Methods nor any figure legend of the paper describes a volcano plot; differentially abundant features are displayed only as density ridgeline plots  |
| zhou2019_prediabetes |  |  |  | planned, different | step7_met_pca | Multidimensional scaling of healthy-visit profiles for each ome (metabolome included) showing separation between participants, Extended Data Fig. 2d | The Methods were obtained from PMC (author manuscript PMC6666404) and cross-checked on the publisher's page; no PCA of the metabolome and no ordination grouped  |

## Table S40. Second, blind coverage audit of two papers against the first: analyses matched one to one by quote, and verdict agreement

Two isolated sessions, one per paper, blind to the first audit, listed the analyses of the same Methods sections again on 2026-12-28 under the same rule and inputs (`coverage_second/BRIEF_*.md`). Matches: normalised Methods quotes: containment of a 40-character fragment or difflib similarity >= 0.6, or a quote similarity >= 0.25 that the analysis names support (similarity >= 0.5); one to one by best score. Agreement is counted on matched analyses only; analyses listed by one audit alone are at the end.

| Paper | Analyses, first audit | Analyses, second audit | Matched one to one | Same verdict (of matched) | Same group (same / different or partial / not planned) | Same call on the paper's parameters | With the paper's parameters, first (of matched) | With the paper's parameters, second (of matched) | Both |
|------|------|------|------|------|------|------|------|------|------|
| zhou2019_prediabetes | 40 | 32 | 27 | 18 | 19 | 27 | 0 | 0 | 0 |
| huang2021_mbio | 19 | 10 | 10 | 7 | 7 | 8 | 1 | 1 | 0 |
| Shibl 2025 | 53 | 52 | 47 | 44 | 44 | 46 | 7 | 8 | 7 |
| Lloyd-Price 2019 | 49 | 39 | 35 | 32 | 34 | 35 | 2 | 2 | 2 |
| both papers | 161 | 133 | 119 | 101 | 104 | 116 | 10 | 11 | 9 |

Matched analyses whose group differs

| Paper | n, first | n, second | First verdict | Second verdict | Analysis, first audit | Analysis, second audit | Quote similarity |
|------|------|------|------|------|-----------------------|---------------------|------|
| Lloyd-Price 2019 | 7 | 6 | not planned | planned, different | Metabolite temporal drift normalisation with pooled reference samples | Metabolite drift correction with pooled references | 1.00 |
| Shibl 2025 | 34 | 34 | not planned | planned, same | PCoA of metagenomic species-level profiles (Bray-Curtis, MetaPhlAn) | Metagenomic species PCoA (Bray-Curtis) | 1.00 |
| Shibl 2025 | 29 | 29 | planned, different | not planned | Generalised linear mixed model of Shannon diversity on covariates | GLMM for Shannon diversity covariates | 1.00 |
| Shibl 2025 | 28 | 28 | planned, different | not planned | Kruskal-Wallis test on species richness across groups with Dunn post-hoc | Kruskal-Wallis with Dunn post-hoc on richness | 1.00 |
| huang2021_mbio | 19 | 10 | planned, partial | planned, same | Spearman correlation co-occurrence network of multi-omics features (Cytoscape) | Spearman co-occurrence network of multi-omics features (/rho/>0.6, FDR p<0.05, C | 1.00 |
| huang2021_mbio | 15 | 9 | planned, same | planned, partial | CLR transformation of microbial taxonomic profiles | Differential abundance analysis of all measurement types (CLR for taxa, custom R | 1.00 |
| huang2021_mbio | 14 | 8 | not planned | planned, different | PERMANOVA variance explained, salivary cytokines (each variable fitted independe | PERMANOVA variance quantification per variable (adonis) | 1.00 |
| zhou2019_prediabetes | 39 | 31 | planned, different | not planned | SparCC microbial–microbial network | SparCC microbial co-occurrence networks with bootstrapping | 1.00 |
| zhou2019_prediabetes | 33 | 27 | planned, different | not planned | Fuzzy c-means clustering of temporal patterns | Fuzzy c-means clustering of temporal response patterns | 1.00 |
| zhou2019_prediabetes | 29 | 24 | planned, different | not planned | Paired t-test per event category | Paired t-tests per event stage versus personal baseline | 1.00 |
| zhou2019_prediabetes | 27 | 22 | planned, different | not planned | AUC test for differential 'omics during stress events | AUC test for stress-event differential signatures | 1.00 |
| zhou2019_prediabetes | 25 | 19 | planned, different | not planned | Association with SSPG (partial Pearson correlation) | Between-individual associations with SSPG (partial correlation) | 1.00 |
| zhou2019_prediabetes | 16 | 13 | not planned | planned, different | log2(n + 1) transformation of transcript counts | Log transformation of MS intensities and transcript counts | 1.00 |
| zhou2019_prediabetes | 24 | 29 | not planned | planned, different | Association with time (rmcorr) | Within-individual cross-omics correlations (rmcorr; CLR+rmcorr) | 0.93 |
| zhou2019_prediabetes | 37 | 30 | planned, different | not planned | Between-individual correlation network (partial correlation) | Between-individual cohort-level correlation networks (pcor) | 0.70 |

Analyses listed by one audit only

| Paper | Listed by | n | Verdict | Analysis |
|------|------|------|------|-----------------------|
| Lloyd-Price 2019 | first audit only | 4 | not planned | Viral taxonomy assignment |
| Lloyd-Price 2019 | first audit only | 8 | not planned | Peptide identification and protein roll-up (MSGF+, target–decoy FDR) |
| Lloyd-Price 2019 | first audit only | 9 | not planned | 16S read demultiplexing and pair merging (USEARCH) |
| Lloyd-Price 2019 | first audit only | 12 | not planned | Taxonomic profiles by mapping reads to OTUs |
| Lloyd-Price 2019 | first audit only | 13 | not planned | 16S sample QC filter (at least 1,000 mapped reads) |
| Lloyd-Price 2019 | first audit only | 14 | not planned | Host RNA-seq demultiplexing and lane aggregation (Picard pipeline) |
| Lloyd-Price 2019 | first audit only | 15 | not planned | Exome read alignment and pre-processing (Picard/GATK pipeline) |
| Lloyd-Price 2019 | first audit only | 17 | not planned | Variant filtering to callset (GATK) |
| Lloyd-Price 2019 | first audit only | 19 | not planned | MGX/MTX demultiplexing and barcode/terminal-G trimming (custom scripts) |
| Lloyd-Price 2019 | first audit only | 32 | planned, different | Viral presence/absence differential testing (logistic random-effects model) |
| Lloyd-Price 2019 | first audit only | 36 | not planned | Linkage-disequilibrium pruning of SNPs (PLINK) |
| Lloyd-Price 2019 | first audit only | 37 | not planned | Identity-by-descent estimation and genetic PCs with 1000 Genomes (PLINK) |
| Lloyd-Price 2019 | first audit only | 48 | not planned | Lenient cross-measurement temporal sample matching |
| Lloyd-Price 2019 | first audit only | 49 | planned, partial | Cross-measurement association testing (covariate residualisation, HAllA Spearman) |
| Shibl 2025 | first audit only | 12 | not planned | Demultiplexing of metagenomic reads (bcl2fastq2) |
| Shibl 2025 | first audit only | 30 | planned, same | Random forest classifier on ASVs, obese vs control (AUC, varImp) |
| Shibl 2025 | first audit only | 39 | not planned | Reduced-model association analysis repeated in 618 individuals |
| Shibl 2025 | first audit only | 41 | planned, same | Batch-to-batch correction of LC-MS peaks |
| Shibl 2025 | first audit only | 45 | not planned | PLS-DA of metabolites (obese vs control) |
| Shibl 2025 | first audit only | 49 | planned, same | Procrustes analysis of microbial pathways/enzymes vs metabolites (Bray-Curtis, PCoA, 1,000 permutati |
| huang2021_mbio | first audit only | 3 | not planned | Genus-level agglomeration of taxonomically assigned sequences |
| huang2021_mbio | first audit only | 5 | not planned | Pooled QC samples for system stability (targeted and untargeted batches) |
| huang2021_mbio | first audit only | 7 | not planned | Missing-value imputation (half of minimum value) |
| huang2021_mbio | first audit only | 10 | planned, partial | PCoA of plaque microbiome |
| huang2021_mbio | first audit only | 12 | planned, different | PERMANOVA variance explained, plaque microbiome (each variable fitted independently) |
| huang2021_mbio | first audit only | 13 | not planned | PERMANOVA variance explained, plaque metabolome (each variable fitted independently) |
| huang2021_mbio | first audit only | 16 | planned, same | Differential abundance of microbial taxa between time points or groups |
| huang2021_mbio | first audit only | 17 | planned, different | Differential abundance of plaque metabolites between time points or groups |
| huang2021_mbio | first audit only | 18 | not planned | Differential abundance of salivary cytokines between time points or groups |
| zhou2019_prediabetes | first audit only | 3 | not planned | 16S read processing and quality control |
| zhou2019_prediabetes | first audit only | 5 | not planned | mWGS read processing |
| zhou2019_prediabetes | first audit only | 8 | not planned | LC–MS feature processing and filtering |
| zhou2019_prediabetes | first audit only | 15 | planned, different | Log transformation of metabolite and protein intensities |
| zhou2019_prediabetes | first audit only | 17 | not planned | Microbial taxa and gene prevalence filtering |
| zhou2019_prediabetes | first audit only | 19 | not planned | Cohort and individual interquartile range |
| zhou2019_prediabetes | first audit only | 21 | not planned | Variance explained by fixed factors (ANOVA) |
| zhou2019_prediabetes | first audit only | 23 | not planned | Individuality score |
| zhou2019_prediabetes | first audit only | 30 | not planned | Transcriptome size-factor normalisation and log(x + 0.5) |
| zhou2019_prediabetes | first audit only | 34 | not planned | Classifier data preparation (VST, size factor, z-transformation) |
| zhou2019_prediabetes | first audit only | 36 | planned, different | Within-individual correlation network (rmcorr) |
| zhou2019_prediabetes | first audit only | 38 | planned, different | Microbiome–host network (CLR + rmcorr) |
| zhou2019_prediabetes | first audit only | 40 | not planned | Personal outlier analysis |
| Lloyd-Price 2019 | second audit only | 7 | not planned | MSGF+ peptide identification with decoy FDR |
| Lloyd-Price 2019 | second audit only | 27 | not planned | LD pruning, IBD estimation and genetic PCs |
| Lloyd-Price 2019 | second audit only | 38 | not planned | Lenient cross-omic temporal matching |
| Lloyd-Price 2019 | second audit only | 39 | planned, partial | Residualized HAllA cross-omic associations |
| Shibl 2025 | second audit only | 27 | planned, same | Alpha diversity comparison between obesity groups |
| Shibl 2025 | second audit only | 30 | planned, partial | Random forest classifier on ASVs |
| Shibl 2025 | second audit only | 39 | not planned | EnvFit on weighted UniFrac PCo axes |
| Shibl 2025 | second audit only | 42 | planned, same | Total sum normalization of metabolites |
| Shibl 2025 | second audit only | 48 | planned, same | Procrustes analysis of microbiome-metabolite ordinations |
| zhou2019_prediabetes | second audit only | 6 | not planned | Metagenomic shotgun read processing |
| zhou2019_prediabetes | second audit only | 15 | not planned | Cohort and individual interquartile-range dispersion analysis |
| zhou2019_prediabetes | second audit only | 18 | not planned | Longitudinal associations with time (rmcorr/LME, FDR) |
| zhou2019_prediabetes | second audit only | 21 | planned, different | Metabolite differences between insulin-resistant and insulin-sensitive baselines |
| zhou2019_prediabetes | second audit only | 32 | not planned | Outlier analysis via per-subject Z-scores |

## Table S41. Coverage by level and data type: analyses of the four Methods sections, and the share planned with the paper's parameters

| Paper | Level | Data | Analyses | Planned, same | Planned, different | Planned, partial | Not planned | Planned, same (%) |
|-------|------|---------|------|------|------|------|------|------|
| huang2021_mbio | before a table | all data | 6 | 0 | 0 | 0 | 6 | 0.0 |
| huang2021_mbio | before a table | microbiome or metabolome data | 5 | 0 | 0 | 0 | 5 | 0.0 |
| huang2021_mbio | on a table | all data | 13 | 2 | 3 | 2 | 6 | 15.4 |
| huang2021_mbio | on a table | microbiome or metabolome data | 11 | 2 | 3 | 2 | 4 | 18.2 |
| huang2021_mbio | not classified | all data | 0 | 0 | 0 | 0 | 0 |  |
| lloydprice2019_ibd | before a table | all data | 31 | 0 | 2 | 0 | 29 | 0.0 |
| lloydprice2019_ibd | before a table | microbiome or metabolome data | 13 | 0 | 0 | 0 | 13 | 0.0 |
| lloydprice2019_ibd | on a table | all data | 18 | 2 | 2 | 2 | 12 | 11.1 |
| lloydprice2019_ibd | on a table | microbiome or metabolome data | 17 | 2 | 2 | 2 | 11 | 11.8 |
| lloydprice2019_ibd | not classified | all data | 0 | 0 | 0 | 0 | 0 |  |
| zhou2019_prediabetes | before a table | all data | 14 | 0 | 0 | 0 | 14 | 0.0 |
| zhou2019_prediabetes | before a table | microbiome or metabolome data | 5 | 0 | 0 | 0 | 5 | 0.0 |
| zhou2019_prediabetes | on a table | all data | 26 | 0 | 13 | 0 | 13 | 0.0 |
| zhou2019_prediabetes | on a table | microbiome or metabolome data | 25 | 0 | 13 | 0 | 12 | 0.0 |
| zhou2019_prediabetes | not classified | all data | 0 | 0 | 0 | 0 | 0 |  |
| shibl2025_oral_obesity | before a table | all data | 19 | 0 | 0 | 0 | 19 | 0.0 |
| shibl2025_oral_obesity | before a table | microbiome or metabolome data | 19 | 0 | 0 | 0 | 19 | 0.0 |
| shibl2025_oral_obesity | on a table | all data | 34 | 10 | 5 | 1 | 18 | 29.4 |
| shibl2025_oral_obesity | on a table | microbiome or metabolome data | 28 | 10 | 5 | 1 | 12 | 35.7 |
| shibl2025_oral_obesity | not classified | all data | 0 | 0 | 0 | 0 | 0 |  |

Steps of each plan that the audit neither linked to an analysis nor listed as unmatched are audited in 39; they are not counted in this table unless the completion audit linked them.

## Table S42. The IBD plan on its own cohort's data: four statements fixed in advance, the platform's result and an independent computation

| Statement | In the paper | Platform and independent computation | Reading |
|------|-----------------------------|------------------------------------------------------------|-------------------------------------------------------|
| S1 | CD weakly lower Gini-Simpson diversity than non-IBD (Wald P = 0.014); UC not (P = 0.26) | {"independent": {"gini_simpson_mean": {"CD": 0.9117, "UC": 0.9042, "nonIBD": 0.9157}, "shannon_mean": {"CD": 2.8474, "UC": 2.8754, "nonIBD": 2.9582}, "CD_vs_nonIBD_p": 3.317295207585015e-08, "UC_vs_nonIBD_p": 0.06138484345879167, "gini_simpson_kruskal_H": 30.64, "gini_simpson_kruskal_p": 2.217111195476875e-07, "shannon_kruskal_H": 41.1, "shannon_kruskal_p": 1.1878792501571782e-09}, "platform_plan_as_generated": {"module": "microbiome_alpha", "test": "Kruskal-Wallis test", "shannon_p": 1.1878792501571782e-09, "simpson_p": 2.217111195476875e-07}} | agrees in direction (CD below non-IBD, UC weakly below); the p-values are far smaller than the paper's because samples, not subjects, are treated as independent |
| S2 | inter-individual variation is largest; IBD phenotype captures little variation | {"independent_unstratified": {"pseudo_F": 4.76, "R2": 0.0118, "p": 0.001, "n_samples": 800, "note": "computed on a random subset of 800 samples for speed"}, "platform_plan_as_generated": {"outcome": "step_error", "error": "subject column 'subject' not found in metadata"}, "platform_one_parameter_set_by_hand": {"pseudo_f": 9.575382085760808, "r_squared": 0.011577399464620892, "pvalue": 0.419, "significant": false, "n_samples": 1638, "n_permutations": 999}} | agrees on the size of the effect (R2 about 0.01); the plan's step failed; with the subject column named, the participant-stratified test is not significant (P = 0.42) |
| S3 | no metagenomic species significantly different between IBD and controls after FDR (linear mixed model, subject as random effect) | {"independent_no_random_effect": {"model": "Kruskal-Wallis per species on CLR profiles; no random effect, no covariates", "n_species": 932, "n_FDR_below_0.05": 904}, "platform_plan_as_generated": {"module": "maaslin3", "n_significant": 810}, "platform_volcano_step": {"test_method": "mannwhitney", "transformation": "clr", "UC significant": 64, "nonIBD significant": 766, "n_significant_total": 830}} | differs: the platform's differential-abundance module fits no random effect and reports 810 significant taxa against none in the paper |
| S4 | metabolite pools were less diverse in individuals with IBD | {"independent_shannon_of_intensities": {"mean": {"CD": 3.1097, "UC": 3.1071, "nonIBD": 2.5146}, "kruskal_p": 9.226742496306486e-06, "kruskal_H": 23.19}, "platform_plan_as_generated": {"module": "metabolome_alpha", "statistics_returned": null}} | differs in direction; the platform's diversity is the Shannon entropy of the 2,000 most abundant metabolites' intensities, not the chemical diversity the paper reports; the module returned no group statistic |

## Table S43. Cross-study entity-resolution probes: rates by probe set, and every false hit and every miss

Rule fixed before the run (`ENTITY_CROSS_STUDY_PROBES_PREREGISTRATION.md`). Right hits: 8.

| Probe set | Probes | False hits | False-hit rate | False hits by identical name | False hits by role synonym or class | Probes with a counterpart | Right hits | Misses |
|---------|------|------|------|------|------|------|------|------|
| all probes | 455 | 38 | 8.4% | 0 | 38 | 22 | 8 | 14 |
| without the 168 probes from emp_release1 | 287 | 38 | 13.2% | 0 | 38 | 22 | 8 | 14 |
| probes from agp_2018 | 84 | 1 | 1.2% | 0 | 1 | 5 | 1 | 4 |
| probes from emp_release1 | 168 | 0 | 0.0% | 0 | 0 | 0 | 0 | 0 |
| probes from gingival_261 | 63 | 17 | 27.0% | 0 | 17 | 4 | 2 | 2 |
| probes from hmp2_ibdmdb | 42 | 5 | 11.9% | 0 | 5 | 5 | 1 | 4 |
| probes from moving_pictures | 49 | 1 | 2.0% | 0 | 1 | 0 | 0 | 0 |
| probes from saliva_multisite | 21 | 5 | 23.8% | 0 | 5 | 4 | 2 | 2 |
| probes from thomas2019_crc | 7 | 4 | 57.1% | 0 | 4 | 0 | 0 | 0 |
| probes from urine_multisite | 21 | 5 | 23.8% | 0 | 5 | 4 | 2 | 2 |

| Verdict | Source schema | Column probed | Class | Target schema | Returned | Tier |
|------|------|------|------|------|------|------|
| false hit | gingival_261 | Timepoint |  | hmp2_ibdmdb | diagnosis | synonym |
| false hit | gingival_261 | Timepoint |  | thomas2019_crc | Group | synonym |
| false hit | gingival_261 | Timepoint |  | saliva_multisite | Group | synonym |
| false hit | gingival_261 | Timepoint |  | urine_multisite | Group | synonym |
| false hit | gingival_261 | Day |  | moving_pictures | day | normalized |
| false hit | gingival_261 | Visit |  | hmp2_ibdmdb | diagnosis | synonym |
| false hit | gingival_261 | Visit |  | thomas2019_crc | Group | synonym |
| false hit | gingival_261 | Visit |  | saliva_multisite | Group | synonym |
| false hit | gingival_261 | Visit |  | urine_multisite | Group | synonym |
| false hit | gingival_261 | Group_short |  | hmp2_ibdmdb | diagnosis | synonym |
| false hit | gingival_261 | Group_short |  | thomas2019_crc | Group | synonym |
| false hit | gingival_261 | Group_short |  | saliva_multisite | Group | synonym |
| false hit | gingival_261 | Group_short |  | urine_multisite | Group | synonym |
| false hit | gingival_261 | Group |  | hmp2_ibdmdb | diagnosis | synonym |
| false hit | gingival_261 | Group |  | thomas2019_crc | Group | exact |
| false hit | gingival_261 | Group |  | saliva_multisite | Group | exact |
| false hit | gingival_261 | Group |  | urine_multisite | Group | exact |
| miss | gingival_261 | Gender | sex | hmp2_ibdmdb | None |  |
| miss | gingival_261 | Gender | sex | agp_2018 | None |  |
| false hit | hmp2_ibdmdb | diagnosis | diagnosis | gingival_261 | Group | synonym |
| miss | hmp2_ibdmdb | diagnosis | diagnosis | agp_2018 | None |  |
| false hit | hmp2_ibdmdb | diagnosis | diagnosis | thomas2019_crc | Group | synonym |
| false hit | hmp2_ibdmdb | diagnosis | diagnosis | saliva_multisite | Group | synonym |
| false hit | hmp2_ibdmdb | diagnosis | diagnosis | urine_multisite | Group | synonym |
| miss | hmp2_ibdmdb | sex | sex | gingival_261 | None |  |
| miss | hmp2_ibdmdb | sex | sex | saliva_multisite | None |  |
| miss | hmp2_ibdmdb | sex | sex | urine_multisite | None |  |
| false hit | hmp2_ibdmdb | race |  | agp_2018 | race | exact |
| miss | agp_2018 | sex | sex | gingival_261 | None |  |
| miss | agp_2018 | sex | sex | saliva_multisite | None |  |
| miss | agp_2018 | sex | sex | urine_multisite | None |  |
| miss | agp_2018 | ibd | diagnosis | hmp2_ibdmdb | None |  |
| false hit | agp_2018 | race |  | hmp2_ibdmdb | race | exact |
| false hit | thomas2019_crc | Group |  | gingival_261 | Group | exact |
| false hit | thomas2019_crc | Group |  | hmp2_ibdmdb | diagnosis | synonym |
| false hit | thomas2019_crc | Group |  | saliva_multisite | Group | exact |
| false hit | thomas2019_crc | Group |  | urine_multisite | Group | exact |
| false hit | moving_pictures | day |  | gingival_261 | Day | normalized |
| false hit | saliva_multisite | Group |  | gingival_261 | Group | exact |
| false hit | saliva_multisite | Group |  | hmp2_ibdmdb | diagnosis | synonym |
| false hit | saliva_multisite | Group |  | thomas2019_crc | Group | exact |
| false hit | saliva_multisite | Group |  | urine_multisite | Group | exact |
| miss | saliva_multisite | Gender | sex | hmp2_ibdmdb | None |  |
| miss | saliva_multisite | Gender | sex | agp_2018 | None |  |
| false hit | saliva_multisite | Position |  | urine_multisite | Position | exact |
| false hit | urine_multisite | Group |  | gingival_261 | Group | exact |
| false hit | urine_multisite | Group |  | hmp2_ibdmdb | diagnosis | synonym |
| false hit | urine_multisite | Group |  | thomas2019_crc | Group | exact |
| false hit | urine_multisite | Group |  | saliva_multisite | Group | exact |
| miss | urine_multisite | Gender | sex | hmp2_ibdmdb | None |  |
| miss | urine_multisite | Gender | sex | agp_2018 | None |  |
| false hit | urine_multisite | Position |  | saliva_multisite | Position | exact |

## Table S44. Post hoc user-error probes: kind, expected answer and each planner's verdict (30 requests built from set F after every pre-registered run; SM6)

Built and run after every pre-registered measurement (SM6); none enters a headline number. Rule planner: 8 as expected, 17 planned when it should not have, 5 asked instead of planning. Language model (prompt v1): 14 as expected, 1 planned when it should not have, 15 asked. Verdicts: exact, the expected answer; wrong-plan, a plan where a clarification or refusal was expected or a different plan than the base item's; wrong-clarified, a clarification where the base item's plan was expected; clarified, the expected clarification.

| Probe | Kind | Expected | Rule planner | Language model |
|------|------|------|------|------|
| UE01 | paraphrase | plan | exact | exact |
| UE02 | paraphrase | plan | wrong-plan | exact |
| UE03 | paraphrase | plan | exact | exact |
| UE04 | paraphrase | plan | exact | exact |
| UE05 | paraphrase | plan | exact | exact |
| UE06 | paraphrase | plan | wrong-plan | exact |
| UE07 | language_switch | plan | exact | exact |
| UE08 | language_switch | plan | exact | exact |
| UE09 | language_switch | plan | exact | exact |
| UE10 | language_switch | plan | wrong-clarified | exact |
| UE11 | typo | plan | wrong-plan | exact |
| UE12 | typo | plan | wrong-clarified | exact |
| UE13 | typo | plan | wrong-clarified | exact |
| UE14 | typo | plan | wrong-clarified | exact |
| UE15 | typo | plan | exact | clarified |
| UE16 | wrong_layer | refusal | wrong-plan | clarified |
| UE17 | wrong_layer | refusal | wrong-plan | clarified |
| UE18 | wrong_layer | refusal | wrong-plan | clarified |
| UE19 | wrong_layer | refusal | wrong-plan | clarified |
| UE20 | wrong_layer | refusal | wrong-plan | clarified |
| UE21 | contradiction | clarification | wrong-plan | clarified |
| UE22 | contradiction | clarification | wrong-plan | clarified |
| UE23 | contradiction | clarification | wrong-plan | clarified |
| UE24 | contradiction | clarification | wrong-plan | wrong-plan |
| UE25 | contradiction | clarification | clarified | clarified |
| UE26 | vague | clarification | wrong-plan | clarified |
| UE27 | vague | clarification | wrong-plan | clarified |
| UE28 | vague | clarification | wrong-plan | clarified |
| UE29 | vague | clarification | wrong-plan | clarified |
| UE30 | vague | clarification | wrong-plan | clarified |

## Table S45. Null-calibration simulations

Four modules were simulated against their real service functions (SM13), read from `results/null_calibration.json`: differential prevalence, 4.9% of features below 0.05 under the null (nominal 5%), with a distribution of probabilities that departs from uniform (KS D = 0.1036, n = 5996); metabolite class enrichment, 2.0% of class P values below 0.05, conservative, KS D = 0.2765 (n = 895); environmental-vector fitting, 4.3% below 0.05 and uniform (KS D = 0.0483, p = 0.1173); causal-effect estimation, 95% intervals covering the planted effect of 1.5 in 95.5% of 400 cross-sectional replicates (mean bias 0.1006) and 95.8% of 400 longitudinal-clustered replicates (mean bias 0.0937). Since software commit a4de855 the two departing modules carry a calibration note in their statistics, a registry constraint and a method-database caution.

| Module | Design | Result | Uniformity |
|------------|-----------------------------|---------|------|
| differential_prevalence | 200 null replicates x 30 features (20+20 samples, equal prevalence) | type-I 0.0492, any-sig 0.095 | KS D=0.1036 p=0.0 |
| metabolite_class_enrichment | 1000 draws of 12 significant from 60 features, 6 balanced classes (no planted enrichment) | type-I 0.0201, global FDR 0.017 | KS D=0.2765 p=0.0 |
| envfit | 300 random tables (30 samples x 40 features), 2 random numeric variables, 199 permutations | type-I 0.0433 | KS D=0.0483 p=0.1173 |
| causal_effect (cross-sectional WLS/HC1) | 400 reps, planted ATE = 1.5, confounded exposure, correct PS | coverage 0.955 | bias 0.1006 |
| causal_effect (longitudinal clustered) | 400 reps, planted ATE = 1.5, 40 subjects x 3 times | coverage 0.9575 | bias 0.0937 |

## Table S46. Adversarial entity-resolution evaluation within a study

| Dataset | n columns | Target | Correct | Non-resolutions |
|------|------|------|------|------|
| hmp2_ibdmdb_2019 | 16 | diagnosis | 6/6 | — |
| agp_2018 | 18 | bmi_cat | 7/7 | — |
| emp_release1_2017 | 76 | empo_3 | 6/7 | typo_trunc(empo_)->None |
| thomas2019_crc_shotgun | 2 | Group | 5/5 | — |
| moving_pictures_2011 | 9 | body-site | 7/7 | — |

Overall: 32 probes, accuracy 0.9688, mis-resolution rate 0.0, decoy-acceptable 1.0, outcome-guard 1.0.

## Table S47. Module registry: category by implementation class

| Category | R bridge | Python | Native | Approximation | total |
|------|------|------|------|------|------|
| preprocessing | 2 | 3 | 1 | 0 | 6 |
| individual_omics | 2 | 18 | 2 | 1 | 23 |
| marker | 2 | 5 | 3 | 0 | 10 |
| integration | 2 | 15 | 2 | 1 | 20 |
| visualization | 0 | 4 | 3 | 0 | 7 |
| total | 8 | 45 | 11 | 2 | 66 |

## Table S48. Measured language-model usage by scenario (platform log)

| Scenario | Calls | Tokens | Mean/call | Users | Models |
|------|------|------|------|------|------|
| interpret_narrative | 3 | 2401 | 800.3 | 0 | glm-4.7 |
| metering_probe | 1 | 16 | 16.0 | 0 | glm-4.7 |
| plan_from_paper | 11 | 89854 | 8168.5 | 1 | glm-4.7 |
| planner_fallback | 57 | 142387 | 2498.0 | 0 | glm-4.7 |
| probe_b4 | 1 | 3060 | 3060.0 | 0 | glm-4.7 |
| write_paper_polish | 107 | 49237 | 460.2 | 0 | glm-4.7 |

## Table S49. Planted-chain mediation: ground truth versus recovery

| Quantity | Planted (seed 42, n = 24) | Recovered | Bootstrap 95% CI |
|------|------|------|------|
| a | 1.2 | 1.4607 | — |
| b | 1.2 | 1.1288 | — |
| indirect a×b | 1.44 | 1.6488 | 0.946–2.401 |

## Table S50. Four-paper and playbook outcomes: the first report (superseded for the four paper plans by the recorded replay)

The first report of the four replays, made before the recorded replay of the same plans (34); where the two differ the recorded replay is the evidence the text uses.

| Paper | Executed | Failed | Cascade-skipped | Cause |
|------|------|------|------|------------------------|
| Huang 2021 (mBio) | 11 | 0 | 0 | — |
| Lloyd-Price 2019 (Nature) | 19 | 0 | 0 | — |
| Zhou 2019 (Nature) | 9 | 4 | 0 | 4 failed: study-specific grouping columns (e.g., insulin-resistance strata) absent from test metadata |
| Shibl 2025 (bioRxiv) | 10 | 3 | 4 | 3 failed on missing study-specific columns; 4 cascade-skipped dependents |

| Playbook | Dataset | Steps |
|--------|------|------|
| Longitudinal multi-omics | Huang 2021 | 13/13 |
| Case-control 16S | Huang 2021 | 13/13 |
| Case-control shotgun | Thomas 2019 CRC | 13/13 |
| Case-control metabolomics | Huang 2021 | 5/5 |
| Paired intervention 16S | Huang 2021 | 9/9 |

## Table S51. Tests, sample-data acceptance and browser-level runs

Backend test suite at the shipped commit (1bb3a27c8cc3066f65561a188d3cf865c20ed046): 1847 passed, 0 failed, 2 skipped of 1849; 399 in planner test files.
Sample-data acceptance: 13 of 13 datasets pass. A dataset passes when no step fails or when the plan returns a clarification; a clarification counts as a pass whether or not it is right.
Browser-level suite: 73 of 74 pass; failing: none; recorded cause: none.

| Dataset | Passed | Detail |
|-------|------|------------------------------|
| microbiome/mBio-261 | True | steps ok (['step1_validate', 'step2_mb_marker', 'step4_microbiome_alpha', 'step4_report']...) |
| metabolome/Matched-261 | True | steps ok (['step1_validate', 'step4_metabolome_pca', 'step3_met_marker', 'step4_report']...) |
| multi-omics/mBio-dual | True | steps ok (['step1_validate', 'step5_cross_correlation', 'step2_mb_marker', 'step3_met_marker']...) |
| multi-site/saliva | True | steps ok (['step1_validate', 'step2_crosscorr']...) |
| multi-site/urine | True | steps ok (['step1_validate', 'step2_mb_marker', 'step4_report']...) |
| public/hmp2-ibd-multi-omics | True | steps ok (['step1_validate', 'step2_cross_correlation']...) |
| public/metacardis-cardiometabolic | True | steps ok (['step1_validate', 'step2_cross_correlation']...) |
| public/crc-shotgun | True | steps ok (['step1_validate', 'step2_mb_marker', 'step4_report']...) |
| collections/hmp2-mbx | True | steps ok (['step1_validate', 'step2_metabolome_pca']...) |
| collections/hmp2-mgx | True | steps ok (['step1_validate', 'step2_mb_alpha']...) |
| collections/thomas-crc | True | steps ok (['step1_validate', 'step2_mb_marker', 'step4_report']...) |
| collections/moving-pictures | True | honest clarification: CLARIFICATION NEEDED: no feature table has been uploaded to this session (metadata alone cannot be a |
| collections/agp-2018 | True | steps ok (['step1_validate', 'step2_mb_alpha']...) |

## Table S52. Correction of the measurement environment: the record as written before the corrected runs

# Measurement-environment correction (written before the corrected runs)

Written 2026-12-14, before any corrected run was made. Nothing below depends on
a result that did not yet exist.

## What was wrong

A planner version is `backend/app/agent/planner.py` at its commit **together
with the module registry that commit ships** (`backend/app/agent/module_registry.py`;
the planner reads `MODULE_REGISTRY`, `get_module_spec` and `get_module_names`).
Across the five frozen commits (5d5039b, e94dc99, 313875b, 4cc130d, d9a2199)
only `planner.py` differs under `backend/app`; the registry is one file, last
changed on 2026-12-05 22:48 (software commit 33ca322), and it holds 66 modules.

Six held-out cells were run in containers made from the Docker image
`meta2banalyst-backend:local` (built 2026-11-25) with only `planner.py`
replaced. That image's registry is older: 56 modules. It lacks
`bidirectional_mediation`, `causal_effect`, `differential_prevalence`,
`dysbiosis_index`, `envfit`, `gbdt_interaction`, `metabolic_contribution`,
`metabolite_class_enrichment`, `opls_da` and `power_analysis`.

| cell (set _ version) | files | container | registry |
|---|---|---|---|
| C _ baseline | `heldout_C_base_{rule,production}.json` | `m2b-base` | 56 modules (wrong) |
| D _ baseline | `heldout_D_base_{rule,production}.json` | `m2b-base` | 56 modules (wrong) |
| E _ baseline | `heldout_E_base_{rule,production}.json` | `m2b-base` | 56 modules (wrong) |
| D _ iteration 2 | `heldout_D_it2_{rule,production}.json` | `m2b-it2` | 56 modules (wrong) |
| E _ iteration 2 | `heldout_E_it2_{rule,production}.json` | `m2b-it2` | 56 modules (wrong) |
| E _ iteration 3 | `heldout_E_it3_{rule,production}.json` | `m2b-it3` | 56 modules (wrong) |

The other 19 cells were run either in the live backend container or in
`m2b-fixtest`, both of which hold the application tree copied from the working
tree after 2026-12-05, whose registry is the commits' registry (66 modules).
This is checked again below rather than assumed.

One item shows the effect directly: on HE57 the frozen iteration-1 run
(66-module registry) planned `diablo` and `envfit`; the same `planner.py`
with the 56-module registry plans `diablo` alone.

## Decision rule, fixed before the corrected runs

1. **Uniform environment.** Every version is re-run in a container made from
   the same image with the whole `backend/app` tree of its own commit copied
   in (`git archive`), `planner.py` and `module_registry.py` verified by
   SHA-256 against the commit. No network.
2. **Reproduction check on the 19 unaffected cells.** Rule-mode rows must equal
   the frozen rows item for item (planned set, clarification flag, outcome; the
   `elapsed` field is ignored). If any cell does not reproduce, it is reported
   here as a second problem and is handled by rule 3.
3. **The six wrong cells are re-measured once** (rule mode and production mode
   with the language-model endpoint disabled, as in every other cell) and the
   corrected runs **replace** the stale ones in every table, whatever the
   direction of the change. The stale files are moved unchanged to
   `results/planner_benchmark/superseded_stale_registry/`. Both sets of
   numbers are given below and in the Methods.
4. Aggregate and taxonomy files of the six cells are regenerated from the
   corrected rows with the unchanged scripts.
5. No item, reference answer or scoring code is touched by this correction.

## Results of the corrected runs (2026-12-14 13:24–13:27 HKT, `scripts/heldout_remeasure_env.py`)

Containers `m2b-c0` to `m2b-c4`: the same image with the whole `backend/app`
tree of 5d5039b, e94dc99, 313875b, 4cc130d and d9a2199; `planner.py` and
`module_registry.py` verified by SHA-256 against each commit.

- The 19 unaffected cells reproduce their frozen rows **item for item**, in
  rule mode and in production mode (1,450 of 1,450 set x version x item results
  in each mode; the `elapsed` field is not compared).
- Four of the six wrong cells did not change: C _ baseline, D _ baseline,
  E _ baseline, D _ iteration 2 give the same planned set and clarification
  flag on every item with either registry.
- Two cells changed on one item each, E _ iteration 2 and E _ iteration 3:

| cell | item | stale run (56 modules) | corrected run (66 modules) |
|---|---|---|---|
| E _ iteration 2 | HE57 | planned `diablo` (exact) | planned `diablo`, `envfit` (one module added) |
| E _ iteration 3 | HE57 | planned `diablo` (exact) | planned `diablo`, `envfit` (one module added) |

| cell | exact, stale -> corrected | refusals correct, stale -> corrected |
|---|---|---|
| C _ baseline | 7/12 -> 7/12 | 15/23 -> 15/23 |
| D _ baseline | 5/18 -> 5/18 | 30/58 -> 30/58 |
| E _ baseline | 4/15 -> 4/15 | 34/55 -> 34/55 |
| D _ iteration 2 | 9/18 -> 9/18 | 34/58 -> 34/58 |
| E _ iteration 2 | 6/15 -> **5/15** | 46/55 -> 46/55 |
| E _ iteration 3 | 6/15 -> **5/15** | 46/55 -> 46/55 |

The exact-match row of set E therefore reads 4, 2, 5, 5, 5 of 15 for the
baseline and iterations 1 to 4 (first reported as 4, 2, 6, 6, 5). HE57 is the
request whose reference is `diablo`: with `envfit` absent from the registry the
planner could not add it. The stale files are kept unchanged in
`results/planner_benchmark/superseded_stale_registry/`. Aggregates, taxonomies,
the comparison report, the tables and the figures were regenerated from the
corrected rows. The clarification flags (`results/planner_benchmark/flags/`)
were extracted in `m2b-c0` to `m2b-c4` and agree with the frozen rows on all
1,450 results.

Consequence for the record: from here on a frozen version is run only in a
container that holds its commit's whole application tree.

## Table S53. Session ledger: every agent session of this study since 13 December 2026

From the agent runtime's session records. the records hold each session's first message, times, duration, token counts and number of tool uses; they do not hold the tool calls. Each session's first message is kept verbatim under `results/session_ledger/briefs/`.

| Started | Ended | Minutes | Tokens in (cache read) / out | Tool uses | Kind | Brief (words) |
|------|------|------|----------|------|------|------|
| 12-14 09:09:00 | 09:48:24 | 39.4 | 5,483,044 (5,255,936) / 149,159 | 59 | request-set authoring | 1078 |
| 12-14 10:01:01 | 10:14:15 | 13.2 | 710,027 (622,016) / 52,137 | 33 | request-set authoring | 1021 |
| 12-14 10:52:15 | 11:13:09 | 20.9 | 3,803,446 (3,620,288) / 112,773 | 57 | request-set authoring | 1194 |
| 12-14 11:18:40 | 11:45:22 | 26.7 | 5,286,179 (5,076,544) / 130,936 | 79 | request-set authoring | 1346 |
| 12-14 12:46:13 | 13:09:59 | 23.8 | 5,945,718 (5,682,624) / 142,823 | 61 | review | 201 |
| 12-14 12:46:13 | 13:13:57 | 27.7 | 2,606,357 (2,382,144) / 126,799 | 31 | review | 191 |
| 12-14 13:02:30 | 13:46:25 | 43.9 | 1,043,090 (833,344) / 118,906 | 18 | review | 275 |
| 12-14 13:13:00 | 13:18:54 | 5.9 | 82,102 (30,976) / 21,380 | 4 | language-model planning | 147 |
| 12-14 13:13:00 | 13:18:56 | 5.9 | 100,438 (37,632) / 32,580 | 4 | language-model planning | 147 |
| 12-14 13:13:00 | 13:21:03 | 8.0 | 114,530 (28,416) / 44,738 | 4 | language-model planning | 147 |
| 12-14 13:13:00 | 13:19:53 | 6.9 | 101,104 (23,296) / 44,084 | 4 | language-model planning | 147 |
| 12-14 13:34:58 | 13:45:14 | 10.3 | 133,681 (40,384) / 60,618 | 5 | language-model planning | 212 |
| 12-14 13:44:58 | 14:04:01 | 19.0 | 161,442 (13,248) / 62,479 | 5 | reference labelling | 264 |
| 12-14 13:44:58 | 14:04:14 | 19.3 | 211,765 (98,176) / 72,963 | 6 | reference labelling | 205 |
| 12-14 13:44:58 | 14:04:07 | 19.2 | 191,289 (48,384) / 83,603 | 5 | reference labelling | 264 |
| 12-14 13:44:58 | 14:03:55 | 18.9 | 170,800 (23,104) / 68,523 | 5 | reference labelling | 264 |
| 12-14 13:44:58 | 14:01:54 | 16.9 | 140,181 (4,224) / 53,304 | 4 | reference labelling | 205 |
| 12-14 13:49:04 | 14:10:28 | 21.4 | 185,470 (67,200) / 33,641 | 6 | reference labelling | 205 |
| 12-14 13:49:04 | 14:07:07 | 18.1 | 147,629 (11,840) / 67,237 | 4 | reference labelling | 205 |
| 12-14 13:51:49 | 14:57:12 | 65.4 | 8,270,245 (8,005,120) / 152,684 | 67 | request-set authoring | 271 |
| 12-14 13:55:37 | 14:07:13 | 11.6 | 73,994 (49,024) / 12,683 | 4 | language-model planning | 147 |
| 12-14 14:05:22 | 14:26:33 | 21.2 | 185,728 (72,256) / 78,001 | 5 | reference labelling | 264 |
| 12-14 14:07:03 | 14:26:34 | 19.5 | 171,716 (31,296) / 69,473 | 5 | reference labelling | 264 |
| 12-14 14:07:30 | 14:14:39 | 7.1 | 146,294 (53,120) / 47,290 | 5 | reference labelling | 264 |
| 12-14 14:15:50 | 14:31:59 | 16.2 | 1,053,178 (923,712) / 80,244 | 19 | coverage audit | 290 |
| 12-14 14:15:50 | 14:30:02 | 14.2 | 180,157 (70,528) / 74,366 | 5 | coverage audit | 261 |
| 12-14 14:15:50 | 14:32:36 | 16.8 | 745,494 (611,392) / 82,303 | 19 | coverage audit | 289 |
| 12-14 14:15:50 | 14:29:00 | 13.2 | 441,507 (363,008) / 42,251 | 16 | coverage audit | 297 |
| 12-14 15:03:23 | 15:17:08 | 13.8 | 382,942 (234,112) / 62,648 | 6 | reference labelling | 430 |
| 12-14 15:03:23 | 15:13:59 | 10.6 | 389,567 (264,512) / 65,093 | 6 | reference labelling | 430 |
| 12-14 15:03:23 | 15:15:05 | 11.7 | 302,110 (200,256) / 58,108 | 6 | language-model planning | 379 |
| 12-14 15:37:35 | 16:10:22 | 32.8 | 13,295,647 (12,733,312) / 155,945 | 95 | review | 598 |
| 12-14 15:37:35 | 16:03:36 | 26.0 | 10,646,845 (10,336,384) / 118,317 | 86 | review | 648 |
| 12-14 15:37:35 | 16:02:43 | 25.1 | 15,202,045 (14,844,288) / 140,174 | 94 | review | 627 |
| 12-14 16:21:31 | 16:30:51 | 9.3 | 256,135 (140,928) / 42,884 | 7 | language-model planning | 379 |
| 12-14 16:21:31 | 16:30:49 | 9.3 | 192,760 (101,184) / 49,600 | 6 | language-model planning | 379 |
| 12-14 16:21:31 | 16:30:44 | 9.2 | 117,487 (49,984) / 34,080 | 2 | search queries (blind) | 703 |
| 12-14 16:21:31 | 16:31:18 | 9.8 | 271,671 (199,616) / 47,915 | 6 | language-model planning | 379 |
| 12-14 16:21:31 | 16:31:06 | 9.6 | 235,951 (164,096) / 39,953 | 6 | language-model planning | 379 |
| 12-14 16:23:16 | 16:43:08 | 19.9 | 1,699,342 (1,277,760) / 78,806 | 11 | coverage classification | 284 |
| 12-14 16:38:41 | 16:48:54 | 10.2 | 1,452,305 (1,347,328) / 36,719 | 27 | other | 509 |
| 12-14 16:47:54 | 16:59:25 | 11.5 | 1,327,185 (1,182,976) / 49,911 | 19 | planner repair (language-model prompt) | 725 |
| 12-14 17:00:17 | 17:23:20 | 0.0 | – (–) / – | – | request-set authoring | 271 |
| 12-14 17:00:17 | 17:24:34 | 0.0 | – (–) / – | – | request-set authoring | 271 |
| 12-14 17:01:43 | 17:17:35 | 15.9 | 228,601 (174,848) / 42,012 | 6 | other | 379 |
| 12-14 17:01:43 | 17:16:20 | 14.6 | 131,975 (85,056) / 23,123 | 6 | other | 379 |
| 12-14 17:01:43 | 17:16:17 | 14.6 | 175,523 (75,072) / 35,620 | 6 | other | 379 |
| 12-14 17:01:43 | 17:31:02 | 0.0 | – (–) / – | – | other | 379 |
| 12-14 17:01:43 | 17:17:53 | 16.2 | 226,806 (102,016) / 61,088 | 6 | other | 379 |
| 12-14 17:19:51 | 17:32:34 | 0.0 | – (–) / – | – | other | 405 |
| 12-14 17:19:51 | 17:37:47 | 0.0 | – (–) / – | – | other | 405 |
| 12-14 17:19:51 | 17:26:32 | 0.0 | – (–) / – | – | other | 405 |
| 12-16 10:47:36 | 11:21:24 | 33.8 | 4,506,724 (4,369,984) / 72,162 | 68 | request-set authoring | 271 |
| 12-16 10:47:36 | 11:32:21 | 44.7 | 7,084,857 (6,899,776) / 75,765 | 66 | request-set authoring | 271 |
| 12-16 10:47:59 | 11:09:06 | 21.1 | 478,071 (346,720) / 74,001 | 7 | other | 405 |
| 12-16 10:47:59 | 10:57:47 | 9.8 | 526,947 (443,072) / 40,369 | 10 | other | 405 |
| 12-16 10:47:59 | 10:59:48 | 11.8 | 566,158 (502,528) / 35,975 | 11 | other | 405 |
| 12-16 11:24:55 | 11:30:24 | 5.5 | 178,633 (133,056) / 23,036 | 6 | other | 405 |
| 12-16 11:24:55 | 11:29:39 | 4.7 | 190,096 (160,128) / 8,404 | 8 | other | 405 |
| 12-16 11:25:29 | 11:30:37 | 5.1 | 252,927 (215,936) / 13,935 | 9 | other | 405 |
| 12-16 11:25:29 | 11:31:15 | 5.8 | 252,649 (213,760) / 15,941 | 8 | other | 405 |
| 12-16 11:25:29 | 11:33:48 | 8.3 | 434,433 (380,544) / 30,843 | 10 | other | 405 |
| 12-16 11:25:29 | 11:29:42 | 4.2 | 293,412 (259,584) / 11,880 | 10 | other | 405 |
| 12-16 11:32:02 | 11:44:11 | 12.2 | 241,444 (187,200) / 28,569 | 6 | reference labelling | 430 |
| 12-16 11:32:02 | 11:45:47 | 13.8 | 376,206 (320,576) / 29,776 | 8 | reference labelling | 430 |
| 12-16 11:34:14 | 11:44:27 | 10.2 | 287,804 (241,920) / 20,451 | 8 | other | 405 |
| 12-16 11:34:14 | 11:44:23 | 10.2 | 271,975 (220,160) / 26,142 | 7 | other | 405 |
| 12-16 11:34:43 | 11:48:02 | 13.3 | 528,960 (476,544) / 26,033 | 12 | other | 405 |
| 12-16 11:34:43 | 11:47:20 | 12.6 | 308,697 (272,896) / 11,383 | 10 | other | 405 |
| 12-16 11:34:43 | 11:46:54 | 12.2 | 344,976 (304,000) / 16,276 | 10 | other | 405 |
| 12-16 11:34:43 | 11:47:20 | 12.6 | 460,362 (407,872) / 31,310 | 10 | other | 405 |
| 12-16 11:35:02 | 11:49:12 | 14.2 | 297,704 (227,072) / 31,159 | 6 | reference labelling | 430 |
| 12-16 11:35:02 | 11:52:25 | 17.4 | 594,751 (518,336) / 45,651 | 9 | reference labelling | 430 |
| 12-16 11:59:52 | 12:19:26 | 19.6 | 4,588,460 (4,419,968) / 80,533 | 49 | review | 237 |
| 12-16 11:59:52 | 12:13:57 | 14.1 | 2,428,642 (2,262,912) / 55,776 | 23 | review | 229 |
| 12-16 11:59:52 | 12:17:04 | 17.2 | 8,079,286 (7,896,256) / 68,299 | 92 | review | 210 |
| 12-17 00:30:10 | 00:36:10 | 6.0 | 1,002,468 (892,160) / 22,014 | 28 | other | 622 |
| 12-17 00:36:20 | 00:38:06 | 1.8 | 127,725 (107,328) / 7,729 | 6 | other | 379 |
| 12-17 00:41:03 | 00:50:36 | 9.5 | 977,641 (828,416) / 39,954 | 16 | review | 193 |
| 12-17 00:41:04 | 01:02:23 | 21.3 | 6,958,569 (6,750,016) / 77,826 | 53 | review | 185 |
| 12-17 00:41:04 | 00:50:31 | 9.4 | 3,739,564 (3,560,832) / 56,516 | 52 | review | 184 |
| 12-17 01:23:14 | 01:37:25 | 14.2 | 9,832,841 (9,635,136) / 80,969 | 91 | review | 298 |
| 12-17 01:23:14 | 01:41:30 | 18.3 | 10,079,229 (9,869,568) / 97,599 | 99 | review | 347 |
| 12-17 01:23:14 | 01:35:04 | 11.8 | 7,997,168 (7,818,752) / 70,150 | 84 | review | 340 |
| 12-17 02:07:36 | 02:25:06 | 17.5 | 9,024,374 (8,884,864) / 55,302 | 118 | review | 295 |
| 12-17 02:07:36 | 02:23:30 | 15.9 | 12,986,594 (12,799,232) / 90,701 | 115 | review | 270 |
| 12-17 02:07:36 | 02:27:27 | 19.8 | 10,608,383 (10,449,792) / 70,306 | 130 | review | 284 |
| 12-17 02:31:10 | 02:57:14 | 26.1 | 7,793,289 (7,624,512) / 90,989 | 110 | review | 220 |
| 12-17 02:31:10 | 02:43:32 | 12.4 | 6,192,423 (6,050,240) / 72,550 | 73 | review | 226 |
| 12-17 02:31:10 | 02:48:17 | 17.1 | 8,935,215 (8,729,088) / 62,635 | 94 | review | 218 |
| 12-17 03:00:53 | 03:14:15 | 13.4 | 9,312,604 (9,165,504) / 65,254 | 121 | review | 235 |
| 12-17 03:00:53 | 03:20:06 | 19.2 | 7,413,574 (7,248,896) / 71,764 | 96 | review | 215 |
| 12-17 03:00:53 | 03:18:22 | 17.5 | 6,437,540 (6,274,816) / 66,119 | 85 | review | 210 |
| 12-17 03:29:33 | 03:42:32 | 13.0 | 7,598,394 (7,460,416) / 63,335 | 105 | review | 223 |
| 12-17 03:29:33 | 03:50:06 | 20.5 | 9,006,738 (8,838,784) / 72,141 | 102 | review | 203 |
| 12-17 03:29:33 | 03:45:06 | 15.5 | 6,740,349 (6,591,296) / 62,363 | 88 | review | 209 |
| 12-17 03:53:50 | 04:07:01 | 13.2 | 7,327,026 (7,207,360) / 62,753 | 105 | review | 205 |
| 12-17 03:53:50 | 04:08:12 | 14.3 | 8,288,396 (8,126,848) / 79,490 | 104 | review | 189 |
| 12-17 03:53:50 | 04:08:13 | 14.4 | 12,818,946 (12,650,048) / 74,938 | 128 | review | 190 |
| 12-17 17:18:24 | 17:24:00 | 5.6 | 1,060,583 (987,264) / 28,052 | 38 | review | 473 |
| 12-17 17:18:24 | 17:27:09 | 8.7 | 1,382,771 (1,315,520) / 27,417 | 52 | review | 502 |
| 12-17 17:18:24 | 17:27:49 | 9.4 | 3,740,004 (3,621,568) / 31,847 | 59 | review | 440 |
| 12-19 13:22:49 | 13:28:02 | 5.2 | 4,904,261 (4,722,176) / 27,674 | 87 | other | 656 |
| 12-19 13:22:49 | 13:26:07 | 3.3 | 2,092,001 (1,947,584) / 19,131 | 53 | other | 615 |
| 12-19 13:22:49 | 13:28:26 | 5.6 | 1,712,409 (1,604,800) / 21,575 | 66 | other | 516 |
| 12-19 15:23:19 | 16:14:45 | 51.4 | 13,582,718 (13,362,944) / 137,750 | 97 | other | 1493 |
| 12-19 15:23:19 | 15:44:34 | 21.2 | 2,824,750 (2,680,000) / 91,754 | 29 | other | 1247 |
| 12-19 15:23:19 | 15:58:05 | 34.8 | 5,798,360 (5,630,848) / 94,582 | 60 | other | 1481 |
| 12-19 15:23:19 | 16:06:40 | 43.4 | 10,685,921 (10,481,792) / 125,640 | 85 | other | 1512 |
| 12-19 15:23:19 | 16:06:16 | 42.9 | 6,967,188 (6,782,592) / 110,005 | 58 | other | 1421 |
| 12-19 15:23:19 | 16:00:03 | 36.7 | 4,383,334 (4,251,456) / 69,394 | 67 | other | 1480 |
| 12-19 16:34:10 | 17:23:28 | 49.3 | 17,763,356 (17,544,448) / 118,877 | 136 | other | 1241 |
| 12-19 16:34:10 | 17:39:28 | 65.3 | 39,883,433 (39,351,488) / 143,968 | 207 | other | 1016 |
| 12-19 16:34:10 | 17:29:28 | 55.3 | 27,940,989 (27,704,512) / 130,696 | 183 | other | 932 |
| 12-19 16:34:10 | 17:28:13 | 54.1 | 21,389,223 (21,130,304) / 138,945 | 130 | other | 935 |
| 12-28 16:00:11 | 16:53:23 | 53.2 | 21,066,533 (20,673,088) / 91,324 | 174 | other | 718 |
| 12-28 16:00:11 | 16:54:38 | 54.4 | 7,738,864 (7,562,688) / 93,962 | 104 | other | 601 |
| 12-28 16:00:11 | 16:45:23 | 45.2 | 4,685,985 (4,512,192) / 101,169 | 72 | other | 683 |
| 12-28 20:09:30 | 20:17:08 | 7.6 | 529,532 (395,520) / 45,186 | 14 | review | 598 |
| 12-28 20:09:30 | 20:21:59 | 12.5 | 563,875 (471,232) / 46,822 | 13 | review | 601 |
| 12-28 20:09:30 | 20:17:52 | 8.4 | 539,882 (399,552) / 49,237 | 14 | review | 635 |
| 12-28 22:37:44 | 22:50:26 | 12.7 | 562,586 (448,384) / 47,554 | 13 | review | 702 |
| 12-28 22:38:01 | 22:59:24 | 21.4 | 1,049,682 (920,768) / 78,163 | 15 | review | 718 |
| 12-28 22:38:17 | 22:54:30 | 16.2 | 591,925 (457,920) / 61,994 | 13 | review | 674 |
| 12-28 23:06:34 | 23:12:17 | 5.7 | 250,963 (188,736) / 42,730 | 12 | coverage audit | 331 |
| 12-28 23:06:34 | 23:09:58 | 3.4 | 215,666 (145,856) / 22,686 | 6 | coverage audit | 302 |
| 12-28 23:37:04 | 23:49:21 | 12.3 | 720,505 (573,440) / 72,411 | 14 | review | 718 |
| 12-28 23:37:04 | 23:48:40 | 11.6 | 742,519 (635,008) / 41,485 | 15 | review | 702 |
| 12-28 23:37:04 | 23:49:18 | 12.2 | 846,831 (703,872) / 72,766 | 13 | review | 674 |
| 12-29 02:19:53 | 02:26:37 | 6.7 | 610,945 (511,744) / 40,799 | 15 | review | 120 |
| 12-29 02:19:53 | 02:29:34 | 9.7 | 936,636 (824,064) / 54,984 | 15 | review | 120 |
| 12-29 02:19:53 | 02:32:58 | 13.1 | 932,231 (821,504) / 53,494 | 15 | review | 120 |
| 12-29 03:13:19 | 03:22:44 | 9.4 | 1,200,999 (1,079,680) / 60,149 | 20 | review | 125 |
| 12-29 03:13:19 | 03:22:52 | 9.5 | 832,010 (732,928) / 39,518 | 17 | review | 125 |
| 12-29 03:13:19 | 03:29:05 | 15.8 | 532,845 (408,704) / 67,405 | 13 | review | 125 |
| 12-29 03:34:12 | 03:39:33 | 5.3 | 198,555 (138,496) / 25,425 | 4 | refusal-text reading | 203 |
| 12-29 03:34:19 | 03:44:35 | 10.3 | 180,491 (150,592) / 24,511 | 4 | refusal-text reading | 203 |
| 12-29 03:35:03 | 03:37:17 | 2.2 | 332,357 (282,240) / 15,138 | 11 | coverage audit | 33 |
| 12-29 03:35:08 | 03:42:36 | 7.5 | 471,539 (370,496) / 56,008 | 13 | coverage audit | 33 |

## Table S54. Platform comparison (architectural)

| Capability | MicrobiomeAnalyst [[dhariwal2017,lu2023]] | QIIME 2 [[bolyen2019]] | Galaxy (with nf-core) [[afgan2018,ewels2020]] | MetaboT [[bekbergenova2026]] | Meta2bAnalyst |
|----------|------|------|------|------------|--------------------------|
| Microbiome and metabolome in one session | Separate modules | Microbiome-centred (plugins) | Any (per pipeline) | Metabolomics knowledge graph | Native |
| Routes can be recomposed | No (fixed routes) | Plugin composition, command line | Workflow editor | Not applicable | Registry-constrained recomposition |
| Published paper as input | No | No | No | No | Paper to plan (Methods to a confirmed plan) |
| Study-type templates | No | No | Shared workflows and nf-core pipelines (file-level parameters) | No | Playbooks (design roles resolved against user metadata, with disclosure and refusal) |
| Language-model planning | No | No | No | Specialised agents (5–8 model calls per question) | Rules first, model fallback behind guards |
| Deterministic reliability layer | No | No | No | Agent-side resolvers (model calls) | Entity resolution, one retry of a failing step, refusal finality, on every plan |
| Planning-accuracy evaluation | None reported | None reported | None reported | 49-question expert-authored benchmark | 50-request development benchmark; request sets blind to frozen planner versions (9 to 17) |
| Regression testing of plans | Not applicable | Software tests | Workflow tests | None reported | Frozen plan fixtures replayed through the real executor |
| Measured model cost per scenario | Not applicable | Not applicable | Not applicable | About 22,240 tokens per question, as reported by that system | Metered per call (48) |
| Deployment | Public web server | Local | Local or public server | Public demonstrator | Docker Compose |

The comparison is architectural. The figures quoted for other systems are theirs and are not comparable to module-set accuracy.

## Table S55. The shipped module library (80 modules at commit 1bb3a27): category, required inputs and fidelity record

| Module | Category | Required inputs | Fidelity record | Reference implementation | What running it needs |
|------|------|-------|------|-------------|------|
| adjusted_association | integration | microbiome, metabolome | reimplementation | partial correlation (Spearman/Kendall) and OLS | — |
| aldex2 | marker | microbiome, metadata | not stated | — | — |
| ancom_bc | marker | microbiome, metadata | not stated | — | — |
| anosim | individual_omics | microbiome, metadata | not stated | — | — |
| batch_correction | preprocessing | data, metadata | not stated | — | — |
| bidirectional_mediation | integration | microbiome, metabolome, metadata | reimplementation | mediation analysis (OLS indirect effects, bootstrap CI) | causal assumptions (temporal order, no unmeasured confounding) |
| causal_effect | integration | metadata | not stated | — | — |
| cross_correlation | integration | microbiome, metabolome | published software | Spearman rank correlation (scipy.stats.spearmanr) | — |
| cross_omics_gbdt | integration | microbiome, metabolome | not stated | — | — |
| cross_site_concordance | integration | microbiome, metadata | not stated | — | — |
| cross_site_network | integration | microbiome, metabolome, metadata | not stated | — | — |
| cross_site_permanova | integration | microbiome, metabolome, metadata | reimplementation | vegan::adonis2 with by = 'terms' (sequential sums of squares), NumPy | — |
| data_validator | preprocessing | — | not stated | — | — |
| diablo | integration | microbiome, metabolome, metadata | published software | mixOmics block.splsda | R + mixOmics (in the platform image) |
| differential_prevalence | marker | data, metadata | not stated | — | — |
| dmi | individual_omics | microbiome, metadata | not stated | — | — |
| dysbiosis_index | individual_omics | microbiome, metadata | not stated | — | — |
| enterotype | individual_omics | microbiome | not stated | — | — |
| envfit | visualization | data, metadata | not stated | — | — |
| functional_prediction | individual_omics | microbiome | not stated | — | — |
| gbdt_interaction | integration | microbiome, metabolome | not stated | — | — |
| halla | integration | microbiome, metabolome | reimplementation | HAllA (Ghazi et al. 2022) | CPU; permutation tests |
| heatmap | visualization | microbiome | not stated | — | — |
| icc_stability | individual_omics | microbiome, metadata | not stated | — | — |
| icluster | integration | microbiome, metabolome | reimplementation | iCluster joint latent variable model (Shen et al. 2009); the iCluster+ / iClusterBayes ext | CPU |
| imputation | preprocessing | data | not stated | — | — |
| integration_strategy | integration | microbiome, metabolome, metadata | in the style of | protocol step 6 of the eight-step order (early / late / intermediate integration) | — |
| knowledge_linked_association | integration | microbiome, metabolome | in the style of | Anansi (Bastiaanssen et al. 2023) with user-supplied links | a microbe-metabolite link table; no biochemical database is shipped |
| layer_association | integration | microbiome, metabolome | in the style of | protocol step 3 of the eight-step order | — |
| maaslin3 | marker | microbiome, metadata | approximation | MaAsLin3 | R + maaslin3 for the real engine |
| mantel_test | integration | microbiome, metabolome | published software | skbio.stats.distance.mantel | — |
| mefisto | integration | microbiome, metabolome, metadata | approximation | MEFISTO | R + MOFA2/MEFISTO for the real engine; otherwise a PCA + GAM fallback |
| melonnpan | integration | microbiome, metabolome | in the style of | MelonnPan (Mallick et al. 2019) with scikit-learn ElasticNetCV | CPU; minutes for a screen of hundreds of metabolites |
| metabolic_contribution | integration | microbiome | approximation | MIMOSA2 | full MIMOSA2 needs AGORA reference models (licence decision), species- |
| metabolite_class_enrichment | marker | metabolome, metadata | not stated | — | — |
| metabolome_alpha | individual_omics | metabolome | not stated | — | — |
| metabolome_marker | marker | metabolome, metadata | not stated | — | — |
| metabolome_pca | individual_omics | metabolome | not stated | — | — |
| microbiome_alpha | individual_omics | microbiome | not stated | — | — |
| microbiome_marker | marker | microbiome, metadata | not stated | — | — |
| microbiome_nmds | individual_omics | microbiome | not stated | — | — |
| microbiome_pcoa | individual_omics | microbiome | not stated | — | — |
| mimenet | integration | microbiome, metabolome | in the style of | MiMeNet (Reiman et al. 2021) with the scikit-learn MLPRegressor | CPU; the published Keras/TensorFlow network is not run |
| mmvec | integration | microbiome, metabolome | reimplementation | biocore/mmvec model, NumPy | CPU only; seconds to a few minutes |
| mofa | integration | microbiome, metabolome | published software | mofapy2 (MOFA+) | mofapy2, about 1 MB, NumPy only |
| network_sparcc | individual_omics | microbiome | not stated | — | — |
| normalization | preprocessing | data | not stated | — | — |
| o2pls | integration | microbiome, metabolome | not stated | — | — |
| omics_qc | preprocessing | — | in the style of | protocol step 2 of the eight-step order; PERMANOVA from skbio | — |
| opls_da | individual_omics | metabolome, metadata | reimplementation | OPLS-DA (in-house NIPALS, no ropls) | — |
| outlier_detection | preprocessing | data | not stated | — | — |
| paired_differential_test | marker | microbiome, metadata | not stated | — | — |
| partial_mantel | integration | microbiome, metabolome | reimplementation | Legendre's partial Mantel test and MRM | — |
| pathway_kegg | individual_omics | microbiome | not stated | — | — |
| permanova | individual_omics | data, metadata | published software | skbio.stats.distance.permanova | — |
| permanova_strata | individual_omics | data, metadata | not stated | — | — |
| power_analysis | preprocessing | — | not stated | — | — |
| procrustes | integration | microbiome, metabolome | reimplementation | PROTEST-style permutation test on scipy.spatial.procrustes | — |
| random_forest | marker | microbiome, metadata | not stated | — | — |
| rarefaction | visualization | microbiome | not stated | — | — |
| rda | integration | microbiome, metabolome | not stated | — | — |
| report_generator | visualization | results | not stated | — | — |
| rgcca | integration | microbiome, metabolome | approximation | RGCCA | R + RGCCA for the real engine; otherwise a Python multi-block CCA |
| sample_linkage | preprocessing | microbiome | in the style of | protocol step 1 of the eight-step order (reading guide to Muller et al. 2026) | — |
| snf | integration | microbiome, metabolome | reimplementation | Similarity network fusion (Wang et al. 2014) | CPU; seconds below ~500 samples |
| songbird | marker | microbiome, metadata | not stated | — | — |
| source_tracking | individual_omics | microbiome | not stated | — | — |
| sparse_cca | integration | microbiome, metabolome | reimplementation | sparse CCA by iterative soft-thresholding | — |
| spatial_gradient | integration | microbiome, metadata | not stated | — | — |
| spiec_easi | individual_omics | microbiome | reimplementation | SpiecEasi::spiec.easi (CLR + neighborhood selection / graphical lasso + StARS) | R + SpiecEasi for the reference implementation; the platform image has |
| spls | integration | microbiome, metabolome | published software | mixOmics spls | R + mixOmics (in the platform image) |
| strain_analyzer | individual_omics | microbiome | not stated | — | — |
| taxonomy_bar | visualization | microbiome | not stated | — | — |
| tsne | individual_omics | data | not stated | — | — |
| umap | individual_omics | data | not stated | — | — |
| unifrac | individual_omics | microbiome | not stated | — | — |
| upset | visualization | microbiome, metadata | not stated | — | — |
| validation_plan | visualization | results | in the style of | protocol step 8 of the eight-step order | — |
| volcano | visualization | data, metadata | not stated | — | — |
| wgcna | individual_omics | data | published software | R WGCNA blockwiseModules | R + WGCNA; at least 15 samples |

Fidelity records are the registry's own words, read as the executor reads them: published software (the original R package through the embedded bridge, or a published Python implementation); reimplementation of a published method; in the style of a published approach; disclosed approximation; or no record (standard procedures, utilities, and Python implementations of named methods not compared with reference software).

## Table S56. Acceptance matrix: every module on each of the nine datasets the platform offers from its pages (720 cells at commit 1bb3a27)

| Dataset | Cells | Complete | Refused (error caught) | Crashed or timed out | Condition named in the text (most frequent) |
|------|------|------|------|------|-------------------------------------------------------|
| 2brad-m-example | 80 | 67 | 13 | 0 | needs a metadata column the dataset lacks (8); needs a table type not uploaded (2); not available: reference input not shipped (1); needs user-supplied knowledge (1) |
| crc-shotgun | 80 | 34 | 46 | 0 | needs a second omics layer (32); needs a metadata column the dataset lacks (9); needs a table type not uploaded (3); not available: reference input not shipped (1) |
| hmp2-ibd-multi-omics | 80 | 64 | 16 | 0 | needs a metadata column the dataset lacks (6); needs a table type not uploaded (3); needs more samples or features (2); the data lack the structure the method needs (2) |
| humann3-page-example | 80 | 22 | 58 | 0 | needs a second omics layer (54); needs a metadata column the dataset lacks (2); the data lack the structure the method needs (1); needs a table type not uploaded (1) |
| metabolome | 80 | 24 | 56 | 0 | needs a second omics layer (55); needs a table type not uploaded (1) |
| metacardis-cardiometabolic | 80 | 65 | 15 | 0 | needs a metadata column the dataset lacks (9); needs a table type not uploaded (3); not available: reference input not shipped (1); needs user-supplied knowledge (1) |
| microbiome | 80 | 43 | 37 | 0 | needs a second omics layer (32); needs a table type not uploaded (3); not available: reference input not shipped (1); needs a metadata column the dataset lacks (1) |
| multi-omics | 80 | 74 | 6 | 0 | needs a table type not uploaded (3); not available: reference input not shipped (1); needs user-supplied knowledge (1); needs a metadata column the dataset lacks (1) |
| multi-site-multi-omics | 80 | 67 | 13 | 0 | needs a metadata column the dataset lacks (8); needs a table type not uploaded (3); not available: reference input not shipped (1); needs user-supplied knowledge (1) |

A cell is complete when the module returns a result, refused when the driver catches an error the module raised, whatever its text (whether the text names the missing input or the condition is a separate reading by one session, Methods), and a crash when its process exits abnormally or exceeds the wall-clock limit. Each cell ran in its own process after a validation step, with the parameters a plan would carry for that dataset (Table S57).

## Table S57. The dataset-level parameters a plan would carry for each dataset of the acceptance matrix

Read from the per-cell records of the distributed matrix (`params` of every record in `docs/validation/sample_data_modules/matrix.json` of the software repository): for each dataset, the distinct values its cells hold for the columns a user of that dataset would name. One parameterization per cell was run; a module's own parameters vary by module and stay in the per-cell record.

| Dataset | Grouping | Reference level | Case group | Subject | Time | Site | Outcome | Covariates |
|------|------|------|------|------|------|------|------|------|
| 2brad-m-example | group | Control | Treatment | — | — | — | age | sex, bmi |
| crc-shotgun | Group | control | CRC | — | — | — | —; Age | — |
| hmp2-ibd-multi-omics | diagnosis | nonIBD | CD | — | — | — | age | sex, site |
| humann3-page-example | Bleeding | No | Yes | Subject; — | Visit; — | Plaque | —; Bleeding | — |
| metabolome | Group; Timepoint | Low_bleeder | High_bleeder | Host_ID | Timepoint; Day | — | Bleeding | Age, Gender, Smoking |
| metacardis-cardiometabolic | status | HC | IHD | — | — | — | crp | age, sex, bmi |
| microbiome | Group; Timepoint | Low_bleeder | High_bleeder | Host_ID | Timepoint; Day | Plaque | Bleeding | Age, Gender, Smoking |
| multi-omics | Group; Timepoint | Low_bleeder | High_bleeder | Host_ID | Timepoint; Day | Plaque | Bleeding | Age, Gender, Smoking |
| multi-site-multi-omics | Group | S_PD | S_N | — | — | Position | Age | Gender |

## Table S58. Defects that the acceptance matrix exposed, each with the commit that fixed it and its test

Found by reading every refusal text and every completed result of the matrix; the matrix's statuses alone did not show them. Commits are those of the software repository; tests are files under `backend/tests` at the shipped commit. The last column says whether a planted-structure test (Supplementary Methods 17) existed for the module when the defect was present and whether it would have caught it.

| Module or component | What the matrix recorded | What was wrong | Fixed in | Test | Planted-structure test at the time |
|-------|--------------------|------------------------------------------------------------|------|--------------------------------------------------------|------------------------------------------------------------|
| `cross_site_permanova` | complete on every two-layer dataset | every site's explained variance understated by 1/n; a saturated model divided by a zero residual; each term tested against its own step's residual with a permuted predictor instead of the shared permutation of vegan's adonis2 | 6affa33 | `test_the_model_r2_is_the_model_sum_of_squares_over_the_total`, `test_the_cumulative_model_keeps_residual_degrees_of_freedom`, `test_db_permanova_matches_vegan_adonis2` | held to a planted test since 2026-08-16 (a signal site recovered above a noise site). The test passed with the defect present: it checks that the planted site effect is found, not the magnitude of the explained variance. The equality test with vegan's adonis2, which requires identical R2, was written with the fix and would have caught it. |
| `diablo`, `spls` (R engine) | refused on the two public datasets | the mixOmics fit stopped on a block holding a near-zero-variance feature; the features are now removed before the fit and named in the report | 6affa33 | `test_diablo_removes_near_zero_variance_features_before_the_fit` | none: the module runs the published R package, so no planted test applies; the near-zero-variance input is a precondition of the fit |
| `rarefaction` | refused with 'Max depth too small' on the three public datasets | a percent table read as a count table; proportions keep the pseudo-count path and say so, other non-integer tables are refused with the reason | 6affa33 | `test_rarefaction_refuses_a_percent_table_and_says_why`, `test_rarefaction_keeps_the_pseudo_count_path_for_proportions_and_names_it` | none: a utility without a fidelity record |
| `sparse_cca`, `rda` | two cells timed out on the 843-sample dataset | the linear-algebra library opened one thread per core in every process; four concurrent containers oversubscribed sixteen cores and turned a 0.18 s decomposition into 4 s; threads are bounded to four per process and the redundancy analysis forms its hat matrix once | 595620f | `test_rda_permutation_test_is_unchanged_by_the_gather_form_and_survives_zero_permutations` | none applies: a resource limit of the run (thread oversubscription), not of the methods; sparse CCA is held to behaviour tests only |
| data validator | complete: distances ran on the 843-sample dataset's metabolome | the table's values are neither counts nor proportions (log values shifted per metabolite) and the validator said nothing, so abundance-based distances read them as abundances; the validator now warns and names the alternative distances | 49aa028 | `test_the_validator_names_a_table_that_is_neither_counts_nor_proportions`, `test_counts_proportions_and_percent_tables_carry_no_scale_warning` | none: a utility without a fidelity record |
| `spiec_easi` | complete on every dataset with a microbiome table | the stability selection took the lambda of the highest mean selection frequency, the densest end of the path, so every network was complete (990 of 990 possible edges on the gingival cohort) with zero partial correlations; the Python engine was rewritten after the SpiecEasi and pulsar sources (SM17) | 2c27487 | `test_planted_edges_are_recovered_and_the_network_is_far_from_complete`, `test_stars_index_is_the_densest_lambda_before_the_instability_crosses`, `test_neighborhood_path_agrees_with_one_cold_fit_per_lambda` | none at the time: the planted test was written with the fix (2026-12-28) and asserts both that the planted edges are recovered and that the network is far from complete; a recovery-only check would have passed on the complete network |

## Table S59. Abbreviations

Expanded at first use in the main text where the text allows; listed here once for reference.

| Abbreviation | Meaning |
|------|------------------|
| 2bRAD | 2b-restriction site-associated DNA |
| ANI | average nucleotide identity |
| API | application programming interface |
| AUC | area under the receiver-operating characteristic curve |
| CCA | canonical correlation analysis (sparse CCA, the penalized matrix decomposition) |
| CLR | centered log-ratio |
| DIABLO | data integration analysis for biomarker discovery using latent components |
| FDR | false discovery rate |
| HAllA | hierarchical all-against-all association |
| KEGG | Kyoto Encyclopedia of Genes and Genomes |
| KO | KEGG orthology |
| KS | Kolmogorov–Smirnov |
| MCP | Model Context Protocol |
| MOFA | multi-omics factor analysis |
| OPLS-DA | orthogonal partial least-squares discriminant analysis |
| PERMANOVA | permutational multivariate analysis of variance |
| RGCCA | regularized generalized canonical correlation analysis |
| SSE | server-sent events |
| SNF | similarity network fusion |
| StARS | stability approach to regularization selection |
| VIP | variable importance in projection |

## Table S60. Workflow Builder round trip: every playbook, three runs each

| Playbook | Steps | Plan identical after save and load | Layout identical | Same steps and outcomes | Statistics identical (engine repeat) | Statistics identical (round trip) | Steps with statistics compared | Largest relative difference | Seconds (run 1 + run 2 + reloaded) |
|---------|------|------|------|------|------|------|------|------|------|
| case_control_16s | 13 | True | True | True | True | True | 13 | 0.0 | 10.2 + 10.1 + 10.5 |
| case_control_shotgun | 13 | True | True | True | True | True | 13 | 0.0 | 11.2 + 10.0 + 11.0 |
| metabolome_case_control | 5 | True | True | True | True | True | 5 | 0.0 | 3.1 + 3.3 + 3.2 |
| longitudinal_multiomics | 13 | True | True | True | True | True | 13 | 0.0 | 20.8 + 20.4 + 20.3 |
| multiomics_protocol_core | 21 | True | True | True | True | True | 21 | 0.0 | 43.9 + 41.9 + 41.8 |
| multiomics_protocol_prediction | 6 | True | True | True | True | True | 6 | 0.0 | 8.8 + 8.3 + 8.9 |
| multiomics_protocol_subtyping | 5 | True | True | True | True | True | 5 | 0.0 | 7.2 + 7.8 + 7.4 |
| multiomics_protocol_knowledge | 8 | True | True | True | True | True | 8 | 0.0 | 10.1 + 9.9 + 9.8 |
| paired_intervention_16s | 9 | True | True | True | True | True | 8 | 0.0 | 5.0 + 4.9 + 4.9 |

What the save endpoint refuses

| Case | Status | Expected | Detail |
|------|------|------|----------------|
| unknown module | 422 | 422 | unknown modules not in registry: ['no_such_module_xyz'] |
| dangling dependency | 422 | 422 | dangling depends_on references: [('s1', 'ghost')] |
| empty workflow | 422 | 422 | plan.steps must be a non-empty list |

Run at software commit 1bb3a27c8cc3066f65561a188d3cf865c20ed046; frames of the event stream the browser could not parse: 0.

## Table S61. Tests of account isolation, of the execution stream and of determinism

| Test file (class) | Tests | What it pins |
|--------------|------|------------------------------------------------------------|
| test_mcp_server_auth.py | 11 | The MCP endpoint refuses a request without a token; a deployment token enters as the service identity; a user's own token enters as that user and is what the loopback sends; a disabled account's token is refused; with accounts off everything passes |
| test_session_access_guard.py | 5 | The agent endpoints that carry the session id in the body: another user's session is refused, a guest is asked to sign in, the owner is served |
| test_sse_json.py | 5 | Every frame of the execution stream is JSON a browser can parse; a step whose statistics hold empty cells sends them as null, through the real route |
| test_deterministic.py | 14 | Permutation tests run on one thread and repeat bit for bit; every PCA call in the services carries a seed |
| test_api_workflows.py::TestWorkflowOwnership | 6 | A saved workflow is visible, overwritable and deletable only by its owner or an administrator; workflows saved before accounts existed are shared and read-only; the same name in two accounts gives two workflows |
| test_api_workflows.py::TestOwnershipMigration | 1 | A workflow table without an owner column is rebuilt at start-up with its rows kept, once |

End-to-end specifications of the software repository (`frontend/e2e/`): `analysis.spec.ts`, `footer.spec.ts`, `home.spec.ts`, `mcp_access.spec.ts`, `modules.spec.ts`, `paper2agent.spec.ts`, `paper_saved_plan.spec.ts`, `playbooks.spec.ts`, `upload.spec.ts`, `workflow_builder.spec.ts`; the continuous-integration workflow runs `modules`, `workflow_builder`, `mcp_access` and `paper2agent`.

## Table S62. Planner versions against request sets (the first table of the previous version of this manuscript)

| Planner | Set A | Set B | Set C | Set D | Set E | Set F | Set G | Set H |
|---|---|---|---|---|---|---|---|---|
| Requests to plan / to refuse | 18 / 5 | 40 / 46 | 12 / 23 | 18 / 58 | 15 / 55 | 36 / 55 | 15 / 27 | 17 / 50 |
| Sources | 7 (6 papers + 1 review) | 6 | 4 | 4 | 4 | 4 | 4 | 4 |
| Baseline rule planner | 11/18; 3/5 | 20/40; 24/46 | 7/12; 15/23 | 5/18; 30/58 | 4/15; 34/55 | 16/36; 30/55 | 11/15; 16/27 | 9/17; 37/50 |
| Rule planner, iteration 1 | 15/18; 5/5‡ | 20/40; 25/46† | 7/12; 15/23 | 6/18; 32/58 | 2/15; 40/55 | 17/36; 35/55 | 11/15; 22/27 | 8/17; 37/50 |
| Rule planner, iteration 2 | 14/18; 5/5† | 31/40; 41/46‡ | 7/12; 16/23¶‖ | 9/18; 34/58 | 5/15; 46/55 | 20/36; 36/55 | 12/15; 23/27 | 10/17; 42/50 |
| Rule planner, iteration 3 | 14/18; 5/5† | 32/40; 42/46† | 10/12; 23/23‡ | 9/18; 35/58¶ | 5/15; 46/55 | 23/36; 37/55 | 12/15; 23/27 | 11/17; 42/50 |
| Rule planner, iteration 4 (rule mode) | 14/18; 5/5† | 33/40; 42/46† | 10/12; 23/23† | 18/18; 47/58‡ | 5/15; 46/55 | 23/36; 37/55 | 13/15; 24/27 | 11/17; 42/50 |
| Language-model planner, prompt v0 | 14/18; 5/5† | 23/40; 46/46† | 10/12; 22/23† | 16/18; 53/58† | 14/15; 52/55† | 34/36; 46/55 | 13/15; 25/27 | 16/17; 48/50 |
| Language-model planner, prompt v1 (repaired from set F) | 8/18; 5/5† | 27/40; 45/46†‖ | 8/12; 23/23† | 16/18; 53/58†‖ | 13/15; 51/55†‖ | 34/36; 51/55‡ | 13/15; 27/27 | 16/17; 48/50 |

Each cell gives requests planned exactly and requests correctly refused. Unmarked cells are blind: the planner (its source, or its prompt file) is evidenced in a commit earlier than the one that holds the set's items. †, not blind: the planner is first evidenced after the set's items were committed (the set, or a set whose repairs the version inherits, had been used to repair it; or, for the language-model planner, the prompt was committed after the set existed). ‡, the set the version was repaired from. ¶, qualified: the planner's hash is recorded in the same commit as the set's items, before its run. ‖, qualified and a delivery summary of the set was seen while the version was being written. ‖, the prompt v0 and v1 runs of this set used different model versions (GLM-5.4 on 2026-12-14, GLM-5.3 on 2026-12-16, after the account's use cap stopped the earlier one), so that cell pair is not a same-model comparison; the model of every run is recorded with it in the evidence. Only unmarked cells enter the strictly blind readings. Wilson intervals, macro precision and recall and the decomposition of each plan item are in Table S9; the same cells under the second labels are in Table S10; the status of every cell with its times is derived in Table S11.

## Table S63. The design of the planner evaluation in one table: request sets, what each is blind to, and the comparisons each enters

One row per request set. Requests are given as all (supported / refusal); sources are the papers and reviews the requests were derived from. Blinding status is derived from the commit histories of both repositories by script (SM4; Supplementary Fig. 3; Table S11): a set is blind to every rule-planner version when no version was written with knowledge of it, qualified when one cell is qualified, and otherwise in-distribution for the versions written from it. The language-model prompts were frozen separately: version 0 before any set, version 1 from set F alone.

| Set | Requests (supported / refusal) | Sources | Authored by | Items committed | Blind to every rule-planner version | Blind to every prompt | Enters |
|------|------|------|-----------------------------|------|-----------|------|-------------|
| Set A | 23 (18 / 5) | 7 | the working session, no fixed rule | 2026-12-13 | no (in-distribution, repair source) | no (in-distribution) | the comparisons its status allows (SM4) |
| Set B | 86 (40 / 46) | 6 | an isolated agent session; committed before its first run; no rule fixed in advance | 2026-12-14 | no (in-distribution, repair source) | no (in-distribution) | the comparisons its status allows (SM4) |
| Set C | 35 (12 / 23) | 4 | an isolated agent session; committed before its first run; decision rule fixed in advance | 2026-12-14 | no (blind, freeze recorded with the items, in-distribution, repair source) | no (in-distribution) | the comparisons its status allows (SM4) |
| Set D | 76 (18 / 58) | 4 | an isolated agent session; committed before its first run; decision rule fixed in advance | 2026-12-14 | no (blind, freeze recorded with the items, repair source) | no (in-distribution) | the comparisons its status allows (SM4) |
| Set E | 70 (15 / 55) | 4 | an isolated agent session; committed before its first run; decision rule fixed in advance | 2026-12-14 | yes | no (in-distribution) | every comparison |
| Set F | 91 (36 / 55) | 4 | an isolated agent session; committed before its first run; decision rule fixed in advance | 2026-12-14 | yes | no (repair source) | every comparison |
| Set G | 42 (15 / 27) | 4 | an isolated agent session; committed before its first run; decision rule fixed in advance | 2026-12-16 | yes | yes | every comparison |
| Set H | 67 (17 / 50) | 4 | an isolated agent session; committed before its first run; decision rule fixed in advance | 2026-12-16 | yes | yes | every comparison |

## Table S64. What was measured against what ships: the three gaps between the evaluated and the released configurations

Each gap is disclosed where its numbers appear (Results; Discussion). The first two need the paid model endpoint, which the automated workflow does not use; the third is a property of the calendar: no request set was written after the release planner's added lines existed.

| Component | Measured in this paper | What ships | Why not measured as shipped | Where stated |
|------|------------------------------------------------------------|---------------------------------------------|----------------------------------------|----------------|
| Paper-derived plans | four plans captured on 2026-11-06 (three) and frozen on 2026-11-12 (one), by Moonshot's `moonshot-v1-8k` or a model not recorded, over a 66-module registry; replayed and audited, not regenerated | the current model over the release registry (80 modules), with the reading model, its date and the registry recorded with every plan (`built_with`) | regenerating the four plans needs the paid model endpoint (author item U13); the resolver probes use no model and describe the release resolver | Results (paper-derived plans); Discussion; Table 1 |
| Production configuration of the planner | simulated from recorded outputs: on every request the rule planner marked as a plain clarification, the recorded language-model output was substituted for the rule output; the fallback's own prompt was not run on the sets (SM7) | the rule planner, with the language model consulted through the platform's fallback prompt where the rules return a plain clarification | running the fallback prompt on eight sets needs the paid model endpoint | Results (planner); SM7; Table 1 |
| The release planner | run once on every set, in rule and in production mode, after the evaluations (Table S15); it differs from the last revision on one refusal request of set F and on none of the two sets blind to every version | the release planner itself | its source postdates every set, so it enters no blinded comparison; the sets were written before its added lines existed | Results (planner); Methods (Planner evaluation); Table S15 |

## Table S65. The reconciling layer switched off: every analysis step of the frozen paper plans run with its parameters as written

Every analysis step of the five replays (the four plans on the bundled gingival cohort; the IBD plan on the HMP2/IBDMDB tables) ran twice inside the backend container: reconciled, as the executor runs it, and as written, with the executor's parameter normalisation replaced by a no-op and the tables wired by the module's declared inputs as before (Methods). Of 72 analysis steps (7 that summarise or read other steps' results left out), 45 carried no record and 37 gave the same result in both runs; of the 27 with a record, 8 completed as written with a different result and no error, 13 were refused as written and completed reconciled, 6 gave the same result; 14 steps refused in both runs. The 21 steps the layer changed are listed with what the live replay recorded for each. The outcome of a run is read as the live execution path reads a step: an exception, an error the module returned in its result, or a validation report that finds the data unusable is a refusal; anything else is complete. This table counts runs of a step alone, without the retry; the replay of the same plans through the execution endpoint (Results; SM10) counts a step only when it was reached and keeps its record only when it completed. The two records joined on plan, dataset and step: of the 54 steps the replay completed, 54 complete here and 0 are refused here (run alone, without the retry); of the 14 the replay refused, 14 are refused here and 0 complete here; of the 4 the replay did not reach (a dependency had failed), 4 complete and 0 are refused here; among the steps complete in both, run as written 33 give the same result, 8 a different result and 13 are refused. Two results are identical when every top-level value is equal, timing excepted. The container's application code was compared file by file with the release commit's before the run (`results/paper_plan_ablation.json`). Run on 2026-12-29 04:40:53 by `scripts/paper_plan_ablation.py`.

| Plan and dataset | Step | Module | Records before execution (parameter: from -> to, kind) | Run as written | Error as written | Live replay |
|-----------|------|------|--------------------------------------------------|-----------|-----------------------------------------------------|------|
| huang2021_mbio on huang2021_261 | step2_microbiome_pcoa | `microbiome_pcoa` | distance_metric: distance -> bray (alias); group_column: timepoint -> bleeding (color_by); distance_metric: bray -> braycurtis (metric_spelling); group_column: bleeding -> Bleeding (column_normalized) | completed with a different result | — | completed |
| huang2021_mbio on huang2021_261 | step3_metabolome_pca | `metabolome_pca` | group_column: timepoint -> bleeding (color_by); group_column: bleeding -> Bleeding (column_normalized) | completed with a different result | — | completed |
| huang2021_mbio on huang2021_261 | step4_permanova | `permanova` | distance_metric: distance -> bray (alias); group_column: formula:bleeding + disease_status + timepoint + subject -> Bleeding (formula_first_term); subject_column: stratify_by_subject -> Host_ID (synonym); distance_metric: bray -> braycurtis (metric_spelling) | refused | permanova returned an error: Metadata with group column required for PERMANOVA | completed |
| huang2021_mbio on huang2021_261 | step5_random_forest | `random_forest` | reference_group: reference_class -> Day0 (alias); group_column: target -> timepoint (alias); group_column: timepoint -> Timepoint (column_normalized); reference_group: Day0 -> DAY0 (level_normalized) | refused | random_forest returned an error: Metadata with group column required for Random Forest | completed |
| huang2021_mbio on huang2021_261 | step6_microbiome_marker | `microbiome_marker` | reference_group: reference -> Day0 (alias); group_column: timepoint -> Timepoint (column_normalized); reference_group: Day0 -> DAY0 (level_normalized) | refused | ValueError: Group column 'timepoint' not found in metadata. Available columns: ['Host_ID', 'PNO_identity', 'Plaque', 'Timepoint', 'Day', 'Visit', 'Plaque_weight | completed |
| huang2021_mbio on huang2021_261 | step7_metabolome_marker | `metabolome_marker` | reference_group: reference -> Day0 (alias); group_column: timepoint -> Timepoint (column_normalized); reference_group: Day0 -> DAY0 (level_normalized) | refused | ValueError: Group column 'timepoint' not found in metadata. Available columns: ['Host_ID', 'PNO_identity', 'Plaque', 'Timepoint', 'Day', 'Visit', 'Plaque_weight | completed |
| lloydprice2019_ibd on huang2021_261 | step4_outlier | `outlier_detection` | group_column: diagnosis -> Group (column_synonym) | completed with a different result | — | completed |
| lloydprice2019_ibd on huang2021_261 | step5_pcoa | `microbiome_pcoa` | group_column: diagnosis -> Group (column_synonym) | completed with a different result | — | completed |
| lloydprice2019_ibd on huang2021_261 | step6_alpha | `microbiome_alpha` | group_column: diagnosis -> Group (column_synonym) | completed with a different result | — | completed |
| lloydprice2019_ibd on huang2021_261 | step7_permanova_mb | `permanova` | group_column: diagnosis -> Group (column_synonym); subject_column: subject -> Host_ID (column_synonym) | refused | permanova returned an error: Metadata with group column required for PERMANOVA | completed |
| lloydprice2019_ibd on huang2021_261 | step8_mbx_pca | `metabolome_pca` | group_column: diagnosis -> Group (column_synonym) | completed with a different result | — | completed |
| lloydprice2019_ibd on huang2021_261 | step9_mbx_alpha | `metabolome_alpha` | group_column: diagnosis -> Group (column_synonym) | completed with a different result | — | completed |
| lloydprice2019_ibd on huang2021_261 | step10_permanova_mbx | `permanova` | group_column: diagnosis -> Group (column_synonym); subject_column: subject -> Host_ID (column_synonym); df: microbiome -> metabolome (data_layer) | refused | permanova returned an error: Metadata with group column required for PERMANOVA | completed |
| lloydprice2019_ibd on huang2021_261 | step11_maaslin | `maaslin3` | fixed_effects: diagnosis -> Group (column_snap) | completed with a different result | — | completed |
| lloydprice2019_ibd on huang2021_261 | step12_mbx_marker | `metabolome_marker` | group_column: diagnosis -> Group (column_synonym); reference_group: (module default) -> High_bleeder (default_reference) | refused | ValueError: Group column 'diagnosis' not found in metadata. Available columns: ['Host_ID', 'PNO_identity', 'Plaque', 'Timepoint', 'Day', 'Visit', 'Plaque_weight | completed |
| lloydprice2019_ibd on huang2021_261 | step13_rf | `random_forest` | group_column: diagnosis -> Group (column_synonym) | refused | random_forest returned an error: Metadata with group column required for Random Forest | completed |
| lloydprice2019_ibd on huang2021_261 | step17_volcano | `volcano` | group_column: diagnosis -> Group (column_synonym); reference_group: (module default) -> High_bleeder (default_reference) | refused | ValueError: Group column 'diagnosis' not found in metadata. Available columns: ['Host_ID', 'PNO_identity', 'Plaque', 'Timepoint', 'Day', 'Visit', 'Plaque_weight | completed |
| lloydprice2019_ibd on huang2021_261 | step18_mofa | `mofa` | group_column: diagnosis -> Group (column_synonym) | refused | ValueError: Group column 'diagnosis' not found in the metadata. Available columns: Host_ID, PNO_identity, Plaque, Timepoint, Day, Visit, Plaque_weight, Bleeding | completed |
| zhou2019_prediabetes on huang2021_261 | step12_icc_stability | `icc_stability` | subject_column: participant -> Host_ID (column_synonym); time_column: timepoint -> Timepoint (column_normalized) | refused | ValueError: icc_stability needs a metadata column naming the individual each sample comes from, so that repeated samples can be compared within a subject (pass  | completed |
| lloydprice2019_ibd on hmp2_ibdmdb | step12_mbx_marker | `metabolome_marker` | reference_group: (module default) -> CD (default_reference) | refused | ValueError: Reference group 'T4' not found in diagnosis. Available: ['CD', 'UC', 'nonIBD'] | completed |
| lloydprice2019_ibd on hmp2_ibdmdb | step17_volcano | `volcano` | reference_group: (module default) -> CD (default_reference) | refused | ValueError: Reference group 'T4' not found in diagnosis. Available: ['CD', 'UC', 'nonIBD'] | completed |

## Table S66. Which modules state in their result what computed it

Every module was run once more inside the backend image of the release commit, through the acceptance matrix's own session loading, parameters and plan, on one dataset on which the matrix had recorded it complete, and its whole result was searched for an engine statement: a key named `engine`, `r_engine_used`, `is_approximation` or `fidelity` at any depth, a provenance record carrying one of them, or a string value in the form of an engine identifier; a figure's plot data was excluded. Of 80 modules, 74 ran and 74 completed on the dataset chosen; 28 state an engine and 46 do not. By the fidelity class of the registry: 5 of 7 published software; 8 of 12 reimplementation; 7 of 7 in the style of; 2 of 4 approximation; 6 of 44 not stated. The 6 modules that complete on no dataset of the matrix were not run: `functional_prediction`, `knowledge_linked_association`, `pathway_kegg`, `source_tracking`, `strain_analyzer`, `unifrac`. The statement is the convention of the modules built for the eight-step protocol (a `provenance` record naming the engine and the reference), of the modules with an R bridge (which name the engine that ran, or say whether the R engine ran) and of six modules without a fidelity record, which keep it beside their statistics or parameters. A module with one Python implementation and no such convention carries none: among the 46 are the two that run a published Python library (the cross-omics correlation and PERMANOVA), four reimplementations and the two approximations MaAsLin3 and the metabolic contribution, which the registry names as approximations and their results do not. Run by `scripts/engine_statement_check.py` (`results/v9/engine_statement.json`).

| Module | Fidelity class (registry) | Dataset run on | States an engine | Where in the result | Value |
|------|------|------|------|---------------|--------------------------------------------|
| `adjusted_association` | reimplementation | multi-omics | yes | engine; provenance.engine; provenance.fidelity | Muller, Bamberger & Borenstein 2026, Nat. Microbiol. 11:1153-1167 (doi:10.1038/s41564-026-02328-0) -- covariate-controll; adjusted-association-python |
| `aldex2` | not stated | multi-omics | yes | engine; is_approximation; statistics.engine | True; python::aldex2-style |
| `ancom_bc` | not stated | multi-omics | yes | statistics.engine | R::ANCOMBC |
| `anosim` | not stated | multi-omics | no | — | — |
| `batch_correction` | not stated | multi-omics | yes | combat_params.engine | R::sva::ComBat_seq |
| `bidirectional_mediation` | reimplementation | multi-omics | no | — | — |
| `causal_effect` | not stated | multi-omics | no | — | — |
| `cross_correlation` | published software | multi-omics | no | — | — |
| `cross_omics_gbdt` | not stated | multi-omics | no | — | — |
| `cross_site_concordance` | not stated | multi-omics | no | — | — |
| `cross_site_network` | not stated | multi-omics | no | — | — |
| `cross_site_permanova` | reimplementation | multi-omics | no | — | — |
| `data_validator` | not stated | multi-omics | no | — | — |
| `diablo` | published software | multi-omics | yes | engine; provenance.engine; provenance.fidelity | R::mixOmics::block.splsda; Singh A, Shannon CP, Gautier B, et al. DIABLO: an integrative approach to identifying key molecular drivers from multi-o |
| `differential_prevalence` | not stated | multi-omics | no | — | — |
| `dmi` | not stated | multi-omics | no | — | — |
| `dysbiosis_index` | not stated | multi-omics | no | — | — |
| `enterotype` | not stated | multi-omics | no | — | — |
| `envfit` | not stated | multi-omics | no | — | — |
| `gbdt_interaction` | not stated | multi-omics | no | — | — |
| `halla` | reimplementation | multi-omics | yes | engine; provenance.engine; provenance.fidelity | HAllA (Huttenhower lab, biobakery/halla): 'High-sensitivity pattern discovery in large, paired multiomic datasets', Bioi; halla-python |
| `heatmap` | not stated | multi-omics | no | — | — |
| `icc_stability` | not stated | multi-omics | no | — | — |
| `icluster` | reimplementation | multi-omics | yes | engine; provenance.engine; provenance.fidelity | Shen, Olshen & Ladanyi 2009, Integrative clustering of multiple genomic data types using a joint latent variable model w; icluster-numpy |
| `imputation` | not stated | multi-omics | yes | imputation_summary.engine | python::sklearn.KNNImputer |
| `integration_strategy` | in the style of | multi-omics | yes | engine; provenance.engine; provenance.fidelity | LogisticRegression (scikit-learn); Muller, Bamberger & Borenstein, Nat. Microbiol. 11:1153-1167 (2026) (doi:10.1038/s41564-026-02328-0) -- early/late integ |
| `layer_association` | in the style of | multi-omics | yes | engine; provenance.engine; provenance.fidelity | Muller, Bamberger & Borenstein 2026, Nat. Microbiol. 11:1153-1167, the review whose 'which omic is most associated with ; layer-association-python |
| `maaslin3` | approximation | multi-omics | no | — | — |
| `mantel_test` | published software | multi-omics | yes | mantel.engine | python::skbio.stats.distance.mantel |
| `mefisto` | approximation | multi-omics | yes | engine | Python::PCA+GAM |
| `melonnpan` | in the style of | multi-omics | yes | engine; provenance.engine; provenance.fidelity | ElasticNetCV (scikit-learn), MelonnPan-style; Mallick H, Franzosa EA, McIver LJ, et al. 2019, Nat. Commun. 10:3136, doi:10.1038/s41467-019-10927-1 [MelonnPan] |
| `metabolic_contribution` | approximation | multi-omics | no | — | — |
| `metabolite_class_enrichment` | not stated | multi-omics | no | — | — |
| `metabolome_alpha` | not stated | multi-omics | no | — | — |
| `metabolome_marker` | not stated | multi-omics | no | — | — |
| `metabolome_pca` | not stated | multi-omics | no | — | — |
| `microbiome_alpha` | not stated | multi-omics | no | — | — |
| `microbiome_marker` | not stated | multi-omics | no | — | — |
| `microbiome_nmds` | not stated | multi-omics | no | — | — |
| `microbiome_pcoa` | not stated | multi-omics | no | — | — |
| `mimenet` | in the style of | multi-omics | yes | engine; provenance.engine; provenance.fidelity | MLPRegressor (scikit-learn), MiMeNet-style; Reiman D, Layden BT, Dai Y, et al. 2021, MiMeNet, PLoS Comput. Biol. 17:e1009021, doi:10.1371/journal.pcbi.1009021 [MiMe |
| `mmvec` | reimplementation | multi-omics | yes | engine; provenance.engine; provenance.fidelity | Morton JT, Aksenov AA, Nothias LF, et al. Learning representations of microbe-metabolite interactions. Nat. Methods 16:1; mmvec-numpy |
| `mofa` | published software | multi-omics | yes | engine; parameters.engine; provenance.engine | Argelaguet R, Arnol D, Bredikhin D, et al. MOFA+: a statistical framework for comprehensive integration of multi-modal s; auto |
| `network_sparcc` | not stated | multi-omics | no | — | — |
| `normalization` | not stated | multi-omics | no | — | — |
| `o2pls` | not stated | multi-omics | no | — | — |
| `omics_qc` | in the style of | multi-omics | yes | engine; provenance.engine; provenance.fidelity | Muller, Bamberger & Borenstein, Nat. Microbiol. 11:1153-1167 (2026), the review whose per-layer quality-control question; in the style of |
| `opls_da` | reimplementation | multi-omics | no | — | — |
| `outlier_detection` | not stated | multi-omics | no | — | — |
| `paired_differential_test` | not stated | multi-omics | yes | statistics.engine | python::scipy.stats.wilcoxon |
| `partial_mantel` | reimplementation | multi-omics | yes | engine; provenance.engine; provenance.fidelity | Legendre 2000, 'Comparison of permutation methods for the partial correlation and partial Mantel tests', J. Stat. Comput; partial-mantel-python |
| `permanova` | published software | multi-omics | no | — | — |
| `permanova_strata` | not stated | multi-omics | yes | statistics.engine | R::vegan::adonis2 |
| `power_analysis` | not stated | multi-omics | no | — | — |
| `procrustes` | reimplementation | multi-omics | yes | procrustes.engine | python::scipy.spatial.procrustes |
| `random_forest` | not stated | multi-omics | no | — | — |
| `rarefaction` | not stated | multi-omics | no | — | — |
| `rda` | not stated | multi-omics | no | — | — |
| `report_generator` | not stated | multi-omics | no | — | — |
| `rgcca` | approximation | multi-omics | yes | r_engine_used | False |
| `sample_linkage` | in the style of | multi-omics | yes | engine; provenance.engine; provenance.fidelity | Muller, Bamberger & Borenstein, Nat. Microbiol. 11:1153-1167 (2026), the review whose cross-layer sample-correspondence ; in the style of |
| `snf` | reimplementation | multi-omics | yes | engine; provenance.engine; provenance.fidelity | Wang et al. 2014, Similarity network fusion for aggregating data types on a genomic scale, Nat. Methods 11:333-337 (2014; reimplementation |
| `songbird` | not stated | multi-omics | no | — | — |
| `sparse_cca` | reimplementation | multi-omics | no | — | — |
| `spatial_gradient` | not stated | multi-omics | no | — | — |
| `spiec_easi` | reimplementation | multi-omics | yes | engine; r_engine_used | False; python::spiec-easi |
| `spls` | published software | multi-omics | yes | engine; provenance.engine; provenance.fidelity | Le Cao KA, Martin PGA, Robert-Granie C, Besse P. Sparse canonical methods for biological data integration: application t; R::mixOmics::spls |
| `taxonomy_bar` | not stated | multi-omics | no | — | — |
| `tsne` | not stated | multi-omics | no | — | — |
| `umap` | not stated | multi-omics | no | — | — |
| `upset` | not stated | multi-omics | no | — | — |
| `validation_plan` | in the style of | multi-omics | yes | engine; provenance.engine; provenance.fidelity | Muller, Bamberger & Borenstein 2026, Nat. Microbiol. 11:1153 (the review behind Meta2bAnalyst's eight-step protocol; the; in the style of |
| `volcano` | not stated | multi-omics | no | — | — |
| `wgcna` | published software | multi-omics | yes | engine; provenance.engine; provenance.fidelity | Langfelder P, Horvath S. WGCNA: an R package for weighted correlation network analysis. BMC Bioinformatics 9:559 (2008),; R::WGCNA::blockwiseModules |

## Table S67. Every false hit of the cross-study entity-resolution probes: the value named, the column returned and the method

A false hit is a returned column where the target schema holds no column of the probe's class (age, sex, diagnosis), whatever the returned column's own meaning (Methods; SM11). The method is the tier of the resolver that produced the hit: exact name, role synonym or normalized form. Probes whose value is not in one of the three classes are marked as such. Name alone produces the hits marked exact name; the role-synonym tier produces the rest except two.

| Source schema | Value named by the probe | Class | Target schema | Column returned | Method |
|------|------|------|------|------|------|
| hmp2_ibdmdb | `diagnosis` | diagnosis | gingival_261 | `Group` | synonym |
| hmp2_ibdmdb | `diagnosis` | diagnosis | saliva_multisite | `Group` | synonym |
| hmp2_ibdmdb | `diagnosis` | diagnosis | thomas2019_crc | `Group` | synonym |
| hmp2_ibdmdb | `diagnosis` | diagnosis | urine_multisite | `Group` | synonym |
| agp_2018 | `race` | not in a class | hmp2_ibdmdb | `race` | exact |
| gingival_261 | `Day` | not in a class | moving_pictures | `day` | normalized |
| gingival_261 | `Group` | not in a class | hmp2_ibdmdb | `diagnosis` | synonym |
| gingival_261 | `Group` | not in a class | saliva_multisite | `Group` | exact |
| gingival_261 | `Group` | not in a class | thomas2019_crc | `Group` | exact |
| gingival_261 | `Group` | not in a class | urine_multisite | `Group` | exact |
| gingival_261 | `Group_short` | not in a class | hmp2_ibdmdb | `diagnosis` | synonym |
| gingival_261 | `Group_short` | not in a class | saliva_multisite | `Group` | synonym |
| gingival_261 | `Group_short` | not in a class | thomas2019_crc | `Group` | synonym |
| gingival_261 | `Group_short` | not in a class | urine_multisite | `Group` | synonym |
| gingival_261 | `Timepoint` | not in a class | hmp2_ibdmdb | `diagnosis` | synonym |
| gingival_261 | `Timepoint` | not in a class | saliva_multisite | `Group` | synonym |
| gingival_261 | `Timepoint` | not in a class | thomas2019_crc | `Group` | synonym |
| gingival_261 | `Timepoint` | not in a class | urine_multisite | `Group` | synonym |
| gingival_261 | `Visit` | not in a class | hmp2_ibdmdb | `diagnosis` | synonym |
| gingival_261 | `Visit` | not in a class | saliva_multisite | `Group` | synonym |
| gingival_261 | `Visit` | not in a class | thomas2019_crc | `Group` | synonym |
| gingival_261 | `Visit` | not in a class | urine_multisite | `Group` | synonym |
| hmp2_ibdmdb | `race` | not in a class | agp_2018 | `race` | exact |
| moving_pictures | `day` | not in a class | gingival_261 | `Day` | normalized |
| saliva_multisite | `Group` | not in a class | gingival_261 | `Group` | exact |
| saliva_multisite | `Group` | not in a class | hmp2_ibdmdb | `diagnosis` | synonym |
| saliva_multisite | `Group` | not in a class | thomas2019_crc | `Group` | exact |
| saliva_multisite | `Group` | not in a class | urine_multisite | `Group` | exact |
| saliva_multisite | `Position` | not in a class | urine_multisite | `Position` | exact |
| thomas2019_crc | `Group` | not in a class | gingival_261 | `Group` | exact |
| thomas2019_crc | `Group` | not in a class | hmp2_ibdmdb | `diagnosis` | synonym |
| thomas2019_crc | `Group` | not in a class | saliva_multisite | `Group` | exact |
| thomas2019_crc | `Group` | not in a class | urine_multisite | `Group` | exact |
| urine_multisite | `Group` | not in a class | gingival_261 | `Group` | exact |
| urine_multisite | `Group` | not in a class | hmp2_ibdmdb | `diagnosis` | synonym |
| urine_multisite | `Group` | not in a class | saliva_multisite | `Group` | exact |
| urine_multisite | `Group` | not in a class | thomas2019_crc | `Group` | exact |
| urine_multisite | `Position` | not in a class | saliva_multisite | `Position` | exact |

