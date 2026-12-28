"""The platform's side of the own-data comparison, copied from the replay records.

results/paper_plan_provenance/own_data_comparison.json holds, for each of the four pre-specified statements, the paper's
words, an independent computation and the platform's outputs. The platform's outputs are not typed: this script copies
them from the two records of the IBD plan's execution on the HMP2/IBDMDB tables (the replay of the plan as generated and
the run with one parameter set by hand), and leaves every other field as it is.

Run from the paper repository after the two records were (re)written:  python3 scripts/ibd_own_data_platform.py
"""
from __future__ import annotations

import json
from pathlib import Path

PP = Path(__file__).resolve().parents[1] / "results" / "paper_plan_provenance"


def stats(step: dict) -> dict:
    return ((step.get("payload") or step).get("summary") or {}).get("statistics") or {}


def main() -> int:
    plan = json.loads((PP / "lloydprice2019_ibd@hmp2_ibdmdb.json").read_text())
    corrected = json.loads((PP / "lloydprice2019_ibd@hmp2_ibdmdb_permanova_corrected.json").read_text())
    own = json.loads((PP / "own_data_comparison.json").read_text())
    by = {s["id"]: s for s in plan["steps"]}
    cor = {s["id"]: s for s in corrected["steps"]}

    a = stats(by["step6_alpha"])
    own["S1"]["platform_plan_as_generated"] = {"module": by["step6_alpha"]["module"], "test": a.get("test_method"),
                                               "shannon_p": a.get("shannon_pvalue"), "simpson_p": a.get("simpson_pvalue")}
    own["S2"]["platform_plan_as_generated"] = {"outcome": by["step7_permanova_mb"]["outcome"], "error": by["step7_permanova_mb"].get("error")}
    own["S2"]["platform_one_parameter_set_by_hand"] = dict(stats(cor["step7_permanova_mb"]))
    m = stats(by["step11_maaslin"])
    own["S3"]["platform_plan_as_generated"] = {"module": by["step11_maaslin"]["module"], "n_significant": m.get("n_significant")}
    v = stats(by["step17_volcano"])
    own["S3"]["platform_volcano_step"] = {k: v.get(k) for k in ("test_method", "transformation", "UC significant", "nonIBD significant", "n_significant_total")}
    own["S4"]["platform_plan_as_generated"] = {"module": by["step9_mbx_alpha"]["module"],
                                               "statistics_returned": ((by["step9_mbx_alpha"].get("payload") or {}).get("summary") or {}).get("statistics")}
    own["_platform"] = {"what": "the platform's outputs copied by scripts/ibd_own_data_platform.py from the replay records; the papers' words, the independent "
                                "computations and the readings are not touched",
                        "replay_date": plan["date"], "corrected_run_date": corrected.get("date")}
    (PP / "own_data_comparison.json").write_text(json.dumps(own, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps({k: own[k] for k in ("S1", "S2", "S3", "S4")}, ensure_ascii=False, indent=1)[:1600])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
