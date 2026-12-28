"""Table 1 of the manuscript (v9): the four plan sources compared.

Every cell that carries a number does so through a {{N:...}} placeholder, which
scripts/build_manuscript.py fills from results/paper_numbers.json after this
table is inserted; the properties that are not numbers are stated from the
software's documented behaviour (Methods, Plan sources) and from where the
manuscript reports each source's evaluation.

Usage:  python3 scripts/make_table_plan_sources.py
Writes results/table1_plan_sources.md.
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

HEADER = ("| Plan source | Starts from | Language model | Deterministic | Bound to the user's data | "
          "Evaluated in this paper | Result |")
RULE = "|---|---|---|---|---|---|---|"

ROWS = [
    "| Natural-language planner | A sentence (Chinese or English) | Consulted only when the rules return a plain clarification | "
    "Yes (rule component; a version is its source plus the registry) | Steps pruned against the session's files; roles bound by name, then by role "
    "| Blind, run-once request sets (Fig. 5) | Revisions transferred unevenly: {{N:every.base.exact}} to {{N:every.it4.exact}} of {{N:every.n_plan}} "
    "supported requests planned exactly and {{N:every.base.refusals}} to {{N:every.it4.refusals}} of {{N:every.n_refusal}} refused on the sets blind to every version; "
    "the release commit's planner file matched the last revision on all but one of {{N:sets.items}} requests (run after the evaluations) |",
    "| Paper-to-plan | A paper's Methods section | One recorded generation per plan, by the model and registry of its day (the audited plans: an earlier model, "
    "2026-11-06, a 66-module registry); the interface names both with every plan | No | Entities named in the paper's vocabulary and "
    "bound at execution, each with the tier that resolved it | Four papers: coverage audit, replay, own-data comparison (Fig. 4) | Plans execute; "
    "{{N:coverage.same}} of {{N:coverage.n}} audited analyses planned with the paper's parameters (plans of 2026-11-06, not regenerated) |",
    "| Playbooks | A study design or a written protocol | No | Yes | Roles bound to the metadata at instantiation; a role that cannot be bound "
    "stops instantiation | Replayed through the real executor as fixtures; protocol steps in the acceptance matrix | {{N:v9.playbooks.n}} playbooks, "
    "{{N:v9.playbooks.n_protocol}} of them the eight-step multi-omics protocol |",
    "| Workflow Builder | The user's sketch on a canvas | No | Yes | Parameters set by hand; every step validated against the registry on save | "
    "Round trip: save, load, three runs per playbook (Fig. 3) | Plan identical after save and load in {{N:v9.builder.plans_identical_after_round_trip}} "
    "of {{N:v9.builder.round_trips_executed}} playbooks; outcomes and statistics identical (one session, cohort, image and host) |",
]

TEXT = "\n".join([HEADER, RULE, *ROWS]) + "\n\n"


def main() -> int:
    out = ROOT / "results" / "table1_plan_sources.md"
    out.write_text(TEXT)
    print("wrote", out.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
