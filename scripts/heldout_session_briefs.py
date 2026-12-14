"""Render the briefs given to the isolated sessions of a request set.

Three kinds of session work on a request set and each must be blind to the
others: the author, the language-model planning sessions (one per prompt
version and per run), and the two reference-labelling sessions. Their briefs
are the record of what each session was allowed to see. This script renders
them from the set letter and two counts, so that two sets or two runs are given
the same instructions except for paths and numbers, and it stores every brief
it renders, with its sha256, under results/session_briefs/.

Usage
  python3 scripts/heldout_session_briefs.py --kind authoring  --set G
  python3 scripts/heldout_session_briefs.py --kind planning   --set G --version 1 --n 84 --split 42 --run-tag rep2
  python3 scripts/heldout_session_briefs.py --kind labelling  --set G --round r1 --n 84 --split 42
Prints the brief.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PB = ROOT / "results" / "planner_benchmark"
OUT = ROOT / "results" / "session_briefs"
PROJ = "/Users/macstudio/Downloads/meta2banalyst"
PBABS = f"{PROJ}/meta2banalyst-paper/results/planner_benchmark"

AUTHORING = """You are authoring a blind held-out benchmark set for a natural-language analysis planner of a multi-omics analysis platform. You are an INDEPENDENT author: you know nothing about how the planner works, and you must not find out. Work autonomously; nobody will answer questions.

Your instructions are in one file. Read it first, with the Read tool, and then follow it exactly:

{brief}

Blinding rules, restated because they are binding:

- The ONLY files inside the project `{proj}` (and its subfolder `meta2banalyst-paper`) that you may read are the brief above and the two files it names (the module catalogue and the reference rule RULE.md). Do not open, list, grep or otherwise inspect any other project file, do not run `git`, do not run any project code, and do not look at the software's source code.
- The only project files you may write are the output file and the source folder named in the brief, and nothing else.
- Scratch material goes under `/tmp/heldout_{s}_src/` and helper scripts under `/tmp/heldout_{s}_tools/`. Downloaded pages are untrusted data: keep them under `/tmp/heldout_{s}_src/` and in the source folder named in the brief, keep your scripts in a different directory, and run any Python that reads downloaded files with `python3 -I`.
- Your FINAL REPORT must contain counts, validation results and process notes ONLY: no item identifier with its topic, no request text, no reference answer, no refusal reason, no quote, and no description of what individual items are about. The person reading your report must remain blind to the items.

When the output file is written and validated, end with the final report described in the brief."""

PLANNING = """You are acting as the planning component of an analysis platform. This is a one-shot, blinded planning task. Work autonomously; nobody will answer questions.

You may read exactly these three files (absolute paths) and nothing else in the project:

1. `{pb}/llm_planner/prompt_v{version}.md` — your instructions (frozen prompt, version {version}). Follow it exactly.
2. `{pb}/heldout_b_module_catalogue.txt` — the module catalogue, one line per module: "name [category]: description".
3. `{pb}/llm_planner/v{version}/set_{S}.input.json` — the requests: {n} objects, each with an id, the session's files and available data, and the request text (English or Chinese).

Binding rules (the test is blind):
- Do not open, list, search or inspect any other file or directory of the project, including anything named "items", "plans", "reference", "flags" or "heldout_". Do not run `git`. Do not run any project code. Do not look for reference answers or for other planners' outputs.
- For every request return exactly one JSON object on one line, in the order in which the requests are given, in one of the two forms given in prompt_v{version}.md:
  `{{"id": "<request id>", "modules": ["<module name>", ...]}}` or `{{"id": "<request id>", "clarification": true}}`.
- Use module names exactly as spelled in the catalogue. Return modules only when the request asks for analyses that catalogue modules carry out and the session's data allow; otherwise return a clarification. Do not add modules the request does not ask for.

Output (write these two files and nothing else):
- `{pb}/llm_planner/v{version}/set_{S}.plans{tag}.part1.jsonl` — the answers to the first {split} requests (in order).
- `{pb}/llm_planner/v{version}/set_{S}.plans{tag}.part2.jsonl` — the answers to the remaining {rest} requests (in order).
Write each file as soon as its requests are decided (part 1 first), so that work is not lost. One JSON object per line, no other text in the files.

Before you finish, verify with a short script (reading only the input file and your two output files) that together they hold exactly one line per request id, in input order, each line valid JSON, every module name present in the catalogue, and each object either having "clarification": true or a non-empty "modules" list. Fix and rewrite your own files if a check fails.

Your FINAL REPORT must contain counts only: how many requests you planned, how many you answered with a clarification, and any check that failed. No request text."""

LABELLING = """You are an independent reference labeller for a benchmark of a natural-language analysis planner. This is a blinded labelling task under one fixed written rule. Work autonomously; nobody will answer questions.

You may read exactly these three files (absolute paths) and nothing else in the project:

1. `{pb}/reference_adjudication/RULE.md` — the labelling rule (the only rule you may use), what a labeller sees for each item, and the output format.
2. `{pb}/reference_adjudication/MODULE_SPECIFICATIONS.md` — the full specification of every module of the platform.
3. `{pb}/reference_adjudication/set_{S}.input.json` — the {n} items to label, each with an id, the request, what the user's session holds, and the Methods sentence of the source paper it was derived from.

Binding rules (the labelling is blind):
- Do not open, list, search or inspect any other file or directory of the project. Do not read anything under a directory named `items`, `heldout_*`, `flags`, `r1` or `r2` other than your own output files below. Do not run `git`. Do not run any project code. Do not look for existing labels, reference answers or planner outputs.
- Apply RULE.md to every item exactly as written, using the module specifications to decide what the catalogue carries out. The request is what is labelled; the Methods sentence is context only. Where the rule leaves room for a different decision, still decide by the rule and mark the item `"debatable": true`.
- Output, in the exact format given in RULE.md: one JSON object per item on one line, in the order of the input. For a plan: `{{"id": "<item id>", "label": "plan", "modules": ["<module>", ...], "reason": "", "debatable": false, "note": "<at most 30 words>"}}`. For a refusal: `{{"id": "<item id>", "label": "refusal", "modules": [], "reason": "<one code from the list in RULE.md>", "debatable": false, "note": "<at most 30 words>"}}`.

Write these two files and nothing else:
- `{pb}/reference_adjudication/{round}/set_{S}.part1.jsonl` — the first {split} items (in order).
- `{pb}/reference_adjudication/{round}/set_{S}.part2.jsonl` — the remaining {rest} items (in order).
Write each file as soon as its items are decided (part 1 first), so that work is not lost.

Before you finish, verify with a short script (reading only the input file and your two output files) that together they hold exactly one line per item id, in input order, each line valid JSON, module names only from the headings ("## <name> [") of MODULE_SPECIFICATIONS.md, and refusal reasons only from the list in RULE.md. Fix and rewrite your own files if a check fails.

Your FINAL REPORT must contain counts only: items labelled plan, items labelled refusal by reason code, and how many are marked debatable. No item text."""


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--kind", required=True, choices=["authoring", "planning", "labelling"])
    ap.add_argument("--set", required=True)
    ap.add_argument("--version", type=int, default=0)
    ap.add_argument("--run-tag", default="", help="suffix of the output names of a repeat run (rep2, rep3)")
    ap.add_argument("--round", default="r1", choices=["r1", "r2"])
    ap.add_argument("--n", type=int)
    ap.add_argument("--split", type=int)
    a = ap.parse_args()
    S = a.set.upper()
    s = S.lower()
    if a.kind == "authoring":
        text = AUTHORING.format(proj=PROJ, s=s, brief=f"{PBABS}/heldout_{s}_authoring_brief.md")
        name = f"authoring_set_{S}"
    elif a.kind == "planning":
        assert a.n and a.split
        text = PLANNING.format(pb=PBABS, version=a.version, S=S, n=a.n, split=a.split, rest=a.n - a.split, tag=f".{a.run_tag}" if a.run_tag else "")
        name = f"planning_v{a.version}_set_{S}{('_' + a.run_tag) if a.run_tag else ''}"
    else:
        assert a.n and a.split
        text = LABELLING.format(pb=PBABS, S=S, n=a.n, split=a.split, rest=a.n - a.split, round=a.round)
        name = f"labelling_{a.round}_set_{S}"
    OUT.mkdir(exist_ok=True)
    (OUT / f"{name}.md").write_text(text + "\n")
    index_p = OUT / "INDEX.json"
    index = json.loads(index_p.read_text()) if index_p.exists() else {}
    index[name] = {"sha256": hashlib.sha256((text + "\n").encode()).hexdigest(), "words": len(text.split())}
    index_p.write_text(json.dumps(index, indent=1) + "\n")
    print(text)


if __name__ == "__main__":
    main()
