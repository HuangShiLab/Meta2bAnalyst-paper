# Round-6 mock review: synthesis

Three mutually blind reviewers (R1 novelty/significance, R2 methods/statistics,
R3 reproducibility), reports frozen in review_2026-12-16_nature-reviewer-round6_R{1,2,3}.md
(commit 7de8bc9). All three recommend major revision. The convergent finding:
the frozen evidence chain reconciles (all 56–72 Table 1 cells, the paired
bootstrap, the registered readings, the repeats with per-run models, probes,
coverage, replay, own-data, relabel statistics all reproduce), but the prose
was not regenerated when sets G and H were added, so pooled sentences name the
wrong populations.

## Agreements

1. **Prose-pool errors (R1-M1 = R2-M1 = R3-M1, blocking).** Fix by rewriting
   every pooled sentence from the frozen JSON with the member sets named
   beside the pool; label the pooled E–H reading post hoc per R5; extend
   check_claims to verify pool–numerator–denominator consistency.
2. **Strict-vs-qualified sequence (R2-M3 = R3-M2, blocking).** Derive
   `repair_strict` from `strict_blind_pool`, not the wide pool; replace the
   "28 of 104"/"14 of 69" sentences with the current wide values (31/106,
   21/87) or drop them; re-derive the exact-planning deltas in the same
   paragraph from the current strict pools.
3. **R2 under the second labels (R1-M2 = R2-M5).** Report in the main text
   that the registered R2 reading flips to failure-to-transfer on G, H and
   pooled under the second labels (while R1 survives), and qualify the
   abstract's "ordering unchanged" sentence accordingly.
4. **Cross-model cells in Table 1 (R2-M6 = R3-M3).** Mark the v1 cells on
   B/D/E as GLM-5.3 in the table and note the failed 14 Dec sessions and their
   16 Dec re-runs; investigate the anomalous ledger session for one v1-on-F
   run (failed, 0 tokens, files present) and disclose the resolution.
5. **Scoping (R1-M3 = R1-M4).** Restore the one-model-family qualifier to the
   abstract; restrict "a planner of another kind did not need repair" to one
   family, one catalogue, 32 blind supported requests; keep the second-family
   recommendation as a limit and a user-gated item.
6. **Presentation (R3-M4 = R3-M5).** Fix the six wrong panel citations, cite
   the uncited panels, renumber the source-data CSVs to the five-figure order
   and add Fig 3 source data; refresh the cover letter numbers; correct the
   Methods' SHA/commit confusion; refresh README and PAPER_OUTPUTS; add a
   Reporting Summary.
7. **Record (R1-M5, R2-M4, R2 minors).** Re-run the timeline so the GitHub
   push record covers the G/H items, the pre-registration and the llmv1
   freeze; name the query-writing session and its inputs in Methods; align
   SM2 with heldout_validation.json; fix the Limits sentence on repeat
   structure; address the smaller minors item by item.

## Implementation order

(1) paper_numbers repair_strict fix and full-chain recompute; (2) manuscript
pool rewrite with member sets named and post hoc labels; (3) R2-v2 reporting;
(4) Table 1 model marks; (5) figures citations and source data; (6) cover
letter, Methods, README, PAPER_OUTPUTS, Reporting Summary; (7) check_claims
pool checks; (8) rebuild, commit, push; (9) round 7 review.

An implementation record will be appended here after the work.
