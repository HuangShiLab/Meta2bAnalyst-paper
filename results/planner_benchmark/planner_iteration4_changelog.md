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
| A (18 + 5) | not derived from A | 14/18 | 5/5 | 0.926 |
| B (40 + 46) | not derived from B in this iteration | 33/40 | 42/46 | 0.908 |
| C (12 + 23) | not derived from C in this iteration | 10/12 | 23/23 | 0.833 |
| D (18 + 58) | **repair source** (in-distribution) | 18/18 | 47/58 | 1.000 |
| E | blind | see `heldout_e_preregistration.md` | | |

Backend test suite on the frozen candidate: 993 passed, 1 skipped
(48 mechanism tests).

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
