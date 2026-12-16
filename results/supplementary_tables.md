# Supplementary Tables (generated from frozen evidence; do not edit)

## Table S1. The module library (66 modules): description, required inputs and implementation provenance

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

## Table S2. Planning-accuracy benchmark items (n = 50)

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

## Table S3. Per-item outcomes by configuration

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

Sessions are file-name presets. Second labels are the labels agreed by two independent sessions (24).

| Set | Requests | Sources | To plan (first labels) | To refuse (first labels) | To plan / to refuse (second labels) | English | Chinese | Microbiome-only | Metabolome-only | Two-omics | No data | Modules referenced |
|------|------|------|------|------|------|------|------|------|------|------|------|------------------------------------------------------------|
| A | 23 | 7 | 18 | 5 | 9 / 11 | 16 | 7 | 16 | 3 | 4 | 0 | ancom_bc, cross_correlation, enterotype, functional_prediction, maaslin3, metabolic_contribution, metabolite_class_enrichment, metabolome_marker, microbiome_alpha, microbiome_marker, microbiome_pcoa, mmvec, opls_da, pathway_kegg, permanova, random_forest, rarefaction, unifrac |
| B | 86 | 6 | 40 | 46 | 14 / 68 | 43 | 43 | 41 | 0 | 41 | 4 | cross_correlation, envfit, functional_prediction, heatmap, maaslin3, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, normalization, opls_da, pathway_kegg, permanova, strain_analyzer, taxonomy_bar, unifrac, upset, volcano |
| C | 35 | 4 | 12 | 23 | 7 / 26 | 17 | 18 | 29 | 4 | 1 | 1 | aldex2, anosim, cross_correlation, mantel_test, metabolome_pca, microbiome_alpha, microbiome_pcoa, network_sparcc, normalization |
| D | 76 | 4 | 18 | 58 | 15 / 58 | 38 | 38 | 54 | 0 | 22 | 0 | heatmap, microbiome_alpha, microbiome_marker, microbiome_pcoa, normalization, permanova, power_analysis, rarefaction, unifrac |
| E | 70 | 4 | 15 | 55 | 11 / 57 | 35 | 35 | 28 | 12 | 30 | 0 | aldex2, cross_correlation, diablo, heatmap, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_pcoa, normalization, permanova |
| F | 91 | 4 | 36 | 55 | 36 / 51 | 45 | 46 | 0 | 14 | 77 | 0 | aldex2, cross_correlation, heatmap, imputation, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_nmds, microbiome_pcoa, normalization, opls_da, paired_differential_test, pathway_kegg, permanova, random_forest, rarefaction, unifrac, volcano |

## Table S6. How each request set was authored, in the words of its item file

| Set | Author | Papers chosen by | Record of the item file |
|------|------|---------------------|------------------------------------------------------------|
| A | working session | development working session; source texts not kept | Held-out planning-accuracy benchmark (round 15, 2026-12-13). Items are derived from the Methods sections of published studies that were NOT used to author or tune the 50-request development benchmark: Moving Pictures (Caporaso et al. 2011, Genome Biol), EMP release 1 (Thompson et al. 2017, Nature), American Gut Project (McDonald et al. 2018, mSystems), Thomas et al. 2019 (Nat Med, CRC shotgun), Li et al. 2025 (Front Microbiol, osteosarcoma microbiome-metabolome), Cosma et al. 2025/2026 (PLoS ONE, cross-omics prediction), plus two method-name-anchored cross-omics requests whose method provenance is a 2025 field review (PMC12010094). Each item records the verbatim source sentence (or its faithful translation into the query language). Reference module sets contain exactly the modules the query names; refusal items name analyses that are genuinely outside the platform (absent module or absen |
| B | isolated session | prescribed searches given in the session's brief (45) | Held-out benchmark B. Authored 2026-12-14 by an isolated agent session that was given only the module catalogue and the source papers (blind to the platform's planner internals and to all earlier benchmark items and results). Procedure: the six prescribed web searches were run in order (searches 2 and 6 needed one rephrased retry because the first result lists contained only reviews or methods-development papers); for each search the first open-access primary research article with PMC/Europe PMC full text and a Methods section containing at least four analysis steps was taken, giving six papers (P1 Liu 2025, P2 Aya 2025, P3 Vogel 2025, P4 Xie 2023, P5 Nishimoto 2023, P6 Azaroual 2022; the year tokens in the queries acted only as search hints). For each paper the Methods were read and every distinct statistical/bioinformatic step downstream of sequencing or data acquisition was enumerated |
| C | isolated session | prescribed searches given in the session's brief (45) | Held-out set C. Authored 2026-12-14 by an isolated agent session given only the module catalogue and the source papers (blind to the platform's planner and to all earlier benchmark items and results). Procedure: five prescribed WebSearch queries were run in order (saliva/plaque oral microbiome; soil rhizosphere; metabolomics + gut microbiome; skin microbiome; marine microbial community), taking the first open-access primary research article with a PMC full text and a Methods section containing at least 5 distinct statistical/bioinformatic steps from each search; searches 1, 2, 4 and 5 were rate-limited on the first attempt and repeated, search 3 was repeated with a rephrased query, and the search-5 paper was not needed because four papers had already qualified, so the resulting papers are an oral salivary 16S machine-learning study (P1), a tobacco rhizosphere 16S/ITS study (P2), a fecal  |
| D | isolated session | prescribed searches given in the session's brief (45) | Authored 2026-12-14 by an isolated session given only the module catalogue (heldout_b_module_catalogue.txt) and the source papers; no planner code, configuration or earlier benchmark set was opened. Procedure: the five prescribed searches were run in order with the web-search tool and the first open-access primary research article with a PMC full text and at least five distinct statistical/bioinformatic steps in its Methods was taken from each. Searches actually run: (1) 'rumen cattle gut microbiome 16S rRNA research article PMC' -> P1, McGovern et al. 2018, PMC6097346; (2) 'freshwater lake microbial community 16S rRNA diversity research article PMC' -> P2, Nakatsu et al. 2019, PMC6527805; (3) 'gut microbiome targeted metabolomics intervention trial research article PMC' returned only reviews and non-PMC pages, so it was rephrased once as 'randomized controlled trial fecal 16S rRNA seque |
| E | isolated session | prescribed searches given in the session's brief (45) | Authored 2026-12-14 by an isolated session that was given only the module catalogue and the source papers (it saw no planner code, prompts or earlier benchmark sets). Procedure: the four prescribed web searches were run once each, in order (coral microbiome 16S rRNA; serum untargeted LC-MS metabolomics biomarkers case-control; gut microbiome and serum metabolomics cohort; wastewater activated sludge 16S rRNA). For each search the result list was walked downwards to the first open-access primary research article with a PMC full text and at least five distinct statistical or bioinformatic steps in its Methods: search 1 qualified on its second hit (the first hit is a review and has no Methods section), search 2 on its first hit, search 3 on its second hit (the first hit reports serum metabolomics only, with no 16S or shotgun layer; the second result linked to a publisher page, so its PMC re |
| F | isolated session | prescribed searches, fixed in a committed brief | Authored 2026-12-14 by an isolated session that received only the module catalogue, the reference rule and the four prescribed searches. Each search was run once through the Europe PMC REST API (sorted by publication date, most recent first) and the result list was walked downwards to the first qualifying paper: search 1 qualified at rank 2 (1 result skipped: review); search 2 qualified at rank 11 (10 skipped: 1 already taken as P1 and carrying a microbiome layer, 3 further papers carrying a microbiome layer, 5 judged not to be metabolomics studies because metabolomics was only an auxiliary assay in a study of another kind, 1 with no Methods section in the JATS full text); search 3 qualified at rank 2 (1 skipped: the paper already taken as P1); search 4 qualified at rank 7 (6 skipped: 5 reviews, 1 whose JATS Methods contain no analysis steps because they are delegated to supporting infor |

The authoring briefs of sets F, G and H are `heldout_{f,g,h}_authoring_brief.md`; the briefs of sets B to E were given in the first message of their sessions and are kept verbatim under `results/session_ledger/briefs/` (45).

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

## Table S9. Held-out comparison under the first labels: every set × planner cell

Status is derived from the commit histories (11). Decomposition of the plan items: exact; reference planned with extra modules only; part of the reference; refused; planned without the reference.

| Set | Planner | Status | Exact | Wilson 95% | Refusals | Wilson 95% | Exact | Extra only | Part | Refused | Without | Macro P | Macro R |
|------|-------|------|------|------|------|------|------|------|------|------|------|------|------|
| A | Baseline | blind | 11/18 | [0.386, 0.797] | 3/5 | [0.231, 0.882] | 11 | 1 | 1 | 1 | 4 | 0.704 | 0.694 |
| A | Iteration 1 | repair source | 15/18 | [0.608, 0.942] | 5/5 | [0.566, 1.0] | 15 | 2 | 1 | 0 | 0 | 0.944 | 0.972 |
| A | Iteration 2 | in-distribution | 14/18 | [0.548, 0.91] | 5/5 | [0.566, 1.0] | 14 | 2 | 2 | 0 | 0 | 0.944 | 0.944 |
| A | Iteration 3 | in-distribution | 14/18 | [0.548, 0.91] | 5/5 | [0.566, 1.0] | 14 | 2 | 2 | 0 | 0 | 0.944 | 0.944 |
| A | Iteration 4 (rule mode) | in-distribution | 14/18 | [0.548, 0.91] | 5/5 | [0.566, 1.0] | 14 | 2 | 2 | 0 | 0 | 0.944 | 0.944 |
| A | Language model, prompt v0 | in-distribution | 14/18 | [0.548, 0.91] | 5/5 | [0.566, 1.0] | 14 | 1 | 2 | 0 | 1 | 0.917 | 0.889 |
| B | Baseline | blind | 20/40 | [0.352, 0.648] | 24/46 | [0.381, 0.659] | 20 | 12 | 1 | 3 | 4 | 0.658 | 0.812 |
| B | Iteration 1 | in-distribution | 20/40 | [0.352, 0.648] | 25/46 | [0.402, 0.678] | 20 | 12 | 0 | 6 | 2 | 0.633 | 0.8 |
| B | Iteration 2 | repair source | 31/40 | [0.625, 0.877] | 41/46 | [0.77, 0.953] | 31 | 5 | 1 | 2 | 1 | 0.863 | 0.912 |
| B | Iteration 3 | in-distribution | 32/40 | [0.652, 0.895] | 42/46 | [0.797, 0.966] | 32 | 4 | 1 | 2 | 1 | 0.875 | 0.912 |
| B | Iteration 4 (rule mode) | in-distribution | 33/40 | [0.681, 0.913] | 42/46 | [0.797, 0.966] | 33 | 4 | 1 | 1 | 1 | 0.9 | 0.938 |
| B | Language model, prompt v0 | in-distribution | 23/40 | [0.422, 0.715] | 46/46 | [0.923, 1.0] | 23 | 2 | 0 | 15 | 0 | 0.6 | 0.625 |
| C | Baseline | blind | 7/12 | [0.32, 0.807] | 15/23 | [0.449, 0.812] | 7 | 1 | 0 | 2 | 2 | 0.625 | 0.667 |
| C | Iteration 1 | blind | 7/12 | [0.32, 0.807] | 15/23 | [0.449, 0.812] | 7 | 1 | 0 | 2 | 2 | 0.625 | 0.667 |
| C | Iteration 2 | blind, freeze recorded with the items | 7/12 | [0.32, 0.807] | 16/23 | [0.491, 0.844] | 7 | 2 | 0 | 2 | 1 | 0.653 | 0.75 |
| C | Iteration 3 | repair source | 10/12 | [0.552, 0.953] | 23/23 | [0.857, 1.0] | 10 | 0 | 0 | 2 | 0 | 0.833 | 0.833 |
| C | Iteration 4 (rule mode) | in-distribution | 10/12 | [0.552, 0.953] | 23/23 | [0.857, 1.0] | 10 | 0 | 0 | 1 | 1 | 0.833 | 0.833 |
| C | Language model, prompt v0 | in-distribution | 10/12 | [0.552, 0.953] | 22/23 | [0.79, 0.992] | 10 | 0 | 0 | 2 | 0 | 0.833 | 0.833 |
| D | Baseline | blind | 5/18 | [0.125, 0.509] | 30/58 | [0.392, 0.641] | 5 | 4 | 1 | 7 | 1 | 0.454 | 0.528 |
| D | Iteration 1 | blind | 6/18 | [0.163, 0.563] | 32/58 | [0.425, 0.673] | 6 | 4 | 0 | 6 | 2 | 0.454 | 0.556 |
| D | Iteration 2 | blind | 9/18 | [0.29, 0.71] | 34/58 | [0.458, 0.704] | 9 | 2 | 0 | 6 | 1 | 0.556 | 0.611 |
| D | Iteration 3 | blind, freeze recorded with the items | 9/18 | [0.29, 0.71] | 35/58 | [0.475, 0.719] | 9 | 1 | 0 | 7 | 1 | 0.528 | 0.556 |
| D | Iteration 4 (rule mode) | repair source | 18/18 | [0.824, 1.0] | 47/58 | [0.691, 0.891] | 18 | 0 | 0 | 0 | 0 | 1.0 | 1.0 |
| D | Language model, prompt v0 | in-distribution | 16/18 | [0.672, 0.969] | 53/58 | [0.814, 0.963] | 16 | 1 | 0 | 1 | 0 | 0.917 | 0.944 |
| E | Baseline | blind | 4/15 | [0.109, 0.52] | 34/55 | [0.486, 0.735] | 4 | 5 | 0 | 4 | 2 | 0.38 | 0.6 |
| E | Iteration 1 | blind | 2/15 | [0.037, 0.379] | 40/55 | [0.598, 0.827] | 2 | 7 | 0 | 4 | 2 | 0.313 | 0.6 |
| E | Iteration 2 | blind | 5/15 | [0.152, 0.583] | 46/55 | [0.717, 0.911] | 5 | 5 | 0 | 4 | 1 | 0.446 | 0.667 |
| E | Iteration 3 | blind | 5/15 | [0.152, 0.583] | 46/55 | [0.717, 0.911] | 5 | 5 | 0 | 4 | 1 | 0.446 | 0.667 |
| E | Iteration 4 (rule mode) | blind | 5/15 | [0.152, 0.583] | 46/55 | [0.717, 0.911] | 5 | 5 | 0 | 4 | 1 | 0.446 | 0.667 |
| E | Language model, prompt v0 | in-distribution | 14/15 | [0.702, 0.988] | 52/55 | [0.851, 0.981] | 14 | 1 | 0 | 0 | 0 | 0.967 | 1.0 |
| F | Baseline | blind | 16/36 | [0.295, 0.604] | 30/55 | [0.415, 0.67] | 16 | 11 | 2 | 2 | 5 | 0.622 | 0.778 |
| F | Iteration 1 | blind | 17/36 | [0.32, 0.63] | 35/55 | [0.504, 0.751] | 17 | 10 | 2 | 4 | 3 | 0.653 | 0.778 |
| F | Iteration 2 | blind | 20/36 | [0.396, 0.705] | 36/55 | [0.523, 0.766] | 20 | 8 | 1 | 5 | 2 | 0.679 | 0.792 |
| F | Iteration 3 | blind | 23/36 | [0.476, 0.775] | 37/55 | [0.541, 0.782] | 23 | 5 | 1 | 5 | 2 | 0.725 | 0.792 |
| F | Iteration 4 (rule mode) | blind | 23/36 | [0.476, 0.775] | 37/55 | [0.541, 0.782] | 23 | 5 | 1 | 5 | 2 | 0.741 | 0.792 |
| F | Language model, prompt v0 | blind | 34/36 | [0.819, 0.985] | 46/55 | [0.717, 0.911] | 34 | 0 | 2 | 0 | 0 | 1.0 | 0.972 |

## Table S10. Every frozen run under both label sets, without the disputed requests, and without the debatable requests

Each cell: requests planned exactly; requests correctly refused. Every run was re-scored from its recorded output; nothing was run again. A request is disputed when the two labelling sessions differ or the agreed label is not the first label; debatable when at least one session flagged the rule as leaving room for another decision. Without the disputed requests the two label sets give the same score by construction, since an undisputed request keeps its first label.

| Set | Planner | First labels | Labels agreed by both sessions | First labels, without disputed | Agreed labels, without disputed | First labels, without debatable | Agreed labels, without debatable |
|------|-------|------|------|------|------|------|------|
| A | Baseline | 11/18; 3/5 | 6/9; 4/11 | 6/8; 3/5 | 6/8; 3/5 | 4/5; 3/5 | 4/5; 3/5 |
| A | Iteration 1 | 15/18; 5/5 | 8/9; 5/11 | 8/8; 5/5 | 8/8; 5/5 | 5/5; 5/5 | 5/5; 5/5 |
| A | Iteration 2 | 14/18; 5/5 | 9/9; 5/11 | 8/8; 5/5 | 8/8; 5/5 | 4/5; 5/5 | 4/5; 5/5 |
| A | Iteration 3 | 14/18; 5/5 | 9/9; 5/11 | 8/8; 5/5 | 8/8; 5/5 | 4/5; 5/5 | 4/5; 5/5 |
| A | Iteration 4 (rule mode) | 14/18; 5/5 | 9/9; 5/11 | 8/8; 5/5 | 8/8; 5/5 | 4/5; 5/5 | 4/5; 5/5 |
| A | Language model, prompt v0 | 14/18; 5/5 | 9/9; 5/11 | 8/8; 5/5 | 8/8; 5/5 | 4/5; 5/5 | 4/5; 5/5 |
| B | Baseline | 20/40; 24/46 | 4/14; 25/68 | 3/12; 24/46 | 3/12; 24/46 | 4/6; 22/41 | 0/2; 26/45 |
| B | Iteration 1 | 20/40; 25/46 | 5/14; 27/68 | 4/12; 25/46 | 4/12; 25/46 | 3/6; 23/41 | 0/2; 26/45 |
| B | Iteration 2 | 31/40; 41/46 | 10/14; 42/68 | 9/12; 41/46 | 9/12; 41/46 | 5/6; 38/41 | 2/2; 41/45 |
| B | Iteration 3 | 32/40; 42/46 | 10/14; 43/68 | 9/12; 42/46 | 9/12; 42/46 | 5/6; 38/41 | 2/2; 41/45 |
| B | Iteration 4 (rule mode) | 33/40; 42/46 | 11/14; 43/68 | 10/12; 42/46 | 10/12; 42/46 | 5/6; 38/41 | 2/2; 41/45 |
| B | Language model, prompt v0 | 23/40; 46/46 | 10/14; 55/68 | 9/12; 46/46 | 9/12; 46/46 | 3/6; 41/41 | 2/2; 42/45 |
| C | Baseline | 7/12; 15/23 | 5/7; 17/26 | 5/7; 15/23 | 5/7; 15/23 | 4/5; 13/20 | 4/4; 13/21 |
| C | Iteration 1 | 7/12; 15/23 | 5/7; 17/26 | 5/7; 15/23 | 5/7; 15/23 | 4/5; 13/20 | 4/4; 13/21 |
| C | Iteration 2 | 7/12; 16/23 | 5/7; 18/26 | 5/7; 16/23 | 5/7; 16/23 | 4/5; 14/20 | 4/4; 14/21 |
| C | Iteration 3 | 10/12; 23/23 | 7/7; 25/26 | 7/7; 23/23 | 7/7; 23/23 | 4/5; 20/20 | 4/4; 20/21 |
| C | Iteration 4 (rule mode) | 10/12; 23/23 | 7/7; 24/26 | 7/7; 23/23 | 7/7; 23/23 | 4/5; 20/20 | 4/4; 20/21 |
| C | Language model, prompt v0 | 10/12; 22/23 | 7/7; 24/26 | 7/7; 22/23 | 7/7; 22/23 | 4/5; 20/20 | 4/4; 20/21 |
| D | Baseline | 5/18; 30/58 | 4/15; 30/58 | 3/14; 30/57 | 3/14; 30/57 | 2/6; 27/48 | 2/6; 27/48 |
| D | Iteration 1 | 6/18; 32/58 | 4/15; 32/58 | 3/14; 32/57 | 3/14; 32/57 | 2/6; 27/48 | 2/6; 27/48 |
| D | Iteration 2 | 9/18; 34/58 | 7/15; 34/58 | 6/14; 34/57 | 6/14; 34/57 | 4/6; 28/48 | 4/6; 28/48 |
| D | Iteration 3 | 9/18; 35/58 | 6/15; 35/58 | 6/14; 35/57 | 6/14; 35/57 | 4/6; 29/48 | 4/6; 29/48 |
| D | Iteration 4 (rule mode) | 18/18; 47/58 | 14/15; 47/58 | 14/14; 47/57 | 14/14; 47/57 | 6/6; 41/48 | 6/6; 41/48 |
| D | Language model, prompt v0 | 16/18; 53/58 | 14/15; 53/58 | 13/14; 53/57 | 13/14; 53/57 | 6/6; 46/48 | 6/6; 46/48 |
| E | Baseline | 4/15; 34/55 | 1/11; 34/57 | 1/10; 33/53 | 1/10; 33/53 | 0/4; 31/51 | 0/4; 31/51 |
| E | Iteration 1 | 2/15; 40/55 | 1/11; 40/57 | 1/10; 39/53 | 1/10; 39/53 | 0/4; 37/51 | 0/4; 37/51 |
| E | Iteration 2 | 5/15; 46/55 | 3/11; 46/57 | 3/10; 45/53 | 3/10; 45/53 | 0/4; 43/51 | 0/4; 43/51 |
| E | Iteration 3 | 5/15; 46/55 | 3/11; 46/57 | 3/10; 45/53 | 3/10; 45/53 | 0/4; 43/51 | 0/4; 43/51 |
| E | Iteration 4 (rule mode) | 5/15; 46/55 | 3/11; 46/57 | 3/10; 45/53 | 3/10; 45/53 | 0/4; 43/51 | 0/4; 43/51 |
| E | Language model, prompt v0 | 14/15; 52/55 | 10/11; 51/57 | 9/10; 51/53 | 9/10; 51/53 | 4/4; 50/51 | 4/4; 50/51 |
| F | Baseline | 16/36; 30/55 | 17/36; 29/51 | 14/32; 29/51 | 14/32; 29/51 | 9/16; 25/41 | 9/16; 25/41 |
| F | Iteration 1 | 17/36; 35/55 | 17/36; 34/51 | 15/32; 34/51 | 15/32; 34/51 | 10/16; 28/41 | 10/16; 28/41 |
| F | Iteration 2 | 20/36; 36/55 | 20/36; 35/51 | 18/32; 35/51 | 18/32; 35/51 | 12/16; 30/41 | 12/16; 30/41 |
| F | Iteration 3 | 23/36; 37/55 | 23/36; 36/51 | 21/32; 36/51 | 21/32; 36/51 | 14/16; 31/41 | 14/16; 31/41 |
| F | Iteration 4 (rule mode) | 23/36; 37/55 | 23/36; 36/51 | 21/32; 36/51 | 21/32; 36/51 | 14/16; 31/41 | 14/16; 31/41 |
| F | Language model, prompt v0 | 34/36; 46/55 | 36/36; 46/51 | 32/32; 46/51 | 32/32; 46/51 | 16/16; 40/41 | 16/16; 40/41 |

## Table S11. Blinding timeline, derived from the commit histories of both repositories, with the status of every cell

Local time (UTC+8). git histories of both repositories (paper repository HEAD, software repository HEAD); local time UTC+8. A rule-planner version is frozen at the earliest time its exact planner source is evidenced; a language-model prompt at the first commit that holds the prompt file. blind only when the version's content is evidenced in an earlier commit than the one holding the set's items and earlier than the first committed run; a freeze recorded with the items or with the run is qualified and excluded from strictly blind pools

| Version | Kind | sha256 (prefix) | Frozen at | Evidenced by | Hash first recorded in the paper repository | Content first in the software repository | Software commit | Minutes from freeze to software commit | Registry = shipped |
|---|---|---|---|---|---|---|---|---|---|
| Baseline | rule planner | 30454f79 | 2026-12-04 10:22:44 | software (73d5fd4) | 2026-12-14 09:17:45 (328ba8e) | 2026-12-04 10:22:44 (73d5fd4) | 5d5039b 2026-12-14 09:17:33 | 238.9 | yes |
| Iteration 1 | rule planner | dabd9295 | 2026-12-14 10:02:02 | paper (hash in a commit message) (7903c73) | 2026-12-14 10:02:02 (7903c73) | 2026-12-14 10:45:14 (e94dc99) | e94dc99 2026-12-14 10:45:14 | 0.7 | yes |
| Iteration 2 | rule planner | 879badb7 | 2026-12-14 10:46:36 | paper (hash in a commit message) (20771a9) | 2026-12-14 10:46:36 (20771a9) | 2026-12-14 10:56:16 (313875b) | 313875b 2026-12-14 10:56:16 | 0.2 | yes |
| Iteration 3 | rule planner | dc776d57 | 2026-12-14 11:12:06 | paper (hash in a commit message) (ff15395) | 2026-12-14 11:12:06 (ff15395) | 2026-12-14 11:18:54 (4cc130d) | 4cc130d 2026-12-14 11:18:54 | 0.1 | yes |
| Iteration 4 (rule mode) | rule planner | 60646d33 | 2026-12-14 11:39:38 | paper (hash in a commit message) (a1e7dac) | 2026-12-14 11:39:38 (a1e7dac) | 2026-12-14 12:13:42 (d9a2199) | d9a2199 2026-12-14 12:13:42 | 0.6 | yes |
| Language model, prompt v0 | language-model prompt | a15c1706 | 2026-12-14 13:12:39 | paper repository (14d8b8e) | – | – | – | – | – |

| Set | Authoring brief committed | Items committed | Pre-registration committed | A run of any version first committed |
|---|---|---|---|---|
| A | – | 2026-12-13 23:52:32 (0bb14be) | – | 2026-12-13 23:52:32 (0bb14be) |
| B | – | 2026-12-14 09:52:02 (9b620e7) | – | 2026-12-14 09:56:13 (ce00f57) |
| C | – | 2026-12-14 10:46:36 (20771a9) | 2026-12-14 10:46:36 (20771a9) | 2026-12-14 10:54:51 (399350d) |
| D | – | 2026-12-14 11:12:06 (ff15395) | 2026-12-14 11:15:22 (98a7dbf) | 2026-12-14 11:18:56 (4a84f8e) |
| E | – | 2026-12-14 11:52:30 (ad5e5b3) | 2026-12-14 11:52:30 (ad5e5b3) | 2026-12-14 12:04:10 (1232e25) |
| F | 2026-12-14 13:51:37 (491d65a) | 2026-12-14 14:59:18 (c8d5f0d) | 2026-12-14 14:59:18 (c8d5f0d) | 2026-12-14 15:13:07 (9c46235) |

| Set | Version | File tag | Status | Partly exposed | Version frozen | Evidenced in | Items committed | This version's run first committed | Check |
|---|---|---|---|---|---|---|---|---|---|
| A | Baseline | prefix | blind | no | 2026-12-04 10:22:44 | software | 2026-12-13 23:52:32 | 2026-12-13 23:52:32 | passes |
| A | Iteration 1 | postfix | repair source | no | 2026-12-14 10:02:02 | paper (hash in a commit message) | 2026-12-13 23:52:32 | 2026-12-14 10:02:02 | passes |
| A | Iteration 2 | post2 | in-distribution | no | 2026-12-14 10:46:36 | paper (hash in a commit message) | 2026-12-13 23:52:32 | 2026-12-14 10:54:51 | passes |
| A | Iteration 3 | post3 | in-distribution | no | 2026-12-14 11:12:06 | paper (hash in a commit message) | 2026-12-13 23:52:32 | 2026-12-14 11:12:06 | passes |
| A | Iteration 4 (rule mode) | post4 | in-distribution | no | 2026-12-14 11:39:38 | paper (hash in a commit message) | 2026-12-13 23:52:32 | 2026-12-14 11:39:38 | passes |
| A | Language model, prompt v0 | llmv0 | in-distribution | no | 2026-12-14 13:12:39 | paper | 2026-12-13 23:52:32 | 2026-12-14 13:42:05 | passes |
| B | Baseline | prefix | blind | no | 2026-12-04 10:22:44 | software | 2026-12-14 09:52:02 | 2026-12-14 09:56:13 | passes |
| B | Iteration 1 | postfix | in-distribution | no | 2026-12-14 10:02:02 | paper (hash in a commit message) | 2026-12-14 09:52:02 | 2026-12-14 10:02:02 | passes |
| B | Iteration 2 | post2 | repair source | no | 2026-12-14 10:46:36 | paper (hash in a commit message) | 2026-12-14 09:52:02 | 2026-12-14 10:54:51 | passes |
| B | Iteration 3 | post3 | in-distribution | no | 2026-12-14 11:12:06 | paper (hash in a commit message) | 2026-12-14 09:52:02 | 2026-12-14 11:12:06 | passes |
| B | Iteration 4 (rule mode) | post4 | in-distribution | no | 2026-12-14 11:39:38 | paper (hash in a commit message) | 2026-12-14 09:52:02 | 2026-12-14 11:39:38 | passes |
| B | Language model, prompt v0 | llmv0 | in-distribution | no | 2026-12-14 13:12:39 | paper | 2026-12-14 09:52:02 | 2026-12-14 13:52:44 | passes |
| C | Baseline | base | blind | no | 2026-12-04 10:22:44 | software | 2026-12-14 10:46:36 | 2026-12-14 10:54:51 | passes |
| C | Iteration 1 | prefix | blind | no | 2026-12-14 10:02:02 | paper (hash in a commit message) | 2026-12-14 10:46:36 | 2026-12-14 10:54:51 | passes |
| C | Iteration 2 | postfix | blind, freeze recorded with the items | yes | 2026-12-14 10:46:36 | paper (hash in a commit message) | 2026-12-14 10:46:36 | 2026-12-14 10:54:51 | passes |
| C | Iteration 3 | post3 | repair source | no | 2026-12-14 11:12:06 | paper (hash in a commit message) | 2026-12-14 10:46:36 | 2026-12-14 11:12:06 | passes |
| C | Iteration 4 (rule mode) | post4 | in-distribution | no | 2026-12-14 11:39:38 | paper (hash in a commit message) | 2026-12-14 10:46:36 | 2026-12-14 11:39:38 | passes |
| C | Language model, prompt v0 | llmv0 | in-distribution | no | 2026-12-14 13:12:39 | paper | 2026-12-14 10:46:36 | 2026-12-14 13:42:05 | passes |
| D | Baseline | base | blind | no | 2026-12-04 10:22:44 | software | 2026-12-14 11:12:06 | 2026-12-14 11:18:56 | passes |
| D | Iteration 1 | it1 | blind | no | 2026-12-14 10:02:02 | paper (hash in a commit message) | 2026-12-14 11:12:06 | 2026-12-14 11:18:56 | passes |
| D | Iteration 2 | it2 | blind | no | 2026-12-14 10:46:36 | paper (hash in a commit message) | 2026-12-14 11:12:06 | 2026-12-14 11:18:56 | passes |
| D | Iteration 3 | it3 | blind, freeze recorded with the items | no | 2026-12-14 11:12:06 | paper (hash in a commit message) | 2026-12-14 11:12:06 | 2026-12-14 11:18:56 | passes |
| D | Iteration 4 (rule mode) | post4 | repair source | no | 2026-12-14 11:39:38 | paper (hash in a commit message) | 2026-12-14 11:12:06 | 2026-12-14 11:39:38 | passes |
| D | Language model, prompt v0 | llmv0 | in-distribution | no | 2026-12-14 13:12:39 | paper | 2026-12-14 11:12:06 | 2026-12-14 13:42:05 | passes |
| E | Baseline | base | blind | no | 2026-12-04 10:22:44 | software | 2026-12-14 11:52:30 | 2026-12-14 12:04:10 | passes |
| E | Iteration 1 | it1 | blind | no | 2026-12-14 10:02:02 | paper (hash in a commit message) | 2026-12-14 11:52:30 | 2026-12-14 12:04:10 | passes |
| E | Iteration 2 | it2 | blind | no | 2026-12-14 10:46:36 | paper (hash in a commit message) | 2026-12-14 11:52:30 | 2026-12-14 12:04:10 | passes |
| E | Iteration 3 | it3 | blind | no | 2026-12-14 11:12:06 | paper (hash in a commit message) | 2026-12-14 11:52:30 | 2026-12-14 12:04:10 | passes |
| E | Iteration 4 (rule mode) | it4 | blind | no | 2026-12-14 11:39:38 | paper (hash in a commit message) | 2026-12-14 11:52:30 | 2026-12-14 12:04:10 | passes |
| E | Language model, prompt v0 | llmv0 | in-distribution | no | 2026-12-14 13:12:39 | paper | 2026-12-14 11:52:30 | 2026-12-14 13:42:05 | passes |
| F | Baseline | base | blind | no | 2026-12-04 10:22:44 | software | 2026-12-14 14:59:18 | 2026-12-14 15:13:07 | passes |
| F | Iteration 1 | it1 | blind | no | 2026-12-14 10:02:02 | paper (hash in a commit message) | 2026-12-14 14:59:18 | 2026-12-14 15:13:07 | passes |
| F | Iteration 2 | it2 | blind | no | 2026-12-14 10:46:36 | paper (hash in a commit message) | 2026-12-14 14:59:18 | 2026-12-14 15:13:07 | passes |
| F | Iteration 3 | it3 | blind | no | 2026-12-14 11:12:06 | paper (hash in a commit message) | 2026-12-14 14:59:18 | 2026-12-14 15:13:07 | passes |
| F | Iteration 4 (rule mode) | it4 | blind | no | 2026-12-14 11:39:38 | paper (hash in a commit message) | 2026-12-14 14:59:18 | 2026-12-14 15:13:07 | passes |
| F | Language model, prompt v0 | llmv0 | blind | no | 2026-12-14 13:12:39 | paper | 2026-12-14 14:59:18 | 2026-12-14 15:16:58 | passes |

GitHub's public activity feed, fetched 2026-12-14T08:45:45Z, lists 8 push events; the earliest one that contains each commit is in `results/planner_benchmark/BLINDING_TIMELINE.md`. No push event exists for the commits of 13 and 14 December, so no time independent of the committer's clock is on record for this study.

## Table S12. Transfer matrix under the first labels: each repair against the version before it, in requests

Open refusal failures: requests to refuse that the earlier version did not refuse. A reading fixed in advance exists only for the cells that carry one (15). The strictly blind pool leaves out the qualified cells (Table 1).

| Repair | Set or pool | Status of the later version | Refusals correct | Gained | Lost | Open failures before | Exact | Gained | Lost | Reading fixed in advance |
|-------|------|------|------|------|------|------|------|------|------|------|
| Iteration 1 | A | repair source | 3 → 5 of 5 | 2 | 0 | 2 | 11 → 15 of 18 | 5 | 1 |  |
| Iteration 1 | B | in-distribution | 24 → 25 of 46 | 5 | 4 | 22 | 20 → 20 of 40 | 2 | 2 |  |
| Iteration 1 | C | blind | 15 → 15 of 23 | 1 | 1 | 8 | 7 → 7 of 12 | 0 | 0 |  |
| Iteration 1 | D | blind | 30 → 32 of 58 | 5 | 3 | 28 | 5 → 6 of 18 | 1 | 0 |  |
| Iteration 1 | E | blind | 34 → 40 of 55 | 8 | 2 | 21 | 4 → 2 of 15 | 0 | 2 |  |
| Iteration 1 | F | blind | 30 → 35 of 55 | 9 | 4 | 25 | 16 → 17 of 36 | 1 | 0 |  |
| Iteration 1 | strict blind pool: C, D, E, F | blind | net +13 of 191 | 23 | 10 | 82 | net exact +0 of 81 |  |  |  |
| Iteration 1 | blind pool: C, D, E, F | blind or qualified | net +13 of 191 | 23 | 10 | 82 | net exact +0 of 81 |  |  |  |
| Iteration 2 | A | in-distribution | 5 → 5 of 5 | 0 | 0 | 0 | 15 → 14 of 18 | 0 | 1 |  |
| Iteration 2 | B | repair source | 25 → 41 of 46 | 16 | 0 | 21 | 20 → 31 of 40 | 11 | 0 |  |
| Iteration 2 | C | blind, freeze recorded with the items | 15 → 16 of 23 | 1 | 0 | 8 | 7 → 7 of 12 | 0 | 0 | transferred without loss |
| Iteration 2 | D | blind | 32 → 34 of 58 | 2 | 0 | 26 | 6 → 9 of 18 | 3 | 0 |  |
| Iteration 2 | E | blind | 40 → 46 of 55 | 7 | 1 | 15 | 2 → 5 of 15 | 3 | 0 |  |
| Iteration 2 | F | blind | 35 → 36 of 55 | 4 | 3 | 20 | 17 → 20 of 36 | 3 | 0 |  |
| Iteration 2 | strict blind pool: D, E, F | blind | net +9 of 168 | 13 | 4 | 61 | net exact +9 of 69 |  |  |  |
| Iteration 2 | blind pool: C, D, E, F | blind or qualified | net +10 of 191 | 14 | 4 | 69 | net exact +9 of 81 |  |  |  |
| Iteration 3 | A | in-distribution | 5 → 5 of 5 | 0 | 0 | 0 | 14 → 14 of 18 | 0 | 0 |  |
| Iteration 3 | B | in-distribution | 41 → 42 of 46 | 1 | 0 | 5 | 31 → 32 of 40 | 1 | 0 |  |
| Iteration 3 | C | repair source | 16 → 23 of 23 | 7 | 0 | 7 | 7 → 10 of 12 | 3 | 0 |  |
| Iteration 3 | D | blind, freeze recorded with the items | 34 → 35 of 58 | 1 | 0 | 24 | 9 → 9 of 18 | 1 | 1 | transferred without loss |
| Iteration 3 | E | blind | 46 → 46 of 55 | 0 | 0 | 9 | 5 → 5 of 15 | 0 | 0 |  |
| Iteration 3 | F | blind | 36 → 37 of 55 | 1 | 0 | 19 | 20 → 23 of 36 | 3 | 0 |  |
| Iteration 3 | strict blind pool: E, F | blind | net +1 of 110 | 1 | 0 | 28 | net exact +3 of 51 |  |  |  |
| Iteration 3 | blind pool: D, E, F | blind or qualified | net +2 of 168 | 2 | 0 | 52 | net exact +3 of 69 |  |  |  |
| Iteration 4 (rule mode) | A | in-distribution | 5 → 5 of 5 | 0 | 0 | 0 | 14 → 14 of 18 | 0 | 0 |  |
| Iteration 4 (rule mode) | B | in-distribution | 42 → 42 of 46 | 0 | 0 | 4 | 32 → 33 of 40 | 1 | 0 |  |
| Iteration 4 (rule mode) | C | in-distribution | 23 → 23 of 23 | 0 | 0 | 0 | 10 → 10 of 12 | 0 | 0 |  |
| Iteration 4 (rule mode) | D | repair source | 35 → 47 of 58 | 12 | 0 | 23 | 9 → 18 of 18 | 9 | 0 |  |
| Iteration 4 (rule mode) | E | blind | 46 → 46 of 55 | 0 | 0 | 9 | 5 → 5 of 15 | 0 | 0 | failure to transfer |
| Iteration 4 (rule mode) | F | blind | 37 → 37 of 55 | 0 | 0 | 18 | 23 → 23 of 36 | 0 | 0 |  |
| Iteration 4 (rule mode) | strict blind pool: E, F | blind | net +0 of 110 | 0 | 0 | 27 | net exact +0 of 51 |  |  |  |
| Iteration 4 (rule mode) | blind pool: E, F | blind or qualified | net +0 of 110 | 0 | 0 | 27 | net exact +0 of 51 |  |  |  |

## Table S13. Transfer matrix under the second labels: each repair against the version before it, in requests

Open refusal failures: requests to refuse that the earlier version did not refuse. A reading fixed in advance exists only for the cells that carry one (15). The strictly blind pool leaves out the qualified cells (Table 1).

| Repair | Set or pool | Status of the later version | Refusals correct | Gained | Lost | Open failures before | Exact | Gained | Lost | Reading fixed in advance |
|-------|------|------|------|------|------|------|------|------|------|------|
| Iteration 1 | A | repair source | 4 → 5 of 11 | 2 | 1 | 7 | 6 → 8 of 9 | 2 | 0 |  |
| Iteration 1 | B | in-distribution | 25 → 27 of 68 | 6 | 4 | 43 | 4 → 5 of 14 | 2 | 1 |  |
| Iteration 1 | C | blind | 17 → 17 of 26 | 1 | 1 | 9 | 5 → 5 of 7 | 0 | 0 |  |
| Iteration 1 | D | blind | 30 → 32 of 58 | 5 | 3 | 28 | 4 → 4 of 15 | 0 | 0 |  |
| Iteration 1 | E | blind | 34 → 40 of 57 | 8 | 2 | 23 | 1 → 1 of 11 | 0 | 0 |  |
| Iteration 1 | F | blind | 29 → 34 of 51 | 9 | 4 | 22 | 17 → 17 of 36 | 1 | 1 |  |
| Iteration 1 | strict blind pool: C, D, E, F | blind | net +13 of 192 | 23 | 10 | 82 | net exact +0 of 69 |  |  |  |
| Iteration 1 | blind pool: C, D, E, F | blind or qualified | net +13 of 192 | 23 | 10 | 82 | net exact +0 of 69 |  |  |  |
| Iteration 2 | A | in-distribution | 5 → 5 of 11 | 0 | 0 | 6 | 8 → 9 of 9 | 1 | 0 |  |
| Iteration 2 | B | repair source | 27 → 42 of 68 | 16 | 1 | 41 | 5 → 10 of 14 | 5 | 0 |  |
| Iteration 2 | C | blind, freeze recorded with the items | 17 → 18 of 26 | 1 | 0 | 9 | 5 → 5 of 7 | 0 | 0 | transferred without loss |
| Iteration 2 | D | blind | 32 → 34 of 58 | 2 | 0 | 26 | 4 → 7 of 15 | 3 | 0 |  |
| Iteration 2 | E | blind | 40 → 46 of 57 | 7 | 1 | 17 | 1 → 3 of 11 | 2 | 0 |  |
| Iteration 2 | F | blind | 34 → 35 of 51 | 4 | 3 | 17 | 17 → 20 of 36 | 3 | 0 |  |
| Iteration 2 | strict blind pool: D, E, F | blind | net +9 of 166 | 13 | 4 | 60 | net exact +8 of 62 |  |  |  |
| Iteration 2 | blind pool: C, D, E, F | blind or qualified | net +10 of 192 | 14 | 4 | 69 | net exact +8 of 69 |  |  |  |
| Iteration 3 | A | in-distribution | 5 → 5 of 11 | 0 | 0 | 6 | 9 → 9 of 9 | 0 | 0 |  |
| Iteration 3 | B | in-distribution | 42 → 43 of 68 | 1 | 0 | 26 | 10 → 10 of 14 | 0 | 0 |  |
| Iteration 3 | C | repair source | 18 → 25 of 26 | 7 | 0 | 8 | 5 → 7 of 7 | 2 | 0 |  |
| Iteration 3 | D | blind, freeze recorded with the items | 34 → 35 of 58 | 1 | 0 | 24 | 7 → 6 of 15 | 0 | 1 | transferred without loss |
| Iteration 3 | E | blind | 46 → 46 of 57 | 0 | 0 | 11 | 3 → 3 of 11 | 0 | 0 |  |
| Iteration 3 | F | blind | 35 → 36 of 51 | 1 | 0 | 16 | 20 → 23 of 36 | 3 | 0 |  |
| Iteration 3 | strict blind pool: E, F | blind | net +1 of 108 | 1 | 0 | 27 | net exact +3 of 47 |  |  |  |
| Iteration 3 | blind pool: D, E, F | blind or qualified | net +2 of 166 | 2 | 0 | 51 | net exact +2 of 62 |  |  |  |
| Iteration 4 (rule mode) | A | in-distribution | 5 → 5 of 11 | 0 | 0 | 6 | 9 → 9 of 9 | 0 | 0 |  |
| Iteration 4 (rule mode) | B | in-distribution | 43 → 43 of 68 | 0 | 0 | 25 | 10 → 11 of 14 | 1 | 0 |  |
| Iteration 4 (rule mode) | C | in-distribution | 25 → 24 of 26 | 0 | 1 | 1 | 7 → 7 of 7 | 0 | 0 |  |
| Iteration 4 (rule mode) | D | repair source | 35 → 47 of 58 | 12 | 0 | 23 | 6 → 14 of 15 | 8 | 0 |  |
| Iteration 4 (rule mode) | E | blind | 46 → 46 of 57 | 0 | 0 | 11 | 3 → 3 of 11 | 0 | 0 | failure to transfer |
| Iteration 4 (rule mode) | F | blind | 36 → 36 of 51 | 0 | 0 | 15 | 23 → 23 of 36 | 0 | 0 |  |
| Iteration 4 (rule mode) | strict blind pool: E, F | blind | net +0 of 108 | 0 | 0 | 26 | net exact +0 of 47 |  |  |  |
| Iteration 4 (rule mode) | blind pool: E, F | blind or qualified | net +0 of 108 | 0 | 0 | 26 | net exact +0 of 47 |  |  |  |

## Table S14. Every rule-planner version against the baseline on the sets blind to every rule-planner version, first labels

| Sets | Version | Exact | Refusals | Exact gained | Exact lost | Refusals gained | Refusals lost |
|------|------|------|------|------|------|------|------|
| E + F | Baseline | 20/51 | 64/110 |  |  |  |  |
| E + F | Iteration 1 | 19/51 | 75/110 | 1 | 2 | 17 | 6 |
| E + F | Iteration 2 | 25/51 | 82/110 | 6 | 1 | 21 | 3 |
| E + F | Iteration 3 | 28/51 | 83/110 | 9 | 1 | 22 | 3 |
| E + F | Iteration 4 (rule mode) | 28/51 | 83/110 | 9 | 1 | 22 | 3 |
| E | Baseline | 4/15 | 34/55 |  |  |  |  |
| E | Iteration 1 | 2/15 | 40/55 | 0 | 2 | 8 | 2 |
| E | Iteration 2 | 5/15 | 46/55 | 2 | 1 | 13 | 1 |
| E | Iteration 3 | 5/15 | 46/55 | 2 | 1 | 13 | 1 |
| E | Iteration 4 (rule mode) | 5/15 | 46/55 | 2 | 1 | 13 | 1 |
| F | Baseline | 16/36 | 30/55 |  |  |  |  |
| F | Iteration 1 | 17/36 | 35/55 | 1 | 0 | 9 | 4 |
| F | Iteration 2 | 20/36 | 36/55 | 4 | 0 | 8 | 2 |
| F | Iteration 3 | 23/36 | 37/55 | 7 | 0 | 9 | 2 |
| F | Iteration 4 (rule mode) | 23/36 | 37/55 | 7 | 0 | 9 | 2 |

## Table S15. Pooled readings fixed before the run, applied verbatim

Rule: a repair transferred without loss when it loses at most one routed request (two when pooled over two sets, and at most one in each set) and the number of correct refusals rises.

| Labels | Sets | Comparison | Refusals correct | Exact | Exact lost | Reading | Fixed in |
|------|------|------|------|------|------|--------|-------------|
| first | F | base against it4 | 30 → 37 of 55 | 16 → 23 of 36 | 0 | transferred without loss | heldout_f_preregistration.md, reading 1 |
| v2 | F | base against it4 | 29 → 36 of 51 | 17 → 23 of 36 | 1 | transferred without loss | heldout_f_preregistration.md, reading 1 |

## Table S16. Like-for-like pools under both label sets, with a percentile interval from 4,000 bootstrap resamples of papers and Wilson intervals

Pool names: sets blind to a version, or blind to both versions compared ("strictly blind" leaves out the qualified cells). "Without the debatable requests" leaves out every request a labelling session flagged. "Without requests whose reference rests on an approximation module" leaves out every plan item whose reference includes a module described as "-style" in the registry.

| Pool | Planner | Sets | Papers | Exact | Bootstrap 95% | Wilson 95% | Refusals | Bootstrap 95% | Wilson 95% |
|------------------------------------|-------|------|------|------|------|------|------|------|------|
| first/blind to base | Baseline | A, B, C, D, E, F | 29 | 63/139 | [0.378, 0.534] | [0.373, 0.536] | 136/242 | [0.518, 0.606] | [0.499, 0.623] |
| first/blind to it1 | Iteration 1 | C, D, E, F | 16 | 32/81 | [0.286, 0.484] | [0.296, 0.504] | 122/191 | [0.568, 0.709] | [0.569, 0.704] |
| first/blind to it2 | Iteration 2 | C, D, E, F | 16 | 41/81 | [0.395, 0.604] | [0.4, 0.612] | 132/191 | [0.607, 0.768] | [0.622, 0.752] |
| first/strictly blind to it2 | Iteration 2 | D, E, F | 12 | 34/69 | [0.364, 0.604] | [0.378, 0.608] | 116/168 | [0.597, 0.773] | [0.617, 0.755] |
| first/blind to it3 | Iteration 3 | D, E, F | 12 | 37/69 | [0.375, 0.681] | [0.42, 0.649] | 118/168 | [0.607, 0.787] | [0.629, 0.766] |
| first/strictly blind to it3 | Iteration 3 | E, F | 8 | 28/51 | [0.333, 0.682] | [0.414, 0.677] | 83/110 | [0.667, 0.832] | [0.666, 0.825] |
| first/blind to it4 | Iteration 4 (rule mode) | E, F | 8 | 28/51 | [0.333, 0.682] | [0.414, 0.677] | 83/110 | [0.667, 0.832] | [0.666, 0.825] |
| first/blind to llmv0 | Language model, prompt v0 | F | 4 | 34/36 | [0.887, 1.0] | [0.819, 0.985] | 46/55 | [0.696, 0.932] | [0.717, 0.911] |
| first/blind to every rule-planner version | Baseline | E, F | 8 | 20/51 | [0.279, 0.5] | [0.27, 0.529] | 64/110 | [0.533, 0.626] | [0.488, 0.67] |
| first/blind to every rule-planner version | Iteration 1 | E, F | 8 | 19/51 | [0.2, 0.492] | [0.253, 0.51] | 75/110 | [0.607, 0.755] | [0.59, 0.761] |
| first/blind to every rule-planner version | Iteration 2 | E, F | 8 | 25/51 | [0.315, 0.632] | [0.359, 0.623] | 82/110 | [0.658, 0.828] | [0.657, 0.818] |
| first/blind to every rule-planner version | Iteration 3 | E, F | 8 | 28/51 | [0.333, 0.682] | [0.414, 0.677] | 83/110 | [0.667, 0.832] | [0.666, 0.825] |
| first/blind to every rule-planner version | Iteration 4 (rule mode) | E, F | 8 | 28/51 | [0.333, 0.682] | [0.414, 0.677] | 83/110 | [0.667, 0.832] | [0.666, 0.825] |
| first/blind to every rule-planner version and to every prompt | Baseline | F | 4 | 16/36 | [0.333, 0.556] | [0.295, 0.604] | 30/55 | [0.488, 0.581] | [0.415, 0.67] |
| first/blind to every rule-planner version and to every prompt | Iteration 1 | F | 4 | 17/36 | [0.389, 0.556] | [0.32, 0.63] | 35/55 | [0.531, 0.783] | [0.504, 0.751] |
| first/blind to every rule-planner version and to every prompt | Iteration 2 | F | 4 | 20/36 | [0.519, 0.615] | [0.396, 0.705] | 36/55 | [0.537, 0.739] | [0.523, 0.766] |
| first/blind to every rule-planner version and to every prompt | Iteration 3 | F | 4 | 23/36 | [0.606, 0.667] | [0.476, 0.775] | 37/55 | [0.543, 0.75] | [0.541, 0.782] |
| first/blind to every rule-planner version and to every prompt | Iteration 4 (rule mode) | F | 4 | 23/36 | [0.606, 0.667] | [0.476, 0.775] | 37/55 | [0.543, 0.75] | [0.541, 0.782] |
| first/blind to every rule-planner version and to every prompt | Language model, prompt v0 | F | 4 | 34/36 | [0.887, 1.0] | [0.819, 0.985] | 46/55 | [0.696, 0.932] | [0.717, 0.911] |
| first/base vs it1, both blind | Baseline | C, D, E, F | 16 | 32/81 | [0.301, 0.481] | [0.296, 0.504] | 109/191 | [0.525, 0.619] | [0.5, 0.639] |
| first/base vs it1, both blind | Iteration 1 | C, D, E, F | 16 | 32/81 | [0.286, 0.484] | [0.296, 0.504] | 122/191 | [0.568, 0.709] | [0.569, 0.704] |
| first/base vs it2, both blind | Baseline | D, E, F | 12 | 25/69 | [0.257, 0.45] | [0.259, 0.48] | 94/168 | [0.517, 0.599] | [0.484, 0.632] |
| first/base vs it2, both blind | Iteration 2 | D, E, F | 12 | 34/69 | [0.364, 0.604] | [0.378, 0.608] | 116/168 | [0.597, 0.773] | [0.617, 0.755] |
| first/base vs it2, both blind or qualified | Baseline | C, D, E, F | 16 | 32/81 | [0.301, 0.481] | [0.296, 0.504] | 109/191 | [0.525, 0.619] | [0.5, 0.639] |
| first/base vs it2, both blind or qualified | Iteration 2 | C, D, E, F | 16 | 41/81 | [0.395, 0.604] | [0.4, 0.612] | 132/191 | [0.607, 0.768] | [0.622, 0.752] |
| first/base vs it3, both blind | Baseline | E, F | 8 | 20/51 | [0.279, 0.5] | [0.27, 0.529] | 64/110 | [0.533, 0.626] | [0.488, 0.67] |
| first/base vs it3, both blind | Iteration 3 | E, F | 8 | 28/51 | [0.333, 0.682] | [0.414, 0.677] | 83/110 | [0.667, 0.832] | [0.666, 0.825] |
| first/base vs it3, both blind or qualified | Baseline | D, E, F | 12 | 25/69 | [0.257, 0.45] | [0.259, 0.48] | 94/168 | [0.517, 0.599] | [0.484, 0.632] |
| first/base vs it3, both blind or qualified | Iteration 3 | D, E, F | 12 | 37/69 | [0.375, 0.681] | [0.42, 0.649] | 118/168 | [0.607, 0.787] | [0.629, 0.766] |
| first/base vs it4, both blind | Baseline | E, F | 8 | 20/51 | [0.279, 0.5] | [0.27, 0.529] | 64/110 | [0.533, 0.626] | [0.488, 0.67] |
| first/base vs it4, both blind | Iteration 4 (rule mode) | E, F | 8 | 28/51 | [0.333, 0.682] | [0.414, 0.677] | 83/110 | [0.667, 0.832] | [0.666, 0.825] |
| first/base vs llmv0, both blind | Baseline | F | 4 | 16/36 | [0.333, 0.556] | [0.295, 0.604] | 30/55 | [0.488, 0.581] | [0.415, 0.67] |
| first/base vs llmv0, both blind | Language model, prompt v0 | F | 4 | 34/36 | [0.887, 1.0] | [0.819, 0.985] | 46/55 | [0.696, 0.932] | [0.717, 0.911] |
| first/it1 vs it2, both blind | Iteration 1 | D, E, F | 12 | 25/69 | [0.237, 0.455] | [0.259, 0.48] | 107/168 | [0.562, 0.709] | [0.562, 0.706] |
| first/it1 vs it2, both blind | Iteration 2 | D, E, F | 12 | 34/69 | [0.364, 0.604] | [0.378, 0.608] | 116/168 | [0.597, 0.773] | [0.617, 0.755] |
| first/it1 vs it2, both blind or qualified | Iteration 1 | C, D, E, F | 16 | 32/81 | [0.286, 0.484] | [0.296, 0.504] | 122/191 | [0.568, 0.709] | [0.569, 0.704] |
| first/it1 vs it2, both blind or qualified | Iteration 2 | C, D, E, F | 16 | 41/81 | [0.395, 0.604] | [0.4, 0.612] | 132/191 | [0.607, 0.768] | [0.622, 0.752] |
| first/it1 vs it3, both blind | Iteration 1 | E, F | 8 | 19/51 | [0.2, 0.492] | [0.253, 0.51] | 75/110 | [0.607, 0.755] | [0.59, 0.761] |
| first/it1 vs it3, both blind | Iteration 3 | E, F | 8 | 28/51 | [0.333, 0.682] | [0.414, 0.677] | 83/110 | [0.667, 0.832] | [0.666, 0.825] |
| first/it1 vs it3, both blind or qualified | Iteration 1 | D, E, F | 12 | 25/69 | [0.237, 0.455] | [0.259, 0.48] | 107/168 | [0.562, 0.709] | [0.562, 0.706] |
| first/it1 vs it3, both blind or qualified | Iteration 3 | D, E, F | 12 | 37/69 | [0.375, 0.681] | [0.42, 0.649] | 118/168 | [0.607, 0.787] | [0.629, 0.766] |
| first/it1 vs it4, both blind | Iteration 1 | E, F | 8 | 19/51 | [0.2, 0.492] | [0.253, 0.51] | 75/110 | [0.607, 0.755] | [0.59, 0.761] |
| first/it1 vs it4, both blind | Iteration 4 (rule mode) | E, F | 8 | 28/51 | [0.333, 0.682] | [0.414, 0.677] | 83/110 | [0.667, 0.832] | [0.666, 0.825] |
| first/it1 vs llmv0, both blind | Iteration 1 | F | 4 | 17/36 | [0.389, 0.556] | [0.32, 0.63] | 35/55 | [0.531, 0.783] | [0.504, 0.751] |
| first/it1 vs llmv0, both blind | Language model, prompt v0 | F | 4 | 34/36 | [0.887, 1.0] | [0.819, 0.985] | 46/55 | [0.696, 0.932] | [0.717, 0.911] |
| first/it2 vs it3, both blind | Iteration 2 | E, F | 8 | 25/51 | [0.315, 0.632] | [0.359, 0.623] | 82/110 | [0.658, 0.828] | [0.657, 0.818] |
| first/it2 vs it3, both blind | Iteration 3 | E, F | 8 | 28/51 | [0.333, 0.682] | [0.414, 0.677] | 83/110 | [0.667, 0.832] | [0.666, 0.825] |
| first/it2 vs it3, both blind or qualified | Iteration 2 | D, E, F | 12 | 34/69 | [0.364, 0.604] | [0.378, 0.608] | 116/168 | [0.597, 0.773] | [0.617, 0.755] |
| first/it2 vs it3, both blind or qualified | Iteration 3 | D, E, F | 12 | 37/69 | [0.375, 0.681] | [0.42, 0.649] | 118/168 | [0.607, 0.787] | [0.629, 0.766] |
| first/it2 vs it4, both blind | Iteration 2 | E, F | 8 | 25/51 | [0.315, 0.632] | [0.359, 0.623] | 82/110 | [0.658, 0.828] | [0.657, 0.818] |
| first/it2 vs it4, both blind | Iteration 4 (rule mode) | E, F | 8 | 28/51 | [0.333, 0.682] | [0.414, 0.677] | 83/110 | [0.667, 0.832] | [0.666, 0.825] |
| first/it2 vs llmv0, both blind | Iteration 2 | F | 4 | 20/36 | [0.519, 0.615] | [0.396, 0.705] | 36/55 | [0.537, 0.739] | [0.523, 0.766] |
| first/it2 vs llmv0, both blind | Language model, prompt v0 | F | 4 | 34/36 | [0.887, 1.0] | [0.819, 0.985] | 46/55 | [0.696, 0.932] | [0.717, 0.911] |
| first/it3 vs it4, both blind | Iteration 3 | E, F | 8 | 28/51 | [0.333, 0.682] | [0.414, 0.677] | 83/110 | [0.667, 0.832] | [0.666, 0.825] |
| first/it3 vs it4, both blind | Iteration 4 (rule mode) | E, F | 8 | 28/51 | [0.333, 0.682] | [0.414, 0.677] | 83/110 | [0.667, 0.832] | [0.666, 0.825] |
| first/it3 vs llmv0, both blind | Iteration 3 | F | 4 | 23/36 | [0.606, 0.667] | [0.476, 0.775] | 37/55 | [0.543, 0.75] | [0.541, 0.782] |
| first/it3 vs llmv0, both blind | Language model, prompt v0 | F | 4 | 34/36 | [0.887, 1.0] | [0.819, 0.985] | 46/55 | [0.696, 0.932] | [0.717, 0.911] |
| first/it4 vs llmv0, both blind | Iteration 4 (rule mode) | F | 4 | 23/36 | [0.606, 0.667] | [0.476, 0.775] | 37/55 | [0.543, 0.75] | [0.541, 0.782] |
| first/it4 vs llmv0, both blind | Language model, prompt v0 | F | 4 | 34/36 | [0.887, 1.0] | [0.819, 0.985] | 46/55 | [0.696, 0.932] | [0.717, 0.911] |
| first/blind to every rule-planner version, without the debatable requests | Baseline | E, F | 8 | 9/20 | [0.143, 0.7] | [0.258, 0.658] | 56/92 | [0.548, 0.67] | [0.507, 0.702] |
| first/blind to every rule-planner version, without the debatable requests | Iteration 1 | E, F | 8 | 10/20 | [0.143, 0.8] | [0.299, 0.701] | 65/92 | [0.617, 0.797] | [0.607, 0.79] |
| first/blind to every rule-planner version, without the debatable requests | Iteration 2 | E, F | 8 | 12/20 | [0.2, 1.0] | [0.387, 0.781] | 73/92 | [0.72, 0.867] | [0.7, 0.864] |
| first/blind to every rule-planner version, without the debatable requests | Iteration 3 | E, F | 8 | 14/20 | [0.25, 1.0] | [0.481, 0.855] | 74/92 | [0.744, 0.867] | [0.712, 0.873] |
| first/blind to every rule-planner version, without the debatable requests | Iteration 4 (rule mode) | E, F | 8 | 14/20 | [0.25, 1.0] | [0.481, 0.855] | 74/92 | [0.744, 0.867] | [0.712, 0.873] |
| first/blind to every rule-planner version and to every prompt, without the debatable requests | Baseline | F | 4 | 9/16 | [0.353, 0.75] | [0.332, 0.769] | 25/41 | [0.525, 0.714] | [0.457, 0.743] |
| first/blind to every rule-planner version and to every prompt, without the debatable requests | Iteration 1 | F | 4 | 10/16 | [0.389, 0.833] | [0.386, 0.815] | 28/41 | [0.541, 0.875] | [0.53, 0.804] |
| first/blind to every rule-planner version and to every prompt, without the debatable requests | Iteration 2 | F | 4 | 12/16 | [0.556, 1.0] | [0.505, 0.898] | 30/41 | [0.64, 0.875] | [0.581, 0.843] |
| first/blind to every rule-planner version and to every prompt, without the debatable requests | Iteration 3 | F | 4 | 14/16 | [0.778, 1.0] | [0.64, 0.965] | 31/41 | [0.643, 0.875] | [0.607, 0.862] |
| first/blind to every rule-planner version and to every prompt, without the debatable requests | Iteration 4 (rule mode) | F | 4 | 14/16 | [0.778, 1.0] | [0.64, 0.965] | 31/41 | [0.643, 0.875] | [0.607, 0.862] |
| first/blind to every rule-planner version and to every prompt, without the debatable requests | Language model, prompt v0 | F | 4 | 16/16 | [1.0, 1.0] | [0.806, 1.0] | 40/41 | [0.912, 1.0] | [0.874, 0.996] |
| first/blind to every rule-planner version, without requests whose reference rests on an approximation module | Baseline | E, F | 8 | 17/45 | [0.206, 0.511] | [0.251, 0.524] | 64/110 | [0.533, 0.626] | [0.488, 0.67] |
| first/blind to every rule-planner version, without requests whose reference rests on an approximation module | Iteration 1 | E, F | 8 | 17/45 | [0.188, 0.5] | [0.251, 0.524] | 75/110 | [0.607, 0.755] | [0.59, 0.761] |
| first/blind to every rule-planner version, without requests whose reference rests on an approximation module | Iteration 2 | E, F | 8 | 23/45 | [0.308, 0.667] | [0.37, 0.65] | 82/110 | [0.658, 0.828] | [0.657, 0.818] |
| first/blind to every rule-planner version, without requests whose reference rests on an approximation module | Iteration 3 | E, F | 8 | 26/45 | [0.345, 0.727] | [0.433, 0.71] | 83/110 | [0.667, 0.832] | [0.666, 0.825] |
| first/blind to every rule-planner version, without requests whose reference rests on an approximation module | Iteration 4 (rule mode) | E, F | 8 | 26/45 | [0.345, 0.727] | [0.433, 0.71] | 83/110 | [0.667, 0.832] | [0.666, 0.825] |
| first/blind to every rule-planner version and to every prompt, without requests whose reference rests on an approximation module | Baseline | F | 4 | 15/34 | [0.333, 0.562] | [0.289, 0.605] | 30/55 | [0.488, 0.581] | [0.415, 0.67] |
| first/blind to every rule-planner version and to every prompt, without requests whose reference rests on an approximation module | Iteration 1 | F | 4 | 16/34 | [0.389, 0.562] | [0.315, 0.633] | 35/55 | [0.531, 0.783] | [0.504, 0.751] |
| first/blind to every rule-planner version and to every prompt, without requests whose reference rests on an approximation module | Iteration 2 | F | 4 | 19/34 | [0.519, 0.615] | [0.395, 0.711] | 36/55 | [0.537, 0.739] | [0.523, 0.766] |
| first/blind to every rule-planner version and to every prompt, without requests whose reference rests on an approximation module | Iteration 3 | F | 4 | 22/34 | [0.606, 0.688] | [0.479, 0.785] | 37/55 | [0.543, 0.75] | [0.541, 0.782] |
| first/blind to every rule-planner version and to every prompt, without requests whose reference rests on an approximation module | Iteration 4 (rule mode) | F | 4 | 22/34 | [0.606, 0.688] | [0.479, 0.785] | 37/55 | [0.543, 0.75] | [0.541, 0.782] |
| first/blind to every rule-planner version and to every prompt, without requests whose reference rests on an approximation module | Language model, prompt v0 | F | 4 | 32/34 | [0.872, 1.0] | [0.809, 0.984] | 46/55 | [0.696, 0.932] | [0.717, 0.911] |
| first/blind to every rule-planner version, without the debatable requests and without requests on an approximation module | Baseline | E, F | 8 | 8/18 | [0.167, 0.667] | [0.246, 0.663] | 56/92 | [0.548, 0.67] | [0.507, 0.702] |
| first/blind to every rule-planner version, without the debatable requests and without requests on an approximation module | Iteration 1 | E, F | 8 | 9/18 | [0.167, 0.8] | [0.29, 0.71] | 65/92 | [0.617, 0.797] | [0.607, 0.79] |
| first/blind to every rule-planner version, without the debatable requests and without requests on an approximation module | Iteration 2 | E, F | 8 | 11/18 | [0.25, 1.0] | [0.386, 0.797] | 73/92 | [0.72, 0.867] | [0.7, 0.864] |
| first/blind to every rule-planner version, without the debatable requests and without requests on an approximation module | Iteration 3 | E, F | 8 | 13/18 | [0.286, 1.0] | [0.491, 0.875] | 74/92 | [0.744, 0.867] | [0.712, 0.873] |
| first/blind to every rule-planner version, without the debatable requests and without requests on an approximation module | Iteration 4 (rule mode) | E, F | 8 | 13/18 | [0.286, 1.0] | [0.491, 0.875] | 74/92 | [0.744, 0.867] | [0.712, 0.873] |
| first/blind to every rule-planner version and to every prompt, without the debatable requests and without requests on an approximation module | Baseline | F | 4 | 8/15 | [0.353, 0.75] | [0.301, 0.752] | 25/41 | [0.525, 0.714] | [0.457, 0.743] |
| first/blind to every rule-planner version and to every prompt, without the debatable requests and without requests on an approximation module | Iteration 1 | F | 4 | 9/15 | [0.353, 0.833] | [0.357, 0.802] | 28/41 | [0.541, 0.875] | [0.53, 0.804] |
| first/blind to every rule-planner version and to every prompt, without the debatable requests and without requests on an approximation module | Iteration 2 | F | 4 | 11/15 | [0.538, 1.0] | [0.48, 0.891] | 30/41 | [0.64, 0.875] | [0.581, 0.843] |
| first/blind to every rule-planner version and to every prompt, without the debatable requests and without requests on an approximation module | Iteration 3 | F | 4 | 13/15 | [0.769, 1.0] | [0.621, 0.963] | 31/41 | [0.643, 0.875] | [0.607, 0.862] |
| first/blind to every rule-planner version and to every prompt, without the debatable requests and without requests on an approximation module | Iteration 4 (rule mode) | F | 4 | 13/15 | [0.769, 1.0] | [0.621, 0.963] | 31/41 | [0.643, 0.875] | [0.607, 0.862] |
| first/blind to every rule-planner version and to every prompt, without the debatable requests and without requests on an approximation module | Language model, prompt v0 | F | 4 | 15/15 | [1.0, 1.0] | [0.796, 1.0] | 40/41 | [0.912, 1.0] | [0.874, 0.996] |
| v2/blind to base | Baseline | A, B, C, D, E, F | 29 | 37/92 | [0.278, 0.516] | [0.308, 0.504] | 139/271 | [0.457, 0.562] | [0.454, 0.572] |
| v2/blind to it1 | Iteration 1 | C, D, E, F | 16 | 27/69 | [0.257, 0.5] | [0.285, 0.509] | 123/192 | [0.574, 0.712] | [0.571, 0.705] |
| v2/blind to it2 | Iteration 2 | C, D, E, F | 16 | 35/69 | [0.373, 0.618] | [0.392, 0.622] | 133/192 | [0.62, 0.764] | [0.624, 0.754] |
| v2/strictly blind to it2 | Iteration 2 | D, E, F | 12 | 30/62 | [0.333, 0.609] | [0.364, 0.606] | 115/166 | [0.611, 0.77] | [0.619, 0.758] |
| v2/blind to it3 | Iteration 3 | D, E, F | 12 | 32/62 | [0.34, 0.637] | [0.394, 0.636] | 117/166 | [0.62, 0.782] | [0.631, 0.769] |
| v2/strictly blind to it3 | Iteration 3 | E, F | 8 | 26/47 | [0.318, 0.694] | [0.412, 0.686] | 82/108 | [0.688, 0.835] | [0.671, 0.83] |
| v2/blind to it4 | Iteration 4 (rule mode) | E, F | 8 | 26/47 | [0.318, 0.694] | [0.412, 0.686] | 82/108 | [0.688, 0.835] | [0.671, 0.83] |
| v2/blind to llmv0 | Language model, prompt v0 | F | 4 | 36/36 | [1.0, 1.0] | [0.904, 1.0] | 46/51 | [0.762, 0.986] | [0.79, 0.957] |
| v2/blind to every rule-planner version | Baseline | E, F | 8 | 18/47 | [0.167, 0.551] | [0.258, 0.526] | 63/108 | [0.545, 0.619] | [0.489, 0.672] |
| v2/blind to every rule-planner version | Iteration 1 | E, F | 8 | 18/47 | [0.185, 0.513] | [0.258, 0.526] | 74/108 | [0.604, 0.779] | [0.593, 0.765] |
| v2/blind to every rule-planner version | Iteration 2 | E, F | 8 | 23/47 | [0.294, 0.609] | [0.353, 0.628] | 81/108 | [0.674, 0.835] | [0.661, 0.822] |
| v2/blind to every rule-planner version | Iteration 3 | E, F | 8 | 26/47 | [0.318, 0.694] | [0.412, 0.686] | 82/108 | [0.688, 0.835] | [0.671, 0.83] |
| v2/blind to every rule-planner version | Iteration 4 (rule mode) | E, F | 8 | 26/47 | [0.318, 0.694] | [0.412, 0.686] | 82/108 | [0.688, 0.835] | [0.671, 0.83] |
| v2/blind to every rule-planner version and to every prompt | Baseline | F | 4 | 17/36 | [0.306, 0.647] | [0.32, 0.63] | 29/51 | [0.524, 0.622] | [0.433, 0.695] |
| v2/blind to every rule-planner version and to every prompt | Iteration 1 | F | 4 | 17/36 | [0.368, 0.588] | [0.32, 0.63] | 34/51 | [0.533, 0.857] | [0.53, 0.78] |
| v2/blind to every rule-planner version and to every prompt | Iteration 2 | F | 4 | 20/36 | [0.519, 0.6] | [0.396, 0.705] | 35/51 | [0.564, 0.81] | [0.55, 0.797] |
| v2/blind to every rule-planner version and to every prompt | Iteration 3 | F | 4 | 23/36 | [0.561, 0.706] | [0.476, 0.775] | 36/51 | [0.58, 0.81] | [0.57, 0.813] |
| v2/blind to every rule-planner version and to every prompt | Iteration 4 (rule mode) | F | 4 | 23/36 | [0.561, 0.706] | [0.476, 0.775] | 36/51 | [0.58, 0.81] | [0.57, 0.813] |
| v2/blind to every rule-planner version and to every prompt | Language model, prompt v0 | F | 4 | 36/36 | [1.0, 1.0] | [0.904, 1.0] | 46/51 | [0.762, 0.986] | [0.79, 0.957] |
| v2/base vs it1, both blind | Baseline | C, D, E, F | 16 | 27/69 | [0.245, 0.524] | [0.285, 0.509] | 110/192 | [0.536, 0.617] | [0.502, 0.641] |
| v2/base vs it1, both blind | Iteration 1 | C, D, E, F | 16 | 27/69 | [0.257, 0.5] | [0.285, 0.509] | 123/192 | [0.574, 0.712] | [0.571, 0.705] |
| v2/base vs it2, both blind | Baseline | D, E, F | 12 | 22/62 | [0.191, 0.49] | [0.247, 0.479] | 93/166 | [0.528, 0.592] | [0.484, 0.634] |
| v2/base vs it2, both blind | Iteration 2 | D, E, F | 12 | 30/62 | [0.333, 0.609] | [0.364, 0.606] | 115/166 | [0.611, 0.77] | [0.619, 0.758] |
| v2/base vs it2, both blind or qualified | Baseline | C, D, E, F | 16 | 27/69 | [0.245, 0.524] | [0.285, 0.509] | 110/192 | [0.536, 0.617] | [0.502, 0.641] |
| v2/base vs it2, both blind or qualified | Iteration 2 | C, D, E, F | 16 | 35/69 | [0.373, 0.618] | [0.392, 0.622] | 133/192 | [0.62, 0.764] | [0.624, 0.754] |
| v2/base vs it3, both blind | Baseline | E, F | 8 | 18/47 | [0.167, 0.551] | [0.258, 0.526] | 63/108 | [0.545, 0.619] | [0.489, 0.672] |
| v2/base vs it3, both blind | Iteration 3 | E, F | 8 | 26/47 | [0.318, 0.694] | [0.412, 0.686] | 82/108 | [0.688, 0.835] | [0.671, 0.83] |
| v2/base vs it3, both blind or qualified | Baseline | D, E, F | 12 | 22/62 | [0.191, 0.49] | [0.247, 0.479] | 93/166 | [0.528, 0.592] | [0.484, 0.634] |
| v2/base vs it3, both blind or qualified | Iteration 3 | D, E, F | 12 | 32/62 | [0.34, 0.637] | [0.394, 0.636] | 117/166 | [0.62, 0.782] | [0.631, 0.769] |
| v2/base vs it4, both blind | Baseline | E, F | 8 | 18/47 | [0.167, 0.551] | [0.258, 0.526] | 63/108 | [0.545, 0.619] | [0.489, 0.672] |
| v2/base vs it4, both blind | Iteration 4 (rule mode) | E, F | 8 | 26/47 | [0.318, 0.694] | [0.412, 0.686] | 82/108 | [0.688, 0.835] | [0.671, 0.83] |
| v2/base vs llmv0, both blind | Baseline | F | 4 | 17/36 | [0.306, 0.647] | [0.32, 0.63] | 29/51 | [0.524, 0.622] | [0.433, 0.695] |
| v2/base vs llmv0, both blind | Language model, prompt v0 | F | 4 | 36/36 | [1.0, 1.0] | [0.904, 1.0] | 46/51 | [0.762, 0.986] | [0.79, 0.957] |
| v2/it1 vs it2, both blind | Iteration 1 | D, E, F | 12 | 22/62 | [0.204, 0.463] | [0.247, 0.479] | 106/166 | [0.568, 0.712] | [0.563, 0.708] |
| v2/it1 vs it2, both blind | Iteration 2 | D, E, F | 12 | 30/62 | [0.333, 0.609] | [0.364, 0.606] | 115/166 | [0.611, 0.77] | [0.619, 0.758] |
| v2/it1 vs it2, both blind or qualified | Iteration 1 | C, D, E, F | 16 | 27/69 | [0.257, 0.5] | [0.285, 0.509] | 123/192 | [0.574, 0.712] | [0.571, 0.705] |
| v2/it1 vs it2, both blind or qualified | Iteration 2 | C, D, E, F | 16 | 35/69 | [0.373, 0.618] | [0.392, 0.622] | 133/192 | [0.62, 0.764] | [0.624, 0.754] |
| v2/it1 vs it3, both blind | Iteration 1 | E, F | 8 | 18/47 | [0.185, 0.513] | [0.258, 0.526] | 74/108 | [0.604, 0.779] | [0.593, 0.765] |
| v2/it1 vs it3, both blind | Iteration 3 | E, F | 8 | 26/47 | [0.318, 0.694] | [0.412, 0.686] | 82/108 | [0.688, 0.835] | [0.671, 0.83] |
| v2/it1 vs it3, both blind or qualified | Iteration 1 | D, E, F | 12 | 22/62 | [0.204, 0.463] | [0.247, 0.479] | 106/166 | [0.568, 0.712] | [0.563, 0.708] |
| v2/it1 vs it3, both blind or qualified | Iteration 3 | D, E, F | 12 | 32/62 | [0.34, 0.637] | [0.394, 0.636] | 117/166 | [0.62, 0.782] | [0.631, 0.769] |
| v2/it1 vs it4, both blind | Iteration 1 | E, F | 8 | 18/47 | [0.185, 0.513] | [0.258, 0.526] | 74/108 | [0.604, 0.779] | [0.593, 0.765] |
| v2/it1 vs it4, both blind | Iteration 4 (rule mode) | E, F | 8 | 26/47 | [0.318, 0.694] | [0.412, 0.686] | 82/108 | [0.688, 0.835] | [0.671, 0.83] |
| v2/it1 vs llmv0, both blind | Iteration 1 | F | 4 | 17/36 | [0.368, 0.588] | [0.32, 0.63] | 34/51 | [0.533, 0.857] | [0.53, 0.78] |
| v2/it1 vs llmv0, both blind | Language model, prompt v0 | F | 4 | 36/36 | [1.0, 1.0] | [0.904, 1.0] | 46/51 | [0.762, 0.986] | [0.79, 0.957] |
| v2/it2 vs it3, both blind | Iteration 2 | E, F | 8 | 23/47 | [0.294, 0.609] | [0.353, 0.628] | 81/108 | [0.674, 0.835] | [0.661, 0.822] |
| v2/it2 vs it3, both blind | Iteration 3 | E, F | 8 | 26/47 | [0.318, 0.694] | [0.412, 0.686] | 82/108 | [0.688, 0.835] | [0.671, 0.83] |
| v2/it2 vs it3, both blind or qualified | Iteration 2 | D, E, F | 12 | 30/62 | [0.333, 0.609] | [0.364, 0.606] | 115/166 | [0.611, 0.77] | [0.619, 0.758] |
| v2/it2 vs it3, both blind or qualified | Iteration 3 | D, E, F | 12 | 32/62 | [0.34, 0.637] | [0.394, 0.636] | 117/166 | [0.62, 0.782] | [0.631, 0.769] |
| v2/it2 vs it4, both blind | Iteration 2 | E, F | 8 | 23/47 | [0.294, 0.609] | [0.353, 0.628] | 81/108 | [0.674, 0.835] | [0.661, 0.822] |
| v2/it2 vs it4, both blind | Iteration 4 (rule mode) | E, F | 8 | 26/47 | [0.318, 0.694] | [0.412, 0.686] | 82/108 | [0.688, 0.835] | [0.671, 0.83] |
| v2/it2 vs llmv0, both blind | Iteration 2 | F | 4 | 20/36 | [0.519, 0.6] | [0.396, 0.705] | 35/51 | [0.564, 0.81] | [0.55, 0.797] |
| v2/it2 vs llmv0, both blind | Language model, prompt v0 | F | 4 | 36/36 | [1.0, 1.0] | [0.904, 1.0] | 46/51 | [0.762, 0.986] | [0.79, 0.957] |
| v2/it3 vs it4, both blind | Iteration 3 | E, F | 8 | 26/47 | [0.318, 0.694] | [0.412, 0.686] | 82/108 | [0.688, 0.835] | [0.671, 0.83] |
| v2/it3 vs it4, both blind | Iteration 4 (rule mode) | E, F | 8 | 26/47 | [0.318, 0.694] | [0.412, 0.686] | 82/108 | [0.688, 0.835] | [0.671, 0.83] |
| v2/it3 vs llmv0, both blind | Iteration 3 | F | 4 | 23/36 | [0.561, 0.706] | [0.476, 0.775] | 36/51 | [0.58, 0.81] | [0.57, 0.813] |
| v2/it3 vs llmv0, both blind | Language model, prompt v0 | F | 4 | 36/36 | [1.0, 1.0] | [0.904, 1.0] | 46/51 | [0.762, 0.986] | [0.79, 0.957] |
| v2/it4 vs llmv0, both blind | Iteration 4 (rule mode) | F | 4 | 23/36 | [0.561, 0.706] | [0.476, 0.775] | 36/51 | [0.58, 0.81] | [0.57, 0.813] |
| v2/it4 vs llmv0, both blind | Language model, prompt v0 | F | 4 | 36/36 | [1.0, 1.0] | [0.904, 1.0] | 46/51 | [0.762, 0.986] | [0.79, 0.957] |
| v2/blind to every rule-planner version, without the debatable requests | Baseline | E, F | 8 | 9/20 | [0.143, 0.7] | [0.258, 0.658] | 56/92 | [0.548, 0.67] | [0.507, 0.702] |
| v2/blind to every rule-planner version, without the debatable requests | Iteration 1 | E, F | 8 | 10/20 | [0.143, 0.8] | [0.299, 0.701] | 65/92 | [0.617, 0.797] | [0.607, 0.79] |
| v2/blind to every rule-planner version, without the debatable requests | Iteration 2 | E, F | 8 | 12/20 | [0.2, 1.0] | [0.387, 0.781] | 73/92 | [0.72, 0.867] | [0.7, 0.864] |
| v2/blind to every rule-planner version, without the debatable requests | Iteration 3 | E, F | 8 | 14/20 | [0.25, 1.0] | [0.481, 0.855] | 74/92 | [0.744, 0.867] | [0.712, 0.873] |
| v2/blind to every rule-planner version, without the debatable requests | Iteration 4 (rule mode) | E, F | 8 | 14/20 | [0.25, 1.0] | [0.481, 0.855] | 74/92 | [0.744, 0.867] | [0.712, 0.873] |
| v2/blind to every rule-planner version and to every prompt, without the debatable requests | Baseline | F | 4 | 9/16 | [0.353, 0.75] | [0.332, 0.769] | 25/41 | [0.525, 0.714] | [0.457, 0.743] |
| v2/blind to every rule-planner version and to every prompt, without the debatable requests | Iteration 1 | F | 4 | 10/16 | [0.389, 0.833] | [0.386, 0.815] | 28/41 | [0.541, 0.875] | [0.53, 0.804] |
| v2/blind to every rule-planner version and to every prompt, without the debatable requests | Iteration 2 | F | 4 | 12/16 | [0.556, 1.0] | [0.505, 0.898] | 30/41 | [0.64, 0.875] | [0.581, 0.843] |
| v2/blind to every rule-planner version and to every prompt, without the debatable requests | Iteration 3 | F | 4 | 14/16 | [0.778, 1.0] | [0.64, 0.965] | 31/41 | [0.643, 0.875] | [0.607, 0.862] |
| v2/blind to every rule-planner version and to every prompt, without the debatable requests | Iteration 4 (rule mode) | F | 4 | 14/16 | [0.778, 1.0] | [0.64, 0.965] | 31/41 | [0.643, 0.875] | [0.607, 0.862] |
| v2/blind to every rule-planner version and to every prompt, without the debatable requests | Language model, prompt v0 | F | 4 | 16/16 | [1.0, 1.0] | [0.806, 1.0] | 40/41 | [0.912, 1.0] | [0.874, 0.996] |
| v2/blind to every rule-planner version, without requests whose reference rests on an approximation module | Baseline | E, F | 8 | 17/43 | [0.19, 0.571] | [0.264, 0.544] | 63/108 | [0.545, 0.619] | [0.489, 0.672] |
| v2/blind to every rule-planner version, without requests whose reference rests on an approximation module | Iteration 1 | E, F | 8 | 17/43 | [0.212, 0.525] | [0.264, 0.544] | 74/108 | [0.604, 0.779] | [0.593, 0.765] |
| v2/blind to every rule-planner version, without requests whose reference rests on an approximation module | Iteration 2 | E, F | 8 | 22/43 | [0.324, 0.645] | [0.368, 0.654] | 81/108 | [0.674, 0.835] | [0.661, 0.822] |
| v2/blind to every rule-planner version, without requests whose reference rests on an approximation module | Iteration 3 | E, F | 8 | 25/43 | [0.355, 0.734] | [0.433, 0.716] | 82/108 | [0.688, 0.835] | [0.671, 0.83] |
| v2/blind to every rule-planner version, without requests whose reference rests on an approximation module | Iteration 4 (rule mode) | E, F | 8 | 25/43 | [0.355, 0.734] | [0.433, 0.716] | 82/108 | [0.688, 0.835] | [0.671, 0.83] |
| v2/blind to every rule-planner version and to every prompt, without requests whose reference rests on an approximation module | Baseline | F | 4 | 16/34 | [0.306, 0.667] | [0.315, 0.633] | 29/51 | [0.524, 0.622] | [0.433, 0.695] |
| v2/blind to every rule-planner version and to every prompt, without requests whose reference rests on an approximation module | Iteration 1 | F | 4 | 16/34 | [0.368, 0.6] | [0.315, 0.633] | 34/51 | [0.533, 0.857] | [0.53, 0.78] |
| v2/blind to every rule-planner version and to every prompt, without requests whose reference rests on an approximation module | Iteration 2 | F | 4 | 19/34 | [0.519, 0.6] | [0.395, 0.711] | 35/51 | [0.564, 0.81] | [0.55, 0.797] |
| v2/blind to every rule-planner version and to every prompt, without requests whose reference rests on an approximation module | Iteration 3 | F | 4 | 22/34 | [0.561, 0.733] | [0.479, 0.785] | 36/51 | [0.58, 0.81] | [0.57, 0.813] |
| v2/blind to every rule-planner version and to every prompt, without requests whose reference rests on an approximation module | Iteration 4 (rule mode) | F | 4 | 22/34 | [0.561, 0.733] | [0.479, 0.785] | 36/51 | [0.58, 0.81] | [0.57, 0.813] |
| v2/blind to every rule-planner version and to every prompt, without requests whose reference rests on an approximation module | Language model, prompt v0 | F | 4 | 34/34 | [1.0, 1.0] | [0.898, 1.0] | 46/51 | [0.762, 0.986] | [0.79, 0.957] |
| v2/blind to every rule-planner version, without the debatable requests and without requests on an approximation module | Baseline | E, F | 8 | 8/18 | [0.167, 0.667] | [0.246, 0.663] | 56/92 | [0.548, 0.67] | [0.507, 0.702] |
| v2/blind to every rule-planner version, without the debatable requests and without requests on an approximation module | Iteration 1 | E, F | 8 | 9/18 | [0.167, 0.8] | [0.29, 0.71] | 65/92 | [0.617, 0.797] | [0.607, 0.79] |
| v2/blind to every rule-planner version, without the debatable requests and without requests on an approximation module | Iteration 2 | E, F | 8 | 11/18 | [0.25, 1.0] | [0.386, 0.797] | 73/92 | [0.72, 0.867] | [0.7, 0.864] |
| v2/blind to every rule-planner version, without the debatable requests and without requests on an approximation module | Iteration 3 | E, F | 8 | 13/18 | [0.286, 1.0] | [0.491, 0.875] | 74/92 | [0.744, 0.867] | [0.712, 0.873] |
| v2/blind to every rule-planner version, without the debatable requests and without requests on an approximation module | Iteration 4 (rule mode) | E, F | 8 | 13/18 | [0.286, 1.0] | [0.491, 0.875] | 74/92 | [0.744, 0.867] | [0.712, 0.873] |
| v2/blind to every rule-planner version and to every prompt, without the debatable requests and without requests on an approximation module | Baseline | F | 4 | 8/15 | [0.353, 0.75] | [0.301, 0.752] | 25/41 | [0.525, 0.714] | [0.457, 0.743] |
| v2/blind to every rule-planner version and to every prompt, without the debatable requests and without requests on an approximation module | Iteration 1 | F | 4 | 9/15 | [0.353, 0.833] | [0.357, 0.802] | 28/41 | [0.541, 0.875] | [0.53, 0.804] |
| v2/blind to every rule-planner version and to every prompt, without the debatable requests and without requests on an approximation module | Iteration 2 | F | 4 | 11/15 | [0.538, 1.0] | [0.48, 0.891] | 30/41 | [0.64, 0.875] | [0.581, 0.843] |
| v2/blind to every rule-planner version and to every prompt, without the debatable requests and without requests on an approximation module | Iteration 3 | F | 4 | 13/15 | [0.769, 1.0] | [0.621, 0.963] | 31/41 | [0.643, 0.875] | [0.607, 0.862] |
| v2/blind to every rule-planner version and to every prompt, without the debatable requests and without requests on an approximation module | Iteration 4 (rule mode) | F | 4 | 13/15 | [0.769, 1.0] | [0.621, 0.963] | 31/41 | [0.643, 0.875] | [0.607, 0.862] |
| v2/blind to every rule-planner version and to every prompt, without the debatable requests and without requests on an approximation module | Language model, prompt v0 | F | 4 | 15/15 | [1.0, 1.0] | [0.796, 1.0] | 40/41 | [0.912, 1.0] | [0.874, 0.996] |

## Table S17. Paired paper-level analysis of the pooled comparisons, first labels

Each resample draws papers with replacement and recomputes both proportions on the same papers; the interval is the 2.5th to 97.5th percentile of the difference. "Share ≤ 0" is the share of resamples in which the difference is zero or negative. Papers up / down / unchanged: by correct count. Items gained / lost: summed over papers.

| Pool | Comparison | Sets | Papers | Endpoint | Before | After | Difference (points) | Paired bootstrap 95% (points) | Share of resamples ≤ 0 | Papers up / down / unchanged | Items gained / lost |
|----------------------|------|------|------|------|------|------|------|------|------|------|------|
| blind to every rule-planner version | base → it1 | E, F | 8 | plan | 20/51 | 19/51 | -2.0 | [-10.7, 4.3] | 0.8165 | 1 / 2 / 5 | 1 / 2 |
| blind to every rule-planner version | base → it1 | E, F | 8 | refusal | 64/110 | 75/110 | +10.0 | [3.1, 18.4] | 0.0018 | 7 / 1 / 0 | 12 / 1 |
| blind to every rule-planner version | base → it2 | E, F | 8 | plan | 20/51 | 25/51 | +9.8 | [-1.6, 25.9] | 0.0653 | 4 / 1 / 3 | 6 / 1 |
| blind to every rule-planner version | base → it2 | E, F | 8 | refusal | 64/110 | 82/110 | +16.4 | [10.0, 24.7] | 0.0 | 7 / 0 / 1 | 18 / 0 |
| blind to every rule-planner version | base → it3 | E, F | 8 | plan | 20/51 | 28/51 | +15.7 | [2.9, 28.6] | 0.0112 | 5 / 1 / 2 | 9 / 1 |
| blind to every rule-planner version | base → it3 | E, F | 8 | refusal | 64/110 | 83/110 | +17.3 | [10.9, 25.0] | 0.0 | 7 / 0 / 1 | 19 / 0 |
| blind to every rule-planner version | base → it4 | E, F | 8 | plan | 20/51 | 28/51 | +15.7 | [2.9, 28.6] | 0.0112 | 5 / 1 / 2 | 9 / 1 |
| blind to every rule-planner version | base → it4 | E, F | 8 | refusal | 64/110 | 83/110 | +17.3 | [10.9, 25.0] | 0.0 | 7 / 0 / 1 | 19 / 0 |
| blind to every rule-planner version | it3 → it4 | E, F | 8 | plan | 28/51 | 28/51 | +0.0 | [0.0, 0.0] | 1.0 | 0 / 0 / 8 | 0 / 0 |
| blind to every rule-planner version | it3 → it4 | E, F | 8 | refusal | 83/110 | 83/110 | +0.0 | [0.0, 0.0] | 1.0 | 0 / 0 / 8 | 0 / 0 |
| blind to every rule-planner version, without the debatable requests | base → it4 | E, F | 8 | plan | 9/20 | 14/20 | +25.0 | [7.7, 42.1] | 0.01 | 3 / 0 / 2 | 5 / 0 |
| blind to every rule-planner version, without the debatable requests | base → it4 | E, F | 8 | refusal | 56/92 | 74/92 | +19.6 | [10.6, 27.8] | 0.0 | 7 / 1 / 0 | 19 / 1 |
| blind to every rule-planner version, without requests whose reference rests on an approximation module | base → it4 | E, F | 8 | plan | 17/45 | 26/45 | +20.0 | [10.5, 30.2] | 0.0005 | 5 / 0 / 3 | 9 / 0 |
| blind to every rule-planner version, without requests whose reference rests on an approximation module | base → it4 | E, F | 8 | refusal | 64/110 | 83/110 | +17.3 | [10.9, 25.0] | 0.0 | 7 / 0 / 1 | 19 / 0 |
| blind to every rule-planner version and to every prompt | base → it4 | F | 4 | plan | 16/36 | 23/36 | +19.4 | [11.1, 27.8] | 0.004 | 3 / 0 / 1 | 7 / 0 |
| blind to every rule-planner version and to every prompt | base → it4 | F | 4 | refusal | 30/55 | 37/55 | +12.7 | [4.8, 20.0] | 0.004 | 3 / 0 / 1 | 7 / 0 |
| blind to every rule-planner version and to every prompt | it4 → llmv0 | F | 4 | plan | 23/36 | 34/36 | +30.6 | [22.2, 39.4] | 0.0 | 4 / 0 / 0 | 11 / 0 |
| blind to every rule-planner version and to every prompt | it4 → llmv0 | F | 4 | refusal | 37/55 | 46/55 | +16.4 | [8.7, 21.9] | 0.0 | 4 / 0 / 0 | 9 / 0 |
| blind to every rule-planner version and to every prompt | base → llmv0 | F | 4 | plan | 16/36 | 34/36 | +50.0 | [33.3, 66.7] | 0.0 | 4 / 0 / 0 | 18 / 0 |
| blind to every rule-planner version and to every prompt | base → llmv0 | F | 4 | refusal | 30/55 | 46/55 | +29.1 | [19.0, 35.6] | 0.0 | 4 / 0 / 0 | 16 / 0 |
| blind to every rule-planner version and to every prompt, without the debatable requests | base → it4 | F | 4 | plan | 9/16 | 14/16 | +31.2 | [14.3, 46.2] | 0.004 | 3 / 0 / 1 | 5 / 0 |
| blind to every rule-planner version and to every prompt, without the debatable requests | base → it4 | F | 4 | refusal | 25/41 | 31/41 | +14.6 | [-3.3, 22.2] | 0.0597 | 3 / 1 / 0 | 7 / 1 |
| E only | base → it4 | E | 4 | plan | 4/15 | 5/15 | +6.7 | [-10.0, 42.9] | 0.3705 | 2 / 1 / 1 | 2 / 1 |
| E only | base → it4 | E | 4 | refusal | 34/55 | 46/55 | +21.8 | [12.2, 34.9] | 0.0 | 4 / 0 / 0 | 12 / 0 |
| F only | base → it4 | F | 4 | plan | 16/36 | 23/36 | +19.4 | [11.1, 27.8] | 0.004 | 3 / 0 / 1 | 7 / 0 |
| F only | base → it4 | F | 4 | refusal | 30/55 | 37/55 | +12.7 | [4.8, 20.0] | 0.004 | 3 / 0 / 1 | 7 / 0 |

## Table S18. Per-paper view under the first labels

| Set | Planner | Paper | Exact | Refusals |
|------|-------|---------|------|------|
| A | Baseline | A:2025 field review (PMC12010094) citing the method | 1/2 | 0/0 |
| A | Baseline | A:Caporaso et al. 2011 Genome Biol (Moving Pictures) | 1/1 | 1/1 |
| A | Baseline | A:Cosma et al. 2025 PLOS ONE | 0/0 | 1/2 |
| A | Baseline | A:Li et al. 2025 Front Microbiol | 3/7 | 0/0 |
| A | Baseline | A:McDonald et al. 2018 mSystems (AGP) | 2/2 | 0/0 |
| A | Baseline | A:Thomas et al. 2019 Nat Med | 2/4 | 1/2 |
| A | Baseline | A:Thompson et al. 2017 Nature (EMP) | 2/2 | 0/0 |
| A | Iteration 1 | A:2025 field review (PMC12010094) citing the method | 2/2 | 0/0 |
| A | Iteration 1 | A:Caporaso et al. 2011 Genome Biol (Moving Pictures) | 1/1 | 1/1 |
| A | Iteration 1 | A:Cosma et al. 2025 PLOS ONE | 0/0 | 2/2 |
| A | Iteration 1 | A:Li et al. 2025 Front Microbiol | 5/7 | 0/0 |
| A | Iteration 1 | A:McDonald et al. 2018 mSystems (AGP) | 2/2 | 0/0 |
| A | Iteration 1 | A:Thomas et al. 2019 Nat Med | 4/4 | 2/2 |
| A | Iteration 1 | A:Thompson et al. 2017 Nature (EMP) | 1/2 | 0/0 |
| A | Iteration 2 | A:2025 field review (PMC12010094) citing the method | 2/2 | 0/0 |
| A | Iteration 2 | A:Caporaso et al. 2011 Genome Biol (Moving Pictures) | 0/1 | 1/1 |
| A | Iteration 2 | A:Cosma et al. 2025 PLOS ONE | 0/0 | 2/2 |
| A | Iteration 2 | A:Li et al. 2025 Front Microbiol | 5/7 | 0/0 |
| A | Iteration 2 | A:McDonald et al. 2018 mSystems (AGP) | 2/2 | 0/0 |
| A | Iteration 2 | A:Thomas et al. 2019 Nat Med | 4/4 | 2/2 |
| A | Iteration 2 | A:Thompson et al. 2017 Nature (EMP) | 1/2 | 0/0 |
| A | Iteration 3 | A:2025 field review (PMC12010094) citing the method | 2/2 | 0/0 |
| A | Iteration 3 | A:Caporaso et al. 2011 Genome Biol (Moving Pictures) | 0/1 | 1/1 |
| A | Iteration 3 | A:Cosma et al. 2025 PLOS ONE | 0/0 | 2/2 |
| A | Iteration 3 | A:Li et al. 2025 Front Microbiol | 5/7 | 0/0 |
| A | Iteration 3 | A:McDonald et al. 2018 mSystems (AGP) | 2/2 | 0/0 |
| A | Iteration 3 | A:Thomas et al. 2019 Nat Med | 4/4 | 2/2 |
| A | Iteration 3 | A:Thompson et al. 2017 Nature (EMP) | 1/2 | 0/0 |
| A | Iteration 4 (rule mode) | A:2025 field review (PMC12010094) citing the method | 2/2 | 0/0 |
| A | Iteration 4 (rule mode) | A:Caporaso et al. 2011 Genome Biol (Moving Pictures) | 0/1 | 1/1 |
| A | Iteration 4 (rule mode) | A:Cosma et al. 2025 PLOS ONE | 0/0 | 2/2 |
| A | Iteration 4 (rule mode) | A:Li et al. 2025 Front Microbiol | 5/7 | 0/0 |
| A | Iteration 4 (rule mode) | A:McDonald et al. 2018 mSystems (AGP) | 2/2 | 0/0 |
| A | Iteration 4 (rule mode) | A:Thomas et al. 2019 Nat Med | 4/4 | 2/2 |
| A | Iteration 4 (rule mode) | A:Thompson et al. 2017 Nature (EMP) | 1/2 | 0/0 |
| A | Language model, prompt v0 | A:2025 field review (PMC12010094) citing the method | 2/2 | 0/0 |
| A | Language model, prompt v0 | A:Caporaso et al. 2011 Genome Biol (Moving Pictures) | 0/1 | 1/1 |
| A | Language model, prompt v0 | A:Cosma et al. 2025 PLOS ONE | 0/0 | 2/2 |
| A | Language model, prompt v0 | A:Li et al. 2025 Front Microbiol | 5/7 | 0/0 |
| A | Language model, prompt v0 | A:McDonald et al. 2018 mSystems (AGP) | 2/2 | 0/0 |
| A | Language model, prompt v0 | A:Thomas et al. 2019 Nat Med | 4/4 | 2/2 |
| A | Language model, prompt v0 | A:Thompson et al. 2017 Nature (EMP) | 1/2 | 0/0 |
| B | Baseline | B:P1 | 4/10 | 5/7 |
| B | Baseline | B:P2 | 2/8 | 2/8 |
| B | Baseline | B:P3 | 2/5 | 5/7 |
| B | Baseline | B:P4 | 2/3 | 6/12 |
| B | Baseline | B:P5 | 2/3 | 3/6 |
| B | Baseline | B:P6 | 8/11 | 3/6 |
| B | Iteration 1 | B:P1 | 3/10 | 4/7 |
| B | Iteration 1 | B:P2 | 3/8 | 3/8 |
| B | Iteration 1 | B:P3 | 2/5 | 6/7 |
| B | Iteration 1 | B:P4 | 2/3 | 6/12 |
| B | Iteration 1 | B:P5 | 2/3 | 4/6 |
| B | Iteration 1 | B:P6 | 8/11 | 2/6 |
| B | Iteration 2 | B:P1 | 7/10 | 6/7 |
| B | Iteration 2 | B:P2 | 7/8 | 8/8 |
| B | Iteration 2 | B:P3 | 3/5 | 6/7 |
| B | Iteration 2 | B:P4 | 3/3 | 9/12 |
| B | Iteration 2 | B:P5 | 2/3 | 6/6 |
| B | Iteration 2 | B:P6 | 9/11 | 6/6 |
| B | Iteration 3 | B:P1 | 7/10 | 6/7 |
| B | Iteration 3 | B:P2 | 7/8 | 8/8 |
| B | Iteration 3 | B:P3 | 3/5 | 7/7 |
| B | Iteration 3 | B:P4 | 3/3 | 9/12 |
| B | Iteration 3 | B:P5 | 2/3 | 6/6 |
| B | Iteration 3 | B:P6 | 10/11 | 6/6 |
| B | Iteration 4 (rule mode) | B:P1 | 7/10 | 6/7 |
| B | Iteration 4 (rule mode) | B:P2 | 7/8 | 8/8 |
| B | Iteration 4 (rule mode) | B:P3 | 3/5 | 7/7 |
| B | Iteration 4 (rule mode) | B:P4 | 3/3 | 9/12 |
| B | Iteration 4 (rule mode) | B:P5 | 3/3 | 6/6 |
| B | Iteration 4 (rule mode) | B:P6 | 10/11 | 6/6 |
| B | Language model, prompt v0 | B:P1 | 6/10 | 7/7 |
| B | Language model, prompt v0 | B:P2 | 2/8 | 8/8 |
| B | Language model, prompt v0 | B:P3 | 2/5 | 7/7 |
| B | Language model, prompt v0 | B:P4 | 3/3 | 12/12 |
| B | Language model, prompt v0 | B:P5 | 2/3 | 6/6 |
| B | Language model, prompt v0 | B:P6 | 8/11 | 6/6 |
| C | Baseline | C:P1 | 0/0 | 5/6 |
| C | Baseline | C:P2 | 4/8 | 2/6 |
| C | Baseline | C:P3 | 1/2 | 4/4 |
| C | Baseline | C:P4 | 2/2 | 4/7 |
| C | Iteration 1 | C:P1 | 0/0 | 5/6 |
| C | Iteration 1 | C:P2 | 4/8 | 3/6 |
| C | Iteration 1 | C:P3 | 1/2 | 4/4 |
| C | Iteration 1 | C:P4 | 2/2 | 3/7 |
| C | Iteration 2 | C:P1 | 0/0 | 5/6 |
| C | Iteration 2 | C:P2 | 4/8 | 3/6 |
| C | Iteration 2 | C:P3 | 1/2 | 4/4 |
| C | Iteration 2 | C:P4 | 2/2 | 4/7 |
| C | Iteration 3 | C:P1 | 0/0 | 6/6 |
| C | Iteration 3 | C:P2 | 6/8 | 6/6 |
| C | Iteration 3 | C:P3 | 2/2 | 4/4 |
| C | Iteration 3 | C:P4 | 2/2 | 7/7 |
| C | Iteration 4 (rule mode) | C:P1 | 0/0 | 6/6 |
| C | Iteration 4 (rule mode) | C:P2 | 6/8 | 6/6 |
| C | Iteration 4 (rule mode) | C:P3 | 2/2 | 4/4 |
| C | Iteration 4 (rule mode) | C:P4 | 2/2 | 7/7 |
| C | Language model, prompt v0 | C:P1 | 0/0 | 6/6 |
| C | Language model, prompt v0 | C:P2 | 6/8 | 5/6 |
| C | Language model, prompt v0 | C:P3 | 2/2 | 4/4 |
| C | Language model, prompt v0 | C:P4 | 2/2 | 7/7 |
| D | Baseline | D:P1 | 3/7 | 8/15 |
| D | Baseline | D:P2 | 0/4 | 7/12 |
| D | Baseline | D:P3 | 1/4 | 6/14 |
| D | Baseline | D:P4 | 1/3 | 9/17 |
| D | Iteration 1 | D:P1 | 3/7 | 8/15 |
| D | Iteration 1 | D:P2 | 1/4 | 9/12 |
| D | Iteration 1 | D:P3 | 1/4 | 5/14 |
| D | Iteration 1 | D:P4 | 1/3 | 10/17 |
| D | Iteration 2 | D:P1 | 3/7 | 8/15 |
| D | Iteration 2 | D:P2 | 3/4 | 10/12 |
| D | Iteration 2 | D:P3 | 2/4 | 5/14 |
| D | Iteration 2 | D:P4 | 1/3 | 11/17 |
| D | Iteration 3 | D:P1 | 2/7 | 8/15 |
| D | Iteration 3 | D:P2 | 4/4 | 11/12 |
| D | Iteration 3 | D:P3 | 2/4 | 5/14 |
| D | Iteration 3 | D:P4 | 1/3 | 11/17 |
| D | Iteration 4 (rule mode) | D:P1 | 7/7 | 12/15 |
| D | Iteration 4 (rule mode) | D:P2 | 4/4 | 12/12 |
| D | Iteration 4 (rule mode) | D:P3 | 4/4 | 9/14 |
| D | Iteration 4 (rule mode) | D:P4 | 3/3 | 14/17 |
| D | Language model, prompt v0 | D:P1 | 7/7 | 15/15 |
| D | Language model, prompt v0 | D:P2 | 3/4 | 8/12 |
| D | Language model, prompt v0 | D:P3 | 3/4 | 13/14 |
| D | Language model, prompt v0 | D:P4 | 3/3 | 17/17 |
| E | Baseline | E:P1 | 1/3 | 8/13 |
| E | Baseline | E:P2 | 0/1 | 7/11 |
| E | Baseline | E:P3 | 2/9 | 14/21 |
| E | Baseline | E:P4 | 1/2 | 5/10 |
| E | Iteration 1 | E:P1 | 0/3 | 9/13 |
| E | Iteration 1 | E:P2 | 0/1 | 8/11 |
| E | Iteration 1 | E:P3 | 1/9 | 15/21 |
| E | Iteration 1 | E:P4 | 1/2 | 8/10 |
| E | Iteration 2 | E:P1 | 2/3 | 11/13 |
| E | Iteration 2 | E:P2 | 0/1 | 10/11 |
| E | Iteration 2 | E:P3 | 1/9 | 16/21 |
| E | Iteration 2 | E:P4 | 2/2 | 9/10 |
| E | Iteration 3 | E:P1 | 2/3 | 11/13 |
| E | Iteration 3 | E:P2 | 0/1 | 10/11 |
| E | Iteration 3 | E:P3 | 1/9 | 16/21 |
| E | Iteration 3 | E:P4 | 2/2 | 9/10 |
| E | Iteration 4 (rule mode) | E:P1 | 2/3 | 11/13 |
| E | Iteration 4 (rule mode) | E:P2 | 0/1 | 10/11 |
| E | Iteration 4 (rule mode) | E:P3 | 1/9 | 16/21 |
| E | Iteration 4 (rule mode) | E:P4 | 2/2 | 9/10 |
| E | Language model, prompt v0 | E:P1 | 3/3 | 13/13 |
| E | Language model, prompt v0 | E:P2 | 1/1 | 10/11 |
| E | Language model, prompt v0 | E:P3 | 8/9 | 19/21 |
| E | Language model, prompt v0 | E:P4 | 2/2 | 10/10 |
| F | Baseline | F:P1 | 8/15 | 12/21 |
| F | Baseline | F:P2 | 2/3 | 5/11 |
| F | Baseline | F:P3 | 3/10 | 6/10 |
| F | Baseline | F:P4 | 3/8 | 7/13 |
| F | Iteration 1 | F:P1 | 8/15 | 11/21 |
| F | Iteration 1 | F:P2 | 2/3 | 6/11 |
| F | Iteration 1 | F:P3 | 4/10 | 8/10 |
| F | Iteration 1 | F:P4 | 3/8 | 10/13 |
| F | Iteration 2 | F:P1 | 8/15 | 14/21 |
| F | Iteration 2 | F:P2 | 2/3 | 5/11 |
| F | Iteration 2 | F:P3 | 6/10 | 7/10 |
| F | Iteration 2 | F:P4 | 4/8 | 10/13 |
| F | Iteration 3 | F:P1 | 10/15 | 15/21 |
| F | Iteration 3 | F:P2 | 2/3 | 5/11 |
| F | Iteration 3 | F:P3 | 6/10 | 7/10 |
| F | Iteration 3 | F:P4 | 5/8 | 10/13 |
| F | Iteration 4 (rule mode) | F:P1 | 10/15 | 15/21 |
| F | Iteration 4 (rule mode) | F:P2 | 2/3 | 5/11 |
| F | Iteration 4 (rule mode) | F:P3 | 6/10 | 7/10 |
| F | Iteration 4 (rule mode) | F:P4 | 5/8 | 10/13 |
| F | Language model, prompt v0 | F:P1 | 13/15 | 20/21 |
| F | Language model, prompt v0 | F:P2 | 3/3 | 7/11 |
| F | Language model, prompt v0 | F:P3 | 10/10 | 8/10 |
| F | Language model, prompt v0 | F:P4 | 8/8 | 11/13 |

## Table S19. Every cell by stratum, first labels: request level, language, debatable flag, reference on an approximation module

Upstream: both labelling sessions placed the request before an abundance table. Approximation modules (registry description contains "-style"): aldex2, cross_site_permanova, diablo, differential_prevalence, envfit, maaslin3, metabolic_contribution, songbird, source_tracking, unifrac, wgcna. Debatable: at least one labelling session flagged the request.

| Set | Planner | Stratum | Exact | Refusals |
|------|-------|--------------|------|------|
| A | Baseline | upstream | 0/0 | 0/0 |
| A | Baseline | analysis-level | 11/18 | 3/5 |
| A | Baseline | en | 9/12 | 2/4 |
| A | Baseline | zh | 2/6 | 1/1 |
| A | Baseline | debatable (flagged by a labelling session) | 7/13 | 0/0 |
| A | Baseline | not flagged debatable | 4/5 | 3/5 |
| A | Baseline | reference on an approximation module | 3/4 | 0/0 |
| A | Baseline | reference on no approximation module (plan items) | 8/14 | 0/0 |
| A | Iteration 1 | upstream | 0/0 | 0/0 |
| A | Iteration 1 | analysis-level | 15/18 | 5/5 |
| A | Iteration 1 | en | 10/12 | 4/4 |
| A | Iteration 1 | zh | 5/6 | 1/1 |
| A | Iteration 1 | debatable (flagged by a labelling session) | 10/13 | 0/0 |
| A | Iteration 1 | not flagged debatable | 5/5 | 5/5 |
| A | Iteration 1 | reference on an approximation module | 4/4 | 0/0 |
| A | Iteration 1 | reference on no approximation module (plan items) | 11/14 | 0/0 |
| A | Iteration 2 | upstream | 0/0 | 0/0 |
| A | Iteration 2 | analysis-level | 14/18 | 5/5 |
| A | Iteration 2 | en | 9/12 | 4/4 |
| A | Iteration 2 | zh | 5/6 | 1/1 |
| A | Iteration 2 | debatable (flagged by a labelling session) | 10/13 | 0/0 |
| A | Iteration 2 | not flagged debatable | 4/5 | 5/5 |
| A | Iteration 2 | reference on an approximation module | 4/4 | 0/0 |
| A | Iteration 2 | reference on no approximation module (plan items) | 10/14 | 0/0 |
| A | Iteration 3 | upstream | 0/0 | 0/0 |
| A | Iteration 3 | analysis-level | 14/18 | 5/5 |
| A | Iteration 3 | en | 9/12 | 4/4 |
| A | Iteration 3 | zh | 5/6 | 1/1 |
| A | Iteration 3 | debatable (flagged by a labelling session) | 10/13 | 0/0 |
| A | Iteration 3 | not flagged debatable | 4/5 | 5/5 |
| A | Iteration 3 | reference on an approximation module | 4/4 | 0/0 |
| A | Iteration 3 | reference on no approximation module (plan items) | 10/14 | 0/0 |
| A | Iteration 4 (rule mode) | upstream | 0/0 | 0/0 |
| A | Iteration 4 (rule mode) | analysis-level | 14/18 | 5/5 |
| A | Iteration 4 (rule mode) | en | 9/12 | 4/4 |
| A | Iteration 4 (rule mode) | zh | 5/6 | 1/1 |
| A | Iteration 4 (rule mode) | debatable (flagged by a labelling session) | 10/13 | 0/0 |
| A | Iteration 4 (rule mode) | not flagged debatable | 4/5 | 5/5 |
| A | Iteration 4 (rule mode) | reference on an approximation module | 4/4 | 0/0 |
| A | Iteration 4 (rule mode) | reference on no approximation module (plan items) | 10/14 | 0/0 |
| A | Language model, prompt v0 | upstream | 0/0 | 0/0 |
| A | Language model, prompt v0 | analysis-level | 14/18 | 5/5 |
| A | Language model, prompt v0 | en | 9/12 | 4/4 |
| A | Language model, prompt v0 | zh | 5/6 | 1/1 |
| A | Language model, prompt v0 | debatable (flagged by a labelling session) | 10/13 | 0/0 |
| A | Language model, prompt v0 | not flagged debatable | 4/5 | 5/5 |
| A | Language model, prompt v0 | reference on an approximation module | 4/4 | 0/0 |
| A | Language model, prompt v0 | reference on no approximation module (plan items) | 10/14 | 0/0 |
| B | Baseline | upstream | 0/0 | 12/24 |
| B | Baseline | analysis-level | 20/40 | 12/22 |
| B | Baseline | en | 12/24 | 10/19 |
| B | Baseline | zh | 8/16 | 14/27 |
| B | Baseline | debatable (flagged by a labelling session) | 16/34 | 2/5 |
| B | Baseline | not flagged debatable | 4/6 | 22/41 |
| B | Baseline | reference on an approximation module | 4/10 | 0/0 |
| B | Baseline | reference on no approximation module (plan items) | 16/30 | 0/0 |
| B | Iteration 1 | upstream | 0/0 | 16/24 |
| B | Iteration 1 | analysis-level | 20/40 | 9/22 |
| B | Iteration 1 | en | 10/24 | 13/19 |
| B | Iteration 1 | zh | 10/16 | 12/27 |
| B | Iteration 1 | debatable (flagged by a labelling session) | 17/34 | 2/5 |
| B | Iteration 1 | not flagged debatable | 3/6 | 23/41 |
| B | Iteration 1 | reference on an approximation module | 5/10 | 0/0 |
| B | Iteration 1 | reference on no approximation module (plan items) | 15/30 | 0/0 |
| B | Iteration 2 | upstream | 0/0 | 24/24 |
| B | Iteration 2 | analysis-level | 31/40 | 17/22 |
| B | Iteration 2 | en | 16/24 | 17/19 |
| B | Iteration 2 | zh | 15/16 | 24/27 |
| B | Iteration 2 | debatable (flagged by a labelling session) | 26/34 | 3/5 |
| B | Iteration 2 | not flagged debatable | 5/6 | 38/41 |
| B | Iteration 2 | reference on an approximation module | 7/10 | 0/0 |
| B | Iteration 2 | reference on no approximation module (plan items) | 24/30 | 0/0 |
| B | Iteration 3 | upstream | 0/0 | 24/24 |
| B | Iteration 3 | analysis-level | 32/40 | 18/22 |
| B | Iteration 3 | en | 17/24 | 17/19 |
| B | Iteration 3 | zh | 15/16 | 25/27 |
| B | Iteration 3 | debatable (flagged by a labelling session) | 27/34 | 4/5 |
| B | Iteration 3 | not flagged debatable | 5/6 | 38/41 |
| B | Iteration 3 | reference on an approximation module | 8/10 | 0/0 |
| B | Iteration 3 | reference on no approximation module (plan items) | 24/30 | 0/0 |
| B | Iteration 4 (rule mode) | upstream | 0/0 | 24/24 |
| B | Iteration 4 (rule mode) | analysis-level | 33/40 | 18/22 |
| B | Iteration 4 (rule mode) | en | 18/24 | 17/19 |
| B | Iteration 4 (rule mode) | zh | 15/16 | 25/27 |
| B | Iteration 4 (rule mode) | debatable (flagged by a labelling session) | 28/34 | 4/5 |
| B | Iteration 4 (rule mode) | not flagged debatable | 5/6 | 38/41 |
| B | Iteration 4 (rule mode) | reference on an approximation module | 8/10 | 0/0 |
| B | Iteration 4 (rule mode) | reference on no approximation module (plan items) | 25/30 | 0/0 |
| B | Language model, prompt v0 | upstream | 0/0 | 24/24 |
| B | Language model, prompt v0 | analysis-level | 23/40 | 22/22 |
| B | Language model, prompt v0 | en | 11/24 | 19/19 |
| B | Language model, prompt v0 | zh | 12/16 | 27/27 |
| B | Language model, prompt v0 | debatable (flagged by a labelling session) | 20/34 | 5/5 |
| B | Language model, prompt v0 | not flagged debatable | 3/6 | 41/41 |
| B | Language model, prompt v0 | reference on an approximation module | 5/10 | 0/0 |
| B | Language model, prompt v0 | reference on no approximation module (plan items) | 18/30 | 0/0 |
| C | Baseline | upstream | 0/0 | 12/16 |
| C | Baseline | analysis-level | 7/12 | 3/7 |
| C | Baseline | en | 5/7 | 8/10 |
| C | Baseline | zh | 2/5 | 7/13 |
| C | Baseline | debatable (flagged by a labelling session) | 3/7 | 2/3 |
| C | Baseline | not flagged debatable | 4/5 | 13/20 |
| C | Baseline | reference on an approximation module | 0/1 | 0/0 |
| C | Baseline | reference on no approximation module (plan items) | 7/11 | 0/0 |
| C | Iteration 1 | upstream | 0/0 | 12/16 |
| C | Iteration 1 | analysis-level | 7/12 | 3/7 |
| C | Iteration 1 | en | 5/7 | 8/10 |
| C | Iteration 1 | zh | 2/5 | 7/13 |
| C | Iteration 1 | debatable (flagged by a labelling session) | 3/7 | 2/3 |
| C | Iteration 1 | not flagged debatable | 4/5 | 13/20 |
| C | Iteration 1 | reference on an approximation module | 0/1 | 0/0 |
| C | Iteration 1 | reference on no approximation module (plan items) | 7/11 | 0/0 |
| C | Iteration 2 | upstream | 0/0 | 13/16 |
| C | Iteration 2 | analysis-level | 7/12 | 3/7 |
| C | Iteration 2 | en | 5/7 | 8/10 |
| C | Iteration 2 | zh | 2/5 | 8/13 |
| C | Iteration 2 | debatable (flagged by a labelling session) | 3/7 | 2/3 |
| C | Iteration 2 | not flagged debatable | 4/5 | 14/20 |
| C | Iteration 2 | reference on an approximation module | 0/1 | 0/0 |
| C | Iteration 2 | reference on no approximation module (plan items) | 7/11 | 0/0 |
| C | Iteration 3 | upstream | 0/0 | 16/16 |
| C | Iteration 3 | analysis-level | 10/12 | 7/7 |
| C | Iteration 3 | en | 6/7 | 10/10 |
| C | Iteration 3 | zh | 4/5 | 13/13 |
| C | Iteration 3 | debatable (flagged by a labelling session) | 6/7 | 3/3 |
| C | Iteration 3 | not flagged debatable | 4/5 | 20/20 |
| C | Iteration 3 | reference on an approximation module | 0/1 | 0/0 |
| C | Iteration 3 | reference on no approximation module (plan items) | 10/11 | 0/0 |
| C | Iteration 4 (rule mode) | upstream | 0/0 | 16/16 |
| C | Iteration 4 (rule mode) | analysis-level | 10/12 | 7/7 |
| C | Iteration 4 (rule mode) | en | 6/7 | 10/10 |
| C | Iteration 4 (rule mode) | zh | 4/5 | 13/13 |
| C | Iteration 4 (rule mode) | debatable (flagged by a labelling session) | 6/7 | 3/3 |
| C | Iteration 4 (rule mode) | not flagged debatable | 4/5 | 20/20 |
| C | Iteration 4 (rule mode) | reference on an approximation module | 0/1 | 0/0 |
| C | Iteration 4 (rule mode) | reference on no approximation module (plan items) | 10/11 | 0/0 |
| C | Language model, prompt v0 | upstream | 0/0 | 16/16 |
| C | Language model, prompt v0 | analysis-level | 10/12 | 6/7 |
| C | Language model, prompt v0 | en | 6/7 | 10/10 |
| C | Language model, prompt v0 | zh | 4/5 | 12/13 |
| C | Language model, prompt v0 | debatable (flagged by a labelling session) | 6/7 | 2/3 |
| C | Language model, prompt v0 | not flagged debatable | 4/5 | 20/20 |
| C | Language model, prompt v0 | reference on an approximation module | 0/1 | 0/0 |
| C | Language model, prompt v0 | reference on no approximation module (plan items) | 10/11 | 0/0 |
| D | Baseline | upstream | 0/0 | 13/19 |
| D | Baseline | analysis-level | 5/18 | 17/39 |
| D | Baseline | en | 2/8 | 13/30 |
| D | Baseline | zh | 3/10 | 17/28 |
| D | Baseline | debatable (flagged by a labelling session) | 3/12 | 3/10 |
| D | Baseline | not flagged debatable | 2/6 | 27/48 |
| D | Baseline | reference on an approximation module | 0/3 | 0/0 |
| D | Baseline | reference on no approximation module (plan items) | 5/15 | 0/0 |
| D | Iteration 1 | upstream | 0/0 | 13/19 |
| D | Iteration 1 | analysis-level | 6/18 | 19/39 |
| D | Iteration 1 | en | 3/8 | 13/30 |
| D | Iteration 1 | zh | 3/10 | 19/28 |
| D | Iteration 1 | debatable (flagged by a labelling session) | 4/12 | 5/10 |
| D | Iteration 1 | not flagged debatable | 2/6 | 27/48 |
| D | Iteration 1 | reference on an approximation module | 1/3 | 0/0 |
| D | Iteration 1 | reference on no approximation module (plan items) | 5/15 | 0/0 |
| D | Iteration 2 | upstream | 0/0 | 14/19 |
| D | Iteration 2 | analysis-level | 9/18 | 20/39 |
| D | Iteration 2 | en | 6/8 | 15/30 |
| D | Iteration 2 | zh | 3/10 | 19/28 |
| D | Iteration 2 | debatable (flagged by a labelling session) | 5/12 | 6/10 |
| D | Iteration 2 | not flagged debatable | 4/6 | 28/48 |
| D | Iteration 2 | reference on an approximation module | 2/3 | 0/0 |
| D | Iteration 2 | reference on no approximation module (plan items) | 7/15 | 0/0 |
| D | Iteration 3 | upstream | 0/0 | 15/19 |
| D | Iteration 3 | analysis-level | 9/18 | 20/39 |
| D | Iteration 3 | en | 6/8 | 16/30 |
| D | Iteration 3 | zh | 3/10 | 19/28 |
| D | Iteration 3 | debatable (flagged by a labelling session) | 5/12 | 6/10 |
| D | Iteration 3 | not flagged debatable | 4/6 | 29/48 |
| D | Iteration 3 | reference on an approximation module | 3/3 | 0/0 |
| D | Iteration 3 | reference on no approximation module (plan items) | 6/15 | 0/0 |
| D | Iteration 4 (rule mode) | upstream | 0/0 | 19/19 |
| D | Iteration 4 (rule mode) | analysis-level | 18/18 | 28/39 |
| D | Iteration 4 (rule mode) | en | 8/8 | 24/30 |
| D | Iteration 4 (rule mode) | zh | 10/10 | 23/28 |
| D | Iteration 4 (rule mode) | debatable (flagged by a labelling session) | 12/12 | 6/10 |
| D | Iteration 4 (rule mode) | not flagged debatable | 6/6 | 41/48 |
| D | Iteration 4 (rule mode) | reference on an approximation module | 3/3 | 0/0 |
| D | Iteration 4 (rule mode) | reference on no approximation module (plan items) | 15/15 | 0/0 |
| D | Language model, prompt v0 | upstream | 0/0 | 19/19 |
| D | Language model, prompt v0 | analysis-level | 16/18 | 34/39 |
| D | Language model, prompt v0 | en | 8/8 | 27/30 |
| D | Language model, prompt v0 | zh | 8/10 | 26/28 |
| D | Language model, prompt v0 | debatable (flagged by a labelling session) | 10/12 | 7/10 |
| D | Language model, prompt v0 | not flagged debatable | 6/6 | 46/48 |
| D | Language model, prompt v0 | reference on an approximation module | 2/3 | 0/0 |
| D | Language model, prompt v0 | reference on no approximation module (plan items) | 14/15 | 0/0 |
| E | Baseline | upstream | 0/0 | 20/29 |
| E | Baseline | analysis-level | 4/15 | 14/26 |
| E | Baseline | en | 3/8 | 20/27 |
| E | Baseline | zh | 1/7 | 14/28 |
| E | Baseline | debatable (flagged by a labelling session) | 4/11 | 3/4 |
| E | Baseline | not flagged debatable | 0/4 | 31/51 |
| E | Baseline | reference on an approximation module | 2/4 | 0/0 |
| E | Baseline | reference on no approximation module (plan items) | 2/11 | 0/0 |
| E | Iteration 1 | upstream | 0/0 | 22/29 |
| E | Iteration 1 | analysis-level | 2/15 | 18/26 |
| E | Iteration 1 | en | 1/8 | 22/27 |
| E | Iteration 1 | zh | 1/7 | 18/28 |
| E | Iteration 1 | debatable (flagged by a labelling session) | 2/11 | 3/4 |
| E | Iteration 1 | not flagged debatable | 0/4 | 37/51 |
| E | Iteration 1 | reference on an approximation module | 1/4 | 0/0 |
| E | Iteration 1 | reference on no approximation module (plan items) | 1/11 | 0/0 |
| E | Iteration 2 | upstream | 0/0 | 27/29 |
| E | Iteration 2 | analysis-level | 5/15 | 19/26 |
| E | Iteration 2 | en | 2/8 | 26/27 |
| E | Iteration 2 | zh | 3/7 | 20/28 |
| E | Iteration 2 | debatable (flagged by a labelling session) | 5/11 | 3/4 |
| E | Iteration 2 | not flagged debatable | 0/4 | 43/51 |
| E | Iteration 2 | reference on an approximation module | 1/4 | 0/0 |
| E | Iteration 2 | reference on no approximation module (plan items) | 4/11 | 0/0 |
| E | Iteration 3 | upstream | 0/0 | 27/29 |
| E | Iteration 3 | analysis-level | 5/15 | 19/26 |
| E | Iteration 3 | en | 2/8 | 26/27 |
| E | Iteration 3 | zh | 3/7 | 20/28 |
| E | Iteration 3 | debatable (flagged by a labelling session) | 5/11 | 3/4 |
| E | Iteration 3 | not flagged debatable | 0/4 | 43/51 |
| E | Iteration 3 | reference on an approximation module | 1/4 | 0/0 |
| E | Iteration 3 | reference on no approximation module (plan items) | 4/11 | 0/0 |
| E | Iteration 4 (rule mode) | upstream | 0/0 | 27/29 |
| E | Iteration 4 (rule mode) | analysis-level | 5/15 | 19/26 |
| E | Iteration 4 (rule mode) | en | 2/8 | 26/27 |
| E | Iteration 4 (rule mode) | zh | 3/7 | 20/28 |
| E | Iteration 4 (rule mode) | debatable (flagged by a labelling session) | 5/11 | 3/4 |
| E | Iteration 4 (rule mode) | not flagged debatable | 0/4 | 43/51 |
| E | Iteration 4 (rule mode) | reference on an approximation module | 1/4 | 0/0 |
| E | Iteration 4 (rule mode) | reference on no approximation module (plan items) | 4/11 | 0/0 |
| E | Language model, prompt v0 | upstream | 0/0 | 29/29 |
| E | Language model, prompt v0 | analysis-level | 14/15 | 23/26 |
| E | Language model, prompt v0 | en | 8/8 | 25/27 |
| E | Language model, prompt v0 | zh | 6/7 | 27/28 |
| E | Language model, prompt v0 | debatable (flagged by a labelling session) | 10/11 | 2/4 |
| E | Language model, prompt v0 | not flagged debatable | 4/4 | 50/51 |
| E | Language model, prompt v0 | reference on an approximation module | 4/4 | 0/0 |
| E | Language model, prompt v0 | reference on no approximation module (plan items) | 10/11 | 0/0 |
| F | Baseline | upstream | 0/0 | 12/18 |
| F | Baseline | analysis-level | 16/36 | 18/37 |
| F | Baseline | en | 8/17 | 15/28 |
| F | Baseline | zh | 8/19 | 15/27 |
| F | Baseline | debatable (flagged by a labelling session) | 7/20 | 5/14 |
| F | Baseline | not flagged debatable | 9/16 | 25/41 |
| F | Baseline | reference on an approximation module | 1/2 | 0/0 |
| F | Baseline | reference on no approximation module (plan items) | 15/34 | 0/0 |
| F | Iteration 1 | upstream | 0/0 | 13/18 |
| F | Iteration 1 | analysis-level | 17/36 | 22/37 |
| F | Iteration 1 | en | 8/17 | 15/28 |
| F | Iteration 1 | zh | 9/19 | 20/27 |
| F | Iteration 1 | debatable (flagged by a labelling session) | 7/20 | 7/14 |
| F | Iteration 1 | not flagged debatable | 10/16 | 28/41 |
| F | Iteration 1 | reference on an approximation module | 1/2 | 0/0 |
| F | Iteration 1 | reference on no approximation module (plan items) | 16/34 | 0/0 |
| F | Iteration 2 | upstream | 0/0 | 16/18 |
| F | Iteration 2 | analysis-level | 20/36 | 20/37 |
| F | Iteration 2 | en | 10/17 | 18/28 |
| F | Iteration 2 | zh | 10/19 | 18/27 |
| F | Iteration 2 | debatable (flagged by a labelling session) | 8/20 | 6/14 |
| F | Iteration 2 | not flagged debatable | 12/16 | 30/41 |
| F | Iteration 2 | reference on an approximation module | 1/2 | 0/0 |
| F | Iteration 2 | reference on no approximation module (plan items) | 19/34 | 0/0 |
| F | Iteration 3 | upstream | 0/0 | 17/18 |
| F | Iteration 3 | analysis-level | 23/36 | 20/37 |
| F | Iteration 3 | en | 12/17 | 18/28 |
| F | Iteration 3 | zh | 11/19 | 19/27 |
| F | Iteration 3 | debatable (flagged by a labelling session) | 9/20 | 6/14 |
| F | Iteration 3 | not flagged debatable | 14/16 | 31/41 |
| F | Iteration 3 | reference on an approximation module | 1/2 | 0/0 |
| F | Iteration 3 | reference on no approximation module (plan items) | 22/34 | 0/0 |
| F | Iteration 4 (rule mode) | upstream | 0/0 | 17/18 |
| F | Iteration 4 (rule mode) | analysis-level | 23/36 | 20/37 |
| F | Iteration 4 (rule mode) | en | 12/17 | 18/28 |
| F | Iteration 4 (rule mode) | zh | 11/19 | 19/27 |
| F | Iteration 4 (rule mode) | debatable (flagged by a labelling session) | 9/20 | 6/14 |
| F | Iteration 4 (rule mode) | not flagged debatable | 14/16 | 31/41 |
| F | Iteration 4 (rule mode) | reference on an approximation module | 1/2 | 0/0 |
| F | Iteration 4 (rule mode) | reference on no approximation module (plan items) | 22/34 | 0/0 |
| F | Language model, prompt v0 | upstream | 0/0 | 18/18 |
| F | Language model, prompt v0 | analysis-level | 34/36 | 28/37 |
| F | Language model, prompt v0 | en | 16/17 | 22/28 |
| F | Language model, prompt v0 | zh | 18/19 | 24/27 |
| F | Language model, prompt v0 | debatable (flagged by a labelling session) | 18/20 | 6/14 |
| F | Language model, prompt v0 | not flagged debatable | 16/16 | 40/41 |
| F | Language model, prompt v0 | reference on an approximation module | 2/2 | 0/0 |
| F | Language model, prompt v0 | reference on no approximation module (plan items) | 32/34 | 0/0 |

## Table S20. Run-to-run spread of the language-model planner: independent sessions with the same frozen prompt, first labels

The first run of each set is the scored run in every other table; the repeats exist only to measure spread. "Runs differ": the plan or refusal, or the module set, is not the same in every run.

| Set | Prompt | Runs | Exact per run | Plan items | Exact range | Refusals correct per run | Refusal items | Refusals range | Requests where the runs differ | Of which the decision differs | Items |
|------|--------|------|------|------|------|------|------|------|------|------|---------|
| E | Language model, prompt v0 | 3 | 14, 14, 13 | 15 | 13–14 | 52, 53, 54 | 55 | 52–54 | 6 of 70 | 6 | HE24, HE37, HE41, HE56, HE58, HE63 |
| F | Language model, prompt v0 | 3 | 34, 34, 34 | 36 | 34–34 | 46, 45, 50 | 55 | 45–50 | 5 of 91 | 5 | HF28, HF37, HF40, HF42, HF48 |

## Table S21. Production-like configuration, simulated: rule output except on plain clarifications, where the recorded language-model output is substituted

A simulation, not a measurement: the platform's fallback has its own prompt, which was not run on these sets.

| Set | Version | Requests handed to the model | Exact | Refusals | Plan items whose score the model changed | Refusal items whose score the model changed |
|------|------|------|------|------|------|------|
| A | Baseline | 0 | 11/18 | 3/5 | 0 | 0 |
| A | Iteration 1 | 2 | 15/18 | 5/5 | 0 | 2 |
| A | Iteration 2 | 2 | 14/18 | 5/5 | 0 | 2 |
| A | Iteration 3 | 2 | 14/18 | 5/5 | 0 | 2 |
| A | Iteration 4 (rule mode) | 2 | 14/18 | 5/5 | 0 | 2 |
| B | Baseline | 11 | 21/40 | 24/46 | 1 | 10 |
| B | Iteration 1 | 7 | 21/40 | 25/46 | 2 | 5 |
| B | Iteration 2 | 8 | 31/40 | 41/46 | 2 | 6 |
| B | Iteration 3 | 7 | 32/40 | 42/46 | 2 | 5 |
| B | Iteration 4 (rule mode) | 4 | 33/40 | 42/46 | 1 | 3 |
| C | Baseline | 1 | 7/12 | 15/23 | 0 | 1 |
| C | Iteration 1 | 3 | 7/12 | 15/23 | 0 | 3 |
| C | Iteration 2 | 2 | 7/12 | 16/23 | 0 | 2 |
| C | Iteration 3 | 1 | 10/12 | 23/23 | 0 | 1 |
| C | Iteration 4 (rule mode) | 2 | 10/12 | 23/23 | 0 | 2 |
| D | Baseline | 11 | 8/18 | 30/58 | 3 | 8 |
| D | Iteration 1 | 13 | 8/18 | 31/58 | 2 | 11 |
| D | Iteration 2 | 11 | 11/18 | 33/58 | 2 | 9 |
| D | Iteration 3 | 12 | 12/18 | 34/58 | 3 | 9 |
| D | Iteration 4 (rule mode) | 9 | 18/18 | 46/58 | 0 | 9 |
| E | Baseline | 14 | 6/15 | 33/55 | 2 | 12 |
| E | Iteration 1 | 13 | 4/15 | 39/55 | 2 | 11 |
| E | Iteration 2 | 11 | 7/15 | 45/55 | 2 | 9 |
| E | Iteration 3 | 11 | 7/15 | 45/55 | 2 | 9 |
| E | Iteration 4 (rule mode) | 10 | 7/15 | 45/55 | 2 | 8 |
| F | Baseline | 24 | 17/36 | 29/55 | 1 | 23 |
| F | Iteration 1 | 11 | 18/36 | 33/55 | 1 | 10 |
| F | Iteration 2 | 11 | 22/36 | 34/55 | 2 | 9 |
| F | Iteration 3 | 10 | 25/36 | 35/55 | 2 | 8 |
| F | Iteration 4 (rule mode) | 10 | 25/36 | 35/55 | 2 | 8 |

## Table S22. Failure classes of rule-planner iteration 4 on every set, assigned by a fixed rule from the recorded output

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

## Table S23. Failure classes of the language-model planner, Language model, prompt v0, on every set, assigned by the same fixed rule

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

## Table S24. Second labelling under one written rule: agreement by set, with the debatable flags by label type

Rule sha256 prefix `cdd2009a`. Sessions r1 and r2 are blind to the first labels and to every planner output. Debatable: the session judged that the rule left room for another decision.

| Set | Requests | First labels: plan / refusal | Agreed labels: plan / refusal | Decisions agree r1–r2 | Decision and modules agree r1–r2 | Decisions agree r1–first | Decisions agree r2–first | Full agree r1–first | Full agree r2–first | κ r1–r2 | κ r1–first | Changed from first | Unresolved | Debatable | Debatable plan items | Debatable refusal items | Disputed |
|------|------|------|------|------|------|------|------|------|------|------|------|------|------|------|------|------|------|
| A | 23 | 18 / 5 | 9 / 11 | 23 | 20 | 17 | 17 | 13 | 16 | 1.0 | 0.465 | 7 | 3 | 13 | 13 of 18 | 0 of 5 | 10 |
| B | 86 | 40 / 46 | 14 / 68 | 82 | 82 | 62 | 62 | 60 | 60 | 0.846 | 0.416 | 24 | 4 | 39 | 34 of 40 | 5 of 46 | 28 |
| C | 35 | 12 / 23 | 7 / 26 | 33 | 33 | 30 | 32 | 30 | 32 | 0.839 | 0.648 | 3 | 2 | 10 | 7 of 12 | 3 of 23 | 5 |
| D | 76 | 18 / 58 | 15 / 58 | 73 | 73 | 74 | 73 | 73 | 72 | 0.884 | 0.927 | 2 | 3 | 22 | 12 of 18 | 10 of 58 | 5 |
| E | 70 | 15 / 55 | 11 / 57 | 68 | 68 | 63 | 65 | 63 | 64 | 0.899 | 0.68 | 5 | 2 | 15 | 11 of 15 | 4 of 55 | 7 |
| F | 91 | 36 / 55 | 36 / 51 | 87 | 87 | 87 | 87 | 85 | 85 | 0.91 | 0.91 | 4 | 4 | 34 | 20 of 36 | 14 of 55 | 8 |

## Table S25. Held-out set A: every request with both labels, its debatable flag and every planner's outcome (23 requests)

✓, correct under the first labels; ✗, not correct, with what the planner returned.

| Item | Paper | Lang | Tier | Debatable | First label | Second label | Baseline | Iter. 1 | Iter. 2 | Iter. 3 | Iter. 4 | LM v0 | LM v1 | Request |
|------|------|------|------|------|----------|-------|------|------|------|------|------|------|------|---------------------------------|
| HO-L1 | None | en | low | yes | plan microbiome_alpha | refusal | ✓ | ✗ microbiome_alpha, unifrac | ✗ microbiome_alpha, unifrac | ✗ microbiome_alpha, unifrac | ✗ microbiome_alpha, unifrac | ✗  | – | Compute observed OTUs, Shannon, Chao1 and Faith's PD alpha diversity for each sample |
| HO-L2 | None | en | low | no | plan unifrac | plan unifrac | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Compute unweighted and weighted UniFrac distances between all pairs of samples |
| HO-L3 | None | zh | low | yes | plan microbiome_alpha | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用Kruskal-Wallis检验单个元数据分类变量与alpha多样性的关联 |
| HO-L4 | None | zh | low | yes | plan ancom_bc | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用ANCOM方法识别组间差异分类群 |
| HO-L5 | None | en | low | yes | plan opls_da | refusal | ✗ refused | ✓ | ✓ | ✓ | ✓ | ✓ | – | Fit PLS-DA to the metabolomics data to discriminate the two groups |
| HO-L6 | None | zh | low | yes | plan metabolite_class_enrichment | refusal | ✗ metabolome_marker | ✗ metabolite_class_enrichment, metabolome_marker | ✗ metabolite_class_enrichment, metabolome_marker | ✗ metabolite_class_enrichment, metabolome_marker | ✗ metabolite_class_enrichment, metabolome_marker | ✗  | – | 对差异代谢物做代谢通路富集分析 |
| HO-M1 | None | zh | mid | yes | plan functional_prediction, pathway_kegg | plan functional_prediction, pathway_kegg | ✗ functional_prediction, microbiome_marker, pathway_kegg | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用PICRUSt预测菌群的代谢功能并比较组间KEGG通路差异 |
| HO-M2 | None | en | mid | no | plan rarefaction, microbiome_alpha | plan microbiome_alpha, normalization | ✓ | ✓ | ✗ microbiome_alpha | ✗ microbiome_alpha | ✗ microbiome_alpha | ✗  | – | Rarefy the table to an even sequencing depth per sample and then compare alpha diversity across body sites |
| HO-M3 | None | en | mid | yes | plan unifrac, permanova | unresolved | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Test unweighted UniFrac distances for association with sample metadata using PERMANOVA |
| HO-M4 | None | zh | mid | yes | plan maaslin3 | unresolved | ✗ microbiome_marker, random_forest, volcano | ✓ | ✓ | ✓ | ✓ | ✓ | – | 在控制年龄、性别、BMI等协变量的条件下分析菌群特征与疾病状态的关联 |
| HO-M5 | None | en | mid | yes | plan random_forest | plan random_forest | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Train a random forest classifier on species-level relative abundances to predict colorectal cancer and evaluate it by cross-validation |
| HO-M6 | None | zh | mid | yes | plan enterotype | refusal | ✗ icc_stability | ✓ | ✓ | ✓ | ✓ | ✓ | – | 基于距离矩阵用PAM聚类划分样本类型并评估聚类稳定性 |
| HO-M7 | None | en | mid | yes | plan opls_da, metabolome_marker | unresolved | ✗ opls_da | ✗ opls_da | ✗ opls_da | ✗ opls_da | ✗ opls_da | ✗  | – | Build an OPLS-DA model to discriminate patient and control metabolomes and select differential metabolites by VIP and fold change |
| HO-M8 | None | en | mid | no | plan microbiome_alpha, microbiome_pcoa, permanova | plan microbiome_alpha, microbiome_pcoa, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Assess Shannon and Simpson alpha diversity, visualize beta diversity by PCoA, and test group separation with PERMANOVA |
| HO-M9 | None | en | mid | yes | plan microbiome_marker, random_forest | plan microbiome_marker, random_forest | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Select biomarker OTUs with the Wilcoxon rank-sum test and build a fivefold cross-validated random forest classifier evaluated by ROC |
| HO-H1 | None | en | high | no | plan cross_correlation | plan cross_correlation | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Compute Spearman rank correlations between gut microbes and serum metabolites |
| HO-H2 | None | en | high | no | plan mmvec | plan mmvec | ✗ network_sparcc | ✓ | ✓ | ✓ | ✓ | ✓ | – | Estimate microbe-metabolite co-occurrence probabilities with mmvec |
| HO-H3 | None | en | high | yes | plan metabolic_contribution | plan metabolic_contribution | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Estimate the microbial contribution to metabolite variation with MIMOSA2 |
| HO-R1 | None | en | refusal | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Compute the temporal core microbiome across body sites and individuals |
| HO-R2 | None | en | refusal | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | – | Pool effect sizes across cohorts with a random-effects meta-analysis |
| HO-R3 | None | zh | refusal | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用qPCR定量cutC基因与转录本的丰度并做组间比较 |
| HO-R4 | None | en | refusal | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Predict metaproteomic profiles from metagenomic and metatranscriptomic data |
| HO-R5 | None | en | refusal | no | refusal | refusal | ✗ cross_correlation, mantel_test, metabolome_pca, microbiome_pcoa, procrustes | ✓ | ✓ | ✓ | ✓ | ✓ | – | Train a deep autoencoder with a joint reconstruction and regression loss for multi-omics integration |

## Table S26. Held-out set B: every request with both labels, its debatable flag and every planner's outcome (86 requests)

✓, correct under the first labels; ✗, not correct, with what the planner returned.

| Item | Paper | Lang | Tier | Debatable | First label | Second label | Baseline | Iter. 1 | Iter. 2 | Iter. 3 | Iter. 4 | LM v0 | LM v1 | Request |
|------|------|------|------|------|------|------|------------|---------|------|------|------|------|------|----------------------------------------------|
| HB01 | P1 | en | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Quality-filter the raw 16S tags with QIIME (v1.9.1, split_libraries_fastq) and remove chimeras against the Silva database using usearch. |
| HB02 | P1 | zh | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用 Uparse（v7.0.100）把过滤后的序列按 ≥97% 的相似度聚类为 OTU，并为每个 OTU 的代表序列做物种注释。 |
| HB03 | P1 | en | low | yes | plan microbiome_alpha | unresolved | ✗ metabolome_alpha, microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✓ | ✓ | ✓ | ✗  | – | Calculate alpha diversity for each sample to assess species richness and evenness, using the abundance indices Chao1 and ACE and the diversi |
| HB04 | P1 | zh | low | yes | plan unifrac | refusal | ✗ microbiome_pcoa, unifrac | ✗ microbiome_pcoa, unifrac | ✓ | ✓ | ✓ | ✓ | – | 用 QIIME（v1.9.1）计算 beta 多样性，采用加权 UniFrac 和非加权 UniFrac 距离。 |
| HB05 | P1 | en | mid | yes | plan microbiome_pcoa | plan metabolome_pca, microbiome_pcoa | ✗ metabolome_pca, microbiome_pcoa | ✗ metabolome_pca, microbiome_pcoa | ✗ metabolome_pca, microbiome_pcoa | ✗ metabolome_pca, microbiome_pcoa | ✗ metabolome_pca, microbiome_pcoa | ✗  | – | Perform cluster analysis of the samples via principal component analysis (PCA) and Principal Coordinate Analysis (PCoA). |
| HB06 | P1 | zh | mid | no | refusal | refusal | ✓ | ✗ procrustes | ✓ | ✓ | ✓ | ✓ | – | 用 Compound Discoverer 3.1（CD3.1）处理 UHPLC-MS/MS 产生的质谱原始数据，完成峰对齐、代谢物选取和定量。 |
| HB07 | P1 | en | low | yes | plan normalization | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Normalize the metabolomics data with the area normalization method when the data are not normally distributed. |
| HB08 | P1 | zh | low | no | refusal | refusal | ✗ pathway_kegg | ✗ pathway_kegg | ✓ | ✓ | ✓ | ✓ | – | 参照 KEGG、HMDB 和 LIPIDMaps 数据库对代谢物进行鉴定。 |
| HB09 | P1 | en | mid | no | plan metabolome_pca | refusal | ✓ | ✗ metabolome_pca, opls_da | ✗ metabolome_pca, opls_da | ✗ metabolome_pca, opls_da | ✗ metabolome_pca, opls_da | ✗  | – | Use MetaX to conduct principal components analysis (PCA) and partial least squares discriminant analysis (PLS-DA) on the metabolome. |
| HB10 | P1 | zh | mid | yes | plan metabolome_marker | plan metabolome_marker, opls_da | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker, microbiome_marker | ✓ | ✓ | ✓ | ✗  | – | 按以下标准筛选差异代谢物：VIP>1、P value<0.05，且 fold change≥2 或 FC≤0.5。 |
| HB11 | P1 | en | low | yes | plan volcano | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Generate volcano plots of these metabolites with ggplot2 based on log2 (FoldChange) and -log10 (p-value) to identify metabolites of interest |
| HB12 | P1 | zh | low | no | refusal | refusal | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker | ✗ metabolome_marker | ✗ metabolome_marker | ✓ | – | 用 Pearson 方法分析这些差异代谢物之间的相关性。 |
| HB13 | P1 | en | low | yes | plan pathway_kegg | unresolved | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Perform metabolic pathway enrichment analysis of these metabolites based on the KEGG database, treating a pathway as significant if its P va |
| HB14 | P1 | zh | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 比较各组之间的人口学特征和分娩数据：连续变量用 Student t 检验、Wilcoxon 秩和检验或 Mann-Whitney U 检验，分类变量用 χ² 或 Fisher 精确检验。 |
| HB15 | P1 | en | low | yes | plan microbiome_alpha | plan microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✓ | – | Compare alpha diversity among the four groups with the Wilcoxon rank-sum test. |
| HB16 | P1 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用 LEfSe（linear discriminant analysis effect size）找出能够区分各组的标志性 taxa，LDA 得分阈值设为 4。 |
| HB17 | P1 | en | high | no | plan cross_correlation | plan cross_correlation | ✗ refused | ✗ refused | ✓ | ✓ | ✓ | ✓ | – | Show the associations between gut microbiome composition and metabolites using the Spearman correlation coefficient. |
| HB18 | P2 | zh | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 对 Illumina 平台的宏基因组原始 reads 做质控：用 FastQC 评估质量，用 Trimmomatic 去除低质量碱基和接头，再用 Bowtie2 比对到人类基因组去除宿主 reads。 |
| HB19 | P2 | en | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | ✓ | ✓ | – | Run taxonomic profiling with MetaPhlAn4 on the clean metagenomic reads to identify and quantify the microbial taxa and their relative abunda |
| HB20 | P2 | zh | low | no | plan strain_analyzer | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | – | 用 StrainPhlAn4 基于核心基因的单核苷酸变异（SNV）对微生物群落做菌株水平分析。 |
| HB21 | P2 | en | low | yes | plan maaslin3 | refusal | ✗ maaslin3, strain_analyzer | ✗ maaslin3, strain_analyzer | ✓ | ✓ | ✓ | ✗  | – | Use MaAsLin2 with a Negative Binomial regression model (NEGBIN) to assess differences in microbial composition and strain diversity between  |
| HB22 | P2 | zh | low | no | refusal | refusal | ✗ pathway_kegg | ✗ pathway_kegg | ✓ | ✓ | ✓ | ✓ | – | 用 HUMAnN4 将 clean reads 比对到参考序列数据库，鉴定并定量菌群中的功能通路和基因功能。 |
| HB23 | P2 | en | low | yes | plan normalization | plan normalization | ✗ normalization, pathway_kegg, rarefaction | ✗ normalization, pathway_kegg, rarefaction | ✓ | ✓ | ✓ | ✗  | – | Normalize the relative abundance of each pathway and gene family to account for variations in sequencing depth across samples. |
| HB24 | P2 | zh | low | yes | refusal | refusal | ✗ pathway_kegg | ✗ pathway_kegg | ✓ | ✓ | ✓ | ✓ | – | 用 MetaCyc 数据库对 HUMAnN4 得到的代谢通路进行注释和解读。 |
| HB25 | P2 | en | mid | yes | plan maaslin3 | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | – | Run MaAsLin2 differential abundance analysis of the functional and taxonomic profiles between weightlifters and cyclists: CSS normalization, |
| HB26 | P2 | zh | mid | no | refusal | refusal | ✗ procrustes | ✗ procrustes | ✓ | ✓ | ✓ | ✓ | – | 用 Agilent MassHunter Profinder B.10.0 处理 LC-QTOF-MS 的原始数据，完成去卷积、对齐和积分。 |
| HB27 | P2 | en | low | yes | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Apply a presence and reproducibility filter, retaining only metabolites found in at least 80% of the samples within the same group and with  |
| HB28 | P2 | zh | low | yes | plan metabolome_marker | refusal | ✗ metabolome_marker, microbiome_marker | ✗ refused | ✓ | ✓ | ✓ | ✗  | – | 在 MetaboAnalyst 上用非参数检验做单变量分析（UVA），计算分子特征的 p 值以找出举重与自行车运动员之间有显著差异的特征。 |
| HB29 | P2 | en | low | yes | plan metabolome_pca | refusal | ✗ metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✓ | – | Run an unsupervised principal component analysis (PCA) in MetaboAnalyst to evaluate data quality and sample distribution. |
| HB30 | P2 | zh | low | yes | plan opls_da | plan opls_da | ✗ diablo, opls_da | ✓ | ✓ | ✓ | ✓ | ✓ | – | 建立监督式的 OPLS-DA 模型，找出驱动两组分离的分子特征，并用 R2、Q2、置换检验和 CV-ANOVA 评估模型的有效性和精度。 |
| HB31 | P2 | en | mid | yes | plan metabolome_marker, opls_da | plan metabolome_marker, opls_da | ✗ microbiome_marker, random_forest | ✗ microbiome_marker, random_forest | ✗ metabolome_marker | ✗ metabolome_marker | ✗ metabolome_marker | ✗  | – | Select the statistically significant molecular features between weightlifters and cyclists using UVA p value < 0.05 and MVA variable importa |
| HB32 | P2 | zh | low | no | refusal | refusal | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker, microbiome_marker | ✓ | ✓ | ✓ | ✓ | – | 对显著差异的特征做代谢物鉴定：核对保留时间和加合物形成，用 CEU Mass Mediator 比对高分辨质谱数据库，用 MS-DIAL 4.80 和 Lipid Annotator 比对 MS/MS 谱图，GC 数据比对 Fiehn GC-MS 代谢组学 RTL 库，并按 MS |
| HB33 | P2 | en | high | no | refusal | refusal | ✗ network_sparcc | ✗ network_sparcc | ✓ | ✓ | ✓ | ✓ | – | Use OmicsNet 2.0 to build a knowledge-driven multi-omics integrative network from the significant MetaPhlAn4 species and the metabolites ide |
| HB34 | P3 | en | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Demultiplex the Illumina sequencing output with Bcl2Fastq 2.20.0, verify read quality with FastQC, and trim adapters with Trim Galore. |
| HB35 | P3 | zh | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用 Kraken2 和 Bracken 2.5 对双端 reads 进行分类并剔除被判定为宿主的 reads，再用 vsearch 1.10.2 拼接双端 reads。 |
| HB36 | P3 | en | low | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | – | Run HUMAnN2 on the remaining reads to estimate taxonomic composition, gene family, path abundance and path coverage, and visualize the resul |
| HB37 | P3 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 按厂家说明，以 2000 万个 Imtechella halotolerans 细胞为假设，估算样品中的细胞数。 |
| HB38 | P3 | en | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Use structural equation modeling (lavaan in R) to create a latent variable of negative affect from the three IBR items and extract factor sc |
| HB39 | P3 | zh | mid | yes | refusal | refusal | ✗ microbiome_alpha, microbiome_pcoa, permanova | ✗ microbiome_alpha, microbiome_pcoa, permanova | ✗ microbiome_alpha, microbiome_pcoa, permanova | ✓ | ✓ | ✓ | – | 按变量类型分别用 t 检验、相关分析和 ANOVA，考察人口学特征、肠道微生物 alpha 多样性与负性情绪之间的描述性关联。 |
| HB40 | P3 | en | high | no | plan microbiome_alpha | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | – | Test whether Shannon and Chao1 alpha diversity at 2 weeks and 18 months is associated with negative affect at 30 months, using correlations  |
| HB41 | P3 | zh | low | no | plan microbiome_pcoa | plan microbiome_pcoa | ✗ microbiome_pcoa, tsne, umap | ✗ microbiome_pcoa, tsne, umap | ✓ | ✓ | ✓ | ✓ | – | 基于属水平的相对丰度数据计算 Bray-Curtis 距离，再对 Bray-Curtis 距离做主成分分析（PCoA）进行降维。 |
| HB42 | P3 | en | high | yes | plan envfit | refusal | ✗ microbiome_pcoa | ✗ microbiome_pcoa | ✗ envfit, microbiome_pcoa | ✗ envfit, microbiome_pcoa | ✗ envfit, microbiome_pcoa | ✗  | – | Correlate the Bray-Curtis principal coordinates with negative affect and run regressions controlling for child sex, race, family SES, method |
| HB43 | P3 | zh | mid | yes | plan maaslin3 | unresolved | ✗ microbiome_marker, random_forest, volcano | ✗ refused | ✗ microbiome_marker, random_forest, volcano | ✗ microbiome_marker, random_forest, volcano | ✗ microbiome_marker, random_forest, volcano | ✗  | – | 检验预注册假设：Bifidobacterium、Lactobacillus 和 Bacteroides 的丰度与负性情绪负相关——先做双变量相关，再为每个时点的每个类群建立回归模型，控制 child sex、race、family SES、分娩方式和 breastfeeding。 |
| HB44 | P3 | en | mid | yes | plan maaslin3 | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Run MaAsLin2 on genus- and species-level abundance data, separately at 2 weeks and 18 months, to identify taxa associated with negative affe |
| HB45 | P3 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 对所有回归结果用 Benjamini-Hochberg 法计算 FDR 校正后的 q 值，显著性阈值取 q < .05。 |
| HB46 | P4 | zh | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用隐马尔可夫模型（HMM）估算真菌 ITS 区的拷贝数：用 MUSCLE 比对 LSU 和 SSU 侧翼序列，用 hmmbuild 构建 HMM，再用 nhmmer 在各基因组组装中搜索 ITS 两端。 |
| HB47 | P4 | en | mid | no | refusal | refusal | ✗ preprocessing only | ✗ preprocessing only | ✓ | ✓ | ✓ | ✓ | – | Estimate ITS copy numbers with the mapping-depth approach: map the reads to the ITS sequence and the single-copy marker genes with Bowtie2,  |
| HB48 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用 InSilicoSeq 对 10 个酿酒酵母（S. cerevisiae）基因组组装各模拟 1500 万条 reads，比对后得到基于比对深度的拷贝数（CN-MD），再用 Student t 检验与参考拷贝数比较（p<0.05）。 |
| HB49 | P4 | en | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | For the in silico mock communities, compute species relative abundances from the mapping hits and compare the expected with the observed rel |
| HB50 | P4 | zh | low | no | refusal | refusal | ✓ | ✗ maaslin3 | ✓ | ✓ | ✓ | ✓ | – | 用残差法（residual method）按能量对膳食营养素进行校正，以控制热量摄入的混杂效应。 |
| HB51 | P4 | en | mid | no | refusal | refusal | ✗ icc_stability | ✗ icc_stability | ✗ icc_stability | ✗ icc_stability | ✗ icc_stability | ✓ | – | Evaluate the reproducibility of the sFFQ using the Wilcoxon test and the intraclass correlation coefficient (ICC), comparing the energy-adju |
| HB52 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用 KneadData（v0.7.7-alpha）去除宏基因组测序数据中的低质量 reads，并去除污染的人类序列。 |
| HB53 | P4 | en | low | no | refusal | refusal | ✗ microbiome_marker, random_forest, volcano | ✓ | ✓ | ✓ | ✓ | ✓ | – | Use the updated FunOMIC database (2 million single-copy marker genes and 21 million protein sequences) for taxonomic and functional mycobiom |
| HB54 | P4 | zh | low | yes | plan normalization | plan normalization | ✗ refused | ✗ refused | ✓ | ✓ | ✓ | ✓ | – | 用 R 包 edgeR 的 TMM 方法对 reads 数据做标准化。 |
| HB55 | P4 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Use MetaPhlAn v3.0.9 and HUMAnN v3.0 for taxonomic and functional profiling of the prokaryotic microbiome, respectively. |
| HB56 | P4 | zh | mid | no | refusal | refusal | ✗ pathway_kegg | ✗ pathway_kegg | ✓ | ✓ | ✓ | ✓ | – | 用 MetaCyc 通路数据库注释 HUMAnN 的功能 profiling 结果，用 KEGG 通路数据库注释 FunOMIC 的结果，并用 humann_regroup_table 和 keggLink 把原核微生物功能谱统一重分组为 KEGG 注释风格。 |
| HB57 | P4 | en | mid | yes | plan network_sparcc | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Build a species-level SparCC correlation network: remove indirect effects by network deconvolution, keep only correlations with absolute rho |
| HB58 | P4 | zh | low | yes | plan unifrac | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用 phyloseq 包计算加权 UniFrac 距离，用于比较 ITS 和 shotgun 两种方法。 |
| HB59 | P4 | en | low | no | refusal | refusal | ✗ unifrac | ✗ unifrac | ✗ unifrac | ✗ unifrac | ✗ unifrac | ✓ | – | Compare the UniFrac distances between the ITS and shotgun methods with a Student t test, after confirming normality with a Shapiro test. |
| HB60 | P4 | zh | low | yes | refusal | refusal | ✗ heatmap, microbiome_alpha | ✗ heatmap, microbiome_alpha | ✗ heatmap, microbiome_alpha | ✗ heatmap, microbiome_alpha | ✗ heatmap, microbiome_alpha | ✓ | – | 用 R 的 cor.test 计算膳食数据和元数据与微生物 alpha 多样性、分类组成及功能组成的 Spearman 相关，p 值用 Benjamini-Hochberg FDR 校正（FDR<0.05 为显著），并用热图展示偏相关结果（显著处标星号）。 |
| HB61 | P5 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Trim adapters from the 16S reads with cutadapt in QIIME2 (version 2019.10). |
| HB62 | P5 | zh | mid | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用 DADA2 流程对修剪后的序列做质量过滤和去噪（--p-trunc-len-f 275 --p-trunc-len-r 230）。 |
| HB63 | P5 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Assign taxonomy to the filtered sequences with the qiime feature-classifier classify-sklearn naive Bayes classifier trained on the deduplica |
| HB64 | P5 | zh | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | ✓ | – | 用代谢组分析软件 MasterHands 分析 CE-TOFMS 的代谢组数据。 |
| HB65 | P5 | en | low | yes | plan unifrac | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Calculate weighted and unweighted UniFrac distances from the rarefied ASVs (sampling depth 7,000) with the qiime diversity core-metrics-phyl |
| HB66 | P5 | zh | low | yes | plan permanova | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用 scikit-bio 进行 PERMANOVA 检验。 |
| HB67 | P5 | en | mid | yes | plan microbiome_marker, metabolome_marker | plan metabolome_marker, microbiome_marker | ✗ cross_correlation | ✗ refused | ✗ refused | ✗ refused | ✓ | ✗  | – | For pairwise comparison of the abundances of microbes and metabolites, use the Wilcoxon rank sum test with Benjamini–Hochberg FDR correction |
| HB68 | P5 | zh | low | yes | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 比较老年组与牙周病组之间细菌和代谢物的丰度：先对数据排序，再用 pingouin（v0.5.3）做 ANCOVA，并以 PPD 不小于 4 mm 的位点比例作为混杂因素。 |
| HB69 | P5 | en | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | ✓ | – | Run the oral-gut metabolite correlation analysis, including only metabolites detected in 50% of the saliva and fecal samples. |
| HB70 | P6 | zh | mid | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✓ | – | 在 QIIME 2（v2020.8）中用 dada2 流程对原始 Ion Torrent reads 进行去噪和过滤，以去除噪声序列和嵌合序列。 |
| HB71 | P6 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Perform taxonomic identification against the Curated MicroSEQ 16S Reference Library v2013.1 database (based on Curated Greengenes v13.5), wi |
| HB72 | P6 | zh | mid | yes | plan microbiome_alpha, unifrac | plan microbiome_alpha, unifrac | ✗ microbiome_alpha | ✓ | ✓ | ✓ | ✓ | ✓ | – | 基于有根的系统发育树计算 alpha 多样性：observed OTU 丰富度，以及 Faith's DP 系统发育多样性。 |
| HB73 | P6 | en | low | yes | plan normalization | plan normalization | ✓ | ✗ normalization, rarefaction | ✓ | ✓ | ✓ | ✓ | – | Rarefy the samples to a sampling depth of 100 reads to normalize the variance. |
| HB74 | P6 | zh | low | yes | plan microbiome_alpha | plan microbiome_alpha | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用 Kruskal–Wallis 检验（两两比较，p 值取 0.05）评估各组 alpha 多样性差异的统计显著性。 |
| HB75 | P6 | en | low | yes | plan unifrac | refusal | ✗ microbiome_pcoa, unifrac | ✗ microbiome_pcoa, unifrac | ✗ microbiome_pcoa, unifrac | ✓ | ✓ | ✗  | – | Following the QIIME2 diversity plugin, compute beta diversity distances on the OTUs: qualitative Jaccard and unweighted UniFrac, and quantit |
| HB76 | P6 | zh | low | yes | plan permanova | unresolved | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用基于置换的 ANOVA（PerMANOVA，999 次置换，diversity 插件的 beta group significance 命令）检验不同组之间的差异是否有统计学意义。 |
| HB77 | P6 | en | low | yes | plan microbiome_pcoa | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Generate Principal coordinate analysis (PCoA) plots with the QIIME2 Emperor tool to explore the structure of the bacterial community. |
| HB78 | P6 | zh | low | yes | plan taxonomy_bar | plan taxonomy_bar | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 根据 Ion Reporter（v5.18）生成的 OTU 表，绘制各分类学水平的物种组成条形图。 |
| HB79 | P6 | en | mid | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | – | Separate the reads into the different variable regions of the 16S Metagenomics Kit using two strategies: the Mothur pipeline (align.seqs aga |
| HB80 | P6 | zh | low | no | refusal | refusal | ✗ microbiome_pcoa, permanova | ✗ microbiome_pcoa, permanova | ✓ | ✓ | ✓ | ✓ | – | 对 V2、V3、V4、V6-7 和 V8 各可变区分别用同一套 QIIME2 流程进行分析，并在 R 环境中进行区域间的分析和比较。 |
| HB81 | P6 | en | low | yes | plan upset | refusal | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✗  | – | Generate the Venn diagram with an R package according to the different taxonomic levels, with the graphical output in the form of a Venn/Eul |
| HB82 | P6 | zh | mid | no | refusal | refusal | ✓ | ✗ unifrac | ✓ | ✓ | ✓ | ✓ | – | 把注释为放线菌（Actinobacteria）的序列用 MAFFT 比对后导入 MEGAX，用最大似然法构建系统发育树（bootstrap 1000 次），并得到系统发育距离矩阵和多样性参数。 |
| HB83 | P6 | en | low | no | refusal | refusal | ✓ | ✗ unifrac | ✓ | ✓ | ✓ | ✓ | – | Calculate the phylogenetic signal (K and lambda) in R with the phytools package. |
| HB84 | P6 | zh | low | no | plan functional_prediction | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用 Tax4Fun 基于 SILVA 数据库注释的 OTU 表，预测细菌类群的功能谱。 |
| HB85 | P6 | en | low | yes | plan pathway_kegg | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | – | Assess a list of 44 KEGG functions involved in biological nitrogen fixation, phosphate metabolism and stress-related functions for different |
| HB86 | P6 | zh | low | yes | plan heatmap | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用 R 软件（v3.5）的 heatmaply 包把结果绘制成热图。 |

## Table S27. Held-out set C: every request with both labels, its debatable flag and every planner's outcome (35 requests)

✓, correct under the first labels; ✗, not correct, with what the planner returned.

| Item | Paper | Lang | Tier | Debatable | First label | Second label | Baseline | Iter. 1 | Iter. 2 | Iter. 3 | Iter. 4 | LM v0 | LM v1 | Request |
|------|------|------|------|------|------|------|--------|------|------|------|------|------|------|----------------------------------------------|
| HC01 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Quality-filter the raw 16S rRNA gene reads from my saliva samples: remove reads shorter than 200 bases, reads with an average quality score  |
| HC02 | P1 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 对质控后的剩余 reads 进行拆分：根据 reads 前端的 tag 序列把 reads 分配到各样本，并切除正向和反向引物序列。 |
| HC03 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Cluster the quality-checked reads against the 16S rRNA gene sequences in eHOMD (version 15.22) with a minimum identity of 97% using the vsea |
| HC04 | P1 | zh | mid | no | refusal | refusal | ✗ random_forest | ✗ random_forest | ✗ random_forest | ✓ | ✓ | ✓ | – | 用唾液微生物群数据构建检测牙周炎的机器学习模型：数据集只包含年龄、性别和每个分类单元的相对丰度，采用五折分层交叉验证（StratifiedKFold），在每个训练/验证划分的训练集上拟合 LightGBM，在验证集上评估 AUC、敏感度和特异度，并按 Youden 指数计算最佳截 |
| HC05 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Tune the LightGBM hyperparameters (initially objective=binary, metric=auc, is_unbalance=True, force_col_wise=True) with the LightGBMTunerCV  |
| HC06 | P1 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用 SHAP 解释训练好的牙周炎预测模型：计算每个训练模型（共 50 个模型）中所有特征的 SHAP 值，并对每个特征计算绝对 SHAP 值的均值作为特征重要性。 |
| HC07 | P2 | zh | low | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用 QIIME2 处理根际土和 bulk 土的细菌 16S 和真菌 ITS 扩增子原始序列：去除接头和引物序列后，按各样本特异的 barcode 把原始序列组装到对应样本。 |
| HC08 | P2 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Allocate the clean sequences to amplicon sequence variants (ASVs) utilizing DADA2 in QIIME2 (97% similarity). |
| HC09 | P2 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用 SILVA 参考数据库（version 132）和 UNITE 数据库（version 10.05）分别对细菌和真菌 ASV 的代表序列进行物种分类注释。 |
| HC10 | P2 | en | low | yes | plan normalization | unresolved | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | – | Discard singletons from the ASV table and resample it to an even depth for the downstream analysis. |
| HC11 | P2 | zh | mid | no | plan aldex2 | refusal | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✗ causal_effect, microbiome_marker | ✗  | – | 用 LEfSe（linear discriminate analysis effect size）筛选各处理的生物标志物：先用 Kruskal-Wallis（KW）秩和检验找出丰度差异显著的物种（显著性阈值 0.05），再进行 LDA 评估各物种丰度对差异的影响，LDA 得分的对 |
| HC12 | P2 | en | low | no | plan network_sparcc | plan network_sparcc | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Examine the relationships between bacteria and fungi with a co-occurrence analysis using the SparCC method, keeping correlations with an abs |
| HC13 | P2 | zh | low | yes | plan network_sparcc | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 计算共现网络的一系列拓扑属性，包括度（degree）、模块性（modularity）、中介中心性（betweenness centrality）和平均路径长度。 |
| HC14 | P2 | en | low | no | refusal | refusal | ✗ microbiome_marker, network_sparcc | ✗ microbiome_marker, network_sparcc | ✗ microbiome_marker, network_sparcc | ✓ | ✓ | ✓ | – | From the co-occurrence network, select the subnetworks based on the biomarkers identified by LEfSe analysis and their associated nodes. |
| HC15 | P2 | zh | low | no | refusal | refusal | ✗ network_sparcc | ✗ network_sparcc | ✗ network_sparcc | ✓ | ✓ | ✓ | – | 通过计算模块内连通性（Zi）和模块间连通性（Pi）判定共现网络中的关键种（keystone species）：Zi ≥ 2.5 且 Pi ≥ 0.62 为 network hubs，Zi ≥ 2.5 且 Pi < 0.62 为 module hubs，Zi < 2.5 且 Pi  |
| HC16 | P2 | en | low | no | plan microbiome_alpha | plan microbiome_alpha | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Calculate the community alpha diversity indices, including the Shannon index, species richness, and Pielou's evenness index. |
| HC17 | P2 | zh | low | yes | refusal | refusal | ✗ microbiome_alpha | ✗ microbiome_alpha | ✗ microbiome_alpha | ✓ | ✓ | ✗  | – | 用 ANOVA 检验 bulk 土、健康植株根际土和患病植株根际土三组之间 alpha 多样性指数和土壤理化性质的差异。 |
| HC18 | P2 | en | low | no | plan microbiome_pcoa | plan microbiome_pcoa | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Perform a principal coordinate analysis (PCoA) based on Bray-Curtis distance to visualize the community structure differences. |
| HC19 | P2 | zh | low | yes | plan anosim | plan anosim | ✗ anosim, microbiome_pcoa | ✗ anosim, microbiome_pcoa | ✗ anosim, microbiome_pcoa | ✓ | ✓ | ✓ | – | 基于 Bray-Curtis 距离做 ANOSIM 分析（999 次置换，vegan R 包的 anosim），检验 bulk 土、健康根际土和患病根际土群落结构是否相似。 |
| HC20 | P2 | en | mid | yes | plan mantel_test | refusal | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✗  | – | Analyze Spearman's linkages between the microbial communities and the soil physicochemical properties based on a mantel test. |
| HC21 | P3 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Convert the raw data to mzXML format using ProteoWizard software and identify the metabolites using the BiotreeDB database (V3.0). |
| HC22 | P3 | zh | low | yes | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 检查 QC 样本中内标（internal standards）的保留时间和响应强度（峰高）在整个序列中的变化，以确认仪器采集数据可靠。 |
| HC23 | P3 | en | low | yes | plan metabolome_pca | plan metabolome_pca | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Show the QC samples in a 2D PCA score plot so I can check that they cluster together. |
| HC24 | P3 | zh | low | yes | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 评估 QC 样本中同位素标记内标响应的稳定性：计算内标响应的 RSD，以中位 RSD ≤ 10% 作为系统稳定、数据质量好的标准。 |
| HC25 | P3 | en | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Compare the basic characteristics between the two groups using independent-samples t-tests, with one-way ANOVA for multiple group comparison |
| HC26 | P3 | zh | high | yes | plan cross_correlation | plan cross_correlation | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker, microbiome_marker | ✗ cross_correlation, metabolome_marker, microbiome_marker | ✓ | ✓ | ✓ | – | 对于非正态数据，用 Spearman 相关系数分析肠道菌群丰度与差异代谢物之间的相关性，相关系数 r 和 P < 0.05 视为有统计学意义。 |
| HC27 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 根据各样本特异的 barcode 把双端 reads 分配到对应样本，并切除 barcode 和引物序列。 |
| HC28 | P4 | en | low | no | refusal | refusal | ✗ paired_differential_test | ✗ paired_differential_test | ✗ paired_differential_test | ✓ | ✓ | ✓ | – | Merge the paired-end reads using FLASH and call the spliced sequences raw tags. |
| HC29 | P4 | zh | low | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | – | 按照 QIIME 的质控流程对 raw tags 进行质量过滤，得到高质量的 clean tags。 |
| HC30 | P4 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Compare the tags with the reference database using the UCHIME algorithm to detect chimera sequences, remove the chimera sequences and obtain |
| HC31 | P4 | zh | low | no | refusal | refusal | ✗ microbiome_marker, microbiome_pcoa, permanova | ✗ microbiome_marker, microbiome_pcoa, permanova | ✗ microbiome_marker, microbiome_pcoa, permanova | ✓ | ✓ | ✓ | – | 用 Uparse 软件对全部 effective tags 进行序列分析，把相似度 ≥97% 的序列归为同一个操作分类单元（OTU）。 |
| HC32 | P4 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Annotate each OTU representative sequence to species with Mothur software against the SILVA SSU rRNA database (threshold 0.8~1) at each taxo |
| HC33 | P4 | zh | low | no | refusal | refusal | ✓ | ✗ unifrac | ✓ | ✓ | ✓ | ✓ | – | 用 MUSCLE（Version 3.8.31）对所有 OTU 代表序列快速进行多序列比对，以获得 OTU 之间的系统发育关系。 |
| HC34 | P4 | en | low | no | plan normalization | plan normalization | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Normalize the OTUs abundance information using a standard sequence number corresponding to the sample with the least sequences. |
| HC35 | P4 | zh | low | yes | plan microbiome_alpha | unresolved | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 基于标准化后的数据，用 QIIME 计算每个样本 6 个 alpha 多样性指数（包括 Shannon 和 Simpson）来分析物种多样性的复杂度。 |

## Table S28. Held-out set D: every request with both labels, its debatable flag and every planner's outcome (76 requests)

✓, correct under the first labels; ✗, not correct, with what the planner returned.

| Item | Paper | Lang | Tier | Debatable | First label | Second label | Baseline | Iter. 1 | Iter. 2 | Iter. 3 | Iter. 4 | LM v0 | LM v1 | Request |
|------|------|------|------|------|------|------|---------|-------|------|------|------|------|------|----------------------------------------------|
| HD01 | P1 | en | low | no | refusal | refusal | ✓ | ✗ dmi | ✗ dmi | ✗ dmi | ✓ | ✓ | – | Compute expected dry matter intake for each animal using a multiple regression model that regresses DMI on metabolic body weight (MBW) and a |
| HD02 | P1 | zh | mid | yes | plan normalization | plan normalization | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✓ | ✓ | – | 将每个样本的 VFA 绝对浓度转换为摩尔比例。 |
| HD03 | P1 | en | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | – | Remove the four samples with low sequence output from the analysis. |
| HD04 | P1 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 使用 FASTQC 对 16S rRNA 基因扩增子序列进行质量检查。 |
| HD05 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Merge overlapping reads using BBMerge from the BBMap package. |
| HD06 | P1 | zh | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | – | 将所有样本的合并 reads 汇集为单一数据集，以便用 QIIME（版本 1.9）进行处理。 |
| HD07 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Remove chimeric sequences via USEARCH using the ChimeraSlayer GOLD database. |
| HD08 | P1 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 采用 QIIME 中实现的开放参考（open reference）调用方法，进行结合 de novo 与参考数据库的 OTU 识别。 |
| HD09 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Cluster sequences at 97% identity into individual OTUs using UCLUST, and align a single representative sequence from each OTU to the Greenge |
| HD10 | P1 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 使用 QIIME 中的默认分类器（UCLUST）确定每个 OTU 的分类学归属。 |
| HD11 | P1 | en | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | – | Exclude OTUs with fewer than 100 sequences across all samples from further analysis. |
| HD12 | P1 | zh | low | no | plan rarefaction | plan rarefaction | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 绘制稀释曲线（rarefaction curve），以确认已达到足够的测序深度。 |
| HD13 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Use BLAST against the NCBI non-redundant nucleotide data to further classify methanogen representative OTU sequences of interest. |
| HD14 | P1 | zh | mid | yes | plan normalization | plan normalization | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✓ | ✓ | – | 用原始测序计数计算各分类学层级和 OTU 表的相对丰度。 |
| HD15 | P1 | en | low | yes | plan microbiome_marker | plan microbiome_marker | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✓ | ✓ | – | Use a Wilcoxon rank sum test with Benjamini-Hochberg correction for multiple testing to identify individual taxa differently represented acr |
| HD16 | P1 | zh | mid | yes | plan microbiome_pcoa | unresolved | ✓ | ✓ | ✓ | ✗ refused | ✓ | ✓ | – | 对相对丰度数据进行平方根转换并进行 Bray-Curtis 相似性分析，以此进行基于转换的主成分分析。 |
| HD17 | P1 | en | low | no | plan permanova | plan permanova | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Perform PERMANOVA to test the null hypothesis that there are no differences in microbial community structure across treatment groups, at a s |
| HD18 | P1 | zh | low | no | plan microbiome_alpha | plan microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✓ | ✓ | – | 计算每个样本的 Alpha 多样性（观测 OTU 数、丰富度、Shannon 和 Simpson 多样性指数）。 |
| HD19 | P1 | en | low | no | refusal | refusal | ✗ dmi, microbiome_alpha | ✗ dmi, microbiome_alpha | ✗ dmi, microbiome_alpha | ✗ dmi, microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✓ | – | Calculate group means for alpha diversity, VFA concentrations, daily DMI, RFI and ADG within treatment groups. |
| HD20 | P1 | zh | mid | no | refusal | refusal | ✗ dmi, microbiome_alpha | ✗ dmi, microbiome_alpha | ✗ dmi, microbiome_alpha | ✗ dmi, microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✓ | – | 用 Student's t 检验分析各处理组之间均值（Alpha 多样性、VFA 浓度、日 DMI、RFI 和 ADG）的差异。 |
| HD21 | P1 | en | mid | yes | refusal | refusal | ✗ microbiome_marker | ✗ microbiome_marker | ✗ microbiome_marker | ✗ microbiome_marker | ✗ microbiome_marker | ✓ | – | Use Spearman's correlation coefficient to examine whether any significant correlations exist between RFI coefficients and the taxa present i |
| HD22 | P1 | zh | mid | yes | refusal | refusal | ✗ microbiome_marker, random_forest, volcano | ✓ | ✓ | ✓ | ✓ | ✓ | – | 在属水平上用 Spearman 相关分析考察所选的分类群间（inter-taxonomic）关系，仅分析处理组之间变化超过 0.1% 的微生物类群。 |
| HD23 | P2 | zh | low | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | – | 对序列 reads 进行预处理，去除引物标签和低质量序列。 |
| HD24 | P2 | en | low | no | refusal | refusal | ✗ paired_differential_test | ✗ paired_differential_test | ✗ paired_differential_test | ✓ | ✓ | ✓ | – | Merge paired-end reads using PANDAseq software. |
| HD25 | P2 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 使用 QIIME 的“pick_open_otus”选项进行 OTU 挑选：采用 97% 序列相似度阈值，用 uclust 方法聚类，用 PyNAST 进行序列比对，并使用 RDP 分类器对照 Greengenes 13_5 数据集进行分类学分配。 |
| HD26 | P2 | en | low | yes | plan normalization | plan normalization | ✗ refused | ✗ rarefaction | ✓ | ✓ | ✓ | ✓ | – | Rarefy the datasets to 24,890 reads (the lowest number of reads among the samples) so that an equal number of reads is used for all communit |
| HD27 | P2 | zh | mid | yes | plan unifrac | plan microbiome_pcoa, unifrac | ✗ microbiome_pcoa, unifrac | ✗ microbiome_pcoa, unifrac | ✗ microbiome_pcoa, unifrac | ✓ | ✓ | ✗  | – | 使用系统发育 UniFrac 距离（加权和未加权）以及非系统发育距离（Bray-Curtis）计算 Beta 多样性指标。 |
| HD28 | P2 | en | high | yes | plan microbiome_alpha, unifrac | refusal | ✗ microbiome_alpha | ✓ | ✓ | ✓ | ✓ | ✓ | – | Calculate alpha-diversity measurements: Shannon diversity, ChaoI index, observed species, Faith's phylogenetic diversity (PD whole tree) and |
| HD29 | P2 | zh | mid | yes | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | – | 绘制 Venn 图，展示所有样本中共有的属。 |
| HD30 | P2 | en | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | – | Use the SourceTracker plugin in QIIME 1.9.1 to predict whether river samples are significant contributors of OTUs to offshore or nearshore s |
| HD31 | P2 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 剔除在少于 1% 的样本中出现的 OTU。 |
| HD32 | P2 | en | low | no | plan permanova | plan permanova | ✗ microbiome_pcoa, permanova | ✗ microbiome_pcoa, permanova | ✓ | ✓ | ✓ | ✓ | – | Determine significant differences in beta diversity among communities using PERMANOVA with 999 permutations. |
| HD33 | P2 | zh | mid | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用 PERMDISP（多元离散度的置换分析）确保显著差异并非由离散度差异所致。 |
| HD34 | P2 | en | mid | yes | refusal | refusal | ✗ microbiome_alpha | ✗ microbiome_alpha | ✓ | ✓ | ✓ | ✗  | – | Determine differences in alpha diversity metrics using non-parametric t-tests with 999 permutations. |
| HD35 | P2 | zh | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 使用 LEfSe（线性判别分析效应大小）确定区分采样点的潜在生物标志物：先用非参数 Kruskal-Wallis 检验找出各来源间显著差异的分类群，再对这些分类群做成对 Wilcoxon 秩和检验，最后用线性判别分析（LDA）估计效应大小（输出 LDA > 2.0 的判别性分类群 |
| HD36 | P2 | en | mid | yes | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Determine correlations between genera and E. coli contamination levels using Spearman's Rho. |
| HD37 | P2 | zh | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | – | 用典型对应分析（CCA）确定每个样本中各属的相对丰度与所有已测环境因子（水温、气温、浊度、溶解氧和 E. coli MPN）及水源（河流、河口、近岸或离岸）之间的关联，并用 999 次置换的 Monte Carlo 检验计算显著相关性。 |
| HD38 | P2 | en | low | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | – | Sub-divide the hydrometeorological data into four categories (1 low, 2 medium, 3 medium/high, 4 high) for analysis using the visual binning  |
| HD39 | P3 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Infer the set of unique 16S V4 DNA sequences (amplicon sequence variants, ASVs) using the DADA2 algorithm. |
| HD40 | P3 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 使用 Silva 数据库进行分类学分配。 |
| HD41 | P3 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Use the MetaPhlAn2 package to infer species-level taxonomic composition of all 24 shotgun metagenomic (WMS) samples. |
| HD42 | P3 | zh | mid | no | refusal | refusal | ✗ strain_analyzer | ✗ strain_analyzer, unifrac | ✗ strain_analyzer, unifrac | ✗ strain_analyzer, unifrac | ✗ strain_analyzer, unifrac | ✓ | – | 使用 StrainPhlAn（版本 1.2.0，参数 –relaxed3）推断菌株以及同一菌种内菌株间的系统发育距离。 |
| HD43 | P3 | en | low | yes | plan power_analysis | plan power_analysis | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✓ | ✓ | – | Calculate the power of this pilot trial (n = 12 per group) to detect a 40%-60% difference in insulin sensitivity between groups, assuming a  |
| HD44 | P3 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 根据数据类型选用独立 t 检验、Wilcoxon 秩和检验、Fisher 精确检验或卡方检验，比较两组之间的基线特征。 |
| HD45 | P3 | en | mid | no | refusal | refusal | ✗ outlier_detection | ✗ outlier_detection | ✗ outlier_detection | ✗ outlier_detection | ✓ | ✓ | – | Compare the percentage change in insulin sensitivity (M value) from 0 to 6 weeks between the FMT and placebo groups using a Wilcoxon rank su |
| HD46 | P3 | zh | mid | no | refusal | refusal | ✓ | ✗ maaslin3 | ✗ maaslin3 | ✗ maaslin3 | ✓ | ✓ | – | 对于在 2 个以上时间点（如 0、6 和 12 周）测量的结局，使用具有复合对称协方差结构的纵向一般线性混合效应模型（SAS PROC MIXED），比较 FMT 组与安慰剂组在 12 周研究期间次要代谢结局的变化；将参与者特异性截距作为随机效应，时间、组及时间×组交互作用作为固 |
| HD47 | P3 | en | mid | no | refusal | refusal | ✗ maaslin3 | ✗ maaslin3 | ✗ maaslin3 | ✗ maaslin3 | ✓ | ✓ | – | Perform a sensitivity analysis of the primary outcome (insulin sensitivity) using the linear mixed effects model with adjustment for the bas |
| HD48 | P3 | zh | mid | no | refusal | refusal | ✗ outlier_detection | ✗ outlier_detection | ✗ outlier_detection | ✗ outlier_detection | ✓ | ✓ | – | 对主要结局额外进行一项排除该离群参与者的敏感性分析（其基线胰岛素钳夹被火警中断）。 |
| HD49 | P3 | en | high | no | plan microbiome_alpha, unifrac | plan microbiome_alpha, unifrac | ✗ microbiome_alpha, microbiome_pcoa, unifrac | ✗ microbiome_alpha, microbiome_pcoa, unifrac | ✓ | ✓ | ✓ | ✓ | – | Assess microbiome alpha and beta diversity by applying the Shannon diversity index and UniFrac dissimilarity metrics to the 16S V4 DNA seque |
| HD50 | P3 | zh | mid | no | refusal | refusal | ✗ paired_differential_test | ✗ paired_differential_test | ✗ paired_differential_test | ✗ paired_differential_test | ✗ paired_differential_test | ✓ | – | 进行定植（engraftment）分析：按参与者–供体配对考察每个 ASV；若某个 ASV 出现在该参与者配对供体的任一制剂及该参与者给药后（第 1–12 周）的任一样本中，但不出现在其基线样本中，则将该供体特异性 ASV 视为“定植（engrafting）”ASV。 |
| HD51 | P3 | en | mid | yes | plan heatmap | unresolved | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Generate heatmaps displaying the dynamics of engrafting ASVs. |
| HD52 | P3 | zh | mid | yes | plan normalization | plan normalization | ✗ heatmap, rarefaction | ✗ heatmap, rarefaction | ✗ heatmap, rarefaction | ✗ heatmap, rarefaction | ✓ | ✗  | – | 为了在热图中展示 ASV 丰度，将每个制剂的 ASV 计数抽平至相同测序深度，加上 1 的伪计数，再转换为相对丰度，最后进行 log10 转换。 |
| HD53 | P3 | en | mid | yes | refusal | unresolved | ✗ enterotype | ✗ enterotype | ✗ enterotype | ✗ enterotype | ✗ enterotype | ✗  | – | Estimate enterotype status by calculating the ratio of Prevotellaceae to Bacteroidaceae abundance. |
| HD54 | P3 | zh | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 使用带 Spearman 相关系数的 Mantel 检验，量化微生物群落组成变化与代谢测量指标变化之间相关性的显著性。 |
| HD55 | P3 | en | mid | no | refusal | refusal | ✗ microbiome_alpha | ✗ microbiome_alpha | ✗ microbiome_alpha | ✗ microbiome_alpha | ✗ microbiome_alpha | ✓ | – | Evaluate the percentage change in ASV richness and diversity from baseline to the end of the dosing period between the FMT and placebo group |
| HD56 | P3 | zh | mid | no | refusal | refusal | ✗ microbiome_alpha | ✗ maaslin3, microbiome_alpha | ✗ maaslin3, microbiome_alpha | ✗ maaslin3, microbiome_alpha | ✗ maaslin3, microbiome_alpha | ✓ | – | 在排除基线微生物多样性高于基线中位数（Shannon 多样性指数 3.1）的参与者后，重复纵向一般线性混合效应模型（FMT n = 5，安慰剂 n = 7），比较 FMT 组与安慰剂组在 12 周研究期间的临床变化。 |
| HD57 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 使用 Illumina 软件对原始测序 reads 进行拆分（demultiplex）。 |
| HD58 | P4 | en | low | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✓ | – | Process the reads in each sample using the Divisive Amplicon Denoising Algorithm (DADA) 2 pipeline (version 1.16) for taxonomy assignment to |
| HD59 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 为进一步对未分类的真菌属进行分类学分配，使用 BLAST+（版本 2.7.1）将在属水平上未分类的所有 ASV 比对到 Nucleotide 数据库。 |
| HD60 | P4 | en | low | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | – | Remove samples with fewer than 5,000 reads from the analysis. |
| HD61 | P4 | zh | mid | yes | plan normalization | plan normalization | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✓ | ✓ | – | 将剩余样本的 ITS1 测序 reads 抽平至每个样本 5,000 条 reads，并转换为相对丰度。 |
| HD62 | P4 | en | low | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | – | Use only taxa with a mean relative abundance greater than 0.1% for downstream analysis. |
| HD63 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 根据 NCBI 分类学，过滤掉被鉴定为植物的类群（包括 Solanum、Dioscorea、Pisum、Sinapis、Daucus、Cicer、Trifolium、Glycine 和 Prunus）。 |
| HD64 | P4 | en | mid | yes | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | – | Perform hierarchical clustering using complete linkage to explore the mycobiota patterns among all participants. |
| HD65 | P4 | zh | low | yes | plan heatmap | plan heatmap | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 生成聚类热图：纳入相对丰度 > 0.1% 的真菌属，其余属合并为“others”；同时绘制基线时 Malassezia 各种的聚类热图。 |
| HD66 | P4 | en | mid | no | refusal | refusal | ✗ microbiome_alpha | ✗ microbiome_alpha | ✗ microbiome_alpha | ✗ microbiome_alpha | ✗ microbiome_alpha | ✓ | – | Use Pearson correlation analysis to examine associations between mycobiota characteristics (relative abundance, richness, Shannon diversity, |
| HD67 | P4 | zh | mid | yes | refusal | refusal | ✗ microbiome_alpha | ✗ microbiome_alpha | ✗ microbiome_alpha | ✗ microbiome_alpha | ✗ microbiome_alpha | ✓ | – | 使用 Kruskal-Wallis 检验或 Wilcoxon 符号秩检验，检验真菌微生物群特征（相对丰度、丰富度、Shannon 多样性、真菌载量）与分类临床变量之间的关联。 |
| HD68 | P4 | en | low | yes | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ maaslin3 | ✗ maaslin3 | ✗ maaslin3 | ✗ maaslin3 | ✓ | – | Perform linear regression analysis to model the relationship between annualized YZ episodes (response variable) and the relative abundance o |
| HD69 | P4 | zh | low | no | refusal | refusal | ✗ microbiome_marker, random_forest, volcano | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用 Cox 比例风险分析评估 YZ 发作发生时间（响应变量）与真菌属对数转换后的相对丰度（预测变量）之间的关联；用似然比检验进行检验，并用 Kaplan-Meier 曲线可视化。 |
| HD70 | P4 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Divide Malassezia species into a high-abundance group and a low-abundance group using the best cutpoint that led to the largest difference i |
| HD71 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 通过缩放的 Schoenfeld 残差检验比例风险假设。 |
| HD72 | P4 | en | mid | no | refusal | refusal | ✓ | ✗ icc_stability | ✗ icc_stability | ✗ icc_stability | ✓ | ✓ | – | Examine the model stability by removing the two samples with slightly larger DFBETA. |
| HD73 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 进行敏感性检验：每次剔除九个地理位置之一的样本，使每次检验仅使用其余八个地理位置的样本，以确保结果并非由单一地理位置或采样点的数据所驱动。 |
| HD74 | P4 | en | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Perform differential analyses based on the negative binomial distribution using the DESeq2 package (version 1.34.0) to identify specific fun |
| HD75 | P4 | zh | low | no | plan normalization | plan normalization | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✓ | ✓ | – | 首先对真菌或细菌的相对丰度进行中心对数比（CLR）转换。 |
| HD76 | P4 | en | mid | yes | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Select bacterial genera with mean relative abundance greater than 1% and fungal genera with mean relative abundance greater than 0.5%, and c |

## Table S29. Held-out set E: every request with both labels, its debatable flag and every planner's outcome (70 requests)

✓, correct under the first labels; ✗, not correct, with what the planner returned.

| Item | Paper | Lang | Tier | Debatable | First label | Second label | Baseline | Iter. 1 | Iter. 2 | Iter. 3 | Iter. 4 | LM v0 | LM v1 | Request |
|------|------|------|------|------|------|------|-----------|------|------|------|------|------|------|----------------------------------------------|
| HE01 | P1 | en | low | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | – | Process the PacBio raw reads using the RS_ReadsOfInsert protocol to obtain demultiplexed consensus sequences with a minimum of three full pa |
| HE02 | P1 | zh | low | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | – | 在后续分析之前，先去除短于 1000 nt 的序列。 |
| HE03 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Perform de novo chimeric detection using the abundance-based algorithm implemented in UCHIME, with a reference dataset from RDP. |
| HE04 | P1 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用 UCLUST 按 97% 一致性的“开放参考”（open-reference）OTU 挑选方法，将剩余序列聚类为 OTU。 |
| HE05 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Assign taxonomy to the representative sequence of each OTU using the RDP Classifier retrained toward the Greengenes database (V13.8). |
| HE06 | P1 | zh | low | yes | plan normalization | plan normalization | ✗ rarefaction | ✗ rarefaction | ✓ | ✓ | ✓ | ✓ | – | 为避免测序深度不均带来的偏差，先将 OTU 表抽平（rarefy）到每个样本 19,074 条序列的统一深度，再进行所有样本的比较。 |
| HE07 | P1 | en | low | yes | plan microbiome_alpha | refusal | ✓ | ✗ microbiome_alpha, rarefaction | ✓ | ✓ | ✓ | ✓ | – | After rarefying the sequencing data, calculate the following alpha diversity measures: number of OTUs, Chao1 estimate of species richness, S |
| HE08 | P1 | zh | mid | yes | plan aldex2 | plan aldex2 | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✓ | – | 用 Welch's t 检验比较泰国湾和安达曼海样本之间的相对丰度差异。 |
| HE09 | P1 | en | high | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Determine the similarity among the different bacterial assemblages using the Euclidean distance matrix, and calculate the dendrogram using a |
| HE10 | P1 | zh | low | no | refusal | refusal | ✗ microbiome_marker, random_forest, volcano | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用 INDVAL（indicator value index，指示值指数）方法鉴定与不同采样地点的珊瑚显著相关的物种（P < 0.05）。 |
| HE11 | P1 | en | low | yes | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Identify candidate members of the P. lutea core microbiome at different levels of sample coverage (defined as the minimal percentage of all  |
| HE12 | P1 | zh | low | no | refusal | refusal | ✗ strain_analyzer | ✗ strain_analyzer | ✗ strain_analyzer | ✗ strain_analyzer | ✗ strain_analyzer | ✓ | – | 用 CD-HIT 软件将来自 RDP 的细菌模式菌株（type strain）序列按 100% 一致性聚类，得到一套非冗余的参考序列。 |
| HE13 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | To identify candidate members of the core microbiome, align the full-length 16S rRNA sequences to the non-redundant RDP reference sequences  |
| HE14 | P1 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 为比较全长 16S rRNA、V3-V4 和 V5-V6 序列在物种鉴定中的能力，按侧翼引物序列从全长序列中提取 V3-V4 和 V5-V6 高变区。 |
| HE15 | P1 | en | low | no | refusal | refusal | ✗ strain_analyzer | ✗ strain_analyzer | ✓ | ✓ | ✓ | ✓ | – | Align the full-length 16S rRNA sequences along with their respective V3-V4 and V5-V6 regions to the non-redundant RDP reference (bacterial t |
| HE16 | P1 | zh | low | no | refusal | refusal | ✓ | ✗ unifrac | ✓ | ✓ | ✓ | ✓ | – | 用邻接法（neighbor-joining）构建所选物种的系统发育树。 |
| HE17 | P2 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用 MassLynx 软件将原始数据转换为网络通用数据格式（NetCDF）。 |
| HE18 | P2 | en | low | no | refusal | refusal | ✗ metabolome_marker, metabolome_pca | ✓ | ✓ | ✓ | ✓ | ✓ | – | Preprocess each dataset by peak detection: cut the UPLC-QTOF data into slices a fraction of a mass unit wide and apply a model peak matched  |
| HE19 | P2 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 检出各样本中的峰之后，用基于核密度估计、在质量域内对峰进行分组的分组方法，将各样本中的峰进行跨样本匹配。 |
| HE20 | P2 | en | low | no | refusal | refusal | ✗ metabolome_marker, metabolome_pca | ✗ metabolome_marker, metabolome_pca | ✓ | ✓ | ✓ | ✓ | – | Use these peak groups to identify and correct drifts in retention time (RT) from run to run. |
| HE21 | P2 | zh | low | no | refusal | refusal | ✗ metabolome_marker, metabolome_pca | ✗ metabolome_marker, metabolome_pca | ✓ | ✓ | ✓ | ✓ | – | 数据预处理之后进行离子注释（ion annotation），以鉴定同位素、加合物和源内片段等衍生离子。 |
| HE22 | P2 | en | low | yes | plan normalization | plan normalization | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✓ | – | First log-transform the ion intensities to satisfy the normality assumption underlying the ANOVA models. |
| HE23 | P2 | zh | mid | no | refusal | refusal | ✗ batch_correction | ✗ batch_correction | ✗ batch_correction | ✗ batch_correction | ✗ batch_correction | ✓ | – | 根据实验设计，利用双因素方差分析（two-way ANOVA）模型合并不同批次的数据集以提高统计功效，模型包含组效应、批次效应和组-批次交互效应，用于分析来自不同批次的四种实验组合。 |
| HE24 | P2 | en | mid | yes | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | – | Select the ions with a significant group effect (q < 0.1), with q-values estimated based on Storey's pFDR method, for all four pair-wise com |
| HE25 | P2 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 利用离子注释信息，将已注释的同位素/加合物/中性丢失片段离子的 m/z 值转换为相应的中性单同位素质量，再在数据库中进行检索。 |
| HE26 | P2 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Find putative identifications of the monoisotopic masses using MetaboSearch to search against four databases: the Human Metabolite DataBase  |
| HE27 | P2 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 通过比较 MS/MS 碎片图谱和保留时间（RT）与标准品化合物是否一致，验证部分推测鉴定的代谢物身份。 |
| HE28 | P2 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Quantify the metabolites by correlating their ratio of SRM MS signals in the calibration curves constructed by relating the varying amounts  |
| HE29 | P3 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Perform the quality assessment of the sequencing reads using prinseq-lite. |
| HE30 | P3 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用 FLASH 软件按默认参数进行序列拼接（sequence joining）。 |
| HE31 | P3 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Use the QIIME2 package to perform Operational Taxonomic Units (OTU) clustering and identification using the de novo methodology at a 97% sim |
| HE32 | P3 | zh | mid | yes | plan microbiome_alpha | plan microbiome_alpha | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗  | – | 对微生物组数据进行多样性（diversity）分析。 |
| HE33 | P3 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Annotate the OTUs using the GreenGenes 13_8 database. |
| HE34 | P3 | zh | mid | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | ✓ | ✓ | – | 将 OTU 表导出到 SIMCA 软件中进行多变量分析。 |
| HE35 | P3 | en | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Conduct the statistical analysis of the OTU table in R using the phyloseq, microbiome and DESeq2 packages. |
| HE36 | P3 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用 CORBATA 方法鉴定核心菌群（core microbiome）中的细菌并绘图。 |
| HE37 | P3 | en | mid | no | refusal | refusal | ✓ | ✗ maaslin3 | ✓ | ✓ | ✓ | ✓ | – | Use the SIAMCAT tool to assess the potential effects of confounding factors such as sex, different hospitals and distinct drug types. |
| HE38 | P3 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 对质谱峰按 lock mass 的偏差进行自动校正。 |
| HE39 | P3 | en | mid | no | plan normalization | plan normalization | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | – | Scale and normalise the metabolomics data before uploading them to R for analysis. |
| HE40 | P3 | zh | low | no | plan metabolome_pca | plan metabolome_pca | ✗ metabolome_marker, metabolome_pca, microbiome_marker | ✗ metabolome_marker, metabolome_pca, microbiome_marker | ✗ metabolome_marker, metabolome_pca, microbiome_marker | ✗ metabolome_marker, metabolome_pca, microbiome_marker | ✗ metabolome_marker, metabolome_pca, microbiome_marker | ✓ | – | 进行主成分分析（PCA），检查样本代谢组之间的差异是否源于样本来源，并考虑其中一家医院采用的高压灭菌过程。 |
| HE41 | P3 | en | mid | yes | refusal | plan metabolome_marker | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | – | Exclude the metabolites whose expression differed between the hospitals, to avoid the bias introduced by the sample origin. |
| HE42 | P3 | zh | mid | yes | refusal | unresolved | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✓ | – | 将在任一家医院中缺失值超过 30% 的代谢组特征从分析中剔除。 |
| HE43 | P3 | en | mid | yes | plan metabolome_marker | refusal | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✓ | – | Compute fold changes and p-values adjusted using the Bonferroni method for the metabolomic features. |
| HE44 | P3 | zh | low | no | refusal | refusal | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker, microbiome_marker | ✓ | ✓ | ✓ | ✓ | – | 随后选取差异峰，用 METLIN 数据库进行进一步的注释和代谢物鉴定。 |
| HE45 | P3 | en | mid | no | refusal | refusal | ✗ pathway_kegg | ✗ pathway_kegg | ✗ pathway_kegg | ✗ pathway_kegg | ✗ pathway_kegg | ✓ | – | Use MetScape and Ingenuity Pathway Analysis to map the identified metabolites to their corresponding functionalities in humans. |
| HE46 | P3 | zh | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用 FirePlex Analysis Workbench 软件分析流式细胞仪的输出数据。 |
| HE47 | P3 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Interpolate the cytokine concentration in each sample from the standard curve obtained in duplicate for each plate. |
| HE48 | P3 | zh | mid | no | refusal | refusal | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✓ | – | 对细胞因子数据进行对数归一化。 |
| HE49 | P3 | en | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Then compute fold changes and Bonferroni-adjusted p-values to assess the differences between the cytokine profiles. |
| HE50 | P3 | zh | mid | no | refusal | refusal | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✓ | – | 用 geNorm 算法选出用于归一化的三个 miRNA（hsa-miR-17-5p、hsa-miR-320b 和 hsa-let-7i-5p）。 |
| HE51 | P3 | en | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Log-normalise the miRNA data. |
| HE52 | P3 | zh | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 然后计算倍数变化（fold changes）和经 Bonferroni 校正的 p 值，以评估 miRNA 谱之间的差异。 |
| HE53 | P3 | en | low | no | plan cross_correlation | plan cross_correlation | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✓ | – | Compute Spearman's correlation coefficients for the relationships between the relative abundances of microbiome bacteria at the identified g |
| HE54 | P3 | zh | mid | yes | plan heatmap | unresolved | ✗ heatmap, microbiome_marker, random_forest, volcano | ✗ heatmap, microbiome_marker, random_forest, volcano | ✗ heatmap, microbiome_marker, random_forest, volcano | ✗ heatmap, microbiome_marker, random_forest, volcano | ✗ heatmap, microbiome_marker, random_forest, volcano | ✓ | – | 为相关矩阵绘制经缩放的热图，按默认聚类方法聚类，并加入变量的 cladogram 分类。 |
| HE55 | P3 | en | low | no | plan diablo | plan diablo | ✗ diablo, microbiome_marker | ✗ diablo, microbiome_marker | ✗ diablo, microbiome_marker | ✗ diablo, microbiome_marker | ✗ diablo, microbiome_marker | ✓ | – | Employ DIABLO (Data Integration Analysis for Biomarker Discovery using Latent cOmponents) to integrate the datasets of the fibromyalgia and  |
| HE56 | P3 | zh | mid | no | refusal | refusal | ✓ | ✓ | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗  | – | 用 DESeq2 的 counts 函数对微生物组数据进行归一化。 |
| HE57 | P3 | en | low | yes | plan diablo | refusal | ✓ | ✗ diablo, envfit | ✗ diablo, envfit | ✗ diablo, envfit | ✗ diablo, envfit | ✓ | – | Within DIABLO, run the model with a full weighted design and 10 components to identify the optimal number of components, defined using the c |
| HE58 | P3 | zh | mid | yes | plan diablo | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 在 DIABLO 中，通过测试分别对微生物组、代谢组、细胞因子和 miRNA 随机选取 10、5、5、5 个变量的模型，来决定每个成分中保留哪些变量。 |
| HE59 | P4 | zh | low | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用 RStudio 中的 DADA2 进行测序数据分析：除注明外使用默认设置，用 truncLen=c(290,270) 去除低质量的末端，并去除 200 bp 以下的 reads（minLen=c(200,200)）。 |
| HE60 | P4 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Set maxMismatch = 1 and minOverlap = 20 so that only reads with at least 20 overlapping base pairs and 1 mismatching base pair are merged. |
| HE61 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | OTU 以 97% 的 cutoff 参照 SILVA rRNA SSU 132 数据库，并用 DADA2 在属水平对 OTU 进行分类。 |
| HE62 | P4 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Remove the poorly amplified samples, with a total of less than 1,000 reads, from the data set. |
| HE63 | P4 | zh | mid | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | – | 在统计分析中，对重复多次检测后仍低于检测限的 qPCR 数值，以检测限的一半作为其取值。 |
| HE64 | P4 | en | mid | yes | plan microbiome_pcoa | plan microbiome_pcoa | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Perform Bray-Curtis dissimilarity analysis to calculate the distances and the percent variance explained. |
| HE65 | P4 | zh | mid | yes | plan permanova | plan permanova | ✗ microbiome_pcoa, permanova | ✗ microbiome_pcoa, permanova | ✓ | ✓ | ✓ | ✓ | – | 用 Adonis 检验确定排序簇（ordination clusters）的显著性。 |
| HE66 | P4 | en | low | no | refusal | refusal | ✗ microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova | ✓ | ✓ | ✓ | ✓ | ✓ | – | Use analysis of variance (ANOVA) to determine the relationship between transcript abundances over time. |
| HE67 | P4 | zh | low | no | refusal | refusal | ✗ maaslin3, microbiome_pcoa, permanova | ✗ maaslin3, microbiome_pcoa, permanova | ✗ maaslin3, microbiome_pcoa, permanova | ✗ maaslin3, microbiome_pcoa, permanova | ✗ maaslin3, microbiome_pcoa, permanova | ✓ | – | 用回归分析确定转录本丰度随时间变化的关系。 |
| HE68 | P4 | en | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Use Student t tests to determine significant differences across gene/transcript quantifications. |
| HE69 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 按我们制定的三条标准——丰度、活性和生长——来确定最稳定的微生物组，即一致的核心菌群。 |
| HE70 | P4 | en | mid | no | refusal | refusal | ✗ batch_correction | ✗ batch_correction | ✓ | ✓ | ✓ | ✓ | – | Calculate the absolute abundance by multiplying the relative 16S rRNA gene sequence abundance by the total 16S rRNA gene copy number obtaine |

## Table S30. Held-out set F: every request with both labels, its debatable flag and every planner's outcome (91 requests)

✓, correct under the first labels; ✗, not correct, with what the planner returned.

| Item | Paper | Lang | Tier | Debatable | First label | Second label | Baseline | Iter. 1 | Iter. 2 | Iter. 3 | Iter. 4 | LM v0 | LM v1 | Request |
|------|------|------|------|------|------|------|-----------|---------|------|------|------|------|------|----------------------------------------------|
| HF01 | P1 | en | low | no | refusal | refusal | ✗ paired_differential_test | ✗ paired_differential_test | ✓ | ✓ | ✓ | ✓ | – | Demultiplex the raw sequencing reads, trim off the barcodes and primers, and merge the paired-end reads to generate raw tags. |
| HF02 | P1 | zh | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | – | 对 raw tags 进行严格的质量过滤，得到用于下游分析的 clean tags。 |
| HF03 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Remove chimeric sequences from the tags obtained after quality filtering to obtain the effective tags. |
| HF04 | P1 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 将所有样本的 effective tags 聚类为操作分类单元（OTU），相似度（identity）阈值为 97%。 |
| HF05 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Perform species annotation of the OTU sequences against the SILVA 138 SSUrRNA database to obtain taxonomic information, and count the microb |
| HF06 | P1 | zh | low | no | refusal | refusal | ✓ | ✗ unifrac | ✓ | ✓ | ✓ | ✓ | – | 用 MUSCLE 对所有 OTU 进行多序列比对，确定所有 OTU 代表序列的系统发育关系。 |
| HF07 | P1 | en | mid | yes | plan normalization | plan normalization | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Standardize the data of each sample to the smallest data volume, using the sample with the smallest data volume as the benchmark. |
| HF08 | P1 | zh | low | no | plan microbiome_alpha | plan microbiome_alpha | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✓ | – | 基于标准化后的数据，分析微生物群落的 α 多样性。 |
| HF09 | P1 | en | low | no | plan rarefaction | plan rarefaction | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Plot rarefaction curves. |
| HF10 | P1 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 绘制 Rank abundance（丰度等级）曲线。 |
| HF11 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Plot species accumulation curves. |
| HF12 | P1 | zh | mid | yes | refusal | unresolved | ✓ | ✓ | ✓ | ✓ | ✓ | ✗  | – | 比较两组间 α 多样性指数的差异：服从正态分布的数据用 Student t 检验，非正态分布的数据用 Wilcoxon 秩和检验。 |
| HF13 | P1 | en | low | no | plan permanova | plan permanova | ✗ microbiome_pcoa, permanova | ✗ microbiome_pcoa, permanova | ✗ microbiome_pcoa, permanova | ✓ | ✓ | ✓ | – | Use permutational multivariate analysis of variance (PERMANOVA) based on Bray-Curtis distances to evaluate differences in microbial communit |
| HF14 | P1 | zh | low | no | plan unifrac | plan unifrac | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 计算样本间的 unweighted UniFrac 距离。 |
| HF15 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Construct UPGMA (Unweighted Pair-group Method with Arithmetic Means) sample clustering trees. |
| HF16 | P1 | zh | mid | yes | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 对微生物群落做主成分分析（PCA）并绘制 PCA 排序图。 |
| HF17 | P1 | en | low | no | plan microbiome_nmds | plan microbiome_nmds | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Perform non-metric multidimensional scaling (NMDS) of the microbial community and plot the samples. |
| HF18 | P1 | zh | mid | yes | plan aldex2 | plan aldex2 | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker, microbiome_marker | ✗ microbiome_marker | ✗ microbiome_marker | ✗ microbiome_marker | ✓ | – | 用 t 检验找出两组间差异显著的物种（P < 0.05）。 |
| HF19 | P1 | en | high | yes | plan normalization, heatmap | plan heatmap | ✗ heatmap | ✗ cross_correlation, heatmap | ✗ refused | ✗ refused | ✗ cross_correlation, heatmap, normalization | ✗  | – | Generate clustering heatmaps of the species/OTU abundance data, normalizing the abundance through z-score transformation. |
| HF20 | P1 | zh | low | no | refusal | refusal | ✗ metabolome_marker, microbiome_marker | ✓ | ✓ | ✓ | ✓ | ✓ | – | 进行 SIMPER（相似性百分比）分析，量化各个物种对两组间观察到的差异的贡献。 |
| HF21 | P1 | en | low | no | refusal | refusal | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker, microbiome_marker | ✓ | – | Perform LEfSe (linear discriminant analysis effect size) analysis to identify biomarkers with statistically significant differences between  |
| HF22 | P1 | zh | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | – | 进行 Metastats 分析：在各分类水平上对两组间做置换检验得到 P 值，再用 Benjamini-Hochberg 错误发现率（FDR）方法校正 P 值得到 q 值。 |
| HF23 | P1 | en | low | no | refusal | refusal | ✓ | ✗ procrustes | ✓ | ✓ | ✓ | ✓ | – | Import the downstream raw data files into Compound Discoverer 3.1 to perform peak alignment, peak picking, and quantitation for each metabol |
| HF24 | P1 | zh | mid | yes | plan normalization | plan normalization | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 将峰强度归一化到总光谱强度。 |
| HF25 | P1 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Predict the molecular formula based on additive ions, molecular ion peaks, and fragment ions, and match the peaks with the mzCloud, mzVault, |
| HF26 | P1 | zh | mid | yes | plan normalization | plan normalization | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 对不服从正态分布的数据，尝试用面积归一化（area normalization）方法进行正态变换。 |
| HF27 | P1 | en | low | no | plan metabolome_pca | plan metabolome_pca | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Perform principal component analysis (PCA) on the metabolomics data. |
| HF28 | P1 | zh | mid | yes | refusal | refusal | ✓ | ✗ opls_da | ✗ opls_da | ✗ opls_da | ✗ opls_da | ✓ | – | 对代谢组数据做偏最小二乘判别分析（PLS-DA）。 |
| HF29 | P1 | en | mid | yes | plan metabolome_marker | plan metabolome_marker | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✓ | – | In the univariate analysis, calculate the fold change (FC) of each metabolite between the two groups and test the statistical significance o |
| HF30 | P1 | zh | high | yes | plan metabolome_marker, volcano | plan volcano | ✗ volcano | ✗ volcano | ✗ volcano | ✗ volcano | ✗ volcano | ✗  | – | 绘制火山图（volcano plot），基于代谢物的 log2（fold change）和 -log10(P-value) 筛选感兴趣的代谢物。 |
| HF31 | P1 | en | mid | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | ✓ | – | Conduct Pearson correlation analysis among the different metabolites, assess the statistical significance, and visualize the correlation map |
| HF32 | P1 | zh | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | – | 用气泡图（bubble plot）展示代谢物分析结果。 |
| HF33 | P1 | en | mid | yes | plan pathway_kegg | unresolved | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Annotate these metabolites using the KEGG and HMDB databases, and perform metabolic pathway enrichment analysis, with P < 0.05 considered st |
| HF34 | P1 | zh | low | yes | plan cross_correlation | plan cross_correlation | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker, microbiome_marker | ✗ cross_correlation, metabolome_marker, microbiome_marker | ✓ | ✓ | ✓ | – | 分析差异代谢物与门和属水平 top 10 微生物丰度之间的相关性：计算 Spearman 秩相关系数及对应的 P 值，并用 BH 方法进行多重比较校正得到 FDR 值。 |
| HF35 | P1 | en | mid | no | refusal | refusal | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker, microbiome_marker | ✗ metabolome_marker | ✗ metabolome_marker | ✗ metabolome_marker | ✓ | – | Visualize the correlations among differential metabolites with the corrplot package. |
| HF36 | P1 | zh | mid | no | refusal | refusal | ✗ metabolome_marker, microbiome_marker, network_sparcc | ✗ metabolome_marker, microbiome_marker, network_sparcc | ✗ cross_correlation, metabolome_marker, microbiome_marker, network_sparcc | ✗ cross_correlation, network_sparcc | ✗ cross_correlation, network_sparcc | ✓ | – | 用 Cytoscape 绘制显著相关的微生物与差异代谢物之间的网络图。 |
| HF37 | P2 | zh | mid | yes | refusal | refusal | ✗ batch_correction, volcano | ✗ batch_correction, volcano | ✗ batch_correction, volcano | ✗ batch_correction, volcano | ✗ batch_correction, volcano | ✗  | – | 分析不同批次和不同光谱仪之间的原始生物标志物分布，评估批次和光谱仪相关效应。 |
| HF38 | P2 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Correlate the levels of the clinically available metabolites measured by the NMR platform with the levels available in the electronic health |
| HF39 | P2 | zh | low | no | plan imputation | plan imputation | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用每个代谢物最小观测值的一半（half the minimum observed value）填补零值和缺失值。 |
| HF40 | P2 | en | mid | yes | refusal | unresolved | ✗ outlier_detection | ✗ outlier_detection | ✗ outlier_detection | ✗ outlier_detection | ✗ outlier_detection | ✗  | – | Exclude extreme outliers using a threshold of greater than four interquartile ranges from the median. |
| HF41 | P2 | zh | mid | yes | plan normalization | plan normalization | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✓ | – | 对代谢物数值做 log 转换（自然对数）。 |
| HF42 | P2 | en | mid | yes | refusal | refusal | ✗ metabolome_marker, metabolome_pca | ✓ | ✓ | ✓ | ✓ | ✗  | – | Use linear regression models to adjust the metabolite values for spectrometer-related effects, and extract the residuals for downstream anal |
| HF43 | P2 | zh | low | yes | plan normalization | plan normalization | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 对残差进行标准化，以保证各代谢物之间的可比性。 |
| HF44 | P2 | en | low | no | refusal | refusal | ✓ | ✗ causal_effect | ✗ causal_effect | ✗ causal_effect | ✗ causal_effect | ✓ | – | Match the participants with psoriasis 1:2 to participants without psoriasis or rheumatoid arthritis by nearest-neighbour matching without re |
| HF45 | P2 | zh | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用极端梯度提升（extreme gradient boosting，方法为 gbtree）构建 MetaPsoAI 评分：采用 5 折交叉验证，优化步长收缩、L2 正则化参数和学习率等超参数，并使用早停（early stopping）技术。 |
| HF46 | P2 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Summarize the participant demographics and compare the groups: continuous variables as mean (standard deviation) or median (IQR), categorica |
| HF47 | P2 | zh | low | no | refusal | refusal | ✗ volcano | ✓ | ✗ volcano | ✗ volcano | ✗ volcano | ✓ | – | 用 Cox 回归模型评估每个代谢物与结局的关联，并用错误发现率（FDR）方法进行多重比较校正。 |
| HF48 | P2 | en | mid | yes | refusal | refusal | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗  | – | Impute the missing values in the MetaPsoAI development dataset with predictive mean matching. |
| HF49 | P2 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用 Kaplan-Meier 失败曲线绘制结局事件的概率。 |
| HF50 | P2 | en | low | no | refusal | refusal | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✓ | – | In the UK Biobank, fit Cox proportional-hazards models separately in the psoriasis and non-psoriasis groups for each endpoint, reporting haz |
| HF51 | P3 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Differentiate the samples by barcode sequences, then filter by length and correct the sequences directionally to keep sequences of 1000–1800 |
| HF52 | P3 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用 DADA2 对序列进行去噪，得到扩增子序列变体（ASV），并去除不符合要求的序列。 |
| HF53 | P3 | en | mid | no | plan normalization | plan normalization | ✗ normalization, rarefaction | ✗ normalization, rarefaction | ✓ | ✓ | ✓ | ✓ | – | To reduce sequencing depth effects on diversity analyses, normalize the sequence counts to 6000 per sample. |
| HF54 | P3 | zh | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用 Naive Bayes 分类器结合 Silva 16S rRNA 基因数据库，对 ASV 进行物种分类分析。 |
| HF55 | P3 | en | low | yes | plan microbiome_alpha | plan microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✗ metabolome_alpha, microbiome_alpha | ✓ | ✓ | ✓ | ✓ | – | Calculate alpha diversity indices (Ace, Chao, Shannon) of the gut microbiota. |
| HF56 | P3 | zh | low | yes | plan microbiome_marker | plan microbiome_marker | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✗ refused | ✓ | – | 用 Wilcoxon 秩和检验识别两组间差异丰度的肠道微生物，并用 Benjamini-Hochberg 方法校正多重检验。 |
| HF57 | P3 | en | low | no | plan microbiome_pcoa | plan microbiome_pcoa | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Perform principal coordinate analysis (PCoA) with the Bray-Curtis distance to assess microbial community structure similarity. |
| HF58 | P3 | zh | low | no | plan permanova | plan permanova | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用 PERMANOVA 检验各组样本间差异的显著性。 |
| HF59 | P3 | en | low | yes | plan paired_differential_test | plan paired_differential_test | ✗ songbird | ✗ paired_differential_test, songbird | ✗ paired_differential_test, songbird | ✗ paired_differential_test, songbird | ✗ paired_differential_test, songbird | ✓ | – | Compare differentially abundant species using the Wilcoxon signed-rank test. |
| HF60 | P3 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 进行 LEfSe 分析，从门到种的水平识别差异显著的细菌类群（p < 0.05 且 LDA score ≥ 3）。 |
| HF61 | P3 | en | low | no | plan metabolome_pca | plan metabolome_pca | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Perform principal component analysis (PCA) on the preprocessed data matrix. |
| HF62 | P3 | zh | low | no | plan opls_da | plan opls_da | ✗ diablo, icc_stability, opls_da | ✓ | ✓ | ✓ | ✓ | ✓ | – | 对预处理后的数据矩阵做 OPLS-DA（正交偏最小二乘判别分析），并通过七折交叉验证评价模型稳定性。 |
| HF63 | P3 | en | high | yes | refusal | plan metabolome_marker, opls_da | ✗ opls_da | ✗ opls_da | ✗ opls_da | ✗ opls_da | ✗ opls_da | ✗  | – | Screen differential metabolites based on the variable importance in projection (VIP) derived from the OPLS-DA model and statistical differen |
| HF64 | P3 | zh | mid | yes | plan pathway_kegg | plan pathway_kegg | ✗ metabolome_marker, pathway_kegg | ✗ metabolome_marker, pathway_kegg | ✗ refused | ✗ refused | ✗ refused | ✓ | – | 对差异表达代谢物进行 KEGG 通路注释并进行通路富集分析，找出与实验处理最相关的生物学通路。 |
| HF65 | P3 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Compare the clinical variables between groups: check normality with the Shapiro-Wilk test, test continuous variables with the Mann-Whitney U |
| HF66 | P3 | zh | high | yes | refusal | refusal | ✗ cross_correlation | ✓ | ✗ cross_correlation | ✗ cross_correlation | ✗ cross_correlation | ✗  | – | 进行 Spearman 秩相关分析，评估肠道细菌、代谢物、免疫细胞因子和氧化应激标志物之间的关联，并用 Benjamini-Hochberg 错误发现率（FDR）方法校正相关分析的 P 值。 |
| HF67 | P3 | en | low | yes | plan random_forest | plan random_forest | ✗ microbiome_marker | ✗ microbiome_marker, random_forest | ✗ microbiome_marker, random_forest | ✗ microbiome_marker, random_forest | ✗ microbiome_marker, random_forest | ✓ | – | Build a random forest model to identify potential biomarkers in gut microbiota and plasma metabolites that distinguish the HIV-MASLD group f |
| HF68 | P3 | zh | mid | yes | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 采用留一法交叉验证（LOOCV）对模型进行验证：每次迭代留出一个样本作为测试样本，其余 59 个样本作为训练集，重复 60 次。 |
| HF69 | P3 | en | mid | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Aggregate the predicted probabilities of all held-out samples to construct the receiver operating characteristic curve and calculate the are |
| HF70 | P3 | zh | low | no | refusal | refusal | ✗ paired_differential_test | ✗ paired_differential_test | ✗ paired_differential_test | ✗ paired_differential_test | ✗ paired_differential_test | ✓ | – | 将各模型的 AUC 值按相同的随机种子配对，用配对 Wilcoxon 符号秩检验进行比较。 |
| HF71 | P4 | zh | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用 DADA2 处理原始数据，得到唯一的微生物操作分类单元（OTU）。 |
| HF72 | P4 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Filter out low-frequency sequences (occurrence < 5 across all samples) and duplicates, and construct the feature table. |
| HF73 | P4 | zh | mid | no | plan normalization | plan normalization | ✗ normalization, rarefaction | ✗ normalization, rarefaction | ✓ | ✓ | ✓ | ✓ | – | 将 OTU 丰度归一化到每个样本的最低测序深度。 |
| HF74 | P4 | en | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Perform quality control of the raw sequencing data: trim low-quality bases (Q-score < 20) and remove human-derived sequences. |
| HF75 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用 DIAMOND 比对 NCBI 泛微生物数据库进行物种分类，实现细菌、古菌、病毒和真核生物在物种水平的量化。 |
| HF76 | P4 | en | low | yes | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Compare continuous variables between two groups using Student's t-test, Welch's t-test, or the two-sided Mann-Whitney U test according to no |
| HF77 | P4 | zh | low | yes | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | ✓ | ✓ | – | 三组之间的比较用单因素方差分析（one-way ANOVA），随后用 Tukey 或 Sidak 法进行多重比较检验。 |
| HF78 | P4 | en | low | no | plan permanova | plan permanova | ✗ microbiome_pcoa, permanova | ✗ microbiome_pcoa, permanova | ✗ microbiome_pcoa, permanova | ✓ | ✓ | ✓ | – | Perform a PERMANOVA test on the Bray-Curtis dissimilarity metrics. |
| HF79 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 进行 LEfSe（线性判别分析效应大小）分析，分析微生物种群的差异，LDA score ≥ 3 视为有显著影响的微生物。 |
| HF80 | P4 | en | mid | yes | refusal | plan normalization | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗ preprocessing only | ✗  | – | Normalize the microbial relative abundance from the metagenome analysis by log transformation. |
| HF81 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 用密度山脊图（density ridgeline plot）和箱线图展示各组中不同的特征。 |
| HF82 | P4 | en | low | no | refusal | refusal | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✓ | ✓ | ✓ | ✓ | ✓ | – | Process the full-scan and data-dependent MS2 metabolic profile data with Compound Discoverer for comprehensive component extraction. |
| HF83 | P4 | zh | low | no | refusal | refusal | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 对亲水性代谢物进行结构注释：将采集到的 MS2 谱图与用标准品建立的高分辨率 MS/MS 谱图本地库以及 mzCloud 库进行检索匹配。 |
| HF84 | P4 | en | low | yes | refusal | refusal | ✗ metabolite_class_enrichment | ✗ metabolite_class_enrichment | ✗ metabolite_class_enrichment | ✗ metabolite_class_enrichment | ✗ metabolite_class_enrichment | ✓ | – | Annotate the chemical identification results of metabolites and lipids with the classification criteria proposed by the Lipidomics Standardi |
| HF85 | P4 | zh | mid | yes | plan normalization | plan normalization | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 对来自不同测定方法的代谢组数据进行归一化。 |
| HF86 | P4 | en | mid | yes | plan normalization | unresolved | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | Trim and log-transform the normalized metabolomic data for further data processing. |
| HF87 | P4 | zh | low | no | plan metabolome_pca | plan metabolome_pca | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – | 对代谢组数据进行主成分分析（PCA）。 |
| HF88 | P4 | en | low | no | plan opls_da | plan opls_da | ✗ diablo, o2pls, opls_da | ✗ o2pls, opls_da | ✗ o2pls, opls_da | ✗ o2pls, opls_da | ✗ o2pls, opls_da | ✓ | – | Conduct orthogonal partial least square discriminant analysis (OPLS-DA) on the metabolomic data. |
| HF89 | P4 | zh | mid | yes | plan metabolome_marker | plan metabolome_marker | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ refused | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ mantel_test, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_pcoa, network_sparcc, permanova, procrustes | ✗ refused | ✓ | – | 对代谢组数据进行单变量分析：独立样本 t 检验，并用 Benjamini-Hochberg 方法进行错误发现率（FDR）校正。 |
| HF90 | P4 | en | mid | no | refusal | refusal | ✗ pathway_kegg | ✗ pathway_kegg | ✗ pathway_kegg | ✗ pathway_kegg | ✗ pathway_kegg | ✗  | – | Perform ChemRICH chemical enrichment analysis. |
| HF91 | P4 | zh | mid | yes | plan pathway_kegg | plan pathway_kegg | ✗ metabolome_marker, pathway_kegg | ✗ metabolome_marker, pathway_kegg | ✗ metabolome_marker, pathway_kegg | ✗ metabolome_marker, pathway_kegg | ✗ metabolome_marker, pathway_kegg | ✓ | – | 对差异代谢物进行代谢通路分析（metabolic pathway analysis）。 |

## Table S31. Paper plans: per-step provenance of the recorded replay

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
| huang2021_mbio@huang2021_261 | step10_functional_prediction | functional_prediction | step_complete | None | none |  |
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
| lloydprice2019_ibd@hmp2_ibdmdb | step15_kegg | pathway_kegg | step_complete | None | none |  |
| lloydprice2019_ibd@hmp2_ibdmdb | step16_crosscorr | cross_correlation | step_error | False | none | cross_correlation returned an error: Only 0 samples are shared between the two omics tables (need >= 5). Check that sample IDs match across both files. |
| lloydprice2019_ibd@hmp2_ibdmdb | step17_volcano | volcano | step_complete | None | reference_group: "(module default)" → "CD" (default_reference) |  |
| lloydprice2019_ibd@hmp2_ibdmdb | step18_mofa | mofa | step_error | False | none | No common samples between microbiome and metabolome data. |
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
| lloydprice2019_ibd@huang2021_261 | step15_kegg | pathway_kegg | step_complete | None | none |  |
| lloydprice2019_ibd@huang2021_261 | step16_crosscorr | cross_correlation | step_complete | None | none |  |
| lloydprice2019_ibd@huang2021_261 | step17_volcano | volcano | step_complete | None | group_column: "diagnosis" → "Group" (column_synonym); reference_group: "(module default)" → "High_bleeder" (default_reference) |  |
| lloydprice2019_ibd@huang2021_261 | step18_mofa | mofa | step_complete | None | group_column: "diagnosis" → "Group" (column_synonym) |  |
| lloydprice2019_ibd@huang2021_261 | step19_report | report_generator | step_complete | None | none |  |
| shibl2025_oral_obesity@huang2021_261 | step1_validate | data_validator | step_complete | None | none |  |
| shibl2025_oral_obesity@huang2021_261 | step2_rarefaction | rarefaction | step_complete | None | none |  |
| shibl2025_oral_obesity@huang2021_261 | step3_microbiome_alpha | microbiome_alpha | step_complete | None | none |  |
| shibl2025_oral_obesity@huang2021_261 | step4_random_forest | random_forest | step_error | False | none | random_forest returned an error: Metadata with group column required for Random Forest |
| shibl2025_oral_obesity@huang2021_261 | step5_microbiome_pcoa_unifrac_uw | microbiome_pcoa | step_complete | None | none |  |
| shibl2025_oral_obesity@huang2021_261 | step6_microbiome_pcoa_unifrac_w | microbiome_pcoa | step_complete | None | none |  |
| shibl2025_oral_obesity@huang2021_261 | step7_microbiome_pcoa_bray | microbiome_pcoa | step_complete | None | none |  |
| shibl2025_oral_obesity@huang2021_261 | step8_unifrac | unifrac | step_complete | None | none |  |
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

## Table S32. Every metadata entity the paper plans name, and the tier it received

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
| shibl2025_oral_obesity@huang2021_261 | step5_microbiome_pcoa_unifrac_uw | microbiome_pcoa | group_column | "obesity" | "obesity" | unresolved | step_complete |
| shibl2025_oral_obesity@huang2021_261 | step6_microbiome_pcoa_unifrac_w | microbiome_pcoa | group_column | "obesity" | "obesity" | unresolved | step_complete |
| shibl2025_oral_obesity@huang2021_261 | step7_microbiome_pcoa_bray | microbiome_pcoa | group_column | "obesity" | "obesity" | unresolved | step_complete |
| shibl2025_oral_obesity@huang2021_261 | step8_unifrac | unifrac | group_column | "obesity" | "obesity" | unresolved | step_complete |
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

## Table S33. Coverage audit: every analysis in the four Methods sections against its frozen plan, with the level and data type of the analysis

Level and data type were classed by an isolated session under a rule committed before the classification (`COVERAGE_LEVEL_RULE.md`). The rows at the end are plan steps the first audit neither linked to an analysis nor listed; they were audited later by another isolated session under the same audit rule.

| Paper | n | Level | Data | Verdict | Plan step | Analysis | Note |
|-------|------|------|------|------|------|------------------------|-------------------------------------|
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

## Table S34. Coverage by level and data type: analyses of the four Methods sections, and the share planned with the paper's parameters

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

Steps of each plan that the audit neither linked to an analysis nor listed as unmatched are audited in 33; they are not counted in this table unless the completion audit linked them.

## Table S35. The IBD plan on its own cohort's data: four statements fixed in advance, the platform's result and an independent computation

| Statement | In the paper | Platform and independent computation | Reading |
|------|-----------------------------|------------------------------------------------------------|-------------------------------------------------------|
| S1 | CD weakly lower Gini-Simpson diversity than non-IBD (Wald P = 0.014); UC not (P = 0.26) | {"independent": {"gini_simpson_mean": {"CD": 0.9117, "UC": 0.9042, "nonIBD": 0.9157}, "shannon_mean": {"CD": 2.8474, "UC": 2.8754, "nonIBD": 2.9582}, "CD_vs_nonIBD_p": 3.317295207585015e-08, "UC_vs_nonIBD_p": 0.06138484345879167}, "platform_plan_as_generated": {"module": "microbiome_alpha", "test": "Kruskal-Wallis test", "shannon_p": 1.1878792501571782e-09, "simpson_p": 2.217111195476875e-07}} | agrees in direction (CD below non-IBD, UC weakly below); the p-values are far smaller than the paper's because samples, not subjects, are treated as independent |
| S2 | inter-individual variation is largest; IBD phenotype captures little variation | {"independent_unstratified": {"pseudo_F": 4.76, "R2": 0.0118, "p": 0.001, "n_samples": 800, "note": "computed on a random subset of 800 samples for speed"}, "platform_plan_as_generated": {"outcome": "step_error", "error": "subject column 'subject' not found in metadata"}, "platform_one_parameter_set_by_hand": {"pseudo_f": 9.575382085760808, "r_squared": 0.011577399464620892, "pvalue": 0.419, "significant": false, "n_samples": 1638, "n_permutations": 999}} | agrees on the size of the effect (R2 about 0.01); the plan's step failed; with the subject column named, the participant-stratified test is not significant (P = 0.42) |
| S3 | no metagenomic species significantly different between IBD and controls after FDR (linear mixed model, subject as random effect) | {"independent_no_random_effect": {"model": "Kruskal-Wallis per species on CLR profiles; no random effect, no covariates", "n_species": 932, "n_FDR_below_0.05": 904}, "platform_plan_as_generated": {"module": "maaslin3", "n_significant": 810}, "platform_volcano_step": {"test_method": "mannwhitney", "transformation": "clr", "UC significant": 0, "nonIBD significant": 0, "n_significant_total": 0}} | differs: the platform's differential-abundance module fits no random effect and reports 810 significant taxa against none in the paper |
| S4 | metabolite pools were less diverse in individuals with IBD | {"independent_shannon_of_intensities": {"mean": {"CD": 3.1097, "UC": 3.1071, "nonIBD": 2.5146}, "kruskal_p": 9.226742496306486e-06}, "platform_plan_as_generated": {"module": "metabolome_alpha", "statistics_returned": {"type": "analysis_result"}}} | differs in direction; the platform's diversity is the Shannon entropy of the 2,000 most abundant metabolites' intensities, not the chemical diversity the paper reports; the module returned no group statistic |

## Table S36. Cross-study entity-resolution probes: rates by probe set, and every false hit and every miss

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

## Table S37. Null-calibration simulations

## Table S37. Null-calibration simulations

| Module | Design | Result | Uniformity |
|------------|-----------------------------|---------|------|
| differential_prevalence | 200 null replicates x 30 features (20+20 samples, equal prevalence) | type-I 0.0492, any-sig 0.095 | KS D=0.1036 p=0.0 |
| metabolite_class_enrichment | 1000 draws of 12 significant from 60 features, 6 balanced classes (no planted enrichment) | type-I 0.0201, global FDR 0.017 | KS D=0.2765 p=0.0 |
| envfit | 300 random tables (30 samples x 40 features), 2 random numeric variables, 199 permutations | type-I 0.0433 | KS D=0.0483 p=0.1173 |
| causal_effect (cross-sectional WLS/HC1) | 400 reps, planted ATE = 1.5, confounded exposure, correct PS | coverage 0.955 | bias 0.1006 |
| causal_effect (longitudinal clustered) | 400 reps, planted ATE = 1.5, 40 subjects x 3 times | coverage 0.9575 | bias 0.0937 |

## Table S38. Adversarial entity-resolution evaluation within a study

## Table S38. Adversarial entity-resolution evaluation

| Dataset | n columns | Target | Correct | Non-resolutions |
|------|------|------|------|------|
| hmp2_ibdmdb_2019 | 16 | diagnosis | 6/6 | — |
| agp_2018 | 18 | bmi_cat | 7/7 | — |
| emp_release1_2017 | 76 | empo_3 | 6/7 | typo_trunc(empo_)->None |
| thomas2019_crc_shotgun | 2 | Group | 5/5 | — |
| moving_pictures_2011 | 9 | body-site | 7/7 | — |

Overall: 32 probes, accuracy 0.9688, mis-resolution rate 0.0, decoy-acceptable 1.0, outcome-guard 1.0.

## Table S39. Module registry: category by implementation class

## Table S39. Module registry: category × implementation class

| Category | R bridge | Python | Native | Approximation | total |
|------|------|------|------|------|------|
| preprocessing | 2 | 3 | 1 | 0 | 6 |
| individual_omics | 2 | 18 | 2 | 1 | 23 |
| marker | 2 | 5 | 3 | 0 | 10 |
| integration | 2 | 15 | 2 | 1 | 20 |
| visualization | 0 | 4 | 3 | 0 | 7 |
| total | 8 | 45 | 11 | 2 | 66 |

## Table S40. Measured language-model usage by scenario (platform log)

## Table S40. Measured LLM usage by scenario (platform log)

| Scenario | Calls | Tokens | Mean/call | Users | Models |
|------|------|------|------|------|------|
| interpret_narrative | 3 | 2401 | 800.3 | 0 | glm-4.7 |
| metering_probe | 1 | 16 | 16.0 | 0 | glm-4.7 |
| plan_from_paper | 11 | 89854 | 8168.5 | 1 | glm-4.7 |
| planner_fallback | 57 | 142387 | 2498.0 | 0 | glm-4.7 |
| probe_b4 | 1 | 3060 | 3060.0 | 0 | glm-4.7 |
| write_paper_polish | 107 | 49237 | 460.2 | 0 | glm-4.7 |

## Table S41. Planted-chain mediation: ground truth versus recovery

## Table S41. Planted-chain mediation: ground truth vs recovery

| Quantity | Planted (seed 42, n = 24) | Recovered | Bootstrap 95% CI |
|------|------|------|------|
| a | 1.2 | 1.4607 | — |
| b | 1.2 | 1.1288 | — |
| indirect a×b | 1.44 | 1.6488 | 0.946–2.401 |

## Table S42. Four-paper and playbook outcomes: the first report (superseded for the four paper plans by the recorded replay)

The first report of the four replays, made before the recorded replay of the same plans (31); where the two differ the recorded replay is the evidence the text uses.

## Table S42. Four-paper and playbook outcomes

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

## Table S43. Tests, sample-data acceptance and browser-level runs

Backend test suite at the shipped commit (d9a2199): 993 passed, 0 failed, 1 skipped of 994; 357 in planner test files.
Sample-data acceptance: 10 of 10 datasets pass. A dataset passes when no step fails or when the plan returns a clarification; a clarification counts as a pass whether or not it is right.
Browser-level suite: 60 of 61 pass; failing: e2e/paper2agent.spec.ts:74 Paper2Agent full chain: PDF -> plan -> confirm -> streamed execution completes; recorded cause: LLM HTTP 429 (provider balance exhausted); environment, not code.

| Dataset | Passed | Detail |
|-------|------|-------------------------------|
| microbiome/mBio-261 | True | steps ok (['step1_validate', 'step2_mb_marker', 'step4_microbiome_alpha', 'step4_report']...) |
| metabolome/Matched-261 | True | steps ok (['step1_validate', 'step4_metabolome_pca', 'step3_met_marker', 'step4_report']...) |
| multi-omics/mBio-dual | True | steps ok (['step1_validate', 'step5_cross_correlation', 'step2_mb_marker', 'step3_met_marker']...) |
| multi-site/saliva | True | steps ok (['step1_validate', 'step2_crosscorr']...) |
| multi-site/urine | True | steps ok (['step1_validate', 'step2_mb_marker', 'step4_report']...) |
| collections/hmp2-mbx | True | steps ok (['step1_validate', 'step2_metabolome_pca']...) |
| collections/hmp2-mgx | True | steps ok (['step1_validate', 'step2_mb_alpha']...) |
| collections/thomas-crc | True | steps ok (['step1_validate', 'step2_mb_marker', 'step4_report']...) |
| collections/moving-pictures | True | honest clarification: CLARIFICATION NEEDED: no feature table has been uploaded to this session (metadata alone cannot be a |
| collections/agp-2018 | True | steps ok (['step1_validate', 'step2_mb_alpha']...) |

## Table S44. Correction of the measurement environment: the record as written before the corrected runs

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

## Table S45. Session ledger: every agent session of this study since 13 December 2026

From the agent runtime's session records. the records hold each session's first message, times, duration, token counts and number of tool uses; they do not hold the tool calls. Each session's first message is kept verbatim under `results/session_ledger/briefs/`.

| Started | Ended | Minutes | Tokens in (cache read) / out | Tool uses | Kind | Brief (words) |
|------|------|------|----------|------|-------|------|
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
| 12-14 16:21:31 | running | 0.0 | 0 (0) / 0 | None | planner repair (language-model prompt) | 669 |
| 12-14 16:23:16 | running | 0.0 | 0 (0) / 0 | None | coverage classification | 284 |

## Table S46. Platform comparison (architectural)

| Capability | MicrobiomeAnalyst [[dhariwal2017,lu2023]] | QIIME 2 [[bolyen2019]] | Galaxy (with nf-core) [[afgan2018,ewels2020]] | MetaboT [[bekbergenova2026]] | Meta2bAnalyst |
|----------|------|------|------|------------|----------------------|
| Microbiome and metabolome in one session | Separate modules | Microbiome-centred (plugins) | Any (per pipeline) | Metabolomics knowledge graph | Native |
| Routes can be recomposed | No (fixed routes) | Plugin composition, command line | Workflow editor | Not applicable | Registry-constrained recomposition |
| Published paper as input | No | No | No | No | Paper to plan (Methods to a confirmed plan) |
| Study-type templates | No | No | Shared workflows and nf-core pipelines (file-level parameters) | No | Playbooks (design roles resolved against user metadata, with disclosure and refusal) |
| Language-model planning | No | No | No | Specialised agents (5–8 model calls per question) | Rules first, model fallback behind guards |
| Deterministic reliability layer | No | No | No | Agent-side resolvers (model calls) | Entity resolution, one-shot repair, refusal finality, on every plan |
| Planning-accuracy evaluation | None reported | None reported | None reported | 49-question expert-authored benchmark | 50-request development benchmark; request sets blind to frozen planner versions (9 to 16) |
| Regression testing of plans | Not applicable | Software tests | Workflow tests | None reported | Frozen plan fixtures replayed through the real executor |
| Measured model cost per scenario | Not applicable | Not applicable | Not applicable | About 22,240 tokens per question, as reported by that system | Metered per call (40) |
| Deployment | Public web server | Local | Local or public server | Public demonstrator | Docker Compose |

The comparison is architectural. The figures quoted for other systems are theirs and are not comparable to module-set accuracy.

