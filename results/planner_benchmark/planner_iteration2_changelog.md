# Planner iteration 2: change log and provenance

Iteration 1 added keywords item by item from held-out set A and did not transfer to
the blind set B (exact 20/40 before and after; macro-F1 0.699 to 0.682). Iteration 2
was written by **mechanism** from set B's pre-fix failures. Every change below names
the A or B items that exposed it. No change was derived from set C.

Build: `patch.py` … `patch7.py` in this directory, applied in that order to the
iteration-1 planner (`dabd9295cc7f…`) → `879badb762df…`. Each patch asserts that its
anchors exist exactly once, so it cannot be applied twice or to the wrong base.

## Mechanisms

| # | Mechanism | Exposed by |
|---|---|---|
| 1 | **Input-contract guard.** The platform starts from abundance tables. Requests about raw reads or raw spectra, read processing, assembly and binning, assignment of reads to taxa, identification of metabolites from spectra, tree construction and annotation of profiling output are refused with a statement of that contract (`_UPSTREAM_PATTERNS`, `_out_of_contract_plan`). | B: 21 of 22 missed refusals returned a non-empty unrelated plan |
| 2 | **A named unknown tool next to an incidental generic word.** "差异", "通路" or "network" in a long sentence no longer counts as the request when the sentence names a tool the registry lacks (`_unmatched_named_analyses(names_only=True)`). | B missed refusals; dev parity probes |
| 3 | **Named statistical test.** A compound directly followed by a test word ("Kruskal-Wallis 检验") is a test, not an unknown analysis (`_NAMED_TEST`). The pattern must not start with `^`: `Pattern.match(string, pos)` anchors at `pos`, and `^` only matches the real start of the string. | A HO-L3 (false refusal) |
| 4 | **Coverage is vocabulary, not intent.** Template patterns ("分析.*数据", "run.*analysis") are no longer part of the "known" spans: they stretch across half a sentence and hid an unknown method inside it. | B HB64 (MasterHands), HB69 |
| 5 | **The pipeline recommendation is a fallback, not an addition.** The `auto_analyze` template matched by "run … analysis" is dropped as soon as a module is detected. | B HB29 |
| 6 | **Bare "correlation".** An association word that no registered vocabulary covers is an unknown analysis; it is accepted only when a correlation-type template matched, not when the open-intent template did. | B HB69 (and HB12 class) |
| 7 | **Weak abbreviations and statistics notation** (FDR, SES, UVA, fold change, VIP, P value, Benjamini-Hochberg) are not names of analyses. | B HB28, HB43, HB67, HB11 (false refusals) |
| 8 | **The query's own omics scope applies to template steps.** "Species richness" keeps only the microbiome member of a both-layer template; "差异代谢物" keeps only the metabolome member. Pathway enrichment is exempt: it takes the features of either layer. | B HB03, HB10, HB15; exemption after HB13 (false refusal) |
| 9 | **An explicitly named method outranks purpose phrases.** A module reached only through "beta diversity", "sequencing depth", a bare "pathway" or "降维" is dropped and disclosed when the request names a method. The generic "which taxa are associated with X" pipeline yields to a named cross-omics correlation. | B HB04, HB23, HB41, HB75, HB67, HB17 |
| 10 | **Vocabulary from the registry contract.** Cross-omics correlation in other words (a correlation word with one microbiome word and one metabolite word); envfit ("correlate the principal coordinates with …"); strain analysis means strain-level profiling, not any "strain"; rarefying is a normalization method (the rarefaction module draws curves); two-word keywords bounded so they cannot span a sentence; "taxa and metabolites" without an association word is not a correlation request. | B HB17, HB42, HB21, HB73, HB31, HB67 |

Narrowings made after the first version of the input-contract guard refused
legitimate requests: network deconvolution is not mass-spectra deconvolution
(HB57); a tree named as input is served and the phylogenetic module discloses its
simulated dendrogram (HB72); an annotated OTU table is an input (HB84); "to identify
metabolites of interest" on a volcano plot is not identification (HB11).

## Measured, then withdrawn

| Change | Why withdrawn |
|---|---|
| Let an explicitly named sibling survive `_SPECIFIC_OVERRIDES` ("PCoA and t-SNE", "OPLS-DA … select differential metabolites") | Contradicts the development conventions: development 44/46, two named-method-dominance tests fail |
| "regression model controlling for covariates" → MaAsLin-type module | Fires on "alpha diversity … adjusting for" and "regress coordinates on", where the response is not taxon abundance (HB40, HB42) |
| `strain-level` look-ahead variant | Conflicted with the fixed parity probes |

## State at freeze (2026-12-14)

| Set | Relation to iteration 2 | Exact | Refusals | Macro-F1 |
|---|---|---|---|---|
| Development (46 + 4) | tuned on it | 46/46 | 4/4 | 1.000 |
| Parity probes (204) | probes fixed before inspection | 201/204 | — | — |
| A (18 + 5) | repair source of iteration 1 | 14/18 | 5/5 | 0.926 |
| B (40 + 46) | **source of iteration 2** (in-distribution) | 31/40 | 41/46 | 0.875 |

Backend test suite on the frozen candidate: 972 passed, 1 skipped.

## Remaining failures on A and B, classified by the author

**Disagreement between the frozen reference and the registry** (the planner follows
the registry; the reference is not edited):

- HO-M2: "Rarefy the table …" — the reference names the rarefaction module; the
  registry lists rarefaction among the normalization methods and the rarefaction
  module draws curves.
- HO-L1: Faith's PD — the reference puts it under alpha diversity; the registry
  places the Faith's-PD analogue in the UniFrac module.
- HO-L6: pathway enrichment of differential metabolites — reference names chemical
  class enrichment.
- HB05, HB15: in a two-omics session that names no layer, a both-layer answer.
- HB09, HB42: the reference omits a method the request names (PLS-DA; regressions).
- HB75: Bray-Curtis — the platform computes it inside the ordination module.
- HB81: Venn diagram versus UpSet plot. HB51: ICC of a questionnaire. HB59:
  comparison of two sequencing methods. HB12: correlation within one omics layer.

**Planner limitation, not solved:**

- HO-M7: a named specific method still supersedes a marker module the request
  names as well (see withdrawn change above).
- HB31: "variable importance in projection" not recognised as PLS-DA.
- HB39, HB60: association of diversity or composition with non-omics variables.
- HB43: the generic association pipeline is planned where a covariate-adjusted
  association model is asked for.
- HB67: a named statistical test for two layers should give marker discovery.
