# Written rule for the level and data type of an analysis named in a Methods section

Written 2026-12-14 by the working session, BEFORE the classification was
made, to answer a reviewer's point: the coverage of a paper-derived plan was
reported over every analysis in four Methods sections, including work that
the platform does not accept (it starts from abundance tables). This rule
fixes how each analysis is classed so that coverage can be reported over the
analyses the platform could in principle plan. The session that applies the
rule is given the analysis rows without the audit's verdicts and without the
plans.

For each analysis row (one analysis of the paper's Methods), write

- `level`:
  - `before a table`: work that produces, or precedes, an abundance table
    from raw reads or raw spectra, or that never yields one: demultiplexing,
    read or spectra quality control, trimming, merging, clustering or
    denoising into OTUs or ASVs, taxonomic assignment from reads, assembly,
    gene or genome prediction, annotation or profiling from reads, variant
    calling, metabolite feature detection, peak alignment and metabolite
    identification from spectra, and processing of any data type the
    platform does not accept (for example RNA-seq expression, proteomics,
    genomics, viromics, metabolite identification);
  - `on a table`: statistics or bioinformatic analyses of a table of
    abundances (OTU, ASV, taxon, gene, pathway, feature or metabolite), of
    distances or scores derived from such a table, or of sample metadata:
    diversity, ordination, differential abundance, correlation, networks,
    classification or regression, association tests, variance or stability
    analysis, normalisation or transformation applied to such a table,
    batch correction, imputation;
- `data`: `microbiome`, `metabolome`, `both`, or `other` (name it in
  `data_other`);
- `reason`: one short sentence, in general terms.

When one row mixes work at both levels, class it by what the row's analysis
mainly produces: a row whose product is a table is `before a table`; a row
whose product is a statistic, a model, a plot or a distance matrix is
`on a table`.
