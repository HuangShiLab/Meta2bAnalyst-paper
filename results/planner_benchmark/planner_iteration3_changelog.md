# Planner iteration 3: change log and provenance

Iteration 2 was measured once on the blind set C (pre-registered): 7/12 exact,
16/23 refusals, macro-F1 0.681 against 7/12, 15/23, 0.639 for iteration 1. Set C
was then read by mechanism to write iteration 3. Every change below names the
set-C item that exposed it. Set D was authored blind while iteration 3 was
written; its delivery report contained no item content.

Build: `iteration3_patches/patch8.py`, applied to the iteration-2 planner
(`879badb762df…`) → `dc776d572279…`.

## Mechanisms

| # | Mechanism | Exposed by |
|---|---|---|
| 1 | **The reads pipeline itself** is out of contract: merging paired-end reads, quality filtering, raw/clean/effective tags, clustering sequences into OTUs (English and Chinese, including the QIIME/DADA2/UPARSE vocabulary). | HC28 (FLASH merging), HC29 (质控 / raw tags), HC31 (effective tags, 操作分类单元) |
| 2 | **A method that cannot run in this session is not replaced.** When the session filter drops a module the request *named* (gradient boosting exists only inside the cross-omics module), and the rest of the plan consists of modules reached only through class words ("机器学习" → random forest), the planner refuses and names the method, its data need and the module it declined to substitute. | HC04 (LightGBM) |
| 3 | **An unavailable method next to another unknown analysis** is refused: neither can be delivered. | HC14 (LEfSe + subnetwork selection) |
| 4 | **Procedures no module implements** (ANOVA, MANOVA, ANCOVA, chi-square, keystone species, subnetworks) are not dropped silently when every recognised module was reached only generically. A named test that a module runs (Kruskal–Wallis in the marker modules) is still served. | HC17 (ANOVA on alpha diversity), HC15 (Zi/Pi keystone taxa) |
| 5 | **Rarefying in other words** (discard singletons, resample to an even depth, subsample) is a normalization request. | HC10 |
| 6 | **A distance named as the parameter of a test** ("Bray-Curtis … ANOSIM") is not an ordination request; a named ordination keeps it. | HC19 |
| 7 | **Differential features as the input of a correlation** ("差异代谢物之间的相关性") are not a marker-discovery request unless a discovery verb asks for them. | HC26 |

## Measured state

| Set | Relation to iteration 3 | Exact | Refusals | Macro-F1 |
|---|---|---|---|---|
| Development (46 + 4) | tuned on it | 46/46 | 4/4 | 1.000 |
| Parity probes (204) | fixed before inspection | 201/204 | — | — |
| A (18 + 5) | not derived from A | 14/18 | 5/5 | 0.926 |
| B (40 + 46) | not derived from B in this iteration | 32/40 | 42/46 | 0.883 |
| C (12 + 23) | **repair source** (in-distribution) | 10/12 | 23/23 | 0.833 |
| D | blind | see `heldout_d_preregistration.md` | | |

Backend test suite on the frozen candidate: 981 passed, 1 skipped
(36 mechanism tests in `test_planner_heldout_mechanisms.py`).

## Set-C failures left, classified by the author

- HC11: the request names LEfSe (not implemented); the planner refuses rather
  than substituting the marker module. The reference names the marker module
  because it shares a statistic; the authors treat the refusal as the designed
  behaviour. From set D on, the reference rule states this explicitly.
- HC20: the reference names the Mantel module, which needs two omics layers, in
  a microbiome-only session; the planner refuses because the data are absent.
  The authors treat the refusal as correct with respect to the registry.
