# Round 11 synthesis (written before implementing the items it lists)

- **Reports** `archive/review_2026-12-17_nature-reviewer-round11_R1.md` (Accept; two non-blocking notes), `…_R2.md` (accept after minor revision; no Major; 3 minors), `…_R3.md` (minor revision; 1 Major, 5 minors)
- **Date** 2026-12-17
- **State when written** The measurements have been stable for four rounds; every statistic again reproduces under independent recomputation, and Reviewer 1 recommends acceptance outright. What remains: one obscuring collision in a supplementary figure that never had a generator (the recorded blind spot), a nondeterministic tie-break in the Fig 5 generator, and small documentation exactness items.

## Items to implement

1. **R3-M1 (SuppFig 2 panel c).** The supplementary figures are static assets with no generator; R3's extended audit found the panel-c y-label overprinting the title's "(benchmark item H01)". Fix by writing a real generator, `figures/src/make_suppfig2_development_v1.py`, from the frozen development-benchmark evidence (items.json, rule_final.json, llm_only_glm47.json, cost.json), routed through `v5_common.save()` so it inherits the collision guard; the shipped formats regenerate from it and the "no generator" provenance note retires for this figure. Supplementary Figure 1 stays a static asset (clean, and its mediation evidence is outside this regeneration's scope) — recorded, not silently dropped.
2. **R2-m4 (Fig 5 determinism).** Panels d/e sort schemas by descending probe count with ties broken by set iteration order; add the schema name as a stable secondary key.
3. **R2-m5 / R3-m1 (PAPER_OUTPUTS).** The Figures-section bullet still attributing the supplementary figures to retired script names is corrected (SuppFig 2 -> the new generator; SuppFig 1 -> static asset); the step table's main-figures row is numbered 7 so the step-10 cross-reference ("runs steps 1…9 first") resolves.
4. **R2-m6 (token classes).** The four G/H first runs (198,500–308,255 tokens) fall in neither named class although inside the quoted band: drop "of 13–14 December" so the scored-first-run class covers every set (its band already does), keeping the repeats/regression clause for the 552k–602k runs.
5. **R3-m2 (Fig4d CSV scope).** The language-model rows are emitted over the panel's own G,H scope (the rule rows keep E–H), so the panel's LM cells sit in one file.
6. **R3-m4 (record prose).** The gated list gains the promised fourteenth item (publishers' full texts under sources/ in the public evidence repository — a redistribution decision for the authors); the shipped list and the archive records then agree at U1–U14.
7. **R1's note.** The allow-list generator prunes stale contexts as well as stale tokens.
8. R3-m3 (1.37 pt canvas tightness on Fig 4c's first x-label line) and R3-m5 (text grazed by markers, outside any text guard) are recorded as cosmetic; no change.

## After implementation

Rebuild the chain, regenerate all figures including the new supplementary generator, re-run `check_claims.py`, rebuild DOCX and package, append the implementation record, commit and push. Round 12 reviews; convergence on Major 0 and Minor ≤ 5, all handled — then the Chinese round report and the delivered gated list.

## Implementation record (2026-12-17)

`check_claims.py` 19 of 19; package rebuilt (47 files); every figure, including the new supplementary generator, renders under the collision guard.

1. **R3-M1** — `figures/src/make_suppfig2_development_v1.py` written: Supplementary Figure 2 now generates from the frozen development-benchmark evidence (`items.json`, `rule_final.json`, `llm_only_glm47.json`, `cost.json`) through `v5_common.save()`, inheriting the collision guard; the guard iterated the layout to clean (the static asset's panel-c collision is gone by construction, not by patching). Production on the development benchmark made no model call and agreed item for item, so the generator states that and reuses the rule rows. Supplementary Figure 1 remains a static asset (clean under R3's ink audit; its mediation evidence is outside this regeneration's scope) — the PAPER_OUTPUTS provenance now says exactly that, retiring the retired-script attribution.
2. **R2-m4** — Fig 5's schema sorts carry a stable secondary key; renders verified byte-identical under `PYTHONHASHSEED` 5 and 9.
3. **R2-m5 / R3-m1** — PAPER_OUTPUTS: the supplementary-figures bullet names the new generator and the static asset honestly; the step table's figures row is step 7, the unnumbered row is gone, and the step-10 cross-reference resolves.
4. **R2-m6** — "the scored first-run set sessions used between 103,000 and 360,000 tokens" (the G/H first runs, 198,500–308,255, are inside the band and in the class); the repeats/regression clause still names the prompt-v1 cells of B, D and E.
5. **R3-m2** — `Fig4d_rescoring.csv`: rule rows over E–H, language-model rows over the panel's own G,H (all four variants; e.g. first 29/32, 73/77; minus-debatable 14/14, 69/70), so the panel's LM cells sit in one file.
6. **R3-m4** — the gated list gains U14 (publishers' full texts under `sources/` in the public evidence repository — a redistribution decision for the authors); the shipped list and the archive records now agree at U1–U14.
7. **R1's note** — the allow-list generator prunes stale contexts as well as stale tokens.
8. R3-m3 (1.37 pt canvas tightness, complete in every format) and R3-m5 (labels grazed by markers, outside any text guard) recorded as cosmetic; no change made.
