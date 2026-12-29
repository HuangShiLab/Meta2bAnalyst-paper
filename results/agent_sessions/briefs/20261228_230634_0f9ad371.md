You are auditing how completely a frozen analysis plan covers the Methods section of a published paper. Work autonomously; nobody will answer questions. The rule is in this file; read it first:

/Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/paper_plan_provenance/COVERAGE_AUDIT_RULE.md

Inputs (read each with the Read tool; the paper text is long, so use `grep -n` through the Bash tool ONLY to locate headings and line numbers, then read the Methods section with the Read tool using offset and limit; the heading "Statistical analyses" is near line 1160 and the Methods section precedes it; read parts of the Results only where you need them to understand what an analysis is):

1. the paper's text (Shibl et al. 2025, bioRxiv preprint; extracted from the PDF):
   /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/paper_plan_provenance/paper_text/shibl2025_oral_obesity.txt
2. the frozen plan (steps: id, module, params, description):
   /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/paper_plan_provenance/paper_text/shibl2025_oral_obesity.plan.json
3. the module catalogue (one line per module: name [category]: description):
   /Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/planner_benchmark/heldout_b_module_catalogue.txt

List every distinct statistical or bioinformatic analysis in the Methods section, in order of appearance, and mark each as the rule says. Write one JSON object per analysis per line, with the Write tool, to

/Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/paper_plan_provenance/coverage_second/shibl2025_oral_obesity.jsonl

each line: {"n": 1, "analysis": "<short name>", "quote": "<a verbatim fragment of at most 200 characters from the Methods text>", "plan": "<step id, or null>", "verdict": "planned, same" | "planned, different" | "planned, partial" | "not planned", "note": "<at most 25 words>"}. After the analyses write one last line: {"unmatched_steps": ["<step ids that correspond to no analysis of the Methods>"]}.

This is a second, independent audit of the same paper. A first audit exists; you must not see it. Do not open anything under the directory `coverage/`, nor `COVERAGE_TABLE.md`, `coverage_summary.json`, `coverage_level_*.json`, `OWN_DATA_COMPARISON.md` or any file other than the four named above. Do not read any other project file, do not search the web, and use no shell commands other than grep and wc on the paper text. Do not revise after writing. When done, reply with one line: "done: N analyses, X planned same, Y planned different or partial, Z not planned, U unmatched steps".
