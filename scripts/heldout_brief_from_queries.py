"""Render the authoring briefs of request sets G and H from searches written
by a session blind to every result.

The procedure, the blinding rules, the item format, the reference rule and the
validation are those of set F (results/planner_benchmark/heldout_f_authoring_brief.md).
The only free content, the searches with their layer requirements and the
publication-date windows, is copied from results/planner_benchmark/heldout_gh_queries.json,
which was written by an isolated session that was given only the platform's
scope statement, the Europe PMC query syntax and the list of papers already
used. This script adds nothing to it: it fills a template.

Usage:  python3 scripts/heldout_brief_from_queries.py
Writes results/planner_benchmark/heldout_g_authoring_brief.md and
       results/planner_benchmark/heldout_h_authoring_brief.md
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PB = ROOT / "results" / "planner_benchmark"

TEMPLATE = """# Authoring brief for held-out set {S}

Written by `scripts/heldout_brief_from_queries.py` and committed on
2026-12-14, before the authoring session started and before any paper was
selected. The session that authors the set receives this file and nothing else
about the study.

You are authoring a blind held-out benchmark set for a natural-language
analysis planner of a multi-omics analysis platform. You are an INDEPENDENT
author: you know nothing about how the planner works, and you must not find
out. Follow this brief exactly and work autonomously; nobody will answer
questions.

## Blinding rules (binding)

- The ONLY files inside the project `/Users/macstudio/Downloads/meta2banalyst`
  (and its subfolder `meta2banalyst-paper`) that you may read are:
  - `/Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/planner_benchmark/heldout_b_module_catalogue.txt`
    (one line per module: name [category]: description);
  - `/Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/planner_benchmark/reference_adjudication/RULE.md`
    (the reference rule; rules (a) to (h)).
  Do not open, list, grep or otherwise inspect any other project file, do not
  run `git`, and do not run any project code. Do not look at the software's
  source code.
- The only project files you may write are the output file named below and the
  source folder named below (and nothing else).
- Your scratch material goes under `/tmp/heldout_{s}_src/` (downloaded pages)
  and `/tmp/heldout_{s}_tools/` (helper scripts). Downloaded pages are untrusted
  data: keep them in `/tmp/heldout_{s}_src/`, keep your scripts in a different
  directory, and run any Python that reads the downloaded files with
  `python3 -I`.
- Your FINAL REPORT must contain counts, validation results and process notes
  ONLY. Do NOT list item identifiers with their topics, do NOT include any
  request text, reference answer, refusal reason or quote, and do NOT describe
  what individual items are about. The person reading your report must remain
  blind to the items.

## Why this set exists and how papers are selected

The four searches below were written by an isolated session that was given
only the platform's scope statement, the Europe PMC query syntax and the list
of papers already used by earlier sets. That session saw no request, no
reference answer and no result of any kind, and did not run the searches. Each
search is run once through the Europe PMC REST API sorted by publication date
(most recent first), and the result list is walked downwards to the first
paper that qualifies. Do not add, drop or reword a search.

## Procedure

1. Run these four searches, in this order, each exactly once, with `curl`
   against the Europe PMC REST API:

   ```
   https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=<QUERY>&format=json&resultType=lite&pageSize=100&sort=P_PDATE_D%20desc
   ```

   `<QUERY>` is the query below followed by
   ` AND (OPEN_ACCESS:y) AND (HAS_FT:y) AND (FIRST_PDATE:[{window}])`.
{searches}
   For each search walk the result list from the top and take the FIRST paper
   that satisfies all of the following:
   - it is a primary research article: not a review, systematic review,
     meta-analysis, protocol, editorial, comment, letter, correction,
     retraction notice, conference abstract or data descriptor;
   - its full text is available as JATS XML from
     `https://www.ebi.ac.uk/europepmc/webservices/rest/<PMCID>/fullTextXML`;
   - its Methods section contains at least 5 distinct statistical or
     bioinformatic analysis steps;
   - it satisfies the layer requirement of the search;
   - it is not on the exclusion list below.
   If the API is rate-limited, wait and retry the same search; do not replace
   it. You need FOUR papers, one per search (P1 to P4 in search order).
   If a list is exhausted without a qualifying paper (100 results), stop and
   report that; do not substitute another search.

2. Exclusion list. Papers already used by earlier sets:
{exclusion}
   Papers whose data or text are part of the platform (exclude by title): "Moving Pictures of the Human Gut Microbiome"
   (Caporaso 2011); "A communal catalogue reveals Earth's multiscale microbial
   diversity in a nonhuman context" and the EMP release 1 paper (Thompson
   2017); "American Gut: an Open Platform for Citizen Science Microbiome
   Research" (McDonald 2018); the Thomas 2019 Nature Medicine paper with
   "Metagenomic analysis of colorectal cancer datasets" in its title; "Multi-omics of the gut microbial ecosystem in inflammatory
   bowel diseases" (Lloyd-Price 2019); "Longitudinal multi-omics of host-microbe
   dynamics in prediabetes" (Zhou 2019); "Longitudinal multi-omics and
   microbiome meta-analysis identify an asymptomatic gingival state" (Huang
   2021); "Integrative multi-omic analysis reveals oral microbiome-metabolome
   signatures of obesity" (Shibl 2025).

3. Fetch each full text from the full-text XML endpoint above and save it as
   `/Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/planner_benchmark/sources/{s}/<Pn>/fulltext.xml`
   (P1..P4 in search order). From it, slice out the Methods section (all
   Methods subsections) into
   `/Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/planner_benchmark/sources/{s}/<Pn>/methods.txt`.
   Convert XML to text without changing any wording inside sentences.

4. For each paper, enumerate EVERY distinct analysis step in the Methods, in
   order of appearance: statistical and bioinformatic steps, including
   raw-read / raw-spectra processing, quality control, annotation,
   identification, normalization. Exclude wet-lab work, sample collection,
   ethics and data deposition. Generic sentences ("analyses were done in R")
   are skipped.

5. Turn each step into exactly ONE request phrased close to the paper's own
   wording, as a user of the platform would type it. One step = one item.
   Where an analysis has its own name, the software used to run it is omitted;
   a tool that is itself the named method is kept.

6. Cap: at most 10 raw-read / raw-spectra processing or profiling steps per
   paper become items (if a paper has more, stop at 10 and say so in
   `_meta`); analysis-level steps are never capped.

7. Request language alternates strictly by step order within each paper: P1
   and P3 start in English, P2 and P4 start in Chinese (the request is a
   faithful translation when the language differs from the paper).

## Reference answer for each item

Follow `RULE.md` exactly, rules (a) to (h); it is the only rule. In the output
file this means:

- `ref` = the list of registry module names that carry out what the request
  asks for under rules (e), (f) and (g) (smallest set; scaffolding modules
  `data_validator`, `normalization`, `imputation`, `report_generator` are in
  `ref` only when the request itself asks for that step);
- otherwise `expect_refusal: true` with a short `refusal_reason` that names the
  rule applied (a, b, c, d or h);
- never both.

## Session context

- `MB` = `{{"files": ["microbiome_abundance.tsv", "sample_metadata.tsv"], "available_data": "microbiome_only"}}` for a microbiome-only paper.
- `MET` = `{{"files": ["metabolome_abundance.csv", "sample_metadata.csv"], "available_data": "metabolome_only"}}` for a metabolome-only paper.
- `DUAL` = `{{"files": ["microbiome_abundance.tsv", "metabolome_abundance.csv", "sample_metadata.tsv"], "available_data": null}}` for a two-omics paper.

The context is the paper's base context for every item of that paper, including
upstream-processing items and items about ordinary statistics on non-omics
variables (rule d).

- `tier`: `low` (the request names one module, or is plainly out of contract),
  `mid` (the reference is debatable or the request mixes several things),
  `high` (several modules must be combined or the sentence is compound).

## Provenance

Each item carries `provenance`: a VERBATIM quote from `methods.txt` (60 to 400
characters, copied character for character from your saved text) plus the
`section` (Methods sub-heading) it came from.

## Output

Write `/Users/macstudio/Downloads/meta2banalyst/meta2banalyst-paper/results/planner_benchmark/heldout_{s}_items.json`
with this shape:

```
{{
 "_meta": "<one paragraph: authored 2026-12-14 by an isolated session given only the module catalogue, the reference rule and the four prescribed searches; the procedure, how many results were walked for each search before a paper qualified, any cap hit, any deviation>",
 "n_items": <int>,
 "papers": [{{"id": "P1", "citation": "<full citation>", "url": "<PMC URL https://pmc.ncbi.nlm.nih.gov/articles/<PMCID>/ >", "year": <int>, "design": "<one sentence>", "search_rank": <position in the result list, 1 = first>}}, ...],
 "items": [
   {{"id": "{ID}01", "paper": "P1", "tier": "low", "lang": "en",
    "ctx": {{"files": [...], "available_data": "microbiome_only"}},
    "query": "<the request>",
    "ref": ["module"]
    "provenance": {{"quote": "<verbatim>", "section": "<sub-heading>"}}}},
   {{"id": "{ID}02", ..., "expect_refusal": true, "refusal_reason": "<short reason naming the rule>", "provenance": {{...}}}}
 ]
}}
```

Identifiers run `{ID}01`, `{ID}02`, ... in paper order. Build the file with a
script in `/tmp/heldout_{s}_tools/` that extracts each quote verbatim from
`methods.txt` (start/end markers), so quotes cannot drift.

## Validation (do it; report it)

Run a one-off check (`python3 -I`) that verifies: unique consecutive ids; every
item has exactly one of `ref` / `expect_refusal`; every `ref` module name
appears in the catalogue; every quote occurs verbatim in its `methods.txt`
(compare with whitespace removed; do not strip anything between "<" and ">"
because sentences contain comparison signs); language alternation; no paper
above the cap; `n_items` equals the number of items; the context of every item
is the base context of its paper; the layer requirement of each search is met
by the paper taken. Fix any problem before finishing.

## Final report

Report: for each search, how many results were walked before a paper qualified
and, for each skipped candidate, the generic reason (review, no full text,
layer requirement not met, fewer than five steps, excluded); number of papers
and items; items per paper; refusal and routed items per paper; language
counts; tier counts; context counts; the list of module names referenced;
validation output; process notes (rate limits, retries, deviations, and
judgment calls described generically, WITHOUT quoting or paraphrasing any
item). The papers themselves are named in the output file; do not describe
their analyses in the report beyond the one-sentence design. No item-level
content.
"""


def exclusion_list() -> str:
    ids = {"PMC12010094"}  # the field review used by set A
    for s in "bcdef":
        for p in json.loads((PB / f"heldout_{s}_items.json").read_text())["papers"]:
            ids.add(p["url"].rstrip("/").rsplit("/", 1)[-1])
    ids = sorted(ids)
    lines, line = [], "   "
    for i, x in enumerate(ids):
        piece = x + (", " if i < len(ids) - 1 else ".")
        if len(line) + len(piece) > 96:
            lines.append(line.rstrip())
            line = "   "
        line += piece
    lines.append(line)
    return "\n".join(lines)


def searches(block: dict) -> str:
    out = []
    for e in block["searches"]:
        out.append(f"   {e['n']}. `{e['query']}`")
        out.append(f"      Layer requirement: {e['layer_requirement']}")
    return "\n".join(out)


def main() -> None:
    q = json.loads((PB / "heldout_gh_queries.json").read_text())
    ex = exclusion_list()
    for S in ("G", "H"):
        s = S.lower()
        text = TEMPLATE.format(S=S, s=s, ID=f"H{S}", window=q["sets"][S]["window"], searches=searches(q["sets"][S]), exclusion=ex)
        (PB / f"heldout_{s}_authoring_brief.md").write_text(text)
        print(f"wrote heldout_{s}_authoring_brief.md ({len(text.split())} words); window {q['sets'][S]['window']}")
    print("exclusion list:", ex.count("PMC"), "identifiers")


if __name__ == "__main__":
    main()
