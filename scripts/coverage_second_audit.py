"""Agreement between the first coverage audits and a second, blind audit of two papers.

The first audits (results/paper_plan_provenance/coverage/<paper>.jsonl) were written
by one isolated session per paper on 2026-12-14. The second audits
(coverage_second/<paper>.jsonl) were written by one isolated session per paper on
2026-12-28 under the same rule (COVERAGE_AUDIT_RULE.md), blind to the first: the
briefs are coverage_second/BRIEF_<paper>.md. Nothing in either file is edited.

Analyses are matched by their Methods quote alone: quotes are normalised (case,
whitespace, Unicode punctuation), every first-second pair is scored by containment
and by difflib similarity, and pairs are matched one to one by best score above the
threshold. Verdicts are compared only on the one-to-one matches, at three levels:
the four verdicts; same / different-or-partial / not planned; and "with the paper's
parameters" (planned, same) against everything else.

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
PAPERS = ("lloydprice2019_ibd", "shibl2025_oral_obesity")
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


def score(a: str, b: str) -> float:
    if not a or not b:
        return 0.0
    if len(a) >= MIN_FRAGMENT and a in b or len(b) >= MIN_FRAGMENT and b in a:
        return 1.0
    return difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()


def name_score(a: str, b: str) -> float:
    return difflib.SequenceMatcher(None, norm(a), norm(b), autojunk=False).ratio()


def match(first: list[dict], second: list[dict]) -> list[tuple[int, int, float]]:
    """One to one by best score. A pair scores on its quotes; a quote similarity of at
    least NAME_SUPPORT (0.25) that the analysis names support (at least 0.5) also
    counts, because two sessions may quote different sentences of one paragraph."""
    pairs = []
    for i, x in enumerate(first):
        for j, y in enumerate(second):
            q = score(norm(x.get("quote")), norm(y.get("quote")))
            n = name_score(x.get("analysis", ""), y.get("analysis", ""))
            s = q if q >= THRESHOLD else (max(q, 0.4 * q + 0.6 * n) if q >= NAME_SUPPORT and n >= 0.5 else 0.0)
            if s >= THRESHOLD:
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
                     "second_audit": "results/paper_plan_provenance/coverage_second/, one isolated session per paper, 2026-12-28, blind to the first; briefs BRIEF_<paper>.md beside the files",
                     "rule": "COVERAGE_AUDIT_RULE.md, written 2026-12-14 before the first audits",
                     "matching": f"normalised Methods quotes: containment of a {MIN_FRAGMENT}-character fragment or difflib similarity >= {THRESHOLD}, or a quote similarity >= {NAME_SUPPORT} that the analysis names support (similarity >= 0.5); one to one by best score",
                     "levels": "verdict4: the four verdicts; verdict3: same / different or partial / not planned; with_parameters: planned, same against everything else"},
           "papers": {}}
    tot = {"first": 0, "second": 0, "matched": 0, "v4": 0, "v3": 0, "wp": 0, "first_wp": 0, "second_wp": 0, "both_wp": 0}
    for paper in PAPERS:
        first = [r for r in load_jsonl(PP / "coverage" / f"{paper}.jsonl") if "verdict" in r]
        second = [r for r in load_jsonl(PP / "coverage_second" / f"{paper}.jsonl") if "verdict" in r]
        un1 = next((r["unmatched_steps"] for r in load_jsonl(PP / "coverage" / f"{paper}.jsonl") if "unmatched_steps" in r), None)
        un2 = next((r["unmatched_steps"] for r in load_jsonl(PP / "coverage_second" / f"{paper}.jsonl") if "unmatched_steps" in r), None)
        pairs = match(first, second)
        a = agreement(first, second, pairs)
        mi = {i for i, _, _ in pairs}
        mj = {j for _, j, _ in pairs}
        rec = {"first_n": len(first), "second_n": len(second),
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
    (PP / "coverage_second" / "agreement.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print("totals:", tot)
    return 0


if __name__ == "__main__":
    sys.exit(main())
