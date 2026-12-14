"""Build what a reference-labelling session may see for the second labelling.

The first labels of the five held-out sets were written by four different
sessions under rules that were made explicit only before set D. This script
prepares a second, independent labelling under one written rule
(results/planner_benchmark/reference_adjudication/RULE.md). For every set it
writes

  results/planner_benchmark/reference_adjudication/set_<X>.input.json

holding, per item, the identifier, the language, the session's files and omics
layers, the request and the Methods sentence it was derived from. It carries
no first label, no reference module set, no refusal reason, no difficulty
tier and no planner output. It also writes the full module specifications as
readable text, from the registry dump.

Usage:  python3 scripts/reference_adjudication_pack.py
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PB = ROOT / "results" / "planner_benchmark"
OUT = PB / "reference_adjudication"
BANNED = ('"ref"', "expect_refusal", "refusal_reason", '"tier"', '"debrief"', "planner")


def specifications() -> str:
    dump = json.loads((ROOT / "results" / "module_registry_dump.json").read_text())
    modules = dump["modules"]
    mods = list(modules.values()) if isinstance(modules, dict) else modules
    order = {"preprocessing": 0, "individual_omics": 1, "integration": 2, "marker": 3, "visualization": 4}
    mods = sorted(mods, key=lambda m: (order.get(m["category"], 9), m["name"]))
    lines = [f"# Module specifications of the platform ({len(mods)} modules)", "",
             "One section per module: what it does, what it needs, its parameters, its outputs.", ""]
    for m in mods:
        lines += [f"## {m['name']} [{m['category']}]", "", m["description"], ""]
        req = m.get("input_requirements") or {}
        lines.append("Inputs: " + "; ".join(f"{k}: {v}" for k, v in req.items()))
        params = m.get("parameters") or {}
        if params:
            lines.append("Parameters:")
            for k, v in params.items():
                if isinstance(v, dict):
                    detail = ", ".join(f"{a}={b}" for a, b in v.items() if a != "type")
                    typ = f" ({v['type']})" if v.get("type") else ""
                    lines.append(f"- {k}{typ}: {detail}")
                else:
                    lines.append(f"- {k}: {v}")
        outs = m.get("output_spec") or {}
        if outs:
            lines.append("Outputs: " + "; ".join(f"{k} ({v})" for k, v in outs.items()))
        if m.get("constraints"):
            lines.append("Constraints: " + " | ".join(str(c) for c in m["constraints"]))
        if m.get("depends_on"):
            lines.append("Usually preceded by: " + ", ".join(m["depends_on"]))
        lines.append("")
    return "\n".join(lines)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    rule = OUT / "RULE.md"
    assert rule.exists(), rule
    spec = specifications()
    (OUT / "MODULE_SPECIFICATIONS.md").write_text(spec)
    meta = {"rule_file": rule.name, "rule_sha256": hashlib.sha256(rule.read_bytes()).hexdigest(),
            "specifications_file": "MODULE_SPECIFICATIONS.md",
            "specifications_sha256": hashlib.sha256(spec.encode()).hexdigest(),
            "registry_dump": "results/module_registry_dump.json",
            "registry_dump_sha256": hashlib.sha256((ROOT / "results" / "module_registry_dump.json").read_bytes()).hexdigest(),
            "sets": {}}
    for s in [x for x in "abcdefgh" if (PB / f"heldout_{x}_items.json").exists()]:
        d = json.loads((PB / f"heldout_{s}_items.json").read_text())
        requests = []
        for it in d["items"]:
            prov = it.get("provenance") or {}
            requests.append({
                "id": it["id"],
                "lang": it.get("lang"),
                "session": {"files": it["ctx"]["files"], "available_data": it["ctx"].get("available_data")},
                "request": it["query"],
                "source": {k: v for k, v in prov.items() if k in ("source", "paper", "quote", "section")},
            })
        payload = {"rule_file": rule.name, "requests": requests}
        out = OUT / f"set_{s.upper()}.input.json"
        out.write_text(json.dumps(payload, ensure_ascii=False, indent=1))
        text = out.read_text()
        for banned in BANNED:
            assert banned not in text, (out.name, banned)
        meta["sets"][s.upper()] = {"file": out.name, "n_items": len(requests),
                                   "sha256": hashlib.sha256(out.read_bytes()).hexdigest()}
    (OUT / "INPUT_MANIFEST.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1))
    print(json.dumps(meta, ensure_ascii=False, indent=1))
    print("specifications:", len(spec.splitlines()), "lines")


if __name__ == "__main__":
    main()
