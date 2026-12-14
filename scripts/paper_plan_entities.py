"""Every metadata entity the four frozen paper plans name, with the tier it
received and the outcome of its step, from the recorded replay.

Reads results/paper_plan_provenance/<plan>@<dataset>.json (written by
scripts/paper_plan_provenance.py through the live API) and the fixtures. For
each step and each column-naming or level parameter the plan generated:

- the value as generated;
- the tier: ``exact`` (the value is a column of the dataset), or the method the
  executor recorded (``column_normalized``, ``column_synonym``, ``column_subset``,
  ``column_fuzzy``, ``column_snap``, ``level_normalized``, ``formula_first_term``),
  or ``unresolved`` (no correction recorded and the value is not a column: the
  module then ran with its own default, or the step failed);
- the outcome of the step.

The parameter lists are those of the executor at the shipped commit
(``_COLUMN_PARAMS``, ``_COLUMN_LIST_PARAMS``; level parameters
``reference_group``).

Usage:  python3 scripts/paper_plan_entities.py
Writes results/paper_plan_provenance/entities_table.json and .md
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PP = ROOT / "results" / "paper_plan_provenance"
COLUMN_PARAMS = ("group_column", "subject_column", "time_column", "site_column", "batch_column", "strata_column",
                 "size_column", "source_column", "target_column", "outcome_column", "outcome", "treatment_column")
LIST_PARAMS = ("fixed_effects", "covariates", "biological_covariates", "covariate_columns", "random_effects")
LEVEL_PARAMS = ("reference_group",)
SCAFFOLD = {"data_validator", "report_generator"}


def main() -> None:
    rows, totals = [], {}
    for f in sorted(PP.glob("*@*.json")):
        if "permanova_corrected" in f.name:
            continue
        d = json.loads(f.read_text())
        columns = set((d.get("metadata") or {}).get("columns") or [])
        key = f"{d['plan']}@{d['dataset']}"
        t = totals.setdefault(key, {"steps": 0, "entities": 0, "exact": 0, "synonym": 0, "normalized": 0, "other_tier": 0, "unresolved": 0, "default_level": 0})
        for s in d["steps"]:
            if s["module"] in SCAFFOLD:
                continue
            t["steps"] += 1
            params = s.get("params_as_generated") or {}
            corrs = s.get("param_corrections") or []
            touched = []
            for c in corrs:
                p = c.get("parameter")
                kind = c.get("kind") or ""
                if p in COLUMN_PARAMS + LIST_PARAMS + LEVEL_PARAMS or kind in ("formula_first_term", "default_reference"):
                    touched.append((p, c.get("from"), c.get("to"), kind))
            named = [p for p in list(params) if p in COLUMN_PARAMS + LIST_PARAMS + LEVEL_PARAMS]
            for p, frm, to, kind in touched:
                if p not in named:
                    named.append(p)
            for p in named:
                value = params.get(p)
                corr = next((c for c in touched if c[0] == p), None)
                if corr:
                    kind = corr[3]
                    if kind == "column_synonym" or (kind == "column_snap" and str(corr[1]).lower() not in {str(x).lower() for x in columns} and corr[2] is not None and str(corr[2]).lower() != str(corr[1]).lower()):
                        tier = "synonym"
                    elif kind in ("column_normalized", "level_normalized"):
                        tier = "normalized"
                    else:
                        tier = kind
                else:
                    vals = value if isinstance(value, list) else [value]
                    if all(isinstance(v, str) and v in columns for v in vals if v is not None) and any(v is not None for v in vals):
                        tier = "exact"
                    elif p in LEVEL_PARAMS and value is None:
                        tier = "default level"
                    else:
                        tier = "unresolved"
                t["entities"] += 1
                if tier == "exact": t["exact"] += 1
                elif tier == "synonym": t["synonym"] += 1
                elif tier == "normalized": t["normalized"] += 1
                elif tier == "default level": t["default_level"] += 1
                elif tier == "unresolved": t["unresolved"] += 1
                else: t["other_tier"] += 1
                rows.append({"run": key, "step": s["id"], "module": s["module"], "parameter": p, "value_as_generated": value,
                             "value_after": (corr[2] if corr else value), "tier": tier, "step_outcome": s["outcome"]})
    (PP / "entities_table.json").write_text(json.dumps({"rows": rows, "totals": totals}, ensure_ascii=False, indent=1))
    md = ["# Metadata entities named by the four frozen paper plans, and what each became", "",
          "From the recorded replay (`scripts/paper_plan_provenance.py`, 2026-12-14, live API). Scaffolding steps are not counted.", "",
          "| run | analysis steps | entities named | exact | role synonym | name normalized | level defaulted | unresolved | other |",
          "|---|---|---|---|---|---|---|---|---|"]
    for k, t in totals.items():
        md.append(f"| {k} | {t['steps']} | {t['entities']} | {t['exact']} | {t['synonym']} | {t['normalized']} | {t['default_level']} | {t['unresolved']} | {t['other_tier']} |")
    md += ["", "An unresolved entity means the module ran with its own default for that parameter or the step failed; see the step outcome in `entities_table.json`.", "",
           "| run | step | parameter | as generated | after the executor | tier | step outcome |", "|---|---|---|---|---|---|---|"]
    for r in rows:
        md.append(f"| {r['run']} | {r['step']} | {r['parameter']} | `{json.dumps(r['value_as_generated'], ensure_ascii=False)}` | `{json.dumps(r['value_after'], ensure_ascii=False)}` | {r['tier']} | {r['step_outcome']} |")
    (PP / "entities_table.md").write_text("\n".join(md) + "\n")
    print("\n".join(md[:8]))
    print(len(rows), "entities")


if __name__ == "__main__":
    main()
