"""Draft results/literal_numerals_allowlist.json from the typed-numeral audit.

Every typed numeral that scripts/audit_literal_numbers.py classes as data-like
needs an allow-list entry: a reason (what the number is) and one context
substring per place it occurs. This script collects the unaccounted tokens with
their contexts and writes the file skeleton, with the reason fields left as
"TODO" so that filling them in is a deliberate act; a reason that is still
TODO fails the audit just as a missing entry does. Tokens the current build no
longer contains are dropped, so the allow-list cannot outlive the numerals it
accounts for.

Usage:  python3 scripts/make_literal_allowlist.py   (after scripts/audit_literal_numbers.py)
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NUM = ROOT / "results" / "literal_numerals.json"
ALLOW = ROOT / "results" / "literal_numerals_allowlist.json"


def main() -> None:
    rows = json.loads(NUM.read_text())
    allow = json.loads(ALLOW.read_text()) if ALLOW.exists() else {}
    present = {e["token"] for e in rows if e["class"] == "typed"}
    stale = [t for t in allow if t not in present]
    for t in stale:
        del allow[t]
    n_new = 0
    for e in rows:
        if e["class"] != "typed":
            continue
        tok = e["token"]
        entry = allow.setdefault(tok, {"reason": "TODO", "contexts": []})
        if e["context"] not in entry["contexts"]:
            entry["contexts"].append(e["context"])
            n_new += 1
    ctx = {}
    for e in rows:
        if e["class"] == "typed":
            ctx.setdefault(e["token"], []).append(e["context"])
    for t, entry in allow.items():
        entry["contexts"] = [c for c in entry["contexts"] if c in ctx.get(t, [])] or entry["contexts"]
    ALLOW.write_text(json.dumps(allow, ensure_ascii=False, indent=1) + "\n")
    todo = sum(1 for v in allow.values() if v["reason"] == "TODO")
    print(f"{len(allow)} tokens in the allow-list, {todo} without a reason; {n_new} contexts added this run; {len(stale)} stale removed")
    for tok, v in sorted(allow.items()):
        if v["reason"] == "TODO":
            print(f"  TODO {tok}: {v['contexts'][0][:60]}")


if __name__ == "__main__":
    main()
