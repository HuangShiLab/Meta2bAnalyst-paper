"""Language-model planner arm on the held-out sets.

scripts/llm_planner_pack.py   builds what an isolated planning session may see
scripts/llm_planner_score.py  scores what it wrote, with the scoring function
                              of scripts/heldout_benchmark.py, unchanged

The arm answers a question the rule planner cannot: how does a large language
model do on the same blind requests when it is given the same module catalogue
and the same session context? A planning session sees the prompt (one frozen
file per version), the catalogue and, per set, a request file that carries no
reference answer. It writes one JSON line per request. One run per set and
prompt version; nothing is edited after a run.

Usage
  python3 scripts/llm_planner_pack.py  --version 0            # inputs for v0
  python3 scripts/llm_planner_score.py --set E --version 0    # rows, after the run
"""
