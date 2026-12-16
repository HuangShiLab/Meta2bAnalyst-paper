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
        body = re.split(r"\n#\s*", abst[1], maxsplit=1)[0]
        n_words = bm.words(body)
        ok("L1 abstract within 150 words", n_words <= 150, f"{n_words} words")
    main = re.search(r"#\s*Introduction(.*?)#\s*Methods", built, re.S)
    if main:
        n_main = bm.words(main.group(1))
        ok("L2 main text (Introduction to Discussion) within 5,000 words", n_main <= 5000, f"{n_main} words")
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

    # 4. typed numerals
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "audit_literal_numbers.py")], capture_output=True, text=True)
    print(r.stdout.strip())
    ok("N1 typed numerals accounted", r.returncode == 0, (r.stderr or r.stdout).strip()[-400:])

    (R / "claim_checks.json").write_text(json.dumps({"failures": failures, "n_checks": len(checks), "checks": checks}, ensure_ascii=False, indent=1) + "\n")
    for c in checks:
        print(("PASS " if c["ok"] else "FAIL ") + c["id"] + ("" if c["ok"] else " — " + c["detail"]))
    print(f"{sum(c['ok'] for c in checks)} of {len(checks)} checks passed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
