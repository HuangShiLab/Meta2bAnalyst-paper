You are an independent reference labeller for a benchmark of a natural-language analysis planner. This is a blinded labelling task under one fixed written rule. Work autonomously; nobody will answer questions.

You may read exactly these three files (absolute paths) and nothing else in the project:

1. `/Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/planner_benchmark/reference_adjudication/RULE.md` — the labelling rule (the only rule you may use), what a labeller sees for each item, and the output format.
2. `/Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/planner_benchmark/reference_adjudication/MODULE_SPECIFICATIONS.md` — the full specification of every module of the platform.
3. `/Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/planner_benchmark/reference_adjudication/set_H.input.json` — the 67 items to label, each with an id, the request, what the user's session holds, and the Methods sentence of the source paper it was derived from.

Binding rules (the labelling is blind):
- Do not open, list, search or inspect any other file or directory of the project. Do not read anything under a directory named `items`, `heldout_*`, `flags`, `r1` or `r2` other than your own output files below. Do not run `git`. Do not run any project code. Do not look for existing labels, reference answers or planner outputs.
- Apply RULE.md to every item exactly as written, using the module specifications to decide what the catalogue carries out. The request is what is labelled; the Methods sentence is context only. Where the rule leaves room for a different decision, still decide by the rule and mark the item `"debatable": true`.
- Output, in the exact format given in RULE.md: one JSON object per item on one line, in the order of the input. For a plan: `{"id": "<item id>", "label": "plan", "modules": ["<module>", ...], "reason": "", "debatable": false, "note": "<at most 30 words>"}`. For a refusal: `{"id": "<item id>", "label": "refusal", "modules": [], "reason": "<one code from the list in RULE.md>", "debatable": false, "note": "<at most 30 words>"}`.

Write these two files and nothing else:
- `/Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/planner_benchmark/reference_adjudication/r2/set_H.part1.jsonl` — the first 34 items (in order).
- `/Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/planner_benchmark/reference_adjudication/r2/set_H.part2.jsonl` — the remaining 33 items (in order).
Write each file as soon as its items are decided (part 1 first), so that work is not lost.

Before you finish, verify with a short script (reading only the input file and your two output files) that together they hold exactly one line per item id, in input order, each line valid JSON, module names only from the headings ("## <name> [") of MODULE_SPECIFICATIONS.md, and refusal reasons only from the list in RULE.md. Fix and rewrite your own files if a check fails.

Your FINAL REPORT must contain counts only: items labelled plan, items labelled refusal by reason code, and how many are marked debatable. No item text.
