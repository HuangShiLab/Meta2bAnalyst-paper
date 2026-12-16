# Round 13 synthesis (written before implementing the items it lists)

- **Reports** `archive/review_2026-12-17_nature-reviewer-round13_R1.md` (accept after minor revision; 0 Major; 1 minor), `…_R2.md` (Accept; 0 Major; 0 minor; 3 cosmetic observations), `…_R3.md` (accept after minor revision; 0 Major; 2 minors)
- **Date** 2026-12-17
- **State when written** The round is Major-free across all three reviewers; R2 accepts outright with nothing listed. The remaining items are three small engineering exactness fixes plus two cosmetic observations.

## Items to implement

1. **R3-m1 / R1's minor** — `package()` builds the supplementary tables before refreshing the session ledger, so Table S47 lags by the reviewer sessions (93 vs 96). Reorder: the ledger regenerates first, then the supplementary tables; rebuild.
2. **R3-m2** — `save()` collects per-format dpi into `kw` but never passes it to `savefig`: every raster in `figures/submission/` ships at the canvas default, contradicting the docstring and PAPER_OUTPUTS' "600 dpi" row (package TIFFs were unaffected — rebuilt from vector PDFs). Pass the dpi; re-render; verify the PNGs/TIFFs report 300/600 dpi.
3. **R2's observations (closed, cosmetic)** — Table S17 gains a one-line note that the plan endpoint's per-paper denominator drops the one paper with no routed requests (G:P4), so "Papers 16" sits beside a triplet summing 15; the use-cap sessions' token cells render as dashes, matching the tool-uses treatment, instead of "0 (0) / 0".
4. **U1** stays gated (funding), as ever.

## Convergence

On completion of the above, the loop's condition is met for the first time: a full review round (13) with Major = 0 and Minor ≤ 5 (three, all handled). The Chinese round report and the consolidated gated list U1–U14 are delivered with the final commit.

## Implementation record and convergence declaration (2026-12-17)

`check_claims.py` 19 of 19; all six figures re-rendered clean under the guard; package rebuilt (47 files, 11 MB).

1. **R3-m1 / R1's minor** — `package()` now regenerates the session ledger before the supplementary tables; the shipped Table S47 holds the same 99 rows as the shipped ledger (the round-13 reviewer sessions included, as sessions of this study).
2. **R3-m2** — `save()` passes the per-format dpi to `savefig`: every `figures/submission/` raster now reports 300 dpi (PNG) and 600 dpi (TIFF), as the docstring and PAPER_OUTPUTS always claimed. Verified on the regenerated files.
3. **R2's observations** — Table S17 carries the one-line note (the Papers column counts papers with at least one request of the row's kind; G:P4 has no routed requests); the use-cap sessions' token cells render as dashes, matching the tool-uses treatment.
4. **U1** remains gated.

**Convergence.** Round 13 is the first full round with Major = 0 from all three reviewers and Minor ≤ 5 (three, all handled above; R2 accepted outright with nothing listed). The governing loop's condition — 分析→写作→审稿→优化 until a full review round with Major=0 and Minor≤5 all handled, no needs_recompute, every number traceable to frozen JSON or verified literature, storyline/figures/text self-consistent — is met as of this commit. The Chinese round report and the consolidated gated list U1–U14 are delivered to the authors with this build.
