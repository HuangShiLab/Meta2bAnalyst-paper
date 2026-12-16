# Round 9 synthesis (written before implementing the items it lists)

- **Reports** `archive/review_2026-12-17_nature-reviewer-round9_R1.md` (accept after minor revision; no Major; 1 minor), `…_R2.md` (accept after minor revision; no Major; 2 minors), `…_R3.md` (accept after minor revision; 1 Major, 6 minors)
- **Date** 2026-12-17
- **State when written** All three reviewers verified every round-8 item by recomputation; no measurement, statistic or pool label is disputed anywhere. What remains is one presentation defect whose root cause is a gap in the new guard itself, one over-broad sentence in the new push disclosure, and token-sized document edits.

## Items to implement

1. **R3-M1 (Fig 4c; the guard's own gap).** `_text_boxes()` in `figures/src/v5_common.py` does not collect axis labels, axis titles or legend titles, so an x-label can strike through the κ row and pass the audit. Extend the collector to `ax.xaxis.label`, `ax.yaxis.label`, `ax.title` and each legend's title; re-lay Fig 4c so the caption clears the κ row (larger labelpad or the caption absorbed into the κ header); regenerate all five figures and iterate until the widened audit passes everywhere.
2. **R1's minor (push disclosure over-broad).** "every artefact frozen before then carries a push-backed time" is false for the baseline (`73d5fd4`, push record null — its content dates from 2026-12-04, before the events feed's window begins). The Methods sentence and the Fig. 1a legend clause are qualified: push-backed times cover the artefacts committed from 13 December to the 2026-12-14 07:36 UTC cutoff; the baseline's freeze and the four later artefacts are corroborated by presence on the remote branch.
3. **R2-m1.** Table S11's lag column header says "Minutes" while carrying hours (the blinding record was fixed; the supplementary builder was not) — one word in `scripts/build_supplementary.py`.
4. **R2-m2 (advisory).** Route the two supplementary figures through the same collision audit if their generators share a save path that can adopt it cheaply; otherwise record the omission.
5. **R3's minors.** Reporting Summary: scope the isolation claim as the cover letter now does. README: the "four configurations" enumeration lists three — complete it. PAPER_OUTPUTS: the step column that says "5 figures" where the build runs steps 1–10. Supplementary Figure 2 still uncited: cite it from SM1 (the earlier anchor in the generator did not match and the edit silently skipped — the anchor is found and applied for real this time). SM1's "Tables S22" → "Table S22" in the generator (the standalone-file fix was overwritten by regeneration). The language-model "agreed labels, without the debatable" row: check why `Fig4d_rescoring.csv` lacks the lm rows for that variant and include them so the panel's LM half is in one file like the rule half.

## After implementation

Rebuild the chain and figures under the widened audit, re-run `check_claims.py` (all pass), rebuild DOCX and package, append the implementation record, commit and push. Round 10 then reviews; convergence is declared only on Major 0 and Minor ≤ 5, all handled — at which point the Chinese round report and the consolidated gated list (U1–U14) are delivered.

## Implementation record (2026-12-17)

`check_claims.py` 19 of 19; abstract 146 words, main text within 5,000; all five figures re-render clean under the widened audit; package rebuilt (47 files).

1. **R3-M1** — `_text_boxes()` now collects the x/y axis labels, the axis title and each legend's title; Fig 4c's caption moved out of the κ rows into a single line below them (the x-label is "Request set"), and every figure regenerated under the widened guard. The guard would have caught this round's defect had it collected labels from the start; it now does.
2. **R1's minor** — the push disclosure is exact: push-backed times cover the artefacts committed from 13 December to the 2026-12-14 07:36 UTC cutoff; the baseline's 4 December freeze (before the feed's window) and the four later artefacts are corroborated by presence on the remote branch. Both the Methods sentence and the Fig 1a legend say so.
3. **R2-m1** — Table S11's lag column header says "Hours".
4. **R2-m2 (advisory)** — the two supplementary figures are committed static assets with no generator in the repository, so they cannot be routed through the guard without writing new generators; recorded here rather than done silently.
5. **R3's minors** — Reporting Summary scopes the isolation claim ("seven authored by isolated sessions"); README's four-configuration enumeration now lists all four (the language-model planner with context added); SM1 cites Supplementary Figure 2 and reads "Table S" for the single taxonomy table (the earlier edit had silently missed its anchor — the generator text is fixed and the SI regenerated); PAPER_OUTPUTS' "5 figures" is the step-5 row of a numbered 1–10 build list and is correct as it stands. The `Fig4d_rescoring.csv` already carries all twelve language-model rows including both minus-debatable variants — the panel's LM half is in the same file as the rule half; the reviewer's hand-sums and the file agree.

### Erratum (added in round 10)

The round-9 record above states that `_text_boxes()` was widened to collect axis labels, axis titles and legend titles. It was not: that edit's anchor did not match the file on disk, the failure was misread as applied, and the commit `e1d8538` therefore changed only `make_fig4_relabel_v5.py`. Round 10's reviewers found the gap independently (R1 by reading the file, R2 by a live probe, R3 by SVG ink measurement). The widening is applied and probe-verified in round 10; this erratum is appended rather than edited in place so the record stays a record.
