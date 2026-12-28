# Brief: name the analysis columns of nine datasets

You are given one file, `/tmp/m2b_dev/mapping_blind/metadata_summaries.json`, the metadata summaries of nine datasets of a microbiome and metabolome analysis platform. For every dataset, read the layers uploaded (names, types, shapes) and, for each metadata table, its columns with their number of distinct values, example values and the share of values that look numeric. Then name, for each dataset, the columns a user of that dataset would give an analysis module:

- `group_column`: the categorical column that defines the comparison groups;
- `reference_group`: the level of `group_column` that is the control, healthy or baseline level (exactly as spelled in the data);
- `case_group`: the level that is the disease, treated or case level;
- `subject_column`: the participant or subject identifier, or `null` when there is one sample per subject;
- `time_column`: the visit or timepoint column, or `null` when there is none;
- `site_column`: the body-site column, or `null` when the dataset holds one site;
- `outcome_column`: a numeric outcome of interest, or `null` when there is none;
- `covariates`: a list of demographic or clinical covariates (for example age, sex, BMI, smoking), empty if none.

Rules: use the exact column names and level values as they appear in the summary. When a dataset uploads two metadata tables, use the table with more columns, unless the dataset is a single-omics dataset, in which case use the table that belongs to that omics layer. Judge each dataset on its own summary; do not read any other file, do not search the web, do not look for the platform's own choice, and do not run any software.

Write one JSON object `{ "<dataset>": { "group_column": ..., "reference_group": ..., "case_group": ..., "subject_column": ..., "time_column": ..., "site_column": ..., "outcome_column": ..., "covariates": [...], "note": "<one sentence on any choice you were unsure of>" } }` for all nine datasets to `/tmp/m2b_dev/mapping_blind/mappings_blind.json` with the Write tool. Your final message should say only that the file was written.
