# Story-line decision record — round 15 (2026-12-13)

Gate: Stage 1 of the analyze→write→review→optimize loop, target Nature Methods.
Input state: manuscript v3.x (audit-hardened), held-out benchmark executed this round.

## Candidate A — "Two pillars: acquisition + reliability" (current v3.x framing)
Lead with the platform: 66 modules, three plan sources, reliability layer.
- NM fit: weak-to-moderate. Reads as a resource/software announcement; the methodological
  novelty (honest-failure semantics, guarded reconciliation, registry contract) sits mid-paper.
  NM reviewers ask "what is the *method*?" Differentiation vs QIIME 2/Galaxy/MicrobiomeAnalyst
  is real but framed as feature comparison, not method contribution.
- Fatal interaction with the new held-out evidence: the headline "production answers every
  item exactly" is a development-set statement; held-out macro-F1 ≈ 0.69 makes a
  perfection-framed platform story untenable.

## Candidate B — "Trustworthy LLM data-analysis agents require a deterministic reliability layer" (method-first)
Lead with the three LLM failure modes (vocabulary mismatch → silent wrong-variable analysis;
non-determinism → unauditability; context-blindness → fabricated plans for absent data),
then present the layer: typed registry → guarded reconciliation cascade → one-shot safe
repairs → loud refusal + refusal finality → honest-failure semantics. Meta2bAnalyst becomes
the instance; paper2agent and playbooks are the generality proof (three plan sources, one
contract). The held-out result is not a liability but the paper's central honest datum:
deterministic rule routing trades generalization for auditability — perfect on the
development set, ~0.69 macro-F1 on paper-derived held-out requests — so the layer's value
claim is reframed from "makes planning perfect" to "bounds what an agent can silently get
wrong and makes every failure attributable". Confidence-gated LLM routing is specified as
future work with an explicit two-held-out protocol (patching on this set would destroy it).
- NM fit: strong — method + broadly interesting + self-critical quantification.
- Risk: requires honest re-framing of the abstract and a new held-out table; the four-paper
  execution evidence becomes validation rather than headline.

## Candidate C — "paper2agent: reproducing published analyses on new data"
Lead with reproduction: PDF → plan → execution on independent data, honest failure.
- NM fit: moderate. Reproducibility angle is attractive, but the strongest quantified
  evidence is planner-side; the four-paper execution is a failure-taxonomy study (49/60),
  which as a headline invites "is 82% good?" debates the paper cannot settle.

## Decision: Candidate B
Rationale: (1) only framing under which the held-out gap strengthens rather than weakens
the paper; (2) the reliability layer is the actual invention (three plan sources are
consumers of it); (3) NM methods-first convention; (4) broad interest beyond microbiomics
(any LLM analysis agent needs the layer).
Title direction: "A deterministic reliability layer bounds what LLM analysis agents can
silently get wrong" (system name in subtitle/abstract).

## Consequences for Stage 2 (writing)
1. Retitle; rewrite abstract around failure modes → layer → guarantees → held-out honesty.
2. New Results subsection + table: development vs held-out × {rule, production, llm-only}
   with the 9-defect taxonomy (recorded, not patched — protocol frozen in the runner).
3. Restructure: reliability layer promoted ahead of acquisition paths; paper2agent/playbooks
   become "the layer under three plan sources".
4. Limitations rewritten around the generalization boundary; two-held-out protocol for
   confidence-gated routing specified as the concrete next step.
5. Fig 1c two-pillar panel re-labeled: pillar 1 = plan sources, pillar 2 = reliability layer
   (the method).
