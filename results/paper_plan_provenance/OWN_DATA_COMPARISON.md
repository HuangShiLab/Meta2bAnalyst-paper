# The IBD plan on its own cohort's data: the four pre-specified statements

Pre-specification: `PRESPECIFIED_COMPARISON.md` (written before any value was read). Data: the bundled HMP2/IBDMDB tables (932 taxa × 1,638 metagenomic samples; 2,000 metabolites × 546 samples).

| id | Statement in the paper | Independent computation | Platform | Reading |
|---|---|---|---|---|
| S1 | Alpha diversity lower in CD | CD 0.9117, UC 0.9042, non-IBD 0.9157 (Gini–Simpson); CD vs non-IBD P = 3 × 10⁻⁸, UC vs non-IBD P = 0.061 | Kruskal–Wallis by diagnosis: Shannon P = 1.2 × 10⁻⁹, Simpson P = 2.2 × 10⁻⁷ | agrees in direction; smaller P than the paper's because samples are treated as independent |
| S2 | IBD phenotype captures little variation | PERMANOVA, unstratified: R² = 0.012, P = 0.001 | plan's step failed ('subject' not resolved); with 'Participant ID' named: R² = 0.012, P = 0.42 | agrees on the size of the effect; not significant once participant is the stratum |
| S3 | No species significantly different after FDR | 904 of 932 taxa (Kruskal–Wallis on CLR, no random effect) | 810 of 932 (differential-abundance module) | differs: the platform fits no random effect |
| S4 | Metabolite pools less diverse in IBD | Shannon entropy of intensities higher in IBD: CD 3.110, UC 3.107, non-IBD 2.515 | module completed, returned no group statistic | differs in direction; different construct |

The plan's two PERMANOVA steps and its two cross-omics steps (cross-correlation, multi-omics factor analysis) failed on this dataset: the plan's `subject` was not resolved to the metadata's `Participant ID`, and the bundled metagenomic and metabolomic tables carry different sample-identifier suffixes, so no sample is shared between them.
