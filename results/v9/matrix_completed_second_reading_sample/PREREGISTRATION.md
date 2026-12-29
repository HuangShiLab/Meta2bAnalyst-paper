# Pre-registration: the second, blind reading of completed acceptance-matrix cells on a stratified random sample

Written on 2026-12-29 before any cell of the sample was read, after the eighth blind review asked that the second
reading of completed cells reach all nine datasets or a pre-registered random sample (R2-M1). The first second
reading (`results/v9/matrix_completed_second_reading/`) covered the 74 completed cells of the Multi-omics
dataset alone.

## Population

Every cell that completed in the 720-row record of the acceptance matrix as it is re-run at the software commit
that fixes the two defects the eighth round found (the record written by `scripts/sample_data_module_matrix.py`
with the driver's own role mappings; the commit is named in the record's `_meta`).

## Draw

Ten cells per dataset, without replacement, with `numpy.random.default_rng(20261229)`, from that dataset's
completed cells sorted by module name, the datasets taken in the record's own order (the script
`scripts/matrix_completed_second_sample.py` makes the draw and nothing else). Every drawn cell is read. A drawn
cell whose summary carries no number is not replaced: the reader lists it as unjudgeable, and the count of such
cells is reported.

## Reader and rule

One isolated model session that has not seen the matrix, the first reading or any other reading of these cells
(the same brief as the first second reading: `results/v9/matrix_completed_second_reading/BRIEF.md`, with the
population statement changed). It judges each cell's recorded result against the data description and the
parameters as run, under the rule fixed in that brief, and writes a JSON file of defects, unjudgeable cells and
a rule note. It may not read any other file, search the web or run the platform's software.

## What will be reported

The number of cells read, judged and unjudgeable; the defects the reader names, each then examined by the
authors' session against the module's code and, where needed, a re-run, and adjudicated as before
(`results/v9/matrix_completed_second_reading/ADJUDICATION.md` gives the form); and the agreement of the
reading with the first reading's defects where the two cover the same cells (the first reading's six defects
were fixed before the matrix was run, so the sample is not expected to contain them).

No threshold is fixed for what would count as a finding: the reading is a calibration of the record, and its
result is reported whatever it is.

## Amendment, before the draw (2026-12-29, 10:46 HKT)

The paragraph above was written when two fixes were expected to change matrix cells (the run's refusal rule and sparse CCA). Before
the sample was drawn, a third fix followed from planting the retry's failures (commit af2b053: an absent covariate is refused by
four modules that had dropped it; the metabolome marker finds a reference level named as a string). The population is therefore the
completed cells of the record at af2b053, the commit that holds all the eighth round's fixes; nothing else above changes.

## Amendment, before the reading (2026-12-29, 11:42 HKT)

The first file written for the reader (11:37) carried, in the place of each module's result, the data validator's summary of
the dataset: the script had read the record's `validator` field (87 of the 90 cells carried that summary and 3 nothing). No
cell had been read. The script was corrected to read the module's result summary and given a line that stops it when a drawn
cell has no result summary; the file was written again from the same record. The draw is fixed by the seed and the population
and did not change. The MetaCardis container had been run again on an idle machine before the draw (two of its cells had been
touched by contention: one timed out and one stopped at its time budget), so the population is the 459 completed cells of that
record. Of the 90 drawn cells, 43 carry a summary with numbers; the others are expected to be listed as unjudgeable.
