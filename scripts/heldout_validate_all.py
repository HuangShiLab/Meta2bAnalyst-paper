"""Run the item validator on every request set and store what it reported.

scripts/validate_heldout_items.py was written for set E and is applied to every
set whose source texts are saved. Set A's source texts were not kept, so set A
is run without sources (only the checks that need no source text apply).

Usage:  python3 scripts/heldout_validate_all.py
Writes results/heldout_validation.json.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PB = ROOT / "results" / "planner_benchmark"


def main() -> int:
    out = {}
    for s in "abcdefgh":
        f = PB / f"heldout_{s}_items.json"
        if not f.exists():
            continue
        src = PB / "sources" / s
        cmd = [sys.executable, str(ROOT / "scripts" / "validate_heldout_items.py"), "--items", str(f)]
        if src.exists():
            cmd += ["--sources", str(src)]
        earlier = [str(PB / f"heldout_{x}_items.json") for x in "abcdefg" if x < s and (PB / f"heldout_{x}_items.json").exists()]
        if earlier:
            cmd += ["--earlier", *earlier]
        p = subprocess.run(cmd, capture_output=True, text=True)
        text = p.stdout + p.stderr
        problems = re.findall(r"^  - (.+)$", text, flags=re.M)
        quotes = re.search(r"quotes? verbatim[^\n]*", text)
        out[s.upper()] = {"sources_available": src.exists(), "passed": p.returncode == 0 and "ALL CHECKS PASSED" in text,
                          "n_items": len(json.loads(f.read_text())["items"]), "problems": problems,
                          "summary": [l for l in text.splitlines() if l.startswith(("languages", "sources", "contexts", "quotes"))]}
    (ROOT / "results" / "heldout_validation.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    for s, x in out.items():
        print(s, "passed" if x["passed"] else f"{len(x['problems'])} problems", "|", "; ".join(x["problems"])[:300])
    return 0


if __name__ == "__main__":
    sys.exit(main())
