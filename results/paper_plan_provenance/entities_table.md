# Metadata entities named by the four frozen paper plans, and what each became

From the recorded replay (`scripts/paper_plan_provenance.py`, 2026-12-14, live API). Scaffolding steps are not counted.

| run | analysis steps | entities named | exact | role synonym | name normalized | level defaulted | unresolved | other |
|---|---|---|---|---|---|---|---|---|
| huang2021_mbio@huang2021_261 | 9 | 10 | 0 | 1 | 2 | 0 | 0 | 7 |
| lloydprice2019_ibd@hmp2_ibdmdb | 17 | 16 | 12 | 0 | 0 | 0 | 2 | 2 |
| lloydprice2019_ibd@huang2021_261 | 17 | 16 | 0 | 14 | 0 | 0 | 0 | 2 |
| shibl2025_oral_obesity@huang2021_261 | 15 | 11 | 0 | 0 | 0 | 0 | 11 | 0 |
| zhou2019_prediabetes@huang2021_261 | 11 | 11 | 0 | 1 | 1 | 0 | 9 | 0 |

An unresolved entity means the module ran with its own default for that parameter or the step failed; see the step outcome in `entities_table.json`.

| run | step | parameter | as generated | after the executor | tier | step outcome |
|---|---|---|---|---|---|---|
| huang2021_mbio@huang2021_261 | step2_microbiome_pcoa | group_column | `"timepoint"` | `"bleeding"` | color_by | step_complete |
| huang2021_mbio@huang2021_261 | step3_metabolome_pca | group_column | `"timepoint"` | `"bleeding"` | color_by | step_complete |
| huang2021_mbio@huang2021_261 | step4_permanova | group_column | `null` | `"Bleeding"` | formula_first_term | step_complete |
| huang2021_mbio@huang2021_261 | step4_permanova | subject_column | `null` | `"Host_ID"` | synonym | step_complete |
| huang2021_mbio@huang2021_261 | step5_random_forest | reference_group | `null` | `"Day0"` | alias | step_complete |
| huang2021_mbio@huang2021_261 | step5_random_forest | group_column | `null` | `"timepoint"` | alias | step_complete |
| huang2021_mbio@huang2021_261 | step6_microbiome_marker | group_column | `"timepoint"` | `"Timepoint"` | normalized | step_complete |
| huang2021_mbio@huang2021_261 | step6_microbiome_marker | reference_group | `null` | `"Day0"` | alias | step_complete |
| huang2021_mbio@huang2021_261 | step7_metabolome_marker | group_column | `"timepoint"` | `"Timepoint"` | normalized | step_complete |
| huang2021_mbio@huang2021_261 | step7_metabolome_marker | reference_group | `null` | `"Day0"` | alias | step_complete |
| lloydprice2019_ibd@hmp2_ibdmdb | step4_outlier | group_column | `"diagnosis"` | `"diagnosis"` | exact | step_complete |
| lloydprice2019_ibd@hmp2_ibdmdb | step5_pcoa | group_column | `"diagnosis"` | `"diagnosis"` | exact | step_complete |
| lloydprice2019_ibd@hmp2_ibdmdb | step6_alpha | group_column | `"diagnosis"` | `"diagnosis"` | exact | step_complete |
| lloydprice2019_ibd@hmp2_ibdmdb | step7_permanova_mb | group_column | `"diagnosis"` | `"diagnosis"` | exact | step_error |
| lloydprice2019_ibd@hmp2_ibdmdb | step7_permanova_mb | subject_column | `"subject"` | `"subject"` | unresolved | step_error |
| lloydprice2019_ibd@hmp2_ibdmdb | step8_mbx_pca | group_column | `"diagnosis"` | `"diagnosis"` | exact | step_complete |
| lloydprice2019_ibd@hmp2_ibdmdb | step9_mbx_alpha | group_column | `"diagnosis"` | `"diagnosis"` | exact | step_complete |
| lloydprice2019_ibd@hmp2_ibdmdb | step10_permanova_mbx | group_column | `"diagnosis"` | `"diagnosis"` | exact | step_error |
| lloydprice2019_ibd@hmp2_ibdmdb | step10_permanova_mbx | subject_column | `"subject"` | `"subject"` | unresolved | step_error |
| lloydprice2019_ibd@hmp2_ibdmdb | step11_maaslin | fixed_effects | `["diagnosis"]` | `["diagnosis"]` | exact | step_complete |
| lloydprice2019_ibd@hmp2_ibdmdb | step12_mbx_marker | group_column | `"diagnosis"` | `"diagnosis"` | exact | step_complete |
| lloydprice2019_ibd@hmp2_ibdmdb | step12_mbx_marker | reference_group | `null` | `"CD"` | default_reference | step_complete |
| lloydprice2019_ibd@hmp2_ibdmdb | step13_rf | group_column | `"diagnosis"` | `"diagnosis"` | exact | step_complete |
| lloydprice2019_ibd@hmp2_ibdmdb | step17_volcano | group_column | `"diagnosis"` | `"diagnosis"` | exact | step_complete |
| lloydprice2019_ibd@hmp2_ibdmdb | step17_volcano | reference_group | `null` | `"CD"` | default_reference | step_complete |
| lloydprice2019_ibd@hmp2_ibdmdb | step18_mofa | group_column | `"diagnosis"` | `"diagnosis"` | exact | step_error |
| lloydprice2019_ibd@huang2021_261 | step4_outlier | group_column | `"diagnosis"` | `"Group"` | synonym | step_complete |
| lloydprice2019_ibd@huang2021_261 | step5_pcoa | group_column | `"diagnosis"` | `"Group"` | synonym | step_complete |
| lloydprice2019_ibd@huang2021_261 | step6_alpha | group_column | `"diagnosis"` | `"Group"` | synonym | step_complete |
| lloydprice2019_ibd@huang2021_261 | step7_permanova_mb | group_column | `"diagnosis"` | `"Group"` | synonym | step_complete |
| lloydprice2019_ibd@huang2021_261 | step7_permanova_mb | subject_column | `"subject"` | `"Host_ID"` | synonym | step_complete |
| lloydprice2019_ibd@huang2021_261 | step8_mbx_pca | group_column | `"diagnosis"` | `"Group"` | synonym | step_complete |
| lloydprice2019_ibd@huang2021_261 | step9_mbx_alpha | group_column | `"diagnosis"` | `"Group"` | synonym | step_complete |
| lloydprice2019_ibd@huang2021_261 | step10_permanova_mbx | group_column | `"diagnosis"` | `"Group"` | synonym | step_complete |
| lloydprice2019_ibd@huang2021_261 | step10_permanova_mbx | subject_column | `"subject"` | `"Host_ID"` | synonym | step_complete |
| lloydprice2019_ibd@huang2021_261 | step11_maaslin | fixed_effects | `["diagnosis"]` | `"Group"` | synonym | step_complete |
| lloydprice2019_ibd@huang2021_261 | step12_mbx_marker | group_column | `"diagnosis"` | `"Group"` | synonym | step_complete |
| lloydprice2019_ibd@huang2021_261 | step12_mbx_marker | reference_group | `null` | `"High_bleeder"` | default_reference | step_complete |
| lloydprice2019_ibd@huang2021_261 | step13_rf | group_column | `"diagnosis"` | `"Group"` | synonym | step_complete |
| lloydprice2019_ibd@huang2021_261 | step17_volcano | group_column | `"diagnosis"` | `"Group"` | synonym | step_complete |
| lloydprice2019_ibd@huang2021_261 | step17_volcano | reference_group | `null` | `"High_bleeder"` | default_reference | step_complete |
| lloydprice2019_ibd@huang2021_261 | step18_mofa | group_column | `"diagnosis"` | `"Group"` | synonym | step_complete |
| shibl2025_oral_obesity@huang2021_261 | step3_microbiome_alpha | group_column | `"obesity"` | `"obesity"` | unresolved | step_complete |
| shibl2025_oral_obesity@huang2021_261 | step4_random_forest | group_column | `"obesity"` | `"obesity"` | unresolved | step_error |
| shibl2025_oral_obesity@huang2021_261 | step5_microbiome_pcoa_unifrac_uw | group_column | `"obesity"` | `"obesity"` | unresolved | step_complete |
| shibl2025_oral_obesity@huang2021_261 | step6_microbiome_pcoa_unifrac_w | group_column | `"obesity"` | `"obesity"` | unresolved | step_complete |
| shibl2025_oral_obesity@huang2021_261 | step7_microbiome_pcoa_bray | group_column | `"obesity"` | `"obesity"` | unresolved | step_complete |
| shibl2025_oral_obesity@huang2021_261 | step8_unifrac | group_column | `"obesity"` | `"obesity"` | unresolved | step_complete |
| shibl2025_oral_obesity@huang2021_261 | step9_permanova | group_column | `"obesity"` | `"obesity"` | unresolved | step_error |
| shibl2025_oral_obesity@huang2021_261 | step10_maaslin3 | fixed_effects | `["obesity"]` | `["obesity"]` | unresolved | step_complete |
| shibl2025_oral_obesity@huang2021_261 | step11_batch_correction | biological_covariates | `["obesity"]` | `["obesity"]` | unresolved | step_error |
| shibl2025_oral_obesity@huang2021_261 | step14_metabolome_pca | group_column | `"obesity"` | `"obesity"` | unresolved | not reached |
| shibl2025_oral_obesity@huang2021_261 | step15_procrustes | group_column | `"obesity"` | `"obesity"` | unresolved | not reached |
| zhou2019_prediabetes@huang2021_261 | step4_mb_pcoa | group_column | `"insulin_resistance"` | `"insulin_resistance"` | unresolved | step_complete |
| zhou2019_prediabetes@huang2021_261 | step5_mb_alpha | group_column | `"insulin_resistance"` | `"insulin_resistance"` | unresolved | step_complete |
| zhou2019_prediabetes@huang2021_261 | step6_mb_permanova | group_column | `"insulin_resistance"` | `"insulin_resistance"` | unresolved | step_error |
| zhou2019_prediabetes@huang2021_261 | step6_mb_permanova | subject_column | `"participant"` | `"participant"` | unresolved | step_error |
| zhou2019_prediabetes@huang2021_261 | step7_met_pca | group_column | `"insulin_resistance"` | `"insulin_resistance"` | unresolved | step_complete |
| zhou2019_prediabetes@huang2021_261 | step8_mb_marker | group_column | `"insulin_resistance"` | `"insulin_resistance"` | unresolved | step_error |
| zhou2019_prediabetes@huang2021_261 | step8_mb_marker | reference_group | `"insulin_sensitive"` | `"insulin_sensitive"` | unresolved | step_error |
| zhou2019_prediabetes@huang2021_261 | step9_met_marker | group_column | `"insulin_resistance"` | `"insulin_resistance"` | unresolved | step_error |
| zhou2019_prediabetes@huang2021_261 | step9_met_marker | reference_group | `"insulin_sensitive"` | `"insulin_sensitive"` | unresolved | step_error |
| zhou2019_prediabetes@huang2021_261 | step12_icc_stability | subject_column | `"participant"` | `"Host_ID"` | synonym | step_complete |
| zhou2019_prediabetes@huang2021_261 | step12_icc_stability | time_column | `"timepoint"` | `"Timepoint"` | normalized | step_complete |
