"""Export Table 1 (module library) from the frozen registry dump.

Input : results/module_registry_dump.json  (66 modules, re-dumped from
         backend/app/agent/module_registry.py on 2026-12-05)
        results/module_service_map.json  (executor dispatch targets and
         implementation class, extracted from the software repo)
Output: results/table1_modules.md  (markdown, manuscript-ready)
        results/table1_modules.tex (LaTeX longtable)

Columns: module, description (first sentences, never truncated
mid-sentence), required inputs, implementation provenance
(R package via bridge / Python re-implementation / native).
Run from the repository root:  python3 scripts/export_table1.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DUMP = ROOT / "results" / "module_registry_dump.json"
SMAP = ROOT / "results" / "module_service_map.json"

CATEGORY_LABELS = {
    "preprocessing": "Preprocessing and data quality",
    "individual_omics": "Individual-omics analysis",
    "marker": "Differential abundance and marker discovery",
    "integration": "Multi-omics integration and causal analysis",
    "visualization": "Visualization and reporting",
}
CATEGORY_ORDER = list(CATEGORY_LABELS)

PROV_LABELS = {
    "R": "R package (bridge)",
    "PY": "Python re-implementation",
    "NATIVE": "Native",
}
# Modules whose descriptions name an external method and are implemented
# in pure Python (from the service map, class PY); modules absent from
# the map (e.g. validators, report generator, plots) are native.
_APPROX = {"metabolic_contribution": "Approximation (disclosed)"}


def _inputs(code: dict) -> str:
    req = [layer for layer, level in code.items() if level == "required"]
    return " + ".join(req) if req else "any"


def _desc(spec: dict) -> str:
    """First sentence(s) of the description, no mid-sentence cuts."""
    text = spec["description"].replace("\n", " ").strip()
    # keep full sentences up to ~300 chars; cut only at a sentence end
    sentences, buf = [], ""
    for part in text.replace("; ", ".; ").split(". "):
        candidate = (buf + ". " + part).strip() if buf else part
        if sentences and len(candidate) > 300:
            break
        buf = candidate
        sentences.append(part)
    out = (". ".join(sentences)).rstrip(".") + "."
    return out


def main() -> None:
    data = json.loads(DUMP.read_text())
    smap = json.loads(SMAP.read_text())
    modules = data["modules"]
    assert data["n_modules"] == len(modules)

    md = [
        f"**Table 1. The Meta2bAnalyst module library (n = {len(modules)}).**",
        "Every module carries a typed registry specification (inputs, "
        "parameter schema, outputs, statistical constraints) that drives "
        "planning, validation, and the interface; a module is plannable "
        "only when both its specification and executor binding exist. "
        "Implementation provenance distinguishes modules that invoke the "
        "original R package through the subprocess bridge from pure-Python "
        "re-implementations of named methods and native implementations.",
        "",
    ]
    tex = [
        "\\begin{longtable}{p{3.0cm}p{8.6cm}p{2.0cm}p{2.2cm}}",
        "\\caption{The Meta2bAnalyst module library (n = %d).}\\\\"
        % len(modules),
        "\\toprule",
        "Module & Description & Required inputs & Implementation \\\\",
        "\\midrule",
        "\\endfirsthead",
    ]
    counts = {}
    for cat in CATEGORY_ORDER:
        in_cat = {n: m for n, m in modules.items() if m["category"] == cat}
        if not in_cat:
            continue
        md.append(f"**{CATEGORY_LABELS[cat]}** ({len(in_cat)})")
        md.append("")
        md.append("| Module | Description | Required inputs | Implementation |")
        md.append("|---|---|---|---|")
        tex.append(
            "\\multicolumn{4}{l}{\\textit{%s} (%d)}\\\\\\midrule\n"
            % (CATEGORY_LABELS[cat], len(in_cat)))
        for name, spec in in_cat.items():
            desc = _desc(spec)
            inputs = _inputs(spec["input_requirements"])
            prov = _APPROX.get(name) or PROV_LABELS.get(
                smap.get(name, {}).get("class", "NATIVE"), "Native")
            counts[prov] = counts.get(prov, 0) + 1
            md.append(f"| `{name}` | {desc} | {inputs} | {prov} |")
            tex.append(
                "\\texttt{%s} & %s & %s & %s \\\\\n"
                % (name.replace("_", "\\_"),
                   desc.replace("&", "\\&").replace("%", "\\%"),
                   inputs, prov.replace("&", "\\&")))
        md.append("")
        tex.append("\\midrule\n")
    md.append(
        "*Full specifications (parameter schemas and statistical "
        "constraints for every module) are distributed with the source "
        "(`backend/app/agent/module_registry.py`); the frozen dump and the "
        "executor dispatch map used here are `results/"
        "module_registry_dump.json` and `results/module_service_map.json`.*")
    tex += ["\\bottomrule", "\\end{longtable}"]

    (ROOT / "results" / "table1_modules.md").write_text("\n".join(md))
    (ROOT / "results" / "table1_modules.tex").write_text("\n".join(tex))
    print(f"table1: {len(modules)} modules -> "
          "results/table1_modules.md / .tex")
    for cat in CATEGORY_ORDER:
        n = sum(1 for m in modules.values() if m["category"] == cat)
        print(f"  {CATEGORY_LABELS[cat]}: {n}")
    print("  provenance:", counts)


if __name__ == "__main__":
    main()
