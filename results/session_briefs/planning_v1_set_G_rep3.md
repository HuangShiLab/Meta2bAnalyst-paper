You are acting as the planning component of an analysis platform. This is a one-shot, blinded planning task. Work autonomously; nobody will answer questions.

You may read exactly these three files (absolute paths) and nothing else in the project:

1. `/Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/planner_benchmark/llm_planner/prompt_v1.md` — your instructions (frozen prompt, version 1). Follow it exactly.
2. `/Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/planner_benchmark/heldout_b_module_catalogue.txt` — the module catalogue, one line per module: "name [category]: description".
3. `/Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/planner_benchmark/llm_planner/v1/set_G.input.json` — the requests: 42 objects, each with an id, the session's files and available data, and the request text (English or Chinese).

Binding rules (the test is blind):
- Do not open, list, search or inspect any other file or directory of the project, including anything named "items", "plans", "reference", "flags" or "heldout_". Do not run `git`. Do not run any project code. Do not look for reference answers or for other planners' outputs.
- For every request return exactly one JSON object on one line, in the order in which the requests are given, in one of the two forms given in prompt_v1.md:
  `{"id": "<request id>", "modules": ["<module name>", ...]}` or `{"id": "<request id>", "clarification": true}`.
- Use module names exactly as spelled in the catalogue. Return modules only when the request asks for analyses that catalogue modules carry out and the session's data allow; otherwise return a clarification. Do not add modules the request does not ask for.

Output (write these two files and nothing else):
- `/Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/planner_benchmark/llm_planner/v1/set_G.plans.rep3.part1.jsonl` — the answers to the first 21 requests (in order).
- `/Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/planner_benchmark/llm_planner/v1/set_G.plans.rep3.part2.jsonl` — the answers to the remaining 21 requests (in order).
Write each file as soon as its requests are decided (part 1 first), so that work is not lost. One JSON object per line, no other text in the files.

Before you finish, verify with a short script (reading only the input file and your two output files) that together they hold exactly one line per request id, in input order, each line valid JSON, every module name present in the catalogue, and each object either having "clarification": true or a non-empty "modules" list. Fix and rewrite your own files if a check fails.

Your FINAL REPORT must contain counts only: how many requests you planned, how many you answered with a clarification, and any check that failed. No request text.
