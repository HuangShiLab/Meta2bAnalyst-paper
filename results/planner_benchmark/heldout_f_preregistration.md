# Pre-registration: held-out set F

Written and committed **before the first run of any planner on this set**
(2026-12-14, 14:59 local time). The author of the planner read the item texts
and reference answers for the first time at 14:53, for the validation below.
No planner was run on set F before this commit.

## What is registered

| Item | Value |
|---|---|
| File | `results/planner_benchmark/heldout_f_items.json` |
| sha256 | `cefcd415dece2d825d50e821e541864f6f0648ece21a2c8e7fc54d02198006dd` |
| Items | 91: 36 routed (each names one module or a normalization method) and 55 refusal |
| Sources | 4 research papers, none used by sets A–E |
| Language | 45 English, 46 Chinese |
| Tiers | 58 low, 29 mid, 4 high (author's difficulty rating) |
| Sessions | 77 two-omics (microbiome and metabolome), 14 metabolome-only |
| Modules referenced (19) | aldex2, cross_correlation, heatmap, imputation, metabolome_marker, metabolome_pca, microbiome_alpha, microbiome_marker, microbiome_nmds, microbiome_pcoa, normalization, opls_da, paired_differential_test, pathway_kegg, permanova, random_forest, rarefaction, unifrac, volcano |
| Refusal rules cited | (a) 30, (c) 18, (d) 5, (h) 2; none under (b) |

Per paper (routed / refusal): P1, rumen 16S and serum metabolomics of
lactating cows, 15 / 21; P2, NMR plasma metabolomics risk score in two
biobanks, 3 / 11; P3, faecal 16S and metabolomics in people with HIV, 10 / 10;
P4, faecal 16S, shotgun metagenomics and metabolomics in moyamoya disease, 8 / 13.

## How the set was authored

An isolated agent session received only the authoring brief
(`heldout_f_authoring_brief.md`, committed 13:51:37 before the session
started), the module catalogue (`heldout_b_module_catalogue.txt`) and the
reference rule (`reference_adjudication/RULE.md`). It was blind to the
planner's code, to the development benchmark, to sets A–E and to every measured
result.

The five earlier sets were built from papers found with search topics chosen by
hand. This set differs in one respect, fixed in the brief: nobody chose the
topics. Four searches were prescribed in the brief; each was run once through
the Europe PMC REST API, sorted by publication date (most recent first), and
the result list was walked downwards to the first open-access primary research
article with a PMC full text and at least five analysis steps in its Methods.
Reference labels were written under RULE.md, the one written rule of the second
labelling, which is the first time a set was authored with the full rule (a)–(h).

Judgment calls of the authoring session, recorded in the file's `_meta` at
authoring time and disclosed in its delivery report (counts and process only;
no item text reached the planner author):

1. **Layer requirement of search 2.** The author read "a metabolomics study"
   as a study-type requirement and skipped, among ten results, five papers in
   which metabolomics was only an auxiliary assay. Under a looser reading (any
   paper reporting a metabolomics layer without microbiome data) an earlier
   result might have qualified and P2 would be another paper. The set stays as
   authored: the reading was fixed before any item was written, and changing
   the set now would be a choice made after seeing it.
2. The first result of searches 2 and 3 was the paper already taken as P1; it
   was skipped because the brief asks for four papers.
3. The first request of search 3 returned HTTP 503; the same search was retried
   after 30 s and succeeded. No search was replaced or reworded.
4. Independent analyses listed in one Methods sentence became separate steps;
   dependent operations with a single output stayed one step.
5. Table-level normalization and imputation steps counted as analysis-level
   steps, not as raw-processing steps, for the cap of the brief; no paper hit
   the cap.
6. Labels were written from the one-line catalogue descriptions, because module
   specifications were not available to the session. The 29 mid and 4 high
   items are those whose reference depends on a detail the catalogue line does
   not state, and are where a second labeller is most likely to differ.

## Validation done before registration (script output, 2026-12-14 14:53)

`scripts/validate_heldout_items.py`, written for set E and independent of the
author's own validator:

- Identifiers consecutive (`HF01` … `HF91`); every item carries exactly one of
  `ref` / `expect_refusal`.
- Every provenance quote occurs verbatim in the saved source text: 91 of 91
  (whitespace-insensitive; nothing else removed; eight quotes contain
  comparison signs).
- All 19 referenced modules exist in the module registry; no module that needs
  two omics layers is referenced in a one-layer session.
- No source paper shared with sets A–E; no request a near-duplicate of an A–E
  request (similarity ratio > 0.8: none, over 290 requests).
- Language alternation holds within each paper and matches the script of each
  request; context is constant within each paper.
- Source text sha256 prefixes (`methods.txt`): P1 `03dbfbef7c849f30`,
  P2 `c089898dbd81a357`, P3 `7e11968232e03afa`, P4 `9fffb811b9bd46bb`.

## Blinding statement

- All five planner versions were frozen hours before this set existed: the
  baseline on 2026-12-04, iteration 1 at 10:02, iteration 2 at 10:46,
  iteration 3 at 11:12 and iteration 4 at 11:39 on 2026-12-14
  (`results/planner_benchmark/BLINDING_TIMELINE.md`). The authoring brief was
  committed at 13:51:37 and the authoring session started at about 13:52.
- The planner author received the author's delivery report at about 14:50. It
  contained counts, validation results and process notes; it named the
  referenced modules and the refusal rules cited, and it disclosed the judgment
  calls above. It contained no request text, no quote and no item identifier
  with a topic.
- Set F is blind for **all five** rule-planner versions and for the
  language-model planner (prompt v0, untuned, no repair).
- After its first run, set F is no longer blind for any version.

State of iteration 4 before the first set-F run: development 46/46 exact and
4/4 refusals; planner–registry parity 201/204; set A 14/18 and 5/5; set B
33/40 and 42/46; set C 10/12 and 23/23; set D (its repair source) 18/18 and
47/58; backend test suite 993 passed, 1 skipped.

| Version | planner.py sha256 (prefix) | container (whole `backend/app` tree of the commit; planner and registry hash asserted before every run) |
|---|---|---|
| Baseline | `30454f79` | `m2b-c0` (software commit `5d5039b`) |
| Iteration 1 | `dabd9295` | `m2b-c1` (`e94dc99`) |
| Iteration 2 | `879badb7` | `m2b-c2` (`313875b`) |
| Iteration 3 | `dc776d57` | `m2b-c3` (`4cc130d`) |
| Iteration 4 (shipped) | `60646d33` | `m2b-c4` (`d9a2199`) |

## Measurement protocol (fixed here)

- One run per frozen planner version (`F_base`, `F_it1`, `F_it2`, `F_it3`,
  `F_it4`), rule mode and production mode with the language-model endpoint
  disabled (`LLM_API_KEY` and `KIMI_API_KEY` emptied); the two modes must agree
  on every item.
- Language-model planner: one planning session with prompt v0 (sha256
  `a15c1706…`), the module catalogue and a per-set input file that carries no
  reference answer; scored with the scorer of `scripts/heldout_benchmark.py`
  through `scripts/llm_planner_score.py`.
- Aggregation with `scripts/planner_aggregate.py`; clarification flags with
  `scripts/heldout_planner_flags.py`; failure classes with
  `scripts/heldout_taxonomy.py`; the simulated production-like configuration
  with `scripts/llm_planner_production_sim.py`. No item, reference or score is
  edited after a run.
- Second labels: two independent sessions label every request under RULE.md,
  blind to the first label and to every planner output, exactly as for sets
  A–E (`scripts/reference_adjudication_pack.py`, `reference_adjudication_score.py`).

## Pre-specified readings

1. **Final blind estimate of the shipped planner.** Requests planned exactly,
   of 36, and requests correctly refused, of 55, on set F; then pooled over
   sets E and F, the two sets blind to every version, by items (not by sets),
   with Wilson intervals and a percentile interval from 4,000 bootstrap
   resamples of the eight papers.
2. **Transfer of the four repairs to set F.** Iteration 4 against the baseline
   on the same requests. The repairs are judged to have transferred **without
   loss** only if iteration 4 loses at most 1 of the 36 routed requests relative
   to the baseline. If iteration 4 does not raise refusal correctness on set F,
   or loses more than one routed request, this is reported as a failure to
   transfer.
3. **Language-model planner against the shipped planner on set F.** The
   direction seen on sets A–E (more supported requests planned exactly, more
   unsupported requests refused) is *reproduced* if the language-model planner
   plans at least as many of the 36 routed requests exactly and refuses
   correctly at least as many of the 55; if it is lower on either count, the
   direction did not reproduce on that count. The item-level disagreements are
   reported in both directions whatever the counts.
4. **Second labels.** Every count above is re-read under the labels agreed by
   the two sessions, and without the disputed requests. The readings of 2 and 3
   are applied again verbatim; if a reading changes, both are reported.
5. **No further iteration.** Iteration 4 remains the shipped planner whatever
   set F shows; no iteration 5 follows.

## What this set can and cannot show

Four papers and 91 requests: the Wilson interval of a proportion near one
half will be about ±10 points, and the interval over papers will be wider
because items cluster in papers (13 to 36 requests per paper). Set F is the
first set with a majority of two-omics sessions (77 of 91) and with more
routed than metabolome-only requests; a difference between sets E and F is a
difference between papers, not evidence about a kind of study.
