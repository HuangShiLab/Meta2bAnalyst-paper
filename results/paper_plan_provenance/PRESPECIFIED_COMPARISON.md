# Pre-specified comparison: the IBD plan on its own cohort's data

Written on 2026-12-14 before any value below was computed or read. The frozen
plan of Lloyd-Price et al. 2019 (`lloydprice2019_ibd.json`) was replayed on the
bundled HMP2/IBDMDB tables through the live API
(`lloydprice2019_ibd@hmp2_ibdmdb.json`). Before that replay, only the outcome,
correction and error fields of its steps were read; the statistics in the
payloads were not.

## Data

The platform's bundled collection `sample_data/collections/hmp2_ibdmdb_2019`:
MetaPhlAn 3 taxonomic profiles (932 features, 1,638 samples), the 2,000 most
abundant identified metabolites (546 samples) and the sample metadata (diagnosis
CD / UC / nonIBD, week number, participant identifier). This is the cohort of
the paper, not the whole of it: the paper used 1,595 metagenomic samples after a
read-depth filter and all measured metabolites.

## Statements of the paper that will be checked

Quoted from the paper's main text and Fig. 1 caption.

| id | Statement in the paper | Quantity to compute | Expected if the platform's result agrees |
|---|---|---|---|
| S1 | "Samples from individuals with IBD (CD in particular) had weakly lower Gini–Simpson alpha diversity (Wald test P = 0.26 and 0.014 for UC and CD compared with non-IBD, respectively)" | Mean Gini–Simpson and Shannon diversity per sample by diagnosis; a Kruskal–Wallis test across the three groups; the platform module's own p-values | CD below nonIBD; UC close to nonIBD; an omnibus p between 0.001 and 0.3 |
| S2 | "PERMANOVA shows that inter-individual variation is largest for all measurement types, with even relatively large effects (for example, antibiotics or IBD phenotype) capturing less variation" | PERMANOVA on Bray–Curtis dissimilarity of the species profiles with diagnosis as the sole factor, 999 permutations | a significant omnibus test (P < 0.01) with a small fraction of variation explained (R² below 0.10) |
| S3 | "no metagenomic species were significantly different between samples from individuals with IBD and those from control individuals after correction for multiple hypothesis testing" (linear mixed model with subject as random effect and covariates) | Number of species with Benjamini–Hochberg FDR < 0.05 for diagnosis; the platform module's count | the independent computation with a model without random effect may find some; the paper's zero belongs to a model the platform does not fit |
| S4 | "metabolite pools were less diverse in individuals with IBD" | Mean Shannon diversity of the metabolite table per sample by diagnosis | CD and UC below nonIBD |

## How each quantity is obtained

1. **Independent computation** (not the platform): Python with numpy, pandas
   and scipy on the bundled tables, script
   `scripts/ibd_own_data_comparison.py`, written after this file and committed
   before it is run.
2. **Platform, plan as generated**: the summary statistics the replayed steps
   returned (`step6_alpha`, `step9_mbx_alpha`, `step11_maaslin`).
3. **Platform, with one parameter set by hand**: the two PERMANOVA steps of the
   plan failed because the plan's `subject` did not resolve to the metadata's
   `Participant ID`; the module is run once more with that column named
   explicitly. This is reported as a corrected run, never as the plan's output.

## Reading fixed in advance

Agreement is judged per statement on the direction or the order of magnitude
stated in the table. Whatever the direction, all four are reported. A statement
is "not testable through the plan" when the step that would produce it failed;
"agrees" when the computed quantity meets the expectation; "differs" otherwise.
No statement is added after the values are known.
