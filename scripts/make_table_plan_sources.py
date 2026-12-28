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
    "| Blind, run-once request sets over a registry of {{N:v9.registry_at_freeze}} modules (Fig. 5) | Revisions transferred unevenly: {{N:every.base.exact}} to {{N:every.it4.exact}} of {{N:every.n_plan}} "
    "supported requests planned exactly and {{N:every.base.refusals}} to {{N:every.it4.refusals}} of {{N:every.n_refusal}} refused on the sets blind to every version; "
    "gains of a similar size under the second labels ({{N:relabel.v2_every.base.v2.exact}} to {{N:relabel.v2_every.it4.v2.exact}} of {{N:relabel.v2_every.it4.v2.n_plan}} and {{N:relabel.v2_every.base.v2.refusals}} to {{N:relabel.v2_every.it4.v2.refusals}} of {{N:relabel.v2_every.it4.v2.n_refusal}}; Table S{{T:transfer_v2}}); the release planner matched the last revision on all but one of {{N:sets.items}} requests (run after the evaluations; the production configuration was simulated, not run) |",
    "| Paper-to-plan | A paper's Methods section | One recorded generation per plan, by the model and registry of its day (the audited plans: three captured on 2026-11-06 from an earlier model "
    "and one frozen on 2026-11-12 with its generating model not recorded, under a registry of {{N:v9.registry_at_capture}} modules); the interface names both with every plan | No | Entities named in the paper's vocabulary and "
    "bound at execution, each with the tier that resolved it | Four papers: coverage audit, replay, own-data comparison (Fig. 4) | Plans execute; "
    "{{N:coverage.same}} of {{N:coverage.n}} analyses planned with the paper's parameters under the first enumeration and {{N:coverage.alt_same}} of {{N:coverage.alt_n}} under a second, the analyses enumerated and the verdicts written by model sessions and audited by no person (plans not regenerated) |",
    "| Playbooks | A study design or a written protocol | No | Yes | Roles bound to the metadata at instantiation; a role that cannot be bound "
    "stops instantiation | Replayed through the real executor as fixtures; protocol steps in the acceptance matrix | {{N:v9.playbooks.n}} playbooks, "
    "{{N:v9.playbooks.n_protocol}} of them the eight-step multi-omics protocol |",
    "| Workflow Builder | The user's sketch on a canvas | No | Yes | Parameters set by hand; every step validated against the registry on save | "
    "Round trip through the API path: save, load, three runs per playbook (Fig. 3) | Plan identical after save and load in {{N:v9.builder.plans_identical_after_round_trip}} "
    "of {{N:v9.builder.round_trips_executed}} playbooks, in one session, cohort, image and host, where outcomes and statistics were identical too; the same round trip once on a hosted x86 runner: "
    "{{N:v9.x86.plans_identical}} of {{N:v9.x86.playbooks_tried}} playbooks identical there as well |",
]

TEXT = "\n".join([HEADER, RULE, *ROWS]) + "\n\n"


def main() -> int:
    out = ROOT / "results" / "table1_plan_sources.md"
    out.write_text(TEXT)
    print("wrote", out.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
