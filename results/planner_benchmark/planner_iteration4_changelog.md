# Planner iteration 4: change log and provenance

Iteration 3 was measured once on the blind set D (pre-registered): 9/18 exact,
35/58 refusals, macro-F1 0.537, against 5/18, 30/58 for the baseline. Set D was
then read by mechanism to write iteration 4. Set E was authored blind while
iteration 4 was written; its delivery report contained counts only.

Build: `iteration4_patches/patch9.py` … `patch12.py`, applied in that order to
the iteration-3 planner (`dc776d572279…`) → `60646d33181c…`.

## Mechanisms

| # | Mechanism | Exposed by |
|---|---|---|
| 1 | **The input contract was too wide where it met the table.** "原始测序计数" and "测序 reads" are quantities of an abundance table; only the reads themselves are out of contract. Read-level control was completed: excluding samples on read output, pooling merged reads, read preprocessing (primer tags, low-quality sequences), separating reads by variable region, abundances computed from mapping hits. | HD14, HD61 (false refusals); HD03, HD06, HD23, HD60 (missed) |
| 2 | **Normalization in the registry's own words.** CLR, ILR, TSS, CSS, TMM, log1p, log10, Pareto, z-score, quantile, centred log-ratio, molar proportion, pseudo-count, square-root and log transformation, and a conversion *to* relative abundance when the request says it converts. | HD02, HD14, HD61, HD75 (false refusals) |
| 3 | **An acronym with a digit suffix names data like its stem** (ITS1 like ITS). | HD61 |
| 4 | **"DMI" binds only next to a microbiome or individuality word**: dry-matter intake is not the degree-of-microbial-individuality module. | HD01, HD19, HD20 |
| 5 | **The marker module's own test named for taxa or metabolites** (Wilcoxon, Mann–Whitney, rank-sum) routes to the marker module — unless the test is on a diversity index ("ASV richness"). | HD15 |
| 6 | **"Calculate the power"** and **OTU/ASV as microbiome words** (a both-layer template then keeps the microbiome member). | HD43; HD18 |
| 7 | **Ordinary statistics on variables that are not omics features** (clinical outcomes, phenotypes, feed intake): an inferential procedure with no omics quantity and no module named in the request is refused. | HD01, HD45–HD48, HD72 |
| 8 | **Feature filtering is not a module.** The platform starts from a filtered table; requests to exclude OTUs or taxa by a threshold are refused with that reason. | HD11, HD62 |
| 9 | **An incidental phrase is the analysis when the text says so** ("进行 Bray-Curtis 相似性分析"), and a heatmap named only inside a purpose clause ("为了在热图中展示") is not requested. 抽平 / 抽稀 are rarefying. | HD16, HD52 |
| 10 | **Word boundaries next to Chinese characters.** `"\b"` does not fire before a CJK character, so "CLR转换" and "做PCA分析" did not count as naming a module; the ASCII-only boundaries the keywords already received are now applied to the name tables, and a boundary that closes a group is written out (the import-time normaliser turns `"\b("` into a look-behind). | found while writing 5 |

## Measured state

| Set | Relation to iteration 4 | Exact | Refusals | Macro-F1 |
|---|---|---|---|---|
| Development (46 + 4) | tuned on it | 46/46 | 4/4 | 1.000 |
| Parity probes (204) | fixed before inspection | 201/204 | — | — |
| A (18 + 5) | repaired in iteration 1, inherited | 14/18 | 5/5 | 0.926 |
| B (40 + 46) | repaired in iteration 2, inherited | 33/40 | 42/46 | 0.908 |
| C (12 + 23) | repaired in iteration 3, inherited | 10/12 | 23/23 | 0.833 |
| D (18 + 58) | **repair source** | 18/18 | 47/58 | 1.000 |
| E (15 + 55) | **blind** (pre-registered) | 5/15 | 46/55 | 0.496 |

Backend test suite on the frozen candidate: 993 passed, 1 skipped
(48 mechanism tests).

## Set E: the blind result (2026-12-14, one run, `E_it4`)

Pre-registered endpoints (`heldout_e_preregistration.md`): refusals correct of
55, iteration 4 against iteration 3; exact module sets of 15, with at most one
routed item lost.

| Version | Exact (95% CI) | Macro-F1 | Refusals (95% CI) |
|---|---|---|---|
| Baseline | 4/15 (0.11–0.52) | 0.429 | 34/55 (0.49–0.73) |
| Iteration 1 | 2/15 (0.04–0.38) | 0.385 | 40/55 (0.60–0.82) |
| Iteration 2 | 6/15 (0.20–0.64) | 0.518 | 46/55 (0.72–0.91) |
| Iteration 3 | 6/15 (0.20–0.64) | 0.518 | 46/55 (0.72–0.91) |
| Iteration 4 | 5/15 (0.15–0.58) | 0.496 | 46/55 (0.72–0.91) |

Rule mode and production mode (LLM endpoint disabled) agree on all 70 items
for all five versions.

**Reading as pre-specified: iteration 4 did not transfer to set E.** Refusal
correctness is unchanged (46/55 against 46/55) and one routed item is lost
(HE57). The same iteration raised its repair source, set D, by 21 points
(35/58 to 47/58). This is the last iteration: 46/55 and 5/15 are the final
blind numbers of the planner shipped with the platform.

## Set-E failures of iteration 4 (19 of 70), by the planner's own account

`heldout_E_it4_failure_reasons.json` (read-only; `scripts/heldout_failure_reasons.py`).

| Kind | Items | What the planner returned |
|---|---|---|
| A template where one analysis was asked | 6 routed (HE32, HE39, HE40, HE54, HE55, HE57) | "Diversity analysis of the microbiome data" and "scale and normalise the metabolomics data" in a two-omics session return the nine-module template; PCA returns marker discovery plus PCA; a heatmap returns association plus heatmap; DIABLO returns DIABLO plus a marker module or `envfit` |
| Nearest module for an unlisted tool or an ordinary statistic | 5 to refuse (HE02, HE12, HE23, HE45, HE67) | CD-HIT → `strain_analyzer`; two-way ANOVA across batches → `batch_correction`; MetScape / IPA → `pathway_kegg`; regression over time → temporal template; removing short reads → default pipeline |
| Scaffolding-only plan, no refusal flag | 4 to refuse (HE42, HE48, HE50, HE56) | a filtering, normalizing or imputing word makes the planner plan only scaffolding (`normalization`, `imputation`) without `clarification_needed` |
| Guard misfire: a supported request refused | 2 routed (HE22, HE53) | log transformation "for the ANOVA" → ordinary-statistics refusal; Spearman correlation between genera and metabolite features → named-but-unmapped refusal |
| Plain clarification | 2 routed (HE08, HE43) | Welch's t-test on relative abundance (reference `aldex2`), fold changes with Bonferroni (reference `metabolome_marker`): no `unavailable_methods`, so in production these two would be handed to the LLM fallback, which was not measured |

None of these was repaired: a repair written from set E would end the blind
estimate of the shipped planner.

## Set-D failures left (11), classified by the author

All are refusal items still answered with a plan; the planned module computes a
quantity the sentence mentions:

- tests on diversity indices (HD19, HD20, HD55, HD67): the planner computes alpha
  diversity; set B's author scored the same kind of request as alpha diversity.
- correlations or regressions between omics-derived quantities or taxa and
  non-omics variables (HD21, HD56, HD66, HD68): the planner names the nearest
  association module.
- named tools absent from the catalogue next to a registered analysis
  (HD42 StrainPhlAn, HD50 engraftment, HD53 ratio-based enterotype): the planner
  plans the registered analysis and discloses the unknown name.
