# Round 12 synthesis (written before implementing the items it lists)

- **Reports** `archive/review_2026-12-17_nature-reviewer-round12_R1.md` (minor revision; 1 Major, 6 minors), `…_R2.md` (Accept; no Major, no Minor), `…_R3.md` (minor revision; 1 Major)
- **Date** 2026-12-17
- **State when written** Reviewer 2 recommends acceptance outright with nothing listed; the two Majors are the same single defect — the collision guard never collected left- or right-anchored axis titles (`ax._left_title`/`_right_title`, while it collects `ax.title`), which is exactly how the regenerated Supplementary Figure 2 shipped with its panel-a title struck through by the legend's "F1 (solid)" row. Everything else is caption/chain/wording exactness.

## Items to implement

1. **The guard's last blind class.** `_text_boxes()` collects `ax.title`, `ax.xaxis.label`, `ax.yaxis.label`, legend entries and legend titles — but `set_title(loc="left")` writes `ax._left_title`, which no collector sees. Add the left- and right-title artists (probe first: a left title through a legend row must fail); regenerate all six figures; move Supplementary Figure 2's panel-a legend so the title clears under the widened guard.
2. **R1-m1 / R3** — the SM caption for Supplementary Figure 2 gains its fifth panel ("e, Summary …"), matching what the generator draws and the reviewer recomputed.
3. **R1-m2** — `package()`'s figure step runs `make_suppfig2_development_v1.py` beside the five main generators, and SM16's runnable-environment list names it, so "one command rebuilds and re-checks everything" is true again.
4. **R1-m3** — the SuppFig 2 source-data CSV gains the Production row (equal to the rule's by construction, which the CSV can now show).
5. **R1-m4** — the debatable sentence's antecedent made explicit: "exact on the four unflagged ones (14 of 15 on the full set)".
6. **R1-m5 (recorded, minimal action)** — Table S47 renders the six use-cap sessions' missing tool-use counts as "–" instead of the literal "None"; the failed repeat-2 session whose plan files are complete and used by the scored repeats is recorded here and in the ledger's own limit note territory — no data change, the discrepancy is disclosed not smoothed.
7. **R1-m6** — the funding placeholder stays gated (U1).
8. R3's cosmetic carries (canvas tightness, marker grazes) stay recorded as such.

## After implementation

Rebuild chain and all six figures under the widened guard, re-run `check_claims.py`, rebuild DOCX and package, append the implementation record, commit and push. Round 13 reviews; on Major 0 and Minor ≤ 5, all handled, convergence is declared and the Chinese round report and U1–U14 delivered.

## Implementation record (2026-12-17)

`check_claims.py` 19 of 19; all six figures regenerate clean under the guard with its last blind class closed.

1. **The Major (both R1 and R3, one defect).** `_text_boxes()` now collects `ax._left_title` and `ax._right_title` beside `ax.title` — probe-verified before rendering (a left title through a legend row fails; it had passed). Supplementary Figure 2's panel-a legend moved to two columns under a raised title; the title-through-legend strike is gone by construction. All five main figures re-rendered clean under the widened guard (their titles are loc="left" too — the class was unguarded for every figure; none of the five happened to collide).
2. **R1-m1** — the SM caption gains "e, Summary: exact plans and F1 per configuration, the single model's precision, and its refusal misses."
3. **R1-m2** — `package()`'s figure step runs `make_suppfig2_development_v1.py` beside the five main generators; SM16 names it (and marks Supplementary Figure 1 the static asset it is). "One command rebuilds and re-checks everything" is true again.
4. **R1-m3** — the SuppFig 2 source-data CSV carries the Production row, labelled as equal to the rule rows by construction.
5. **R1-m4** — "exact on the four unflagged ones (14 of 15 on the full set)": the antecedent is explicit.
6. **R1-m5** — Table S47 renders missing tool-use counts as "–"; the failed repeat-2 session with complete plan files stays as the ledger records it (the discrepancy between the ledger row and the disk files is disclosed here, not smoothed — no manuscript claim rests on that row's token count).
7. **R1-m6 / U1** — the funding placeholder remains gated.
8. R3's cosmetic carries stay cosmetic.
