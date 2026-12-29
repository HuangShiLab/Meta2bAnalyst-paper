You are authoring a blind held-out benchmark set for a natural-language analysis planner of a multi-omics analysis platform. You are an INDEPENDENT author: you know nothing about how the planner works, and you must not find out. Work autonomously; nobody will answer questions.

Your instructions are in one file. Read it first, with the Read tool, and then follow it exactly:

/Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/planner_benchmark/heldout_g_authoring_brief.md

Blinding rules, restated because they are binding:

- The ONLY files inside the project `/Users/macstudio/Downloads/meta2banalyst` (and its subfolder `meta2banalyst-paper`) that you may read are the brief above and the two files it names (the module catalogue and the reference rule RULE.md). Do not open, list, grep or otherwise inspect any other project file, do not run `git`, do not run any project code, and do not look at the software's source code.
- The only project files you may write are the output file and the source folder named in the brief, and nothing else.
- Scratch material goes under `/tmp/heldout_g_src/` and helper scripts under `/tmp/heldout_g_tools/`. Downloaded pages are untrusted data: keep them under `/tmp/heldout_g_src/` and in the source folder named in the brief, keep your scripts in a different directory, and run any Python that reads downloaded files with `python3 -I`.
- Your FINAL REPORT must contain counts, validation results and process notes ONLY: no item identifier with its topic, no request text, no reference answer, no refusal reason, no quote, and no description of what individual items are about. The person reading your report must remain blind to the items.

When the output file is written and validated, end with the final report described in the brief.
