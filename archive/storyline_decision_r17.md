# Story-line decision record — round 17 (2026-12-28, for v9)

Gate: Stage 1 of the analyze→write→review→optimize loop. Target journal: *Nature Methods*
Article (the authors' alternative: *Nucleic Acids Research*). Input: manuscript v8 (2026-12-17,
benchmark-transfer story line), software repository at 37bf4ad plus the fixes and additions of
28 December (uncommitted when this record was written; the commit is recorded in the evidence files).

The authors' instruction (28 December 2026): update the paper; write to the requirements of *NAR*
or *Nature Methods*; distinguish the platform from ordinary platforms; foreground the innovative
functions—Paper2Agent (the paper-to-plan route), Workflow Builder and the like.

Journal pages could not be fetched on 28 December (nature.com returned 403/503, OUP 403). The
structural limits applied are the ones already encoded in `scripts/check_claims.py` from the
previous rounds: abstract ≤150 words unreferenced, main text (Introduction to Discussion) ≤5,000
words, ≤50 references, ≤6 display items. The record states this so a later round can re-check.

## Decision

**v9 is a resource paper: the platform, its four plan sources, one reliability layer, and what
was measured about each.** The blind evaluation of the rule planner stays, as one Results section
and in full in the Supplementary Information, because it is the only evidence the paper has on
whether plans are right, and because its result—repairs transfer unevenly; a language model with
session context plans at the same level without repair; paper-derived plans execute but do not
reconstruct on data that are not the paper's—is what justifies the design the paper now foregrounds:
plans are shown, with every correction, before anything runs.

What changed since v8, and what is new evidence:

| Since v8 (registry of 66 at commit d9a2199) | Evidence in v9 |
|---|---|
| Registry of eighty modules; eight-step multi-omics protocol playbooks; fidelity record per module | `results/v9/module_registry_dump.json` |
| Workflow Builder: plans saved, listed and loaded as data through `/workflows` | round trip = plan bit for bit; three runs per playbook (`results/v9/workflow_builder_equivalence.json`) |
| Acceptance matrix on nine demo datasets, three of them public landmark studies | `results/v9/sample_data_matrix.json` |
| Determinism: seeded PCA, single-thread reductions, strict-JSON event stream | `test_deterministic.py`, `test_sse_json.py`; full suite counts |
| Multi-user isolation of sessions, workflows, agent endpoints and the MCP server | `test_session_access_guard.py`, `test_api_workflows.py`, `test_mcp_server_auth.py`; two end-to-end specs |

## Claims, and what the paper does not claim

Claims (each tied to a frozen file):
1. One typed registry; four plan sources—natural-language requests, a paper's Methods (paper-to-plan),
   study-type and protocol playbooks, the Workflow Builder—whose plans all pass through one executor
   layer that reconciles a plan with the data, repairs once, and stops with a cause.
2. The Workflow Builder round trip changes nothing that the engine reproduces: plans and layouts
   identical after save and load; outcomes and statistics identical across two identical runs and
   the round trip.
3. Every module completes or refuses with a reason on every bundled dataset; no crashes.
4. Paper-derived plans: coverage of the Methods sections and the own-data comparison (v8 numbers).
5. The rule planner under blind, run-once evaluation (v8 numbers); the language-model planner with
   context on the same sets.
6. Deployment: accounts, per-user isolation, MCP access; test suites; demo datasets.

Does not claim: that the natural-language planner is accurate on unseen requests (it is not, and the
paper says so); that paper-derived plans reconstruct a paper on other data; numerical equivalence with
reference software for the modules without a fidelity record;
expert-authored benchmarks (every set was authored by agent sessions); that the model family of the
sessions is independent of the planner it evaluated.

## Structure (Nature Methods Article)

- Abstract ≤150 words: the platform, the four sources, one layer; the three numbers a reader should
  remember (round trip, matrix, blind evaluation).
- Introduction: menu-driven platforms and workflow environments; the gap between an analysis
  intention (a sentence, a Methods section, a protocol, a sketch) and an executable, honest workflow;
  Paper2Agent turns a paper into an agent, here a paper's Methods becomes a plan on new data; the
  four contributions; what was measured and the uncomfortable result stated up front.
- Results: (1) one registry, four plan sources, one layer; (2) the module library, its fidelity
  record and the acceptance matrix; (3) the Workflow Builder and determinism; (4) paper-derived
  plans; (5) the natural-language planner under blind evaluation; (6) deployment and access.
- Discussion: the design consequence (show the plan and its corrections; confirm before running;
  fail with a cause), what the builder buys (plans as portable, reviewable data), limits.
- Methods: v8 Methods retained for the evaluation; new Methods for the builder round trip, the
  acceptance matrix, the registry record, playbooks, accounts and MCP.
- Display items: Fig. 1 architecture and registry; Fig. 2 module library and acceptance matrix;
  Fig. 3 Workflow Builder round trip and determinism; Fig. 4 paper-derived plans (v5 Fig. 5);
  Fig. 5 blind evaluation (v5 Fig. 2); Table 1 plan sources compared. The v8 Table 1 (versions ×
  sets) and Figs. 3–4 move to the Supplementary Information.

## Kept from v8 unchanged

Every number of the blind evaluation and of the paper-derived plans; the blinding record and its
limits; the use-of-language-models statement; the items left to the authors
(`results/items_for_authors.json`).
