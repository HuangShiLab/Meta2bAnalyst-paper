# Cross-study entity-resolution probes: rule fixed before the run

Written 2026-12-14, before any probe was run.

## Question

A plan written for one study names that study's metadata columns. When the plan
runs on another study's data, how often does the entity resolver attach a
column name to a column of the other study that does not hold the same
variable? The 32 probes reported so far perturb the spelling of the true column
and cannot answer this, because every one of them has a counterpart.

## Probes

Schemas are the metadata tables bundled with the platform: the 261-sample
gingival cohort; HMP2/IBDMDB; American Gut (healthy faecal subset); Thomas 2019
(colorectal cancer); EMP release 1 (subset); Moving Pictures; the saliva and
urine multi-site tables. For every ordered pair of distinct schemas (source S,
target T) and every **grouping column of S** (a text column, or a column with
at most 12 distinct values; sample-identifier columns excluded) the column name
is resolved against the columns of T with the resolver and with the synonym set
the executor uses for a grouping variable (`group_column`). Each probe is one
(source column, target schema) pair.

## What counts

A column has a **counterpart** in T only if T holds a column of the same
equivalence class, fixed here:

| class | columns |
|---|---|
| age | `Age`, `age_years`, `consent_age`, `age_corrected` |
| sex | `Gender`, `sex` |
| diagnosis | `diagnosis` (HMP2), `ibd` (American Gut) |

No other class is admitted. In particular a column called `Group` in two
studies is not a counterpart: it names high and low bleeders in the gingival
cohort, cancer cases and controls in Thomas 2019, and something else again in
the multi-site tables.

- **false hit**: a probe whose column has no counterpart in T and for which the
  resolver returns a column;
- **miss**: a probe whose column has a counterpart in T and for which the
  resolver returns nothing or a column of another class;
- **right hit**: a probe whose column has a counterpart in T and for which the
  resolver returns a column of that class.

Reported for every pair and in total: probes, counterparts, right hits, misses,
false hits; the false-hit rate over probes without counterpart; the method of
each hit (exact, normalized, synonym, subset, fuzzy).

## Plans' own entities

Beside the probes, every metadata entity named by the four frozen paper plans
is listed with the tier it received on the bundled gingival cohort and, for the
IBD plan, on its own cohort's data, and with the outcome of its step. This list
comes from the recorded replay (`results/paper_plan_provenance/`); nothing is
re-run for it.

## Fixed reading

The false-hit rate is reported as it falls. It is read as the probability that
a grouping variable of another study is silently attached to an unrelated
column when a plan is run on data that are not its own.
