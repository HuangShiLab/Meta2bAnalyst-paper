"""Collect the v9 evidence that is read from the software tree itself: the
demo datasets (their shapes), the playbooks, and the tests that guard access
control. Nothing here is typed; every number is counted from the files.

    python3 scripts/v9_software_facts.py --software /path/to/Meta2bAnalyst --commit <sha>

Writes results/v9/demos.json, results/v9/playbooks.json,
results/v9/access_control.json and results/v9/planted_tests.json.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
V9 = ROOT / "results" / "v9"


def shape(path: Path) -> list[int]:
    """[features, samples] of a features-x-samples table: first row and first column are labels;
    a .csv is comma-separated; a taxonomy table carries seven label columns before its samples."""
    delim = "," if path.suffix == ".csv" else "\t"
    with path.open(newline="") as fh:
        reader = csv.reader(fh, delimiter=delim)
        header = next(reader)
        n_rows = sum(1 for _ in reader)
    labels = 7 if header[:1] == ["Kingdom"] else 1
    return [n_rows, len(header) - labels]


def metadata_shape(path: Path) -> list[int]:
    with path.open(newline="") as fh:
        rows = list(csv.reader(fh, delimiter="\t"))
    return [len(rows) - 1, len(rows[0])]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--software", required=True)
    ap.add_argument("--commit", required=True)
    a = ap.parse_args()
    sw = Path(a.software)
    V9.mkdir(parents=True, exist_ok=True)

    # ── demo datasets: the selector entries and the tables behind them ──
    src = (sw / "frontend" / "src" / "lib" / "demoDatasets.ts").read_text()
    labels = re.findall(r'label:\s*"([^"]+)"', src)
    ids = re.findall(r'id:\s*"([^"]+)"', src)
    files = re.findall(r'\{ name: "([^"]+)", fileType: "([^"]+)" \}', src)
    # the file lists follow their dataset entry in order; split the source per entry
    entries = re.split(r"\n  \{\n    id: ", src)[1:]
    demo_dir = sw / "frontend" / "public" / "examples" / "demo"
    datasets = []
    for entry in entries:
        did = re.match(r'"([^"]+)"', entry).group(1)
        label = re.search(r'label:\s*"([^"]+)"', entry).group(1)
        description = " ".join(re.findall(r'"([^"]*)"', re.search(r"description:\s*\n?\s*(.*?),\n    sessionName", entry, re.S).group(1)))
        names = re.findall(r'\{ name: "([^"]+)", fileType: "([^"]+)" \}', entry)
        tables = []
        for name, ftype in names:
            p = demo_dir / did / name
            tables.append({"name": name, "file_type": ftype, "shape": (metadata_shape(p) if ftype == "metadata" else shape(p)) if p.exists() else None})
        datasets.append({"id": did, "label": label, "description": description, "n_files": len(names), "tables": tables})
    assert len(datasets) == len(ids), (len(datasets), len(ids))
    # the public cuts: the levels of their grouping column, counted from the metadata file
    group_column = {"hmp2-ibd-multi-omics": ("HMP2_metadata.tsv", "diagnosis"),
                    "crc-shotgun": ("thomas_metadata.tsv", "Group"),
                    "metacardis-cardiometabolic": ("MetaCardis_metadata.tsv", "status")}
    public = []
    for d in datasets:
        if d["id"] not in group_column:
            continue
        name, column = group_column[d["id"]]
        with (demo_dir / d["id"] / name).open(newline="") as fh:
            rows = list(csv.DictReader(fh, delimiter="\t"))
        counts: dict = {}
        for row in rows:
            counts[row[column]] = counts.get(row[column], 0) + 1
        d["group_column"] = column
        d["groups"] = dict(sorted(counts.items()))
        d["n_participants"] = len(rows)
        public.append(d)
    (V9 / "demos.json").write_text(json.dumps({
        "_meta": {"software_commit": a.commit, "how": "frontend/src/lib/demoDatasets.ts and the tables under frontend/public/examples/demo/"},
        "n_datasets": len(datasets), "n_public": len(public), "datasets": datasets,
    }, ensure_ascii=False, indent=1) + "\n")
    print(f"demos: {len(datasets)} datasets, {len(public)} public")

    # ── playbooks ──
    pb_ids = sorted(p.stem for p in (sw / "backend" / "app" / "agent" / "playbooks").glob("*.json"))
    protocol = [p for p in pb_ids if p.startswith("multiomics_protocol_")]
    (V9 / "playbooks.json").write_text(json.dumps({
        "_meta": {"software_commit": a.commit, "how": "playbook definition files in backend/app/agent/playbooks/"},
        "n_playbooks": len(pb_ids), "ids": pb_ids, "n_protocol": len(protocol), "protocol_ids": protocol,
    }, ensure_ascii=False, indent=1) + "\n")
    print(f"playbooks: {len(pb_ids)} ({len(protocol)} protocol)")

    # ── tests that guard access control ──
    guard_files = ["test_mcp_server_auth.py", "test_session_access_guard.py", "test_sse_json.py", "test_deterministic.py"]
    counts = {f: len(re.findall(r"def test_", (sw / "backend" / "tests" / f).read_text())) for f in guard_files}
    wf = (sw / "backend" / "tests" / "test_api_workflows.py").read_text()
    owner = re.search(r"class TestWorkflowOwnership.*?(?=\nclass |\Z)", wf, re.S)
    migr = re.search(r"class TestOwnershipMigration.*?(?=\nclass |\Z)", wf, re.S)
    counts["test_api_workflows.py::TestWorkflowOwnership"] = len(re.findall(r"def test_", owner.group(0))) if owner else 0
    counts["test_api_workflows.py::TestOwnershipMigration"] = len(re.findall(r"def test_", migr.group(0))) if migr else 0
    e2e = sorted(p.name for p in (sw / "frontend" / "e2e").glob("*.spec.ts"))
    (V9 / "access_control.json").write_text(json.dumps({
        "_meta": {"software_commit": a.commit, "how": "test functions counted per file (def test_)"},
        "tests": counts, "total": sum(counts.values()), "e2e_specs": e2e,
    }, ensure_ascii=False, indent=1) + "\n")
    print("access-control and determinism tests:", counts)

    # ── reimplementations held to planted-structure tests ──
    # A reimplementation is listed here when a test file at the commit plants a structure in synthetic
    # data and a test requires the method to recover it; the script verifies the marker word and lists
    # the tests that name the planted truth. The other reimplementation (sparse CCA) has behaviour
    # tests only and is not counted.
    # The cross-site PERMANOVA plants a driver in one body site's features and requires that site
    # to outrank a noise site; its file names this in test_signal_site_outranks_noise_site. Its
    # reimplementation of vegan::adonis2 is additionally held to an equivalence test with the R
    # function (test_public_demo_fixes.py, run in the image with R).
    planted = {"mmvec": ("test_mmvec.py", "planted"), "halla": ("test_halla.py", "planted"),
               "snf": ("test_subtyping.py", "planted"), "icluster": ("test_subtyping.py", "planted"),
               "adjusted_association": ("test_adjusted_association.py", "planted"),
               "partial_mantel": ("test_partial_mantel.py", "manufactured"),
               "bidirectional_mediation": ("test_mediation_analysis.py", "planted"),
               "opls_da": ("test_opls_da.py", "planted"),
               "cross_site_permanova": ("test_cross_site_omics.py", "outranks"),
               # Procrustes: a rotated, scaled copy of a configuration must fit perfectly, and the statistic
               # must equal scipy.spatial.procrustes to 1e-12 (test_rotated_scaled_copy_fits_perfectly)
               "procrustes": ("test_verification_fixes.py", "rotated"),
               # SPIEC-EASI: six planted pairs and two planted blocks in compositional counts; every pair must be
               # in the selected network, at least 0.8 of its edges planted, and the network at most half dense
               # (test_planted_edges_are_recovered_and_the_network_is_far_from_complete)
               "spiec_easi": ("test_spiec_easi_stars.py", "planted_edges")}
    found = {}
    for module, (fname, marker) in planted.items():
        text = (sw / "backend" / "tests" / fname).read_text()
        tests = re.findall(r"def (test_\w+)", text)
        names = [t for t in tests if re.search(r"planted|recover|manufactur|confound|top_vip|chain_detected|outranks|rotated", t)]
        assert marker in text.lower() and names, (module, fname)
        found[module] = {"file": fname, "tests_in_file": len(tests), "tests_naming_the_planted_truth": names}
    eq = (sw / "backend" / "tests" / "test_public_demo_fixes.py").read_text()
    assert "def test_db_permanova_matches_vegan_adonis2" in eq
    found["cross_site_permanova"]["equivalence_test"] = "test_public_demo_fixes.py::test_db_permanova_matches_vegan_adonis2 (vegan::adonis2 on the same permutation set)"
    (V9 / "planted_tests.json").write_text(json.dumps({
        "_meta": {"software_commit": a.commit,
                  "how": "test files at the commit in which a structure planted in synthetic data must be recovered; marker word and test names verified by this script"},
        "n": len(found), "modules": found,
    }, ensure_ascii=False, indent=1) + "\n")
    print(f"reimplementations with planted-structure tests: {len(found)} ->", sorted(found))

    # ── fixture-replay test files: how many tests, and which fixtures they name ──
    pb_text = (sw / "backend" / "tests" / "test_playbooks.py").read_text()
    pp_text = (sw / "backend" / "tests" / "test_paper2agent_regression.py").read_text()
    pb_ids = sorted({m for m in re.findall(r'"([a-z0-9_]+)"', pb_text)
                     if (sw / "backend" / "app" / "agent" / "playbooks" / f"{m}.json").exists()})
    paper_ids = sorted(set(re.findall(r'"([a-z]+20\d{2}[a-z0-9_]*)"', pp_text)))
    (V9 / "fixture_tests.json").write_text(json.dumps({
        "_meta": {"software_commit": a.commit, "how": "test functions counted per file (def test_); fixtures named = string literals "
                  "in the file that match a playbook file or a paper-plan fixture at the commit"},
        "playbooks": {"file": "test_playbooks.py", "tests": len(re.findall(r"def test_", pb_text)), "playbooks_named": pb_ids},
        "paper_plans": {"file": "test_paper2agent_regression.py", "tests": len(re.findall(r"def test_", pp_text)),
                        "paper_plans_named": paper_ids},
    }, ensure_ascii=False, indent=1) + "\n")
    print("fixture-replay tests:", len(re.findall(r"def test_", pb_text)), "playbook tests naming", pb_ids, ";",
          len(re.findall(r"def test_", pp_text)), "paper-plan tests naming", paper_ids)
    return 0


if __name__ == "__main__":
    sys.exit(main())
