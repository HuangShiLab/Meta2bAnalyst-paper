"""Agreement between the first coverage audits and a second, blind audit of every paper.

The first audits (results/paper_plan_provenance/coverage/<paper>.jsonl) were written
by one isolated session per paper on 2026-12-14. The second audits
(coverage_second/<paper>.jsonl) were written by one isolated session per paper on
2026-12-28 (Lloyd-Price, Shibl) and 2026-12-29 (Huang, Zhou) under the same rule
(COVERAGE_AUDIT_RULE.md), blind to the first: the briefs are coverage_second/BRIEF_<paper>.md.
Nothing in any file is edited.

Analyses are matched by their Methods quote alone: quotes are normalised (case,
whitespace, Unicode punctuation), every first-second pair is scored by containment
and by difflib similarity, and pairs are matched one to one by best score above the
threshold. Verdicts are compared only on the one-to-one matches, at three levels:
the four verdicts; same / different-or-partial / not planned; and "with the paper's
parameters" (planned, same) against everything else.

Two further records answer the two questions a reader of the agreement has
(round-5 review, R2-M1 and R2-m12):

- the ratio of the main text under each enumeration as a whole (the four first
  sessions' lists; the four second sessions' lists), and the bounds between them:
  the analyses both sessions matched and both marked "planned, same" are carried
  under any reading, and no analysis outside the union of the two lists is;
- the matched-pair count and the agreements on a grid of thresholds (the quote
  similarity and the contained-fragment length), so that the dependence of the
  agreement on the constants is visible.

Run from the paper repository:  python3 scripts/coverage_second_audit.py
"""
from __future__ import annotations

import difflib
import json
import re
import sys
import unicodedata
from pathlib import Path

PP = Path(__file__).resolve().parent.parent / "results" / "paper_plan_provenance"
PAPERS = {"lloydprice2019_ibd": "2026-12-28", "shibl2025_oral_obesity": "2026-12-28", "huang2021_mbio": "2026-12-29", "zhou2019_prediabetes": "2026-12-29"}
THRESHOLD = 0.60          # similarity of the normalised quotes, or containment of a 40-character fragment (0.45 paired unrelated analyses that shared a few words)
MIN_FRAGMENT = 40
NAME_SUPPORT = 0.25        # the least quote similarity that analysis names may raise to a match
GROUP = {"planned, same": "same", "planned, different": "different or partial", "planned, partial": "different or partial", "not planned": "not planned"}


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKC", s or "")
    s = "".join(ch for ch in s.lower() if ch.isalnum() or ch.isspace())
    return re.sub(r"\s+", " ", s).strip()


def load_jsonl(p: Path) -> list[dict]:
    rows = []
    for line in p.read_text().splitlines():
        line = line.strip()
        if line:
            rows.append(json.loads(line))
    return rows


def score(a: str, b: str, min_fragment: int = MIN_FRAGMENT) -> float:
    if not a or not b:
        return 0.0
    if len(a) >= min_fragment and a in b or len(b) >= min_fragment and b in a:
        return 1.0
    return difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()


def name_score(a: str, b: str) -> float:
    return difflib.SequenceMatcher(None, norm(a), norm(b), autojunk=False).ratio()


def match(first: list[dict], second: list[dict], threshold: float = THRESHOLD, min_fragment: int = MIN_FRAGMENT) -> list[tuple[int, int, float]]:
    """One to one by best score. A pair scores on its quotes; a quote similarity of at
    least NAME_SUPPORT (0.25) that the analysis names support (at least 0.5) also
    counts, because two sessions may quote different sentences of one paragraph."""
    pairs = []
    for i, x in enumerate(first):
        for j, y in enumerate(second):
            q = score(norm(x.get("quote")), norm(y.get("quote")), min_fragment)
            n = name_score(x.get("analysis", ""), y.get("analysis", ""))
            s = q if q >= threshold else (max(q, 0.4 * q + 0.6 * n) if q >= NAME_SUPPORT and n >= 0.5 else 0.0)
            if s >= threshold:
                pairs.append((s, i, j))
    pairs.sort(reverse=True)
    used_i, used_j, out = set(), set(), []
    for s, i, j in pairs:
        if i in used_i or j in used_j:
            continue
        used_i.add(i); used_j.add(j)
        out.append((i, j, s))
    return out


def agreement(first: list[dict], second: list[dict], pairs: list[tuple[int, int, float]]) -> dict:
    rows = []
    for i, j, s in pairs:
        v1, v2 = first[i]["verdict"], second[j]["verdict"]
        rows.append({"first_n": first[i]["n"], "second_n": second[j]["n"], "quote_similarity": round(s, 2),
                     "first_verdict": v1, "second_verdict": v2, "first_analysis": first[i]["analysis"], "second_analysis": second[j]["analysis"],
                     "first_plan": first[i].get("plan"), "second_plan": second[j].get("plan"), "quote": first[i]["quote"][:160],
                     "verdict4": v1 == v2, "verdict3": GROUP[v1] == GROUP[v2], "with_parameters": (v1 == "planned, same") == (v2 == "planned, same")})
    return {"matched": len(rows),
            "verdict4_agree": sum(r["verdict4"] for r in rows), "verdict3_agree": sum(r["verdict3"] for r in rows),
            "with_parameters_agree": sum(r["with_parameters"] for r in rows),
            "first_with_parameters_among_matched": sum(r["first_verdict"] == "planned, same" for r in rows),
            "second_with_parameters_among_matched": sum(r["second_verdict"] == "planned, same" for r in rows),
            "both_with_parameters": sum(r["first_verdict"] == "planned, same" and r["second_verdict"] == "planned, same" for r in rows),
            "discordant": [r for r in rows if not r["verdict3"]],
            "rows": rows}


def main() -> int:
    out = {"_meta": {"first_audit": "results/paper_plan_provenance/coverage/, one isolated session per paper, 2026-12-14",
                     "second_audit": "results/paper_plan_provenance/coverage_second/, one isolated session per paper, blind to the first; the date per paper is in papers.<paper>.second_date; briefs BRIEF_<paper>.md beside the files",
                     "rule": "COVERAGE_AUDIT_RULE.md, written 2026-12-14 before the first audits",
                     "matching": f"normalised Methods quotes: containment of a {MIN_FRAGMENT}-character fragment or difflib similarity >= {THRESHOLD}, or a quote similarity >= {NAME_SUPPORT} that the analysis names support (similarity >= 0.5); one to one by best score",
                     "levels": "verdict4: the four verdicts; verdict3: same / different or partial / not planned; with_parameters: planned, same against everything else",
                     "grid": "the same matching on a grid of the two constants: matched pairs and the three agreements, per paper and in total",
                     "enumerations": "the four first sessions' lists as one enumeration and the four second sessions' lists as another: analyses and the four verdicts in each; the bounds count the analyses both sessions matched and both marked planned, same (carried under any reading) and the analyses either session marked planned, same"},
           "papers": {}}
    tot = {"first": 0, "second": 0, "matched": 0, "v4": 0, "v3": 0, "wp": 0, "first_wp": 0, "second_wp": 0, "both_wp": 0}
    lists = {}
    for paper, second_date in PAPERS.items():
        first = [r for r in load_jsonl(PP / "coverage" / f"{paper}.jsonl") if "verdict" in r]
        second = [r for r in load_jsonl(PP / "coverage_second" / f"{paper}.jsonl") if "verdict" in r]
        lists[paper] = (first, second)
        un1 = next((r["unmatched_steps"] for r in load_jsonl(PP / "coverage" / f"{paper}.jsonl") if "unmatched_steps" in r), None)
        un2 = next((r["unmatched_steps"] for r in load_jsonl(PP / "coverage_second" / f"{paper}.jsonl") if "unmatched_steps" in r), None)
        pairs = match(first, second)
        a = agreement(first, second, pairs)
        mi = {i for i, _, _ in pairs}
        mj = {j for _, j, _ in pairs}
        rec = {"second_date": second_date, "first_n": len(first), "second_n": len(second),
               "first_counts": {k: sum(r["verdict"] == k for r in first) for k in GROUP},
               "second_counts": {k: sum(r["verdict"] == k for r in second) for k in GROUP},
               "only_first": [{"n": first[i]["n"], "verdict": first[i]["verdict"], "analysis": first[i]["analysis"]} for i in range(len(first)) if i not in mi],
               "only_second": [{"n": second[j]["n"], "verdict": second[j]["verdict"], "analysis": second[j]["analysis"]} for j in range(len(second)) if j not in mj],
               "unmatched_steps_first": un1, "unmatched_steps_second": un2, **a}
        out["papers"][paper] = rec
        tot["first"] += len(first); tot["second"] += len(second)
        for k, key in (("matched", "matched"), ("v4", "verdict4_agree"), ("v3", "verdict3_agree"), ("wp", "with_parameters_agree"),
                       ("first_wp", "first_with_parameters_among_matched"), ("second_wp", "second_with_parameters_among_matched"), ("both_wp", "both_with_parameters")):
            tot[k] += a[key]
        print(f"{paper}: first {len(first)} analyses, second {len(second)}, matched one to one {a['matched']}; "
              f"same verdict {a['verdict4_agree']}, same group {a['verdict3_agree']}, same parameters call {a['with_parameters_agree']}; "
              f"with the paper's parameters among matched: first {a['first_with_parameters_among_matched']}, second {a['second_with_parameters_among_matched']}, both {a['both_with_parameters']}; "
              f"only first {len(rec['only_first'])}, only second {len(rec['only_second'])}")
    out["total"] = tot

    # ── the two enumerations as wholes, and the bounds between them ──
    def enumeration(k: int) -> dict:
        return {"n": sum(len(v[k]) for v in lists.values()), "counts": {g: sum(r["verdict"] == g for v in lists.values() for r in v[k]) for g in GROUP},
                "per_paper": {p: {"n": len(v[k]), "planned_same": sum(r["verdict"] == "planned, same" for r in v[k])} for p, v in lists.items()}}
    first_all, second_all = enumeration(0), enumeration(1)
    either = sum(1 for p, v in lists.items() for r in v[0] if r["verdict"] == "planned, same") + \
        sum(1 for p, v in lists.items() for j, r in enumerate(v[1]) if r["verdict"] == "planned, same" and j not in {jj for i, jj, _ in match(*v)})
    union_n = first_all["n"] + sum(len(out["papers"][p]["only_second"]) for p in lists)
    out["enumerations"] = {
        "first": first_all, "second": second_all,
        "bounds": {"both_matched_and_marked": tot["both_wp"], "marked_by_either_session": either, "union_n": union_n,
                   "note": "both_matched_and_marked: analyses matched one to one that both sessions marked planned, same; marked_by_either_session: those plus every analysis only one session listed that that session marked planned, same; "
                           "union_n: the first enumeration's analyses plus those only the second sessions listed"},
    }
    print("first enumeration:", first_all["n"], "analyses,", first_all["counts"]["planned, same"], "with the paper's parameters; "
          "second enumeration:", second_all["n"], "analyses,", second_all["counts"]["planned, same"], "; bounds", out["enumerations"]["bounds"]["both_matched_and_marked"],
          "to", either, "of", union_n)

    # ── the same matching on a grid of the two constants ──
    grid = []
    for threshold in (0.5, 0.6, 0.7, 0.8):
        for min_fragment in (30, 40, 60):
            row = {"threshold": threshold, "min_fragment": min_fragment, "papers": {}}
            g = {"matched": 0, "v4": 0, "v3": 0, "wp": 0, "both_wp": 0}
            for paper, (first, second) in lists.items():
                a = agreement(first, second, match(first, second, threshold, min_fragment))
                row["papers"][paper] = {"matched": a["matched"], "verdict4_agree": a["verdict4_agree"], "verdict3_agree": a["verdict3_agree"],
                                        "with_parameters_agree": a["with_parameters_agree"], "both_with_parameters": a["both_with_parameters"]}
                g["matched"] += a["matched"]; g["v4"] += a["verdict4_agree"]; g["v3"] += a["verdict3_agree"]
                g["wp"] += a["with_parameters_agree"]; g["both_wp"] += a["both_with_parameters"]
            row["total"] = g
            grid.append(row)
            print(f"grid threshold {threshold} fragment {min_fragment}: matched {g['matched']}, verdict4 {g['v4']}, verdict3 {g['v3']}, parameters call {g['wp']}, both marked {g['both_wp']}")
    out["grid"] = {"constants_of_record": {"threshold": THRESHOLD, "min_fragment": MIN_FRAGMENT}, "rows": grid}
    (PP / "coverage_second" / "agreement.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print("totals:", tot)
    return 0


if __name__ == "__main__":
    sys.exit(main())
