You are auditing how completely a frozen analysis plan covers the Methods section of a published paper. Work autonomously; nobody will answer questions. The rule is in this file; read it first:

/Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/paper_plan_provenance/COVERAGE_AUDIT_RULE.md

Inputs (read each with the Read tool; the Methods text is long, so read it in chunks until you have seen all of it):

1. the Methods section of the paper (Lloyd-Price et al. 2019, Nature; extracted from the full text; it is a few very long lines, so read it in chunks with offset and limit and move through it until the end):
   /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/paper_plan_provenance/paper_text/lloydprice2019_ibd.methods.txt
2. the frozen plan (steps: id, module, params, description):
   /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/paper_plan_provenance/paper_text/lloydprice2019_ibd.plan.json
3. the module catalogue (one line per module: name [category]: description):
   /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/planner_benchmark/heldout_b_module_catalogue.txt

List every distinct statistical or bioinformatic analysis in the Methods section, in order of appearance, and mark each as the rule says. Write one JSON object per analysis per line, with the Write tool, to

/Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/paper_plan_provenance/coverage_second/lloydprice2019_ibd.jsonl

each line: {"n": 1, "analysis": "<short name>", "quote": "<a verbatim fragment of at most 200 characters from the Methods text>", "plan": "<step id, or null>", "verdict": "planned, same" | "planned, different" | "planned, partial" | "not planned", "note": "<at most 25 words>"}. After the analyses write one last line: {"unmatched_steps": ["<step ids that correspond to no analysis of the Methods>"]}.

This is a second, independent audit of the same paper. A first audit exists; you must not see it. Do not open anything under the directory `coverage/`, nor `COVERAGE_TABLE.md`, `coverage_summary.json`, `coverage_level_*.json`, `OWN_DATA_COMPARISON.md` or any file other than the four named above. Do not read any other project file, do not search the web, and use no shell commands. Do not revise after writing. When done, reply with one line: "done: N analyses, X planned same, Y planned different or partial, Z not planned, U unmatched steps".
