"""Build the input a planning session may see for one prompt version.

For every held-out set this writes

  results/planner_benchmark/llm_planner/v<version>/set_<X>.input.json

holding the request id, the session's files, the omics availability and the
request text, in set order. It carries no reference module, no refusal
expectation and no provenance: a planning session cannot see the answers.

Usage:  python3 scripts/llm_planner_pack.py --version 0
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PB = ROOT / "results" / "planner_benchmark"
LP = PB / "llm_planner"
CATALOGUE = PB / "heldout_b_module_catalogue.txt"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--version", type=int, required=True)
    a = ap.parse_args()
    prompt = LP / f"prompt_v{a.version}.md"
    assert prompt.exists(), prompt
    out_dir = LP / f"v{a.version}"
    out_dir.mkdir(exist_ok=True)
    meta = {
        "prompt_file": prompt.name,
        "prompt_sha256": hashlib.sha256(prompt.read_bytes()).hexdigest(),
        "catalogue_file": CATALOGUE.name,
        "catalogue_sha256": hashlib.sha256(CATALOGUE.read_bytes()).hexdigest(),
        "sets": {},
    }
    for s in [x for x in "abcdefgh" if (PB / f"heldout_{x}_items.json").exists()]:
        d = json.loads((PB / f"heldout_{s}_items.json").read_text())
        requests = []
        for it in d["items"]:
            requests.append({
                "id": it["id"],
                "lang": it.get("lang"),
                "session_files": it["ctx"]["files"],
                "available_data": it["ctx"].get("available_data"),
                "request": it["query"],
            })
        out = out_dir / f"set_{s.upper()}.input.json"
        payload = {"catalogue_file": CATALOGUE.name, "prompt_file": prompt.name, "requests": requests}
        text_new = json.dumps(payload, ensure_ascii=False, indent=1)
        if not out.exists() or out.read_text() != text_new:
            out.write_text(text_new)
        # nothing that reveals an answer may be in the file
        text = out.read_text()
        for banned in ('"ref"', "expect_refusal", "refusal_reason", "provenance", '"tier"', '"paper"'):
            assert banned not in text, banned
        meta["sets"][s.upper()] = {"file": out.name, "n_requests": len(requests),
                                   "sha256": hashlib.sha256(out.read_bytes()).hexdigest()}
    (out_dir / "INPUT_MANIFEST.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1))
    print(json.dumps(meta, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
