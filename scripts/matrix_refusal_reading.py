"""A second reading of every refusal text of the acceptance matrix, and a mechanical screen of the same texts.

The acceptance matrix classes a caught error as refused whatever its text, so that a module bug that raises a
catchable exception would sit in the same class as an intended, informative refusal (round-5 review, R2-M3).
The agent session that ran the matrix read every text once, without a second reader. This script records two
further readings of the same 260 texts, each written by one isolated session blind to the other and to the
first reading under one rule fixed before either started (REFUSAL_TEXT_READING_RULE.md, copied beside the
readings), and a screen that needs no reader: the texts are searched for the signatures of a software fault.

Run from the paper repository:  python3 scripts/matrix_refusal_reading.py
Reads  results/v9/matrix_refusal_reading/reader{1,2}.json (as written by the two sessions),
      results/v9/matrix_refusal_reading/refusal_texts.json (the texts as read, with their cell) and
      docs/validation/sample_data_modules/matrix.json of the software repository at the release commit
      (to state whether the texts the release commit produced are those that were read).
Writes results/v9/matrix_refusal_reading.json.
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "results" / "v9"
SOFTWARE = ROOT.parent
CLASSES = {"A": "names a missing input", "B": "names a condition the data do not meet", "C": "environment",
           "D": "fault", "E": "unclear"}
# the signatures of a software fault: Python error classes and the wording of an interpreter or library error
# (case-sensitive: the executor's own wrapper, "<module> returned an error: <message>", carries the lower-case word)
FAULT = re.compile(r"\b[A-Z][A-Za-z]*(Error|Exception)\b|Traceback|NoneType|unsupported operand|has no attribute|not subscriptable|"
                   r"out of range|too many values|cannot convert|unexpected keyword|positional argument|LinAlgError|did not converge|"
                   r"\.py[\"'], line|^['\"]None['\"]$|(?i:internal error|something went wrong)", re.M)


def kappa(a: list[str], b: list[str]) -> float | None:
    n = len(a)
    if not n:
        return None
    cats = set(a) | set(b)
    po = sum(x == y for x, y in zip(a, b)) / n
    pe = sum((a.count(c) / n) * (b.count(c) / n) for c in cats)
    return (po - pe) / (1 - pe) if pe < 1 else 1.0


def main() -> int:
    src = R / "matrix_refusal_reading"
    texts = json.loads((src / "refusal_texts.json").read_text())
    readers = {k: json.loads((src / f"reader{k}.json").read_text()) for k in (1, 2)}
    for k, rows in readers.items():
        if [r["id"] for r in rows] != [t["id"] for t in texts]:
            sys.exit(f"reader {k} did not return one object per text in order")
    per = {k: [r["class"] for r in rows] for k, rows in readers.items()}
    counts = {f"reader{k}": dict(Counter(v)) for k, v in per.items()}
    agree = [x == y for x, y in zip(per[1], per[2])]
    # the class "names what is missing or what fails": A and B together, the two readings of an informative refusal
    informative = {k: sum(c in ("A", "B") for c in v) for k, v in per.items()}
    names = {k: Counter((r["class"], r["names_the_thing"]) for r in rows if r["class"] in ("A", "B")) for k, rows in readers.items()}
    faults = [{"id": t["id"], "module": t["module"], "dataset": t["dataset"], "text": t["text"][:200], "signature": m.group(0)}
              for t in texts for m in [FAULT.search(t["text"] or "")] if m]
    # are the texts of the release commit's matrix those that were read? (cell by cell: module, dataset, text)
    mx = SOFTWARE / "docs" / "validation" / "sample_data_modules" / "matrix.json"
    same = None
    if mx.exists():
        cells = sorted((c["module"], c["dataset"], c.get("error") or "") for c in json.loads(mx.read_text()) if c.get("status") != "complete")
        read_cells = sorted((t["module"], t["dataset"], t["text"]) for t in texts)
        # the texts the matrix produces that were not read (the record was re-taken after the eighth review's fixes), and those read that it
        # no longer produces; the new ones are screened here and read by two blind sessions under the same rule (reader*_changed.json)
        read_set = set(read_cells)
        new_texts = [{"module": m, "dataset": d, "text": t} for m, d, t in cells if (m, d, t) not in read_set]
        gone = [{"module": m, "dataset": d, "text": t} for m, d, t in read_cells if (m, d, t) not in set(cells)]
        new_faults = sum(1 for c in new_texts for m in [FAULT.search(c["text"] or "")] if m)
        same = {"n_cells_in_release_matrix": len(cells), "n_texts_read": len(read_cells), "identical_module_dataset_text": cells == read_cells,
                "n_texts_not_read": len(new_texts), "texts_not_read": new_texts, "n_texts_no_longer_produced": len(gone),
                "fault_signature_screen_of_the_release_matrix_texts": new_faults}
    out = {
        "_meta": {"what": "two blind readings of every refusal text of the acceptance matrix under one fixed rule, and a mechanical screen of the same texts for the signatures of a software fault",
                  "rule": "results/v9/matrix_refusal_reading/REFUSAL_TEXT_READING_RULE.md, written before either session started",
                  "readers": "two isolated model sessions, each given the rule and the texts only, blind to each other and to the reading the matrix's own session made",
                  "classes": CLASSES, "fault_signatures": FAULT.pattern,
                  "read_texts_of_the_release_matrix": same,
                  "limitation": "model sessions, not persons; the classification is of the text's wording, not of the module's behaviour"},
        "n_texts": len(texts), "class_counts": counts,
        "agreement": {"same_class": sum(agree), "different_class": [texts[i]["id"] for i, ok in enumerate(agree) if not ok],
                      "cohen_kappa": kappa(per[1], per[2]),
                      "both_informative_A_or_B": sum(x in ("A", "B") and y in ("A", "B") for x, y in zip(per[1], per[2])),
                      "any_D_or_E_by_either_reader": sum(x in ("D", "E") or y in ("D", "E") for x, y in zip(per[1], per[2]))},
        "informative_per_reader": informative,
        "names_the_specific_thing_among_A_B": {f"reader{k}": {str(kk): v for kk, v in c.items()} for k, c in names.items()},
        "fault_signature_screen": {"texts_with_a_signature": len(faults), "list": faults},
        "readings": {f"reader{k}": rows for k, rows in readers.items()},
    }
    (R / "matrix_refusal_reading.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps({**{k: out[k] for k in ("n_texts", "class_counts", "agreement", "informative_per_reader")}, "read_texts_of_the_release_matrix": same}, ensure_ascii=False, indent=1))
    print("fault-signature texts:", len(faults))
    return 0


if __name__ == "__main__":
    sys.exit(main())
