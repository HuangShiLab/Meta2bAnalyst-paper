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
    "| Natural-language planner | A sentence (Chinese or English) | Consulted only when the rules return a plain clarification (one with no named unavailable method and no missing data) | "
    "Yes (rule component; a version is its source plus the registry) | Steps pruned against the session's files; roles bound by name, then by role "
    "| Blind, run-once request sets over a registry of {{N:v9.registry_at_freeze}} modules (Fig. 5) | Revisions transferred unevenly: on the sets blind to every version, {{N:every.base.exact}} to {{N:every.it4.exact}} of {{N:every.n_plan}} "
    "supported requests planned exactly and {{N:every.base.refusals}} to {{N:every.it4.refusals}} of {{N:every.n_refusal}} refused (gains of a similar size under the second labels, Table S{{T:transfer_v2}}); the release planner, run after the evaluations, matched the last revision on all but one of {{N:sets.items}} requests |",
    "| Paper-to-plan | A paper's Methods section | One recorded generation per plan, by the model and registry of its day (the audited plans: three captured on 2026-11-06 from an earlier model "
    "and one frozen on 2026-11-12 with its generating model not recorded, under a registry of {{N:v9.registry_at_capture}} modules); the interface names both with every plan | No | Entities named in the paper's vocabulary and "
    "bound at execution, each with the tier that resolved it | Four papers: coverage audit, replay, own-data comparison (Fig. 4) | Plans execute; the paper's parameters kept for "
    "{{N:coverage.bounds.both_matched_and_marked}} to {{N:coverage.bounds.marked_by_either_session}} analyses of {{N:coverage.alt_n}} to {{N:coverage.n}}, as two model sessions enumerated them; the verdicts are model sessions', audited by no person; the plans are those captured on those dates |",
    "| Playbooks | A study design or a written protocol | No | Yes | Roles bound to the metadata at instantiation; a role that cannot be bound "
    "stops instantiation | Replayed through the real executor as fixtures; protocol steps in the acceptance matrix | {{N:v9.playbooks.n}} playbooks, "
    "{{N:v9.playbooks.n_protocol}} of them the eight-step multi-omics protocol |",
    "| Workflow Builder | The user's sketch on a canvas | No | Yes | Parameters set by hand; every step validated against the registry on save | "
    "Round trip through the API path: save, load, three runs per playbook (Fig. 3a, b), and through the page's own controls on plans drawn on the canvas (Fig. 3c) | "
    "Playbook plans identical after save and load through the API in {{N:v9.builder.plans_identical_after_round_trip}} of {{N:v9.builder.round_trips_executed}} playbooks, in one session, cohort, image and host, "
    "outcomes and statistics too; with the same result on a hosted x86 runner; {{N:v9.canvas.n_identity|w}} plans drawn on the canvas identical after the page's own save and load, "
    "and their two runs identical in {{N:v9.canvas.n_statistics_identical|w}} of {{N:v9.canvas.n_statistics_compared|w}} completed steps' statistics |",
]

TEXT = "\n".join([HEADER, RULE, *ROWS]) + "\n\n"


def main() -> int:
    out = ROOT / "results" / "table1_plan_sources.md"
    out.write_text(TEXT)
    print("wrote", out.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
