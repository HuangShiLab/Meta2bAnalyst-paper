# Round 7 synthesis (written before implementing the items it lists)

- **Reports** `archive/review_2026-12-17_nature-reviewer-round7_R1.md` (minor revision), `…_R2.md` (minor revision), `…_R3.md` (accept after minor revision)
- **Date** 2026-12-17
- **State when written** R1's and R3's items were implemented and pushed before R2's report was read (commits `81d5349`, `8f0e765`, `edb8460`; 19 of 19 checks). R2 reviewed the build as it stood before the first of those commits, so one of its Major items (R2-M1) targets a sentence that commit had already fixed; this is verified against the current build below, not assumed.

## Verdicts

| Reviewer | Verdict |
|---|---|
| R1 | minor revision |
| R2 | minor revision (2 Major, 10 minor) |
| R3 | accept after minor revision |

No reviewer asks for a new measurement. Every item is reporting, labelling or wording.

## Already implemented (part 1, before R2's report arrived)

R1 and R3 items plus the round-6 leftovers they carried: the last two-set label in the Discussion opening (the sentence R2-M1 quotes — the current build reads "on the four sets blind to every version, a post hoc pool", with the four-set placeholders `paired.base_it4`); the six uncited panels cited; the qualified-cells sentence stating which cells the wide pools add; the disputed-requests sentence carrying its own minus-disputed numbers; the source-data residuals (Fig1b registry name, Fig4b debatable panel, Fig3c header/rows); the query-writing session named in the Methods with its inputs; README and PAPER_OUTPUTS refreshed; the claim checker's pool-mismatch check; the package rebuilt.

## Items R2 raises that part 1 did not cover, and what will be done

1. **R2-M1** (Discussion pool label) — verify the current numbered file; harmonize the Discussion's rounding with the Introduction (+14/+17, not 14.5/17.1).
2. **R2-M2** (the set-F pre-registration's pooled E+F reading is unreported and uncomputed) — this is the substantive item. The registered reading 1 of `heldout_f_preregistration.md` fixes a pooled estimate over sets E and F ("the two sets blind to every version" when it was written) with Wilson intervals and a percentile interval from 4,000 bootstrap resamples of the eight papers. It will be computed, not described: a new pooled entry in `transfer_analysis.json` (`preregistered.first["E+F|base>it4"]`, marked as an estimate, with the Wilson and paper-bootstrap intervals, and the same entry under `v2`), a paired E+F analysis beside the existing per-set ones, `paper_numbers.json` keys under `ef_reg`, one Results sentence reporting 28 of 51 exact and 83 of 110 refused with its intervals, and one line for reading 4's second-label re-read (the transfer verdict on F still holds and the model-versus-shipped direction still reproduces, from `preregistered.v2` and `cells.v2`). The Methods sentence "applied verbatim to the cell it was written for" then becomes true of this reading too.
3. **R2-m1** — name the two qualified cells as iteration 2 on set C and iteration 3 on set D in the Results prose and the Fig. 1a caption; state that iteration 1's set-B cell is in-distribution because its hash is recorded only with its run.
4. **R2-m2** — replace "26 minutes at most" with the four actual hash-to-carrying-commit gaps (43.2, 9.7, 6.8, 34.1 minutes), derived into `paper_numbers.json` from `blinding_timeline.json`; "two and a half hours" in the Discussion tightened to two hours (the four freezes span 97.5 minutes).
5. **R2-m3** — swap the subject of the set-F overlap sentence's second clause ("the model fails none of the rule planner's exact plans and two of its correct refusals").
6. **R2-m4** — add the set-G and set-H quote-verification counts (42 of 42, 67 of 67) to the Methods sentence; Fig. 1a caption dates 13–14 December → 13–16 December.
7. **R2-m5** — add a Methods paragraph for the user-error probes (construction, one run per planner, acceptance conventions per kind, scoring, post hoc status); record the model of each probe run in the evidence files, derived from the session ledger.
8. **R2-m6** — Fig. 3d legend states the actual repeat coverage (the generic prompt on E, F, G and H, the repaired prompt on F, G and H); the Results spread sentence says the spread is as wide as the pooled refusal effect and larger than the pooled exact effect of zero.
9. **R2-m7** — the debatable-exclusion sentence reports the model exact on all four non-debatable plan items of set E (14 of 15 on the full set).
10. **R2-m8** — Wilson intervals for the four transfer percentages (31 of 106, 20 of 79, 1 of 40, 2 of 39) in the Results; one clause noting the H-level R1 verdict's refusal interval touches zero (+10 points, 0.0 to 23.1, from `paired.H_only_base_it4`). The abstract stays at its 150-word limit and keeps point values; the intervals sit where the percentages are defined.
11. **R2-m9** — one main-text sentence on the null uniformity deviations (differential prevalence 9.5% of runs with any rejection at 0.05; class enrichment conservative), and the Methods sentence no longer says the main text "does not discuss" the check.
12. **R2-m10** — regenerate and prune the typed-numeral allowlist against the current build; "S1–S48" (drop the `|p1` that printed 48.0); scope the token sentence to scored first-run sessions with the repeat-session maximum stated; state the both-modes re-run scope (sets B to F, all five versions, 25 cells); give the era split beside the eight-set model totals (111 exact and 224 refusals under GLM-5.4 on sets A to F, 29 and 73 under GLM-5.3 on G and H).

## Word budget

The main text sits at exactly 5,000 words and the abstract at 150; every Results/Discussion addition above is paid for by cuts in the same sections (the model-family limit sentence that the Limits paragraph already carries, rhetorical tails, duplicated qualifiers). Methods additions are outside the counted range.

## After implementation

Rebuild the chain, re-run the audit and `check_claims.py` (all checks must pass), rebuild the submission package, append the implementation record to this file, commit and push. Round 7 then stands at Major 0 once R2-M1/M2 are verified fixed; per the governing loop a round-8 review confirms it before convergence is declared.

## Implementation record (2026-12-17, after the items above)

Verified and implemented in one pass; `check_claims.py` 19 of 19, abstract 150 words, main text 4,999, package rebuilt (47 files).

1. **R2-M1** — the current build's Discussion opening already read "on the four sets blind to every version, a post hoc pool" (commit `81d5349`, before R2's report was read); the rounding is now harmonized with the Introduction (`|+d`: +14 and +17 points). The same commit had already fixed the intro's four-set sentence.
2. **R2-M2** — computed, not described. `scripts/heldout_transfer_analysis.py` gained the registered E+F entry (`preregistered.first["E+F|base>it4"]`, marked "registered estimate; no transfer verdict was registered for this pool", with Wilson and 4,000-resample eight-paper percentile intervals, under `first` and `v2`) and a paired E+F analysis ("E and F only": exact +15.7 points, +2.9 to +28.6; refusals +17.3, +10.9 to +25.0). `paper_numbers.json` carries it as `ef_reg`. The Results now report: 28 of 51 exact (Wilson 41–68%; over papers 33–68) and 83 of 110 refused (67–82%; over papers 67–83), plus the second-label re-read — neither registered F reading changes (the transfer verdict holds and the model-versus-shipped direction reproduces; the pooled estimate becomes 26 of 47 and 82 of 108). The Methods sentence "applied verbatim" is now true of this reading.
3. **R2-m1** — the Results and the Fig. 1a caption name the two qualified cells as iteration 2 on set C and iteration 3 on set D (freezes recorded only in the same commits as their sets' items); iteration 1's set-B cell is stated to be in-distribution. The Limits paragraph's copy of the old wrong pairing ("one because a freeze is recorded only with its run") — which R2 had not listed — was fixed the same way. The wide-pool sensitivity sentence already carried the correct it2-only change from part 1.
4. **R2-m2** — "26 minutes at most" replaced by the four hash-to-carrying-commit gaps (43.2, 9.7, 6.8, 34.1 minutes; new `timeline.hash_commit_gap_min`, derived from `blinding_timeline.json`); the Discussion's "two and a half hours" tightened to two hours (the four freezes span 97.5 minutes).
5. **R2-m3** — subject swapped: "the model, in turn, fails none of the rule planner's exact plans and two of its correct refusals."
6. **R2-m4** — quote counts "42 of 42 and 67 of 67" (G, H) added; Fig. 1a caption dates now 13–16 December 2026.
7. **R2-m5** — a Methods paragraph "**User-error probes.**" (construction, six kinds, one run per planner, acceptance conventions, scoring, post hoc status); `user_error_probes.json` and `user_error_probes_scores.json` carry a `run_models` block derived from the session ledger (build session GLM-5.3; LM run GLM-5.3; rule run deterministic in container m2b-c4).
8. **R2-m6** — Fig. 3d legend states the actual coverage (generic prompt on E, F, G, H; repaired prompt on F, G, H); the Results sentence says the spread is as wide as the pooled refusal effect and larger than the exact effect of zero.
9. **R2-m7** — "the language-model planner is exact on 4 of 4 of them (14 of 15 on the full set)".
10. **R2-m8** — Wilson 95% intervals for the four transfer percentages in the Results (21–39, 17–36, 0–13, 1–17; new `repair_strict_wilson`); the R1-on-H verdict carries "inside its interval's noise (+10.0 points, +0.0 to +23.1)". The abstract stays at its 150-word limit with point values; the intervals sit where the percentages are defined.
11. **R2-m9** — one main-text sentence: both null p-value distributions deviate from uniformity (differential prevalence 9.5% of runs with a rejection; class enrichment conservative, 2.0% at 0.05); the Methods sentence no longer claims the main text does not discuss the check.
12. **R2-m10** — allowlist regenerated with a prune step (18 stale tokens removed, among them the 28/104 and 14/69 entries; the generator now drops tokens the current build no longer contains); "S1–S48" (the `|p1` that printed 48.0 removed); the token sentence scoped to scored first-run set sessions (103,000–360,000) with the repeat and regression maximum stated (602,000; derived 602,133); the correction paragraph states "The 25 cells of sets B to F, all five versions, were then run in both modes"; the eight-set model totals carry the era split (111 exact and 224 refusals under GLM-5.4 on sets A to F; 29 and 73 under GLM-5.3 on G and H; derived from `RUN_MODELS.json`).

Word budget paid inside Introduction–Discussion: the model-family limit sentence that the Limits paragraph carries in full, the E/F cell counts duplicated by Table 1, the probe-kind enumeration now in Methods, a Results/Methods duplicate module-provenance breakdown, rhetorical tails, and the replay sentence duplicated by the reliability paragraph. Nothing a reviewer verified as evidence was removed.

Round 7 now stands at Major 0 and every minor handled; a round-8 review confirms before convergence is declared.
