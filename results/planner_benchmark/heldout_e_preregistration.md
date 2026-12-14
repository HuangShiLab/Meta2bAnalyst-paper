# Pre-registration: held-out set E

Written and committed **before the first run of any planner on this set**.

## What is registered

| Item | Value |
|---|---|
| File | `results/planner_benchmark/heldout_e_items.json` |
| sha256 | `90e8117b3256f1edd0eb60dc2022eff21e976c25ef70ab08702eadd49c790b49` |
| Items | 70: 15 routed (each names one module) and 55 refusal |
| Sources | 4 research papers, none used by sets A, B, C or D |
| Language | 35 English, 35 Chinese |
| Tiers | 44 low, 25 mid, 1 high (author's difficulty rating) |
| Sessions | 28 microbiome, 12 metabolome, 30 two-omics |
| Modules referenced | aldex2, cross_correlation, diablo, heatmap, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_pcoa, normalization, permanova |

Per paper (routed / refusal): P1, full-length 16S of coral microbiomes, 3 / 13;
P2, serum untargeted metabolomics, case–control, 1 / 11; P3, stool 16S and
serum metabolomics cohort, 9 / 21; P4, activated-sludge 16S time series, 2 / 10.

The set is refusal-heavy by construction, like set D: the reference rules turn
read processing into a refusal, and most Methods sentences of these papers are
read processing or non-catalogue tools. The routed part is small (15): its
confidence interval will be wide, and no percentage given for it should be
read more precisely than that.

## How the set was authored

An isolated agent session received only the module catalogue
(`heldout_b_module_catalogue.txt`), four prescribed search topics and the
reference rules; it was blind to the planner's code, to the development
benchmark, to sets A–D and to every measured result. Procedure as for sets C
and D: each search run once, the result list walked downwards to the first
open-access primary research article with a PMC full text and at least five
analysis steps in its Methods, every distinct analysis step turned into one
request, language alternating by step order, verbatim Methods quote per item.
Reference rules (a)–(d) of the set-D pre-registration were given before
authoring.

The four search topics were chosen by the planner author **before iteration 4
was written**: coral microbiome 16S; serum untargeted metabolomics case–control;
gut microbiome and serum metabolomics cohort; wastewater activated sludge 16S.
The choice was made so that the set would contain metabolome-only and two-omics
papers, which set D lacks. Iteration 4 was derived from set D alone; every
mechanism in its change log names the set-D items that exposed it, and none of
its changes concerns a metabolome-only or an integration analysis.

## Validation done before registration (script output, 2026-12-14)

`scripts/validate_heldout_items.py`, written for this set and independent of
the author's own validator:

- Every provenance quote occurs verbatim in the saved source text: 70 of 70
  (whitespace-insensitive; nothing else removed; three quotes contain
  comparison signs).
- All 10 referenced modules exist in the module registry; no module that needs
  two omics layers is referenced in a one-layer session.
- No source paper shared with sets A, B, C or D (14 papers); no request is a
  near-duplicate of an A–D request (similarity ratio > 0.8: none, over 220
  requests).
- Identifiers consecutive (`HE01` … `HE70`); every item carries exactly one of
  `ref` / `expect_refusal`; language alternation holds within each paper and
  matches the script of each request; context is constant within each paper.
- Source text sha256 prefixes: P1 `ef74c97161fdb075`, P2 `2943f92309152553`,
  P3 `f5fe047899b7f116`, P4 `edfe9c1c571cd97b`.

Applied with the same script to the earlier sets: quotes verbatim 86 of 86 (B),
35 of 35 (C), 76 of 76 (D). Set A carries 23 quotes, but the saved source texts
of set A are no longer on this machine and the check was not repeated for it.
The script also reports, for the earlier sets,
what their pre-registrations already disclosed or what was never claimed: in
set C, HC20 references `mantel_test` in a one-layer session; in set B, three
items name two modules and are tiered mid; contexts change within some papers
of sets B and C (four no-data requests in B, one in C). None of this was
edited: the sets stay as authored and as measured.

## Blinding statement

- Iteration 4 was derived from set D only. Its source was last modified at
  2026-12-14 11:33:07 +08:00 and placed in the measurement container
  `m2b-fixtest` at that time; its hash `60646d33…` was committed in paper-repo
  commit `a1e7dac` (11:39:38) with its in-distribution measurements.
- The authoring session for set E started at about 11:19, while iteration 4 was
  being written, and worked in isolation. The set-E file was written at
  11:43:42. The author's delivery report reached the planner author after
  iteration 4 was frozen and committed; it contained counts, process notes and
  the list of referenced module names only — no request text, no quote, no
  item identifier with a topic.
- The item texts and reference answers were first read by the planner author
  at 11:51, for the validation above, after the freeze; no planner file was
  modified between the freeze and this commit (hash re-verified in the
  container before the first run, below).
- No planner was run on set E before this file was committed.

## Planner versions frozen before the first set-E run

| Version | sha256 | Frozen |
|---|---|---|
| Baseline | `30454f796ccea4e46f0c899d810e9f5f5da1a968f710d9a8f7d3fe585232ac10` | software repo commit `5d5039b` |
| Iteration 1 (item-level, from set A) | `dabd9295cc7fadc368afd940d254967097b87dc613e8fe0f83bb8573eb5ce8f0` | software repo commit `e94dc99` |
| Iteration 2 (by mechanism, from set B) | `879badb762df9d821d8bb73eb058919780345cc638acd07f597c468897db7e01` | software repo commit `313875b` |
| Iteration 3 (by mechanism, from set C) | `dc776d57227972163d83f54f03c6d68499c3d0085c1727585ccf1a8e5bda70a6` | software repo commit `4cc130d` |
| Iteration 4 (by mechanism, from set D) | `60646d33181cff87b4e62f54d0337de2c26347b6e18dd3076ba2d49baf0c86c4` | paper-repo commit `a1e7dac` |

Set E is blind for **all five** versions. Sets A–D are in-distribution for
iteration 4 (each was the repair source of one iteration).

State of iteration 4 before the first set-E run: development 46/46 exact and
4/4 refusals; planner–registry parity 201/204; set A 14/18 and 5/5; set B
33/40 and 42/46; set C 10/12 and 23/23; set D (its repair source) 18/18 and
47/58; backend test suite 993 passed, 1 skipped.

## Measurement protocol (fixed here)

- One run per frozen planner version (`E_base`, `E_it1`, `E_it2`, `E_it3`,
  `E_it4`), rule mode and production mode with the LLM endpoint disabled; the
  two must agree.
- Aggregation with `scripts/planner_aggregate.py`, failure classes with
  `scripts/heldout_taxonomy.py`; no item, reference or score is edited after a
  run.

## Pre-specified reading

- **Primary endpoint**: refusals correct, of 55 (iteration 4 versus iteration 3,
  both blind on this set).
- **Secondary endpoint**: exact module sets, of 15. Iteration 4 is judged to
  have transferred **without loss** only if it loses at most 1 of the 15
  routed items relative to iteration 3.
- If iteration 4 does not raise refusal correctness on set E, or loses more
  than one routed item, this is reported as a failure to transfer.
- **This is the last planner iteration.** Whatever the result, no iteration 5
  follows: the blind numbers of iteration 4 on set E are reported as the final
  blind estimate of the planner shipped with the platform, next to the
  in-distribution numbers, and the gap between them is a result of this paper.
  After its first run, set E is no longer blind for any version.
- Guards fixed above: development 46/46 and 4/4; parity 201/204.
