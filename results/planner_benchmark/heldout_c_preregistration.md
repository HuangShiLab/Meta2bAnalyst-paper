# Pre-registration: held-out set C

Written and committed **before the first run of any planner on this set**.

## What is registered

| Item | Value |
|---|---|
| File | `results/planner_benchmark/heldout_c_items.json` |
| sha256 | `2383606d4bb67d928d28e7d5b50865760b958d0b67defee50806fccd455ca404` |
| Items | 35: 12 routed (reference = module set) and 23 refusal (reference = must be refused) |
| Sources | 4 research papers, none used by set A or set B |
| Language | 17 English, 18 Chinese |
| Tiers | 30 low, 4 mid, 1 high (author's difficulty rating) |
| Sessions | 29 microbiome, 4 metabolome, 1 two-omics, 1 without omics data |

## How the set was authored

An isolated agent session received only the module catalogue
(`heldout_b_module_catalogue.txt`, the catalogue given to the author of set B) and
the source papers. It was blind to the planner's code, to the development
benchmark, to sets A and B, and to every measured result. It searched five
prescribed topics in a fixed order, took the first qualifying research article of
each, extracted the analysis sentences of the Methods, and converted each into a
request with a reference answer from the catalogue. Source texts are kept under
`/tmp/heldout_c_src/<paper>/methods.txt` on the authoring machine.

## Validation done before registration (script output, 2026-12-14)

- Every provenance quote occurs verbatim in the source text: 35 of 35
  (whitespace- and tag-insensitive match).
- All 9 referenced modules exist in the module registry.
- No source paper shared with sets A or B (A and B: 6 sources; C: 4).
- No request is a near-duplicate of an A or B request (similarity ratio > 0.8: none).
- Every refusal item carries no reference; every routed item carries one.

## Blinding statement, including its limit

- Set A was used to repair the planner item by item (iteration 1). Set B was
  authored blind to set A, measured before and after iteration 1, and then read by
  mechanism to write iteration 2. **Set B is therefore no longer blind for
  iteration 2**; its post-iteration-2 numbers are in-distribution.
- Iteration 2 was derived from sets A and B only. The author of this record
  received the set-C author's delivery report (item identifiers with one-line
  topic descriptions) while iteration 2 was still being finished. At that moment
  the candidate planner under test had sha256 prefix `1bfd8be53370` and five
  further edits were already planned from false refusals on A and B (named-test
  anchor; mass-spectra deconvolution; tree construction; annotation; fold-change
  notation). After the report these five and six more mechanism edits were made;
  each is traced to named A or B items in `planner_iteration2_changelog.md`, and
  none was derived from a set-C item. **This is a limitation of the blinding and
  is reported as such**; the item texts and reference answers were not read.
- No planner was run on set C before this file was committed.

## Planner versions frozen before the first set-C run

| Version | sha256 | Where |
|---|---|---|
| Baseline (before any repair) | `30454f796ccea4e46f0c899d810e9f5f5da1a968f710d9a8f7d3fe585232ac10` | software repo, commit `5d5039b` |
| Iteration 1 (item-level, from set A) | `dabd9295cc7fadc368afd940d254967097b87dc613e8fe0f83bb8573eb5ce8f0` | software repo, commit `e94dc99` |
| Iteration 2 (by mechanism, from set B) | `879badb762df9d821d8bb73eb058919780345cc638acd07f597c468897db7e01` | built by `iteration2_patches/patch*.py` on iteration 1 |

State of iteration 2 before the first set-C run (all measured on the sets it was
derived from): development benchmark 46/46 exact and 4/4 refusals; planner-registry
parity 201/204 (the 3 failures are declared refusals); set A 14/18 and 5/5, macro-F1
0.926; set B 31/40 and 41/46, macro-F1 0.875; backend test suite 972 passed, 1 skipped.

## Measurement protocol (fixed here)

- Rule planner (`--mode rule`), then the production path with the LLM endpoint
  disabled; the two must give identical plans.
- One run per planner version; tags `C_base` (baseline), `C_prefix` (iteration 1,
  the version that was current when set C was authored) and `C_postfix`
  (iteration 2). Aggregation with `scripts/planner_aggregate.py`; no item, reference
  or score is edited after a run. Defect classes are derived from the recorded
  planner output.

## Pre-specified reading

- **Primary endpoint**: refusals correct, of 23 (iteration 1 versus iteration 2 on
  set C).
- **Secondary endpoint**: exact module sets, of 12. Iteration 2 is judged to have
  transferred **without loss** only if it loses at most 1 of the 12 routed items
  relative to iteration 1.
- Guards already fixed above: development 46/46 and 4/4; parity 201/204.
- If iteration 2 does not raise refusal correctness on set C, or loses more than
  one routed item, this is reported as a failure to transfer. No further change is
  validated on set C: after its first run the set is no longer blind, and any
  iteration 3 would need a new blind set.
