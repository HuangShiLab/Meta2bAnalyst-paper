"""Whether every commit that fixed a defect the acceptance matrix exposed is contained in the release commit whose matrix record is distributed.

The defects and their fixing commits are those of Supplementary Table ``defects_found`` (read from ``results/supplementary_tables.md``);
the release commit is the one the distributed record names (``results/v9/sample_data_matrix.json``). For each fixing commit the
software repository's history is asked whether it is an ancestor of the release commit.

Run from the paper repository:  python3 scripts/fix_ancestry.py   (after build_supplementary.py has written the table)
Writes results/v9/fix_ancestry.json, which the next build of the Supplementary Information prints as the table's last column.
"""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "results"
SOFTWARE = ROOT.parent


def is_ancestor(commit: str, release: str) -> bool | None:
    try:
        out = subprocess.run(["git", "-C", str(SOFTWARE), "merge-base", "--is-ancestor", commit, release], capture_output=True, text=True)
    except OSError:
        return None
    return out.returncode == 0 if out.returncode in (0, 1) else None


def main() -> int:
    merged = json.loads((R / "v9" / "sample_data_matrix.json").read_text())
    release = merged.get("_meta", {}).get("commit") or merged.get("_meta", {}).get("software_commit")
    assert release, "the merged matrix record names no commit"
    table = (R / "supplementary_tables.md").read_text()
    i = table.index("Defects that the acceptance matrix exposed")
    block = table[i:table.find("\n## Table", i + 10)]
    commits = sorted(set(re.findall(r"\| ([0-9a-f]{7}) \|", block)))
    rows = [{"commit": c, "in_release": is_ancestor(c, release)} for c in commits]
    out = {"_meta": {"what": "for every commit that fixed a defect the acceptance matrix exposed, whether it is an ancestor of the release commit whose matrix record is distributed",
                     "how": "git merge-base --is-ancestor <fix> <release> in the software repository; the fixing commits are read from the defects table of the Supplementary Information; "
                            "the release commit is the one named by results/v9/sample_data_matrix.json",
                     "date": "2026-12-29"},
           "release_commit": release, "fixes": rows, "all_in_release": all(x["in_release"] for x in rows), "n_fixes": len(rows)}
    (R / "v9" / "fix_ancestry.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps({k: out[k] for k in ("release_commit", "all_in_release", "n_fixes")}), [(x["commit"], x["in_release"]) for x in rows])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
