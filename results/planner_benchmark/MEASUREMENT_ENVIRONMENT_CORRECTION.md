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
