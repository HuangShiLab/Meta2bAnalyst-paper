# Module specifications of the platform (66 modules)

One section per module: what it does, what it needs, its parameters, its outputs.

## batch_correction [preprocessing]

ComBat-seq/ComBat/MMUPHin batch effect correction with biological covariate preservation

Inputs: data: required; metadata: required
Parameters:
- batch_column (string): required=True
- biological_covariates (array): default=[]
- method (enum): options=['combat_seq', 'combat', 'mmuphin'], default=combat_seq
- data_type (enum): options=['microbiome', 'metabolome']
Outputs: corrected_matrix (dataframe); combat_params (dict); plot_data (plotly)
Constraints: Requires metadata with batch_column
Usually preceded by: data_validator

## data_validator [preprocessing]

Validate data format, check dimensions, detect missing values, verify sample-metabolite alignment

Inputs: microbiome: optional; metabolome: optional; metadata: optional
Outputs: report (dict); valid (bool)
Constraints: Must run before any analysis module

## imputation [preprocessing]

KNN/random forest/QRILC/half-min/min missing value imputation for MNAR and MAR

Inputs: data: required
Parameters:
- method (enum): options=['knn', 'rf', 'qrilc', 'half_min', 'min'], default=knn
- missing_threshold (float): default=0.5, range=[0.1, 0.9]
- data_type (enum): options=['microbiome', 'metabolome']
Outputs: imputed_matrix (dataframe); imputation_summary (dict); plot_data (plotly)
Constraints: Features with missing rate > threshold are removed
Usually preceded by: data_validator

## normalization [preprocessing]

Unified normalization entry: TSS/CSS/CLR/ILR/TMM/Rarefaction for microbiome; z-score/Pareto/Quantile/Sum/log1p for metabolome

Inputs: data: required
Parameters:
- data_type (enum): options=['microbiome', 'metabolome']
- method (enum): options=['tss', 'css', 'clr', 'ilr', 'tmm', 'rarefaction', 'none', 'zscore', 'pareto', 'quantile', 'sum', 'log1p']
- reference_samples (array): default=None
Outputs: normalized_matrix (dataframe); scaling_factors (dict); plot_data (plotly)
Constraints: Must run before any analysis that requires standardized data

## outlier_detection [preprocessing]

Aitchison distance / Mahalanobis PCA / Isolation Forest / Cook's distance outlier detection

Inputs: data: required; metadata: optional
Parameters:
- method (enum): options=['aitchison', 'mahalanobis_pca', 'isolation_forest', 'cooks_distance'], default=aitchison
- group_column (string): default=None
- threshold (float): default=0.05
Outputs: outlier_flags (dataframe); plot_data (plotly); report (dict)

## power_analysis [preprocessing]

Sample-size / power analysis for a two-group design (teaching support, Gao 2026 RCT): Cohen's d + alpha + target power -> required n per group via statsmodels, or d derived from uploaded pilot data; ships a power-vs-cohort curve

Inputs: metadata: optional
Parameters:
- effect_size (float): default=None, description=Cohen's d; derived from pilot data when omitted
- alpha (float): default=0.05
- target_power (float): default=0.8
- n_per_group (int): default=None, description=give n to compute achieved power instead
- pilot_target_column (string): default=None
- pilot_group_column (string): default=None
Outputs: required_n_per_group (int); power_curve (list); plot_data (plotly); provenance (disclosure)
Constraints: Two-sample t-test framework v1; proportions/ANOVA/survival out of scope

## anosim [individual_omics]

Analysis of Similarities to test whether groups differ in community composition

Inputs: microbiome: required; metadata: required
Parameters:
- group_column (string): default=Visit
- distance_metric (enum): options=['braycurtis', 'jaccard'], default=braycurtis
- n_permutations (int): default=999
Outputs: statistics (dict); r_statistic (float); pvalue (float)
Constraints: Requires metadata with at least 2 groups

## dmi [individual_omics]

DMI (Degree of Microbial Individuality): Quantify per-taxon individual specificity from longitudinal paired distances

Inputs: microbiome: required; metadata: required
Parameters:
- subject_column (string): required=True
- time_column (string): default=None
- n_bootstrap (int): default=20
Outputs: dmi_values (dataframe); bootstrap_ci (dataframe); plot_data (plotly)
Constraints: Requires longitudinal data with repeated measures per subject
Usually preceded by: data_validator

## dysbiosis_index [individual_omics]

Microbial Dysbiosis index (MD-index): screens case-enriched vs case-depleted features (Mann-Whitney), then computes per-sample log ratio of enriched to depleted relative abundance

Inputs: microbiome: required; metadata: required
Parameters:
- group_column (string): required=True
- case_group (string): default=None, description=Level treated as case; auto-picked vs reference if omitted
- reference_group (string): default=None, description=Reference level; second level if omitted
- pvalue_threshold (float): default=0.05
- min_prevalence (float): default=0.1
Outputs: index_table (dataframe); plot_data (plotly); statistics (dict)
Constraints: Two-group designs; uses relative abundances (TSS applied internally)
Usually preceded by: data_validator

## enterotype [individual_omics]

Enterotype clustering (PAM/K-means on Jaccard, Bray-Curtis or Jensen-Shannon distances) with PCoA visualisation; optional automatic k by Calinski-Harabasz scan (Gao 2026 protocol) and medoid-based new-sample assignment protocol

Inputs: microbiome: required; metadata: optional
Parameters:
- n_clusters (int): default=3, range=[2, 10]
- distance_metric (enum): options=['jaccard', 'braycurtis', 'jsd'], default=jaccard
- clustering_method (enum): options=['pam', 'kmeans', 'auto'], default=pam
- group_column (string): default=Visit
Outputs: plot_data (plotly); cluster_assignments (dataframe); statistics (dict)

## functional_prediction [individual_omics]

PICRUSt2 functional prediction from 16S rRNA gene sequencing data

Inputs: microbiome: required
Parameters:
- database (enum): options=['KEGG', 'COG', 'EC'], default=KEGG
Outputs: function_table (dataframe); pathway_abundance (dataframe)

## icc_stability [individual_omics]

Intraclass Correlation Coefficient for microbiome temporal stability: decomposes variance into between-subject and within-subject components

Inputs: microbiome: required; metadata: required
Parameters:
- subject_column (string): required=True
- time_column (string): default=None
- transformation (enum): options=['clr', 'log', 'sqrt', 'asinh', 'none'], default=clr
Outputs: icc_values (dataframe); stability_grade (dict); plot_data (plotly)
Constraints: Requires >=2 timepoints per subject
Usually preceded by: data_validator

## metabolome_alpha [individual_omics]

Alpha diversity analysis for metabolome (metabolite richness, Shannon, Simpson, Pielou)

Inputs: metabolome: required; metadata: optional
Parameters:
- metrics (array): options=['richness', 'shannon', 'simpson', 'pielou', 'inverse_simpson'], default=['richness', 'shannon']
- group_column (string): default=Visit
Outputs: plot_data (plotly); diversity_table (dataframe)

## metabolome_pca [individual_omics]

Principal Component Analysis of metabolite intensities with z-score, log, or CLR transformation

Inputs: metabolome: required; metadata: optional
Parameters:
- transformation (enum): options=['zscore', 'log', 'log1p', 'clr', 'none'], default=zscore
- n_components (int): default=10, range=[2, 50]
- group_column (string): default=Visit
Outputs: plot_data (plotly); explained_variance (array); loadings (dataframe)
Constraints: zscore recommended for most metabolomics data

## microbiome_alpha [individual_omics]

Alpha diversity analysis for microbiome (richness, Shannon, Simpson, Pielou, inverse Simpson)

Inputs: microbiome: required; metadata: optional
Parameters:
- metrics (array): options=['richness', 'shannon', 'simpson', 'pielou', 'inverse_simpson'], default=['shannon', 'simpson']
- group_column (string): default=Visit
Outputs: plot_data (plotly); diversity_table (dataframe)

## microbiome_nmds [individual_omics]

Non-metric Multidimensional Scaling for microbiome community structure

Inputs: microbiome: required; metadata: optional
Parameters:
- distance_metric (enum): options=['braycurtis', 'jaccard'], default=braycurtis
- n_components (int): default=2, range=[2, 3]
- group_column (string): default=Visit
Outputs: plot_data (plotly); stress (float)

## microbiome_pcoa [individual_omics]

Principal Coordinate Analysis of microbiome composition using Bray-Curtis or UniFrac distances

Inputs: microbiome: required; metadata: optional
Parameters:
- distance_metric (enum): options=['braycurtis', 'unweighted_unifrac', 'weighted_unifrac'], default=braycurtis
- ordination_method (enum): options=['pcoa', 'nmds'], default=pcoa
- group_column (string): default=Visit
Outputs: plot_data (plotly); coordinates (dataframe); eigenvalues (array)
Constraints: Requires microbiome count/abundance matrix (samples × taxa)

## network_sparcc [individual_omics]

SparCC correlation network for microbiome taxa, accounting for compositional effects

Inputs: microbiome: required
Parameters:
- threshold (float): default=0.3, range=[0.1, 0.8]
- permutations (int): default=100
Outputs: network_data (dict); adjacency_matrix (dataframe)

## opls_da [individual_omics]

OPLS-DA for two-group supervised discrimination: predictive + Y-orthogonal components, k-fold R2Y/Q2Y, permutation test, VIP and S-plot

Inputs: metabolome: required; metadata: required
Parameters:
- group_column (string): required=True
- case_group (string): default=None
- reference_group (string): default=None
- scaling (enum): options=['pareto', 'uv', 'center'], default=pareto
- n_orthogonal (int): default=2
- cv_folds (int): default=7
- n_permutations (int): default=200
- data_type (enum): options=['microbiome', 'metabolome'], default=metabolome, description=Route to metabolome layer for the standard chemometrics use case
Outputs: score_table (dataframe); vip_table (dataframe); splot_table (dataframe); plot_data (plotly); vip_plot (plotly); splot_plot (plotly); statistics (dict)
Constraints: Two-group designs only | In-house NIPALS implementation (no ropls); provenance disclosed in output statistics
Usually preceded by: data_validator

## pathway_kegg [individual_omics]

KEGG pathway enrichment analysis for differentially abundant features

Inputs: microbiome: required
Parameters:
- pathway_db (enum): options=['KEGG', 'MetaCyc'], default=KEGG
- pvalue_threshold (float): default=0.05
Outputs: enrichment_table (dataframe); plot_data (plotly)

## permanova [individual_omics]

Permutational Multivariate Analysis of Variance to test metadata effects on community/metabolic composition

Inputs: data: required; metadata: required
Parameters:
- group_column (string): default=Visit
- distance_metric (enum): options=['braycurtis', 'euclidean'], default=braycurtis
- permutations (int): default=999
- data_type (enum): options=['microbiome', 'metabolome'], default=microbiome
- subject_column (string): default=None
Outputs: statistics (dict); significant_variables (list)
Constraints: Requires both data matrix and metadata with grouping variable | Repeated measures: set subject_column so permutations respect participants

## permanova_strata [individual_omics]

PERMANOVA with strata for paired or block designs (adonis2), supporting multiple covariates

Inputs: data: required; metadata: required
Parameters:
- group_column (string): required=True
- strata_column (string): default=None
- covariates (array): default=[]
- distance_metric (enum): options=['braycurtis', 'euclidean', 'unweighted_unifrac', 'weighted_unifrac', 'jaccard']
- n_permutations (int): default=999
Outputs: statistics (dict); significant_variables (list); plot_data (plotly)
Constraints: strata_column enables paired/block design correction
Usually preceded by: data_validator

## source_tracking [individual_omics]

Source tracking (FEAST-style NNLS/EM) estimating source contributions to sink samples

Inputs: microbiome: required; metadata: optional
Parameters:
- source_column (string): default=source_type
- method (enum): options=['nnls', 'em'], default=nnls
Outputs: plot_data (plotly); source_proportions (dataframe)

## spiec_easi [individual_omics]

SPIEC-EASI: Sparse Inverse Covariance Estimation for ecological association inference (CLR + glasso/MB + StARS)

Inputs: microbiome: required
Parameters:
- method (enum): options=['glasso', 'mb', 'slr'], default=mb
- lambda_min_ratio (float): default=0.01
- nlambda (int): default=100
- rep_num (int): default=20
Outputs: adjacency_matrix (dataframe); network_data (dict); stability_scores (array); plot_data (plotly)
Constraints: Infers conditional dependencies, not marginal correlations
Usually preceded by: data_validator

## strain_analyzer [individual_omics]

Strain-level profiling for a target species from Strain2bScan output (ANI/coverage filtered)

Inputs: microbiome: required
Parameters:
- species (string): default=None
- min_ani (float): default=95.0
- min_coverage (float): default=0.8
Outputs: strain_profile (dict); strain_count (int)
Constraints: Requires Strain2bScan-format strain table; picks the most recorded species when none is named

## tsne [individual_omics]

t-SNE dimensionality reduction for visualization

Inputs: data: required
Parameters:
- n_components (int): default=2, options=[2, 3]
- perplexity (float): default=30.0, range=[5, 100]
- data_type (enum): options=['microbiome', 'metabolome'], default=microbiome
Outputs: plot_data (plotly); embeddings (dataframe)

## umap [individual_omics]

UMAP dimensionality reduction for visualization

Inputs: data: required
Parameters:
- n_components (int): default=2, options=[2, 3]
- n_neighbors (int): default=15, range=[2, 100]
- min_dist (float): default=0.1, range=[0.0, 1.0]
- data_type (enum): options=['microbiome', 'metabolome'], default=microbiome
Outputs: plot_data (plotly); embeddings (dataframe)

## unifrac [individual_omics]

UniFrac-style phylogenetic diversity (DISCLOSED APPROXIMATION: distances computed on a simulated feature dendrogram because no phylogeny input is accepted in v1): weighted/unweighted UniFrac-formula distances, Faith's-PD analogue, NMDS and PERMANOVA

Inputs: microbiome: required; metadata: optional
Parameters:
- weighted (bool): default=True
- group_column (string): default=Visit
- n_permutations (int): default=999
Outputs: plot_data (plotly); distance_matrix (dataframe); faith_pd (dataframe)
Constraints: Simulated feature dendrogram (no phylogeny input in v1) -- disclosed in every output as tree_provenance

## wgcna [individual_omics]

WGCNA-style co-occurrence module detection with module-trait correlation

Inputs: data: required; metadata: optional
Parameters:
- power (int): default=6, range=[1, 20]
- min_module_size (int): default=10
- merge_cut_height (float): default=0.25
Outputs: plot_data (plotly); modules (dataframe); statistics (dict)

## bidirectional_mediation [integration]

Bidirectional mediation screen between two omics layers and an outcome: Spearman triplet pre-screen, OLS a*b indirect effect with bootstrap CI in both directions, BH-FDR + CI-excludes-0 significance, Sankey of top forward paths

Inputs: microbiome: required; metabolome: required; metadata: required
Parameters:
- outcome_column (string): required=True, description=Metadata column with the continuous/binary outcome
- covariates (array): default=[]
- screen_threshold (float): default=0.05
- n_bootstrap (int): default=500
- fdr_threshold (float): default=0.05
- max_triplets (int): default=50
Outputs: mediation_table (dataframe); significant_table (dataframe); sankey_plot (plotly); statistics (dict)
Constraints: Cross-sectional mediation is associational, not causal - interpret direction labels as modelling choices, not mechanism | Triplet pre-screen capped by max_triplets to bound compute
Usually preceded by: data_validator

## causal_effect [integration]

Causal effect estimation (ATE) of a binary exposure on a numeric outcome via stabilized IPTW: logistic propensity model, truncation-disclosed stabilized weights, weighted-MSM outcome stage (WLS/HC1, or subject-clustered sandwich SEs for longitudinal repeated measures), covariate-balance (SMD Love-plot) and propensity-overlap diagnostics, mandatory ignorability/positivity/SUTVA disclosure

Inputs: metadata: required
Parameters:
- treatment_column (string): required=True, description=Two-level exposure/treatment column
- outcome_column (string): required=True, description=Numeric outcome column
- covariate_columns (list): default=None, description=Confounder adjustment set; default: all usable columns except treatment/outcome/ID-like
- subject_column (string): default=None, description=Subject ID for longitudinal repeated measures (clustered sandwich SEs)
- reference_level (string): default=None, description=Reference (untreated) level; first sorted level if omitted
- weight_truncate_quantile (float): default=0.99
Outputs: estimate (ATE/se/ci95/pvalue); weights (ESS/quantiles/truncation); balance_table (per-confounder SMD before/after); ps_overlap (histogram data); plot_data (plotly); assumptions (mandatory causal-assumption disclosure)
Constraints: Binary treatment only (v1) | Ignorability / positivity / SUTVA are assumptions, not tests -- shipped with every result | Longitudinal tables use a pooled single-PS marginal model (cumulative MSM refinement pending) | CausalPFN backend pending PyTorch + weight-license review

## cross_correlation [integration]

Spearman rank correlation between bacterial genera and metabolites

Inputs: microbiome: required; metabolome: required; metadata: optional
Parameters:
- method (enum): options=['spearman', 'pearson'], default=spearman
- top_n_genera (int): default=15, range=[5, 50]
- top_n_metabolites (int): default=20, range=[5, 100]
Outputs: heatmap (plotly); significant_pairs (dataframe); correlation_matrix (dataframe)

## cross_omics_gbdt [integration]

Per-target GBDT/LASSO predictive screen with nested CV, in-fold Spearman feature pre-selection, bootstrap R2 distribution with 95% CI and feature reproducibility - identifies which microbial features carry cross-omics associations

Inputs: microbiome: required; metabolome: required
Parameters:
- method (enum): options=['gbdt', 'lasso'], default=gbdt
- site (string): default=None, description=Restrict predictors to one body site
- r_threshold (float): default=0.3
- p_threshold (float): default=0.05
- n_bootstrap (int): default=20
- cv_folds (int): default=5
Outputs: results (per-target mean_r2, ci95, t_padj, top_features with reproducibility)
Constraints: Feature selection happens inside each training fold - no leakage

## cross_site_concordance [integration]

Find features disease-associated in the SAME direction across multiple body sites/omics layers (per-layer Mann-Whitney + FDR, concordance = significant in >= min_sites layers with same sign)

Inputs: microbiome: required; metadata: required; metabolome: optional
Parameters:
- group_column (string): required=True, description=Two-level metadata column (e.g. disease status)
- min_sites (int): default=2
- p_threshold (float): default=0.05
Outputs: concordant_features (list with layers, directions, concordant_direction flag)
Constraints: Requires exactly two groups in group_column

## cross_site_network [integration]

Spearman correlation network between each body site's features and target omics features, with hub detection (degree/betweenness) and shared-target identification across sites

Inputs: microbiome: required; metabolome: required; metadata: required
Parameters:
- r_threshold (float): default=0.3
- p_threshold (float): default=0.05
- top_hubs (int): default=5
Outputs: site_hubs (dict); shared_targets (list); n_edges (int)
Constraints: FDR correction applied within each site

## cross_site_permanova [integration]

Distance-based variance estimation: per-site microbiome explanatory power (cumulative R2) over a target omics layer, via univariate feature PERMANOVA screen + multivariable model (adonis2-style)

Inputs: microbiome: required; metabolome: required; metadata: required
Parameters:
- site_column (string): default=None, description=Metadata column with body site (auto-detected if omitted)
- subject_column (string): default=None, description=Metadata column with subject id (auto-detected if omitted)
- p_threshold (float): default=0.05
- n_permutations (int): default=999
- max_features_per_site (int): default=200
Outputs: sites (dict of per-site cumulative_r2 + per-feature results)
Constraints: Longitudinal repeats are collapsed to per-subject means before testing

## diablo [integration]

DIABLO-style supervised integration (sparse PLS-DA) discriminating groups from combined omics blocks

Inputs: microbiome: required; metabolome: required; metadata: required
Parameters:
- group_column (string): default=Visit
- n_components (int): default=2, range=[2, 5]
Outputs: plot_data (plotly); loadings (dict); classification (dict)

## gbdt_interaction [integration]

Cross-layer interaction GBDT (Zhang 2026 'GBDT with interaction factors'): builds product interaction features between two feature layers inside each training fold (variance pre-selection + Spearman-correlated pairs only), then decomposes per-target predictive contribution into layer-A-only / layer-B-only / interaction groups via permutation importance over repeated CV with CIs

Inputs: microbiome: required; metabolome: required; metadata: optional
Parameters:
- target_column (string): default=None, description=Numeric metadata column to predict (interacts microbiome x metabolome features); default: metabolome targets predicted from two body sites of the microbiome table
- site_a (string): default=None, description=First body site (default: first sorted site)
- site_b (string): default=None, description=Second body site (default: second sorted site)
- site_column (string): default=None
- subject_column (string): default=None
- top_features_per_site (int): default=10, description=0 disables the in-fold variance pre-selection
- interaction_r_threshold (float): default=0.3
- max_interactions (int): default=50
- cv_folds (int): default=5
- n_repeats (int): default=5
- n_permutations (int): default=3
- n_targets (int): default=10
- n_estimators (int): default=50
- learning_rate (float): default=0.01
- min_samples_leaf (int): default=8
Outputs: results (per-target mean_r2/ci95/t_padj + group_share (a_only/b_only/interaction) + top_interactions); plot_data (stacked importance-share bar chart)
Constraints: Feature pre-selection, interaction construction and model fitting happen inside training folds only - no leakage | Permutation importance computed on held-out folds, summed per group (not raw tree importances) | One-sided t-test on held-out R2 > 0 | Variance pre-selection assumes comparable feature scales within a layer; set top_features_per_site=0 for heterogenous layers

## mantel_test [integration]

Mantel test to correlate microbiome and metabolome distance matrices

Inputs: microbiome: required; metabolome: required
Parameters:
- microbiome_metric (enum): options=['braycurtis'], default=braycurtis
- metabolome_metric (enum): options=['braycurtis', 'euclidean'], default=braycurtis
- permutations (int): default=999
Outputs: correlation (float); pvalue (float); plot_data (plotly)
Constraints: More robust than Procrustes - does not require dimensionality reduction

## mefisto [integration]

MEFISTO: Spatiotemporal extension of MOFA+ for longitudinal multi-omics with continuous covariates

Inputs: microbiome: required; metabolome: required; metadata: required
Parameters:
- time_column (string): required=True
- subject_column (string): required=True
- n_factors (int): default=5
- smoothness (float): default=0.5
Outputs: factors (dataframe); time_trends (plotly); variance_explained (dict)
Constraints: Requires longitudinal design with time_column and subject_column
Usually preceded by: data_validator

## metabolic_contribution [integration]

MIMOSA2-STYLE microbial metabolic contribution (v1 approximation): curated source-documented capacity model (KO entries where annotation is solid, genus-level priors otherwise) folded with the community profile into per-metabolite contribution potential, tested against the measured metabolome (Spearman + BH-FDR) with per-taxon attribution; NOT genome-scale modeling (no FBA/AGORA2)

Inputs: microbiome: required; metabolome: optional
Parameters:
- min_abs_r (float): default=0.25, description=|Spearman r| threshold for 'microbially explained'
Outputs: table (per-metabolite potential/correlation rows); contributors (per-metabolite top sources); plot_data (plotly); provenance (mandatory disclosure)
Constraints: Full MIMOSA2 (AGORA2/KEGG reference models) blocked on licensing review -- this is the platform-side approximation | Capacity table covers only the disclosed metabolite classes

## mmvec [integration]

mmvec: Neural network estimation of microbe-metabolite conditional co-occurrence probabilities

Inputs: microbiome: required; metabolome: required
Parameters:
- epochs (int): default=1000
- latent_dim (int): default=50
- learning_rate (float): default=0.001
Outputs: conditional_prob_matrix (dataframe); embeddings_u (dataframe); embeddings_v (dataframe); biplot (plotly)
Constraints: Requires aligned microbiome + metabolome samples
Usually preceded by: data_validator

## mofa [integration]

MOFA+ style multi-omics factor analysis extracting latent factors shared across microbiome and metabolome

Inputs: microbiome: required; metabolome: required; metadata: optional
Parameters:
- n_factors (int): default=5, range=[2, 15]
- group_column (string): default=Visit
Outputs: plot_data (plotly); factors (dataframe); variance_explained (dict)

## o2pls [integration]

O2PLS to separate joint variation (shared) from orthogonal variation (unique to each omics) and residual noise

Inputs: microbiome: required; metabolome: required
Parameters:
- n_joint (int): default=2, range=[1, 5]
- n_ortho_x (int): default=1, range=[0, 3]
- n_ortho_y (int): default=1, range=[0, 3]
Outputs: plot_data (plotly); joint_variance_x (float); joint_variance_y (float)

## procrustes [integration]

Procrustes analysis to align and compare microbiome and metabolome ordinations

Inputs: microbiome: required; metabolome: required; metadata: optional
Parameters:
- group_column (string): default=Visit
- procrustes_method (enum): options=['pcoa', 'pca', 'raw'], default=pcoa
- procrustes_metric_1 (enum): options=['braycurtis', 'jaccard', 'euclidean'], default=braycurtis
- procrustes_metric_2 (enum): options=['euclidean', 'braycurtis'], default=euclidean
- n_permutations (int): default=999
Outputs: plot_data (plotly); m2 (float); procrustes_r (float); pvalue (float)
Constraints: Requires both microbiome and metabolome data
Usually preceded by: microbiome_pcoa, metabolome_pca

## rda [integration]

Redundancy Analysis to model metabolome as a linear function of microbiome composition

Inputs: microbiome: required; metabolome: required
Parameters:
- n_components (int): default=2, range=[1, 5]
- scale (bool): default=True
Outputs: plot_data (plotly); constrained_variance (float); pseudo_f (float)

## rgcca [integration]

Regularized Generalized CCA for >2 omics blocks with design matrix and sparse variable selection

Inputs: microbiome: required; metabolome: required
Parameters:
- blocks (dict): description={'microbiome': df1, 'metabolome': df2, ...}
- design_matrix (array): default=None
- sparsity (bool): default=True
- n_components (int): default=2, range=[1, 10]
Outputs: components (dict); loadings (dict); plot_data (plotly); circos (plotly)
Constraints: Requires >=2 omics blocks with aligned samples
Usually preceded by: data_validator

## sparse_cca [integration]

Sparse Canonical Correlation Analysis to find sparse linear combinations of taxa and metabolites maximizing cross-correlation

Inputs: microbiome: required; metabolome: required
Parameters:
- n_components (int): default=2, range=[1, 5]
- sparsity_x (float): default=0.3, range=[0.0, 1.0]
- sparsity_y (float): default=0.3, range=[0.0, 1.0]
Outputs: plot_data (plotly); correlations (array); loadings (dict)

## spatial_gradient [integration]

Distance-decay curves, Mantel correlograms, and gradient forest for anatomical site gradients

Inputs: microbiome: required; metadata: required
Parameters:
- site_column (string): required=True
- spatial_distance_matrix (array): default=None
- method (enum): options=['distance_decay', 'mantel_correlogram', 'gradient_forest']
Outputs: decay_plot (plotly); correlogram_plot (plotly); gradient_importance (dataframe)
Constraints: Requires multi-site data with site_column or explicit distance matrix
Usually preceded by: data_validator

## aldex2 [marker]

ALDEx2-style differential abundance: CLR transform + Welch t-test / Mann-Whitney / Kruskal-Wallis with effect sizes

Inputs: microbiome: required; metadata: required
Parameters:
- group_column (string): default=Visit
- test_method (enum): options=['welch', 'mannwhitney', 'kruskal'], default=welch
- effect_threshold (float): default=1.0
- pvalue_threshold (float): default=0.05
Outputs: volcano_plot (plotly); significant_features (dataframe); statistics (dict)

## ancom_bc [marker]

ANCOM-BC: bias-corrected differential abundance with covariate adjustment and multi-group support

Inputs: microbiome: required; metadata: required
Parameters:
- group_column (string): required=True
- covariates (array): default=[]
- random_effects (string): default=None
- pvalue_threshold (float): default=0.05
Outputs: significant_features (dataframe); volcano_plot (plotly); sensitivity_plot (plotly)
Constraints: Requires raw count matrix (not normalized)
Usually preceded by: data_validator

## differential_prevalence [marker]

Group difference in feature PREVALENCE (detected vs not-detected): conjugate beta-binomial posterior (Jeffreys prior) per group, Monte-Carlo posterior of the between-group difference with median/95% CrI and BH-FDR; DiPPER-style pure-Python implementation

Inputs: data: required; metadata: required
Parameters:
- group_column (string): required=True
- presence_threshold (float): default=0.0, description=abundance above this counts as detected
- fdr_alpha (float): default=0.05
Outputs: table (per-feature prevalence/diff/CrI/q rows); statistics (summary); plot_data (plotly); provenance (mandatory implementation disclosure)
Constraints: Exactly two group levels (v1) | No covariate adjustment or random effects (v1) -- NOT the R DiPPER package

## maaslin3 [marker]

MaAsLin3-style multivariate association analysis with mixed-effects models; joint abundance and prevalence (logistic presence/absence) families with per-family BH-FDR (pure-Python implementation, not the R biobakery package)

Inputs: microbiome: required; metadata: required
Parameters:
- fixed_effects (array): default=['Visit']
- random_effects (array): default=[]
- normalization (enum): options=['TSS', 'CLR', 'NONE'], default=TSS
Outputs: significant_associations (dataframe); volcano_plot (plotly)

## metabolite_class_enrichment [marker]

Chemical-class over-representation among significant metabolites: hypergeometric test + BH-FDR + fold enrichment against the experiment's detected universe, classes from rule-based + curated annotation of chemical names (HMDB-superclass vocabulary), annotation coverage always disclosed

Inputs: metabolome: required; metadata: required
Parameters:
- group_column (string): required=True
- reference_group (string): default=None
- pvalue_threshold (float): default=0.05
- fc_threshold (float): default=1.5
- significant_features (list): default=None, description=precomputed significant metabolite names; an internal log1p+Welch differential test runs when omitted
- annotation (dict): default=None, description=feature name -> class override mapping (e.g. curated HMDB)
Outputs: enrichment_table (per-class k/M/fold/p/q rows); annotation_coverage (mapped/total disclosure); plot_data (plotly); provenance (mandatory implementation disclosure)
Constraints: Class annotation is rule-based v1 on chemical names (not HMDB-ID lookup) | Enrichment runs on the classifiable subset; unmapped features are listed, never hidden

## metabolome_marker [marker]

Differential metabolite analysis using log1p transformation + Welch t-test

Inputs: metabolome: required; metadata: required
Parameters:
- group_column (string): default=Visit
- reference_group (string): default=T4
- transformation (enum): options=['log1p', 'log', 'zscore'], default=log1p
- test_method (enum): options=['welch', 'ttest', 'mannwhitney'], default=welch
- pvalue_threshold (float): default=0.05, range=[0.001, 0.1]
- fc_threshold (float): default=1.5, range=[1.2, 4.0]
Outputs: volcano_plot (plotly); significant_features (dataframe); statistics (dict)
Constraints: log1p + Welch t-test recommended for metabolomics intensity data

## microbiome_marker [marker]

Differential abundance analysis for microbiome using CLR transformation + Wilcoxon rank-sum test (compositionally appropriate)

Inputs: microbiome: required; metadata: required
Parameters:
- group_column (string): default=Visit
- reference_group (string): default=T4
- transformation (enum): options=['clr'], default=clr
- test_method (enum): options=['mannwhitney'], default=mannwhitney
- pvalue_threshold (float): default=0.05, range=[0.001, 0.1]
- fc_threshold (float): default=1.5, range=[1.2, 4.0]
Outputs: volcano_plot (plotly); significant_features (dataframe); statistics (dict)
Constraints: MUST use CLR transformation for compositional microbiome data | MUST use Wilcoxon rank-sum (Mann-Whitney U) test - t-test is inappropriate for compositional data | Reference group must exist in the grouping variable

## paired_differential_test [marker]

Paired differential abundance test for before-after or matched designs (Wilcoxon signed-rank or ALDEx2)

Inputs: microbiome: required; metadata: required
Parameters:
- group_column (string): required=True
- subject_column (string): required=True
- method (enum): options=['paired_wilcoxon', 'paired_aldex2'], default=paired_wilcoxon
- transformation (enum): options=['clr', 'ilr', 'none'], default=clr
- pvalue_threshold (float): default=0.05
- groups (array): default=None, description=[reference, comparison] levels; required when group_column has >2 levels
- allow_approximation (bool): default=False
Outputs: significant_features (dataframe); results (dataframe); volcano_plot (plotly); statistics (dict)
Constraints: Two levels of group_column (choose them with groups) and subject_column for pairing; subjects without both levels are dropped and counted
Usually preceded by: data_validator

## random_forest [marker]

Random Forest classification with feature importance to identify discriminative taxa/features

Inputs: microbiome: required; metadata: required
Parameters:
- group_column (string): default=Visit
- n_estimators (int): default=500, range=[50, 2000]
Outputs: feature_importance (dataframe); accuracy (float); plot_data (plotly)
Constraints: Requires metadata with a grouping variable

## songbird [marker]

Songbird-style multinomial regression differential abundance with rank-based feature comparisons

Inputs: microbiome: required; metadata: required
Parameters:
- group_column (string): default=Visit
- epochs (int): default=1000
- top_n (int): default=50
Outputs: rankings (dataframe); plot_data (plotly); statistics (dict)

## envfit [visualization]

Environmental vector fitting on a Bray-Curtis PCoA (vegan::envfit-style): per numeric metadata variable the multiple-R2 on the ordination coordinates with permutation p-values, categorical factors as level centroids, significant vectors drawn as overlay arrows

Inputs: data: required; metadata: required
Parameters:
- variables (list): default=None, description=numeric metadata columns to fit; all suitable ones when omitted
- n_components (int): default=2
- n_permutations (int): default=999
Outputs: vectors (variable/R2/p/direction rows); factor_centroids (level positions); plot_data (plotly); provenance (disclosure)
Constraints: Pure-Python linear formulation of envfit, not the R implementation

## heatmap [visualization]

Clustered heatmap of the top variable features across samples

Inputs: microbiome: required; metadata: optional
Parameters:
- top_n (int): default=50, range=[10, 200]
- normalize (enum): options=['zscore', 'log', 'none'], default=zscore
- group_column (string): default=None
Outputs: plot_data (plotly)

## rarefaction [visualization]

Rarefaction curves to assess sequencing depth sufficiency per sample or group

Inputs: microbiome: required; metadata: optional
Parameters:
- group_column (string): default=None
- metrics (array): default=['observed', 'shannon']
- max_depth (int): default=None
- steps (int): default=20
- iterations (int): default=10
Outputs: plot_data (plotly); curves (dataframe)

## report_generator [visualization]

Combine all analysis results into a unified PDF or HTML report with figures and tables

Inputs: results: required
Parameters:
- format (enum): options=['pdf', 'html', 'markdown'], default=pdf
- title (string): default=Multi-omics Analysis Report
- include_methods (bool): default=True
Outputs: report_path (string); report_url (string)

## taxonomy_bar [visualization]

Stacked bar chart of community composition at phylum/genus/species level

Inputs: microbiome: required; metadata: optional
Parameters:
- group_column (string): default=None
- tax_level (enum): options=['phylum', 'genus', 'species'], default=genus
- top_n (int): default=15, range=[5, 50]
Outputs: plot_data (plotly); composition_table (dataframe)

## upset [visualization]

UpSet plot of feature-set intersections across groups (shared vs group-specific prevalent features)

Inputs: microbiome: required; metadata: required
Parameters:
- group_column (string): default=Visit
- prevalence_threshold (float): default=0.25, range=[0.0, 1.0]
- top_n (int): default=20
Outputs: plot_data (plotly); intersections (dataframe); set_sizes (dict)

## volcano [visualization]

Volcano plot of differential abundance (effect size vs significance) from marker discovery

Inputs: data: required; metadata: required
Parameters:
- group_column (string): default=Visit
- reference_group (string): default=T4
- pvalue_threshold (float): default=0.05
- fc_threshold (float): default=1.5
Outputs: plot_data (plotly); significant_features (dataframe)
