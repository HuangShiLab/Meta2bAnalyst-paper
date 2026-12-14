# Story-line decision record — round 16 (2026-12-14, final for v4)

Gate: Stage 1 of the analyze→write→review→optimize loop, target Nature Methods.
Input state: manuscript v3.3; held-out sets A–E measured on five frozen planner
versions; iteration 4 frozen as the last iteration; set E measured blind.

## Decision

**Candidate B of round 15 was right in direction and is now the paper**: the
platform is the resource, the blind evaluation is the methodological payload.
Round 15 still hoped that "repair by mechanism" would transfer. It did not:

| Iteration | Written from | Gain on its repair source | Gain on the next blind set |
|---|---|---|---|
| 1 (item by item) | A | +40 points (3/5 → 5/5) | +2 (B) |
| 2 (by mechanism) | B | +35 (25/46 → 41/46) | +4 (C) |
| 3 (by mechanism) | C | +30 (16/23 → 23/23) | +2 (D) |
| 4 (by mechanism) | D | +21 (35/58 → 47/58) | 0 (E) |

Set E, blind for all five versions: refusals 34 → 40 → 46 → 46 → 46 of 55;
exact 4 → 2 → 6 → 6 → 5 of 15. The shipped planner, blind: 46/55 and 5/15.

## What the paper claims, and what it does not

Claims:
1. A registry–executor contract with 66 modules; three plan sources through one
   deterministic reliability layer; honest-failure execution (49/60 steps).
2. On the development benchmark the rule planner is exact with zero LLM calls;
   a context-blind single model over-plans (macro-F1 0.874).
3. Under a pre-registered blind protocol, repairs to the planner did not
   transfer: in-distribution gains of 21–40 points became 0–4 points blind.
4. The protocol (freeze and hash, author blind, pre-register, run once, report
   both numbers) is cheap and should be standard for analysis agents.

Does not claim: that the planner is accurate on unseen papers; that the LLM
fallback helps or hurts on held-out requests (not measured; provider balance
exhausted); that blind sets authored by LLM agent sessions equal expert-authored
sets; numerical equivalence with published statistics.

## Structure (Nature Methods Article)

- Abstract 146 words, unreferenced, ends with the blind numbers.
- Introduction (588 words): reuse problem → tools and agents → three LLM
  failure modes → platform → the evaluation and its uncomfortable result.
- Results (2,323 words), eight subheadings; the blind evaluation is the
  longest section; "What the shipped planner still gets wrong" is its own
  section.
- Discussion (808 words, no subheadings): the lesson, two consequences
  (refusal is the safer failure; the interface matters), limits.
- Methods (2,879 words) incl. blinding record and use-of-LLM statement.
- 37 references. Display items: Fig. 1 architecture, Fig. 2 planner
  evaluation, Fig. 3 validation, Table 1 held-out comparison, Table 2
  playbooks (5 of 6 allowed). Mediation and development-benchmark figures move
  to Supplementary Figs. 1–2.

## Corrections made while writing v4

- Set A is in-distribution for iterations 2–4 (they inherit iteration 1's
  set-A repairs); the comparison table had marked it blind.
- The format audit's frozen record covers seven families, not nine; the text
  now says which, and how the other two are covered.
- Stale browser tests (five upload-page flows) were rewritten for the current
  interface; the suite is 60/61 against the deployed stack, the one failure
  needing the exhausted LLM endpoint.

## Verification

`scripts/check_claims.py`: 107 recomputations from frozen files, 0 failures,
no `needs_recompute` item; 6 user-gated items listed in `results/claim_evidence_matrix.json`.
