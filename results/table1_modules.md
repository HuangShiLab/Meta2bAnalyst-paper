**Table 1. The Meta2bAnalyst module library (n = 66).**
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