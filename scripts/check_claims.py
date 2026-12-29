"""Check the built manuscript against the frozen evidence.

The manuscript's numbers travel by placeholder: the source carries {{N:path}}
and {{T:key}} tokens, scripts/build_manuscript.py substitutes them from
results/paper_numbers.json and results/si_table_numbers.json and records every
substitution in results/number_placeholders.json. This script re-derives each
substitution from those two files with the same formatting code and fails when
the recorded value differs, when the built text still contains a placeholder,
or when the source names a path that does not exist (a silent blank). It then
runs the structural limits of the journal (abstract, main text, display items,
references) and the typed-numeral audit (scripts/audit_literal_numbers.py).

What this replaced: a list of expected strings. The placeholders made the
strings themselves derived, so the checks that remain are the ones a
placeholder cannot express — limits, citations of every display item, and the
accounting of every number typed by hand.

Usage:  python3 scripts/check_claims.py      (after scripts/build_manuscript.py)
Writes results/claim_checks.json; exit status 1 when a check fails.
"""
from __future__ import annotations

import html
import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "results"
SRC = ROOT / "manuscript" / "meta2banalyst_manuscript.md"
BUILT = ROOT / "manuscript" / "meta2banalyst_manuscript_numbered.md"
M = ROOT / "manuscript"

failures: list = []
checks: list = []


def ok(cid: str, cond: bool, detail: str = "") -> None:
    checks.append({"id": cid, "ok": bool(cond), "detail": detail})
    if not cond:
        failures.append(f"{cid}: {detail}")


def load(p: Path):
    return json.loads(p.read_text())


# the same formatting code the build uses, imported from the builder so the two cannot drift
_spec = importlib.util.spec_from_file_location("bm", ROOT / "scripts" / "build_manuscript.py")
bm = importlib.util.module_from_spec(_spec)
sys.modules["bm"] = bm
_spec.loader.exec_module(bm)


def dig(obj, path: str):
    cur = obj
    for part in path.split("."):
        if isinstance(cur, dict) and part in cur:
            cur = cur[part]
        elif isinstance(cur, list) and part.isdigit() and int(part) < len(cur):
            cur = cur[int(part)]
        else:
            return None, False
    return cur, True


def main() -> int:
    N = load(R / "paper_numbers.json")
    T = load(R / "si_table_numbers.json")
    ph = load(R / "number_placeholders.json")
    src = SRC.read_text()
    built = BUILT.read_text()

    # 1. every placeholder in the source resolves, and to the value recorded
    bad, resolved = [], []
    for m in re.finditer(r"\{\{([NT]):([^}|]+)(?:\|([a-z0-9+]+))?\}\}", src):
        kind, path, fmt = m.group(1), m.group(2), m.group(3) or ""
        book, key = (N, path) if kind == "N" else (T, path)
        val, found = dig(book, key)
        if not found:
            bad.append(f"{m.group(0)}: no such key in {'paper_numbers' if kind == 'N' else 'si_table_numbers'}.json")
            continue
        want = bm.fmt(val, fmt) if kind == "N" else str(val)
        resolved.append({"token": m.group(0), "derived": want})
    ok("P1 placeholders resolve", not bad, "; ".join(bad[:6]))
    rec = {e["placeholder"]: e.get("text") for e in ph} if isinstance(ph, list) else {}
    missing_rec = [e["token"] for e in resolved if e["token"] not in rec]
    drift = [f"{e['token']}: built {rec.get(e['token'])!r} != derived {e['derived']!r}"
             for e in resolved if e["token"] in rec and rec[e["token"]] != e["derived"]]
    ok("P2 the build is current (recorded values match a fresh derivation)", not missing_rec and not drift,
       "; ".join([f"not recorded: {x}" for x in missing_rec[:4]] + drift[:6]))
    ok("P3 no placeholder left in the built text", "{{" not in built, "the built manuscript still contains {{")
    ok("P4 every recorded substitution appears in the built text",
       all(str(e.get("text")) in built for e in ph),
       "a recorded value is absent from the built manuscript")

    # 2. journal limits
    plain = re.sub(r"\s+", " ", built)
    abst = re.split(r"#\s*Abstract", built, maxsplit=1)
    if len(abst) == 2:
        body = re.split(r"\n\s*\n", abst[1].lstrip(), maxsplit=1)[0]
        n_words = bm.words(body)
        ok("L1 abstract within 150 words", n_words <= 150, f"{n_words} words")
    main = re.search(r"#\s*Abstract(.*?)#\s*Methods", built, re.S)      # the Introduction follows the abstract without a heading
    if main and len(abst) == 2:
        n_main = bm.words(main.group(1)) - bm.words(re.split(r"\n\s*\n", abst[1].lstrip(), maxsplit=1)[0])
        ok("L2 main text (Introduction to Discussion) within 5,000 words", n_main <= 5000, f"{n_main} words")
        abstract_text = re.split(r"\n\s*\n", abst[1].lstrip(), maxsplit=1)[0]
        n_strict = bm.words(re.sub(r"[—–]+", " ", abstract_text))        # em and en dashes split; a hyphenated term stays one word
        ok("L1b abstract within 150 words with dash-joined pairs split", n_strict <= 150, f"{n_strict} words")
        # round 4: the abstract says "error text recorded" (the cause text is one session's reading), names the auditor of the coverage
        # count and keeps the one-session scope and the retried-parameter classes
        ok("C3 abstract scopes the round trip, the matrix reading and the retry",
           all(x in abstract_text for x in ("API", "one session, cohort, image and host", "announced", "error text recorded", "a reference level or a covariate list", "model session"))
           and "shipped planner" not in abstract_text and "cause recorded" not in abstract_text,
           "the abstract lacks the API path, the one-session scope, the error-text wording, the retried-parameter classes or the named auditor of the coverage count")
        # round 5: the show-before-run claim is the web interface's (R1-M3, R2-m2); the coverage count is given under both enumerations (R1-M4, R2-M1, R3-M3)
        ok("C9 abstract: the sentence that shows corrections before anything runs names the interface",
           all(re.search(r"interface", sent) for sent in re.split(r"(?<=[.;])\s+", abstract_text) if "before anything runs" in sent),
           "the abstract shows corrections before anything runs without naming the interface")
        _letter = (M / "COVER_LETTER.md").read_text() if (M / "COVER_LETTER.md").exists() else ""
        ok("C10 both enumerations of the coverage count wherever the first is quoted",
           all(f"{N['coverage']['alt_same']} of {N['coverage']['alt_n']}" in part for part in
               (abstract_text, re.sub(r"\s+", " ", main.group(1)), re.sub(r"\s+", " ", _letter)) if f"{N['coverage']['same']} of {N['coverage']['n']}" in part),
           "a text quotes the coverage count under the first enumeration without the second")
        discussion = re.search(r"#\s*Discussion(.*?)#\s*Methods", built, re.S)
        d_sent = [x for x in re.split(r"(?<=[.;])\s+", re.sub(r"\s+", " ", discussion.group(1))) if "more often right in its refusals" in x] if discussion else []
        ok("C11 the Discussion's language-model comparison carries the second-label qualifier the Results give",
           bool(d_sent) and all("second labels" in x for x in d_sent),
           "the Discussion says the language model is more often right in its refusals without the second labels")
    n_refs = len(re.findall(r"^\s*(?:\d+\.|-)\s+\w", built.split("# References")[-1], re.M)) if "# References" in built else 0
    ok("L3 references within 50", n_refs <= 50, f"{n_refs} references")
    figures = sorted(set(re.findall(r"figures/submission/(Fig\d+)[^.)\s]*\.(?:png|pdf)", built)))
    n_figs = len(re.findall(r"!\[Figure", built))
    ok("L4 at most 6 display items", n_figs <= 6, f"{n_figs} figures")
    for n in figures:
        cites = len(re.findall(rf"{n[:-1]}\.?\s?{n[-1]}[abcde]?\b|{n}\b", built))
        ok(f"L5 {n} cited in the text", cites >= 2, "a figure is never cited outside its legend")
    for tbl in sorted(set(re.findall(r"\*\*(Table \d+)\.", built))):
        ok(f"L5 {tbl} cited in the text", len(re.findall(rf"{tbl}\b", built)) >= 2, "a table is never cited outside its legend")

    # 2a. every panel a legend defines is cited for its figure in the text (main figures; Supplementary
    # Figures 3 to 5 against the main text, since the Supplementary Methods cite them by number alone)
    def panels_cited(text: str, n: int, supplementary: bool) -> set | None:
        prefix = r"Supplementary " if supplementary else r"(?<!Supplementary )"
        letters, whole = set(), False
        for m in re.finditer(prefix + rf"Figs?\. {n}(?![0-9])([a-e])?", text):
            if not m.group(1):
                whole = True
                continue
            letters.add(m.group(1))
            pos = m.end()
            while True:
                sep = re.match(r"(?:,\s?| to | and |–)([a-e])\b", text[pos:pos + 8])
                if not sep:
                    break
                if text[pos:pos + 4] == " to " and sep.group(1) >= m.group(1):
                    letters.update("abcde"["abcde".index(m.group(1)):"abcde".index(sep.group(1)) + 1])
                else:
                    letters.add(sep.group(1))
                pos += sep.end()
        return None if whole else letters

    body, _, legends = built.partition("# Figure legends")
    for n in sorted(figures, key=lambda x: int(x[3:])):
        legend = re.search(rf"\*\*{n}\..*?(?=\n!\[|\n\*\*(?:Figure|Table)|\Z)", legends, re.S)
        defined = set(re.findall(r"(?:^|[.;] )([a-e]), ", legend.group(0))) if legend else set()
        cited = panels_cited(body, int(n[3:]), False)
        ok(f"L6 {n}: every panel its legend defines is cited in the text", not defined or cited is None or defined <= cited,
           f"defined {sorted(defined)}, cited {sorted(cited) if cited is not None else 'as a whole'}")
    si_path = M / "SUPPLEMENTARY_INFORMATION.md"
    if si_path.exists():
        si_text = si_path.read_text()
        for n in (3, 4, 5, 6):
            legend = re.search(rf"\*\*Supplementary Figure {n}\..*?(?=\n!\[|\n\*\*Supplementary Figure|\Z)", si_text, re.S)
            defined = set(re.findall(r"(?:^|[.;] )([a-e]), ", legend.group(0))) if legend else set()
            cited = panels_cited(body + " " + si_text.split("## Supplementary Figures")[0], n, True)
            ok(f"L6 Supplementary Fig. {n}: every panel its legend defines is cited", not defined or cited is None or defined <= cited,
               f"defined {sorted(defined)}, cited {sorted(cited) if cited is not None else 'as a whole'}")

    # 2b. one meaning per term: the planner's iterations are revisions in the Results and Table 1; repair is the executor's retry
    planner_section = re.search(r"## The natural-language planner under blind, run-once evaluation(.*?)## Deployment", built, re.S)
    table1 = re.search(r"\*\*Table 1\..*?(?=\n# |\Z)", built, re.S)
    stray = [name for name, block in (("Results, planner evaluation", planner_section), ("Table 1", table1)) if block and re.search(r"\brepairs?\b", block.group(0))]
    ok("S5 the planner's iterations are called revisions in the Results and Table 1", not stray, "repair used for the planner in " + ", ".join(stray))

    # 2b. pool-label consistency: a wider pool's numbers may not sit inside a narrower pool's sentence
    mismatches = [f"'{val}' near '{wrong}'" for val, wrong in ((f"{N['every']['it4']['exact']} of {N['every']['n_plan']}", "sets E and F"),
                                                               (f"{N['every']['it4']['refusals']} of {N['every']['n_refusal']}", "sets E and F"),
                                                               (f"{N['every']['base']['exact']} to {N['every']['it4']['exact']}", "two sets"),
                                                               (f"{N['lm_blind_all']['llmv0_exact']} of {N['lm_blind_all']['n_plan']}", "E and F"))
                  for m in re.finditer(re.escape(val), plain) if re.search(re.escape(wrong), plain[max(0, m.start() - 260):m.end() + 260])]
    ok("P5 pooled numbers sit in sentences of their own pool", not mismatches, "; ".join(mismatches[:4]))

    # 3. statements a placeholder cannot express
    ok("S1 one run per version per set", "one run per version per set" in plain or "run once" in plain or "run-once" in plain, "the run-once rule is not stated")
    ok("S2 the model of the sessions is named", "GLM" in plain, "the session model is not named")
    ok("S3 no leftover draft markers", not re.findall(r"\b(TODO|XXX|TBD)\b", built), "draft markers remain")
    leftovers = []
    for name in ("meta2banalyst_manuscript_numbered.md", "SUPPLEMENTARY_INFORMATION.md", "COVER_LETTER.md"):
        txt = (M / name).read_text() if (M / name).exists() else ""
        if re.search(r"\{\{|\{N:|\{T:", txt):
            leftovers.append(name)
    ok("S4 no unfilled placeholder in any built text", not leftovers, "unfilled placeholder in " + ", ".join(leftovers))

    # 3b. the cover letter states the record's numbers, not a stale copy of them
    letter = (M / "COVER_LETTER.md").read_text() if (M / "COVER_LETTER.md").exists() else ""
    w = bm.fmt
    phrases = [("registry of {n} modules", f"registry of {N['v9']['modules']['n']} modules"),
               ("{cells} cells over {k} datasets", f"{N['v9']['matrix']['cells']} cells over {w(N['v9']['matrix']['n_datasets'], 'w')} datasets"),
               ("across {k} playbooks", f"across {w(N['v9']['builder']['playbooks_tried'], 'w')} playbooks"),
               ("{k} one-click demo datasets", f"{w(N['v9']['demos']['n'], 'w')} one-click demo datasets"),
               ("{k} of the {n} refusal texts", f"{N['v9']['refusal_reading']['same_class']} of the {N['v9']['refusal_reading']['n']} refusal texts"),
               ("the other {k} only between", f"the other {N['v9']['refusal_reading']['different_class']} only between"),
               ("moved {k} of the {n} cells", f"moved {N['v9']['mapping_second']['sens_status_changes']} of the {N['v9']['matrix']['cells']} cells")]
    ok("C1 cover letter carries the record's numbers", letter and all(ph in letter for _, ph in phrases),
       "; ".join(name for (name, ph) in phrases if ph not in letter))
    ok("C2 cover letter scopes the review claim to the interface",
       all(re.search(r"interface", sent) for sent in re.split(r"(?<=[.;])\s+", letter) if "before anything runs" in sent),
       "a sentence shows corrections before anything runs without naming the interface")
    # the figures the built texts embed must all be figures the package builder ships: read from the builder's own lists (VECTOR_FIGURES,
    # CAPTURES), not from the package on disk, because the builder runs this check before it assembles the package and then reads
    # the package back itself. The capture of Supplementary Fig. 6 was absent from the package of 2026-12-29 (only the vector
    # figures were listed).
    spec = importlib.util.spec_from_file_location("pkg_builder", ROOT / "scripts" / "build_submission_package.py")
    pkg_builder = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(pkg_builder)
    shipped = set(pkg_builder.VECTOR_FIGURES.values()) | set(pkg_builder.CAPTURES.values())
    si_text = (M / "SUPPLEMENTARY_INFORMATION.md").read_text() if (M / "SUPPLEMENTARY_INFORMATION.md").exists() else ""
    want_figures = ([f"Fig{n}" for n in set(re.findall(r"figures/submission/Fig(\d+)[^.)\s]*\.(?:png|pdf)", built))]
                    + [f"Supplementary_Figure_{n}" for n in set(re.findall(r"figures/submission/SupplementaryFig(\d+)[^.)\s]*\.(?:png|pdf)", si_text))])
    unshipped = sorted(f for f in want_figures if f not in shipped)
    ok("C4 every figure the built texts embed is one the package builder ships", not unshipped, "no shipping rule for " + ", ".join(unshipped))

    # 3c. round-4 corrections that must not come back: the direction of the two null departures (both conservative), the path of the MCP
    # tool (outside the executor), and one name per planner version in the text
    si_built = (M / "SUPPLEMENTARY_INFORMATION.md").read_text() if (M / "SUPPLEMENTARY_INFORMATION.md").exists() else ""
    ok("C5 the two null departures are not said to go in opposite directions",
       "opposite direction" not in plain and "opposite direction" not in re.sub(r"\s+", " ", si_built),
       "the text still says the two departures go in opposite directions; both are conservative (Table S42, results/null_calibration_shape.json)")
    mcp_sentences = [x for x in re.split(r"(?<=[.;])\s+", plain) if "MCP" in x and "record the corrections" in x]
    ok("C6 no sentence has the MCP tool recording the executor's corrections", not mcp_sentences, "; ".join(mcp_sentences)[:300])
    stray_iteration = [x for x in re.split(r"(?<=[.;])\s+", plain) if re.search(r"\b[Ii]teration", x) and "revision" not in x.lower()]
    ok("C7 every mention of an iteration says it is a revision", not stray_iteration, "; ".join(stray_iteration)[:300])

    # 3d. the numerals printed in the display items, read back from the vector files (the SVG keeps its text as text): the figure
    # scripts format their titles and labels from the records, and this check closes the loop at the shipped artifact, so that a
    # figure rebuilt from a stale record, or a label typed by hand, is caught (round-5 review, R1-M2, R3-M1)
    def svg_text(path: Path) -> str:
        return "\n".join(html.unescape(re.sub(r"<[^>]+>", "", m.group(1))) for m in re.finditer(r"<text\b[^>]*>(.*?)</text>", path.read_text(encoding="utf-8"), re.S))

    import html
    figure_texts = {
        "Fig4_plans_entities": [f"{N['probes']['false_hits']} false hits in {N['probes']['no_counterpart']} probes without a counterpart ({N['probes']['rate']:.1f}%);",
                                f"cumulative {N['probes']['baseline']['name']['false_hits']} by exact name alone, {N['probes']['baseline']['name_synonym']['false_hits']} with role synonyms,",
                                f"{N['probes']['baseline']['full']['false_hits']} with normalized forms;",
                                f"{N['probes']['with_counterpart']} probes with a counterpart: {N['probes']['right']} right hits, {N['probes']['misses']} misses;"]
                               # Fig. 4a's label lines: each paper's four verdict counts in the legend's order (round-6 review, R1-m4)
                               + ["/".join(str(x) for x in v) for v in N["coverage"]["per_paper_verdicts"].values()]
                               # Fig. 4d's rows: each source schema's probes without a counterpart, at the right end of its row (the legend lists them top to bottom)
                               + [f"in {n} probes" for n in N["probes"]["per_schema_no_counterpart"]],
        "Fig2_library_matrix": [f"({N['v9']['matrix']['refused']} of {N['v9']['matrix']['cells']} cells; {N['v9']['matrix']['complete']} completed, {N['v9']['matrix']['crash']} crashed)"]
                               + [f"{v['complete']} / {v['refused']}" for v in N["v9"]["matrix_by_dataset"].values()],
    }
    for fig, wanted in figure_texts.items():
        path = ROOT / "figures" / "submission" / f"{fig}.svg"
        text = svg_text(path) if path.exists() else ""
        missing = [x for x in wanted if x not in text]
        ok(f"C8 {fig}: the numerals printed in its titles and labels are those of the records", path.exists() and not missing,
           "; ".join(missing)[:300] or "figure file missing")
    stray_fig = []
    shipped_stems = {Path(k).stem for k in pkg_builder.VECTOR_FIGURES} | set(pkg_builder.CAPTURES)   # the figures the package ships; older versions stay on disk
    for path in sorted(ROOT.glob("figures/submission/*.svg")):
        if path.stem not in shipped_stems:
            continue
        text = svg_text(path)
        for word in ("repair", "Iteration"):
            if re.search(rf"\b{word}", text):
                stray_fig.append(f"{path.stem}: {word}")
    ok("C12 the figures say retry and Revision, not repair and Iteration", not stray_fig, "; ".join(stray_fig)[:300])

    # 4. typed numerals
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "audit_literal_numbers.py")], capture_output=True, text=True)
    print(r.stdout.strip())
    ok("N1 typed numerals accounted", r.returncode == 0, (r.stderr or r.stdout).strip()[-400:])
    # 14. every Supplementary Table is cited somewhere outside the list of titles (round-7 review, R2-m6): in the manuscript before its
    # Supplementary-information list, or in the Supplementary Methods and figure legends before the list of tables; ranges count
    si_nums = json.loads((ROOT / "results" / "si_table_numbers.json").read_text())
    table_nos = sorted(v for k, v in si_nums.items() if not k.startswith("_"))
    supp = (ROOT / "manuscript" / "SUPPLEMENTARY_INFORMATION.md").read_text()
    cited = set()
    for txt in (built.split("# Supplementary information")[0], supp.split("## Supplementary Tables")[0]):
        for m in re.finditer(r"\bS(\d+)(?:\s*(?:–|-|to)\s*S?(\d+))?(?!\d)", txt):
            a_ = int(m.group(1)); b_ = int(m.group(2)) if m.group(2) else a_
            if a_ <= b_ <= a_ + 70:
                cited.update(range(a_, b_ + 1))
    uncited = [n_ for n_ in table_nos if n_ not in cited]
    ok("C13 every Supplementary Table is cited outside the list of titles", not uncited, f"uncited: S{' S'.join(map(str, uncited))}")

    # C14: the manuscript text carries no commit hash and no work-record vocabulary (publication framing: final results only).
    # Scanned: the built manuscript, the Supplementary Information, the Supplementary Tables' titles and preambles (not their data rows) and
    # the cover letter; and the source for a placeholder that would print a commit.
    HASH = re.compile(r"(?<![\w/.-])(?=[0-9a-f]{7,40}(?![\w-]))(?=[0-9a-f]*[a-f])(?=[0-9a-f]*\d)[0-9a-f]{7,40}")
    VOCAB = re.compile(r"\b(ledger|archived|archives?|reruns?|re-runs?|reran|run again|ran again|once more|taken again|re-taken|regenerated?|regenerates?|"
                       r"exploratory|historical|legacy|rebuilt|was rewritten|were rewritten|commits?|committed|distributed|distribute|distributes|distributing|"
                       r"versioned|since fixed|no longer|previously|intermediate|the (eighth|seventh|sixth|fifth|fourth|third|second|first) review|"
                       r"blind review|made first|first planting)\b", re.I)
    si_path, tab_path = M / "SUPPLEMENTARY_INFORMATION.md", R / "supplementary_tables.md"
    texts = {"manuscript": built, "Supplementary Information": si_path.read_text() if si_path.exists() else "",
             "cover letter": (M / "COVER_LETTER.md").read_text() if (M / "COVER_LETTER.md").exists() else "",
             # the dated pre-registration record reproduced whole as a table is a record, not prose: it names the commits it compared
             "Supplementary Tables (titles and preambles)": re.sub(r"(## Table S\d+\. Correction of the measurement environment: the rule fixed in advance).*?(?=\n## Table S\d+\.)", r"\1 [record]", "\n".join(l for l in (tab_path.read_text().splitlines() if tab_path.exists() else []) if not l.startswith("|")), flags=re.S)}
    hits = []
    for name_, txt in texts.items():
        # the reference list is not prose: PLoS article numbers (e1003531) are hex-like, and the citations have their own check
        prose = txt.split("\n# References")[0] if name_ == "manuscript" else txt
        for m in HASH.finditer(prose):
            hits.append(f"{name_}: hash {m.group(0)}")
        for line in txt.splitlines():
            # the record of agent sessions quotes each session's first message verbatim: a quoted brief is data, not manuscript prose
            if line.startswith("|") and name_.startswith("Supplementary Tables"):
                continue
            for m in VOCAB.finditer(line):
                hits.append(f"{name_}: '{m.group(0)}' in …{line[max(0, m.start() - 50):m.end() + 50].strip()}…")
    src_commit_ph = [m.group(0) for m in re.finditer(r"\{\{N:[^}]*commit[^}]*\}\}", src)]
    ok("C14 no commit hash, no work-record vocabulary, no intermediate-versus-final wording in the manuscript text",
       not hits and not src_commit_ph, "; ".join((src_commit_ph[:3] + hits)[:12]))

    # C15: every figure panel's cells, read from its source table against the record: no record cell missing, no NA cell without a disposition
    r_ = subprocess.run([sys.executable, str(ROOT / "scripts" / "figure_coverage_audit.py")], capture_output=True, text=True)
    aud = load(R / "figure_coverage_audit.json") if (R / "figure_coverage_audit.json").exists() else {}
    missing_panels = [k for k, v in (aud.get("panels") or {}).items() if not v.get("present")]
    bad_na = [(k, x["cell"], x["column"]) for k, v in (aud.get("panels") or {}).items() for x in (v.get("na_cells") or []) if x["disposition"] is None]
    ok("C15 figure coverage audit: every record cell of every panel is in its source table and drawn, and no NA cell is undisposed",
       r_.returncode == 0 and aud and not missing_panels and not bad_na and aud.get("n_record_cells_missing", 1) == 0 and aud.get("n_rows_not_in_record", 1) == 0
       and aud.get("n_sum_mismatches", 0) == 0,
       "; ".join([f"panels without a source table: {', '.join(missing_panels)}"] * bool(missing_panels) +
                 [f"NA without disposition: {bad_na[:4]}"] * bool(bad_na) +
                 [f"record cells missing: {aud.get('n_record_cells_missing')}; rows not in record: {aud.get('n_rows_not_in_record')}; parts not summing to the whole: {aud.get('n_sum_mismatches')}"] *
                 ((aud.get("n_record_cells_missing", 0) + aud.get("n_rows_not_in_record", 0) + aud.get("n_sum_mismatches", 0)) > 0)))

    (R / "claim_checks.json").write_text(json.dumps({"failures": failures, "n_checks": len(checks), "checks": checks}, ensure_ascii=False, indent=1) + "\n")
    for c in checks:
        print(("PASS " if c["ok"] else "FAIL ") + c["id"] + ("" if c["ok"] else " — " + c["detail"]))
    print(f"{sum(c['ok'] for c in checks)} of {len(checks)} checks passed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
