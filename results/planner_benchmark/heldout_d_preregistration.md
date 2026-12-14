# Pre-registration: held-out set D

Written and committed **before the first run of any planner on this set**.

## What is registered

| Item | Value |
|---|---|
| File | `results/planner_benchmark/heldout_d_items.json` |
| sha256 | `f6c924138133fbbe48649e5e47224e5c9d0430df87f3a6dc44f70f8700faf780` |
| Items | 76: 18 routed (16 name one module, 2 name two) and 58 refusal |
| Sources | 4 research papers, none used by sets A, B or C |
| Language | 38 English, 38 Chinese |
| Tiers | 41 low, 33 mid, 2 high (author's difficulty rating) |
| Sessions | 54 microbiome, 22 two-omics |
| Modules referenced | heatmap, microbiome_alpha, microbiome_marker, microbiome_pcoa, normalization, permanova, power_analysis, rarefaction, unifrac |

The set is refusal-heavy by construction: all four papers are amplicon-sequencing
studies, and the reference rules turn every read-processing step into a refusal.

## How the set was authored

An isolated agent session received only the module catalogue
(`heldout_b_module_catalogue.txt`) and the source papers; it was blind to the
planner's code, to the development benchmark, to sets A, B and C and to every
measured result. Procedure as for set C (prescribed searches in a fixed order,
first qualifying open-access research article of each, every distinct analysis
step of the Methods, one request per step, language alternating by step order,
verbatim Methods quote per item). Reference rules were made explicit before
authoring, prospectively for this set:

- (a) a named method, tool or model that is not a catalogue module is a refusal
  even when a catalogue module shares a statistic or a purpose with it, unless
  the catalogue entry itself names that method as its implementation;
- (b) a module that needs two omics layers is not a valid reference in a session
  that holds only one layer;
- (c) work before an abundance table is always a refusal;
- (d) ordinary statistics on non-omics variables are a refusal.

Sets A, B and C were authored without rules (a) and (b) and are left as they are.

## Validation done before registration (script output, 2026-12-14)

- Every provenance quote occurs verbatim in the saved source text: 76 of 76
  (whitespace- and tag-insensitive; a first check reported six failures that
  were an artifact of its tag stripper removing text between a "<" and a later
  ">" in sentences containing comparison signs).
- All 9 referenced modules exist in the module registry.
- No source paper shared with sets A, B or C; no request is a near-duplicate of
  an A, B or C request (similarity ratio > 0.8: none).
- Identifiers consecutive (`HD01` … `HD76`); every item carries exactly one of
  `ref` / `expect_refusal`; language alternation holds within each paper.

## Blinding statement

- Iteration 3 was derived from set C only (with set B where the same mechanism
  appears). Its source was last modified at 2026-12-14 11:05:26 +08:00 and
  placed in the measurement container at that time; the set-D file was written
  at 11:11:40 and the author's delivery report reached the author of this paper
  after that. The report contained counts, process notes and the list of
  referenced module names only — no item identifier with a topic, no request
  text, no quote. The item texts and reference answers were not read before this
  commit.
- No planner was run on set D before this file was committed.

## Planner versions frozen before the first set-D run

| Version | sha256 | Frozen |
|---|---|---|
| Baseline | `30454f796ccea4e46f0c899d810e9f5f5da1a968f710d9a8f7d3fe585232ac10` | software repo commit `5d5039b` |
| Iteration 1 (item-level, from set A) | `dabd9295cc7fadc368afd940d254967097b87dc613e8fe0f83bb8573eb5ce8f0` | software repo commit `e94dc99` |
| Iteration 2 (by mechanism, from set B) | `879badb762df9d821d8bb73eb058919780345cc638acd07f597c468897db7e01` | software repo commit `313875b` |
| Iteration 3 (by mechanism, from set C) | `dc776d57227972163d83f54f03c6d68499c3d0085c1727585ccf1a8e5bda70a6` | source time 11:05:26; hash recorded in paper-repo commit `ff15395` |

State of iteration 3 before the first set-D run, on the sets it was derived from
or that were measured with it: development 46/46 exact and 4/4 refusals;
planner–registry parity 201/204; set A 14/18 and 5/5; set B 32/40 and 42/46;
set C (its repair source) 10/12 and 23/23; backend test suite 981 passed, 1 skipped.

## Measurement protocol (fixed here)

- One run per frozen planner version (`D_base`, `D_it1`, `D_it2`, `D_it3`), rule
  mode and production mode with the LLM endpoint disabled; the two must agree.
- Aggregation with `scripts/planner_aggregate.py`, failure classes with
  `scripts/heldout_taxonomy.py`; no item, reference or score is edited after a run.

## Pre-specified reading

- **Primary endpoint**: refusals correct, of 58 (iteration 3 versus iteration 2).
- **Secondary endpoint**: exact module sets, of 18. Iteration 3 is judged to have
  transferred **without loss** only if it loses at most 1 of the 18 routed items
  relative to iteration 2.
- Guards already fixed above: development 46/46 and 4/4; parity 201/204.
- If iteration 3 does not raise refusal correctness on set D, or loses more than
  one routed item, this is reported as a failure to transfer. Set D is blind for
  every version; after its first run it is no longer blind, and any iteration 4
  would need a new blind set.
