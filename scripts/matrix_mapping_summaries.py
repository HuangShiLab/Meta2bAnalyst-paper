"""Metadata summaries of the nine acceptance-matrix datasets for a blind second derivation of their parameter mappings.

Writes one JSON: per dataset, the layers uploaded (name, type, shape) and, per metadata table, its columns with dtype,
number of distinct values and a few example values. No parameter mapping is written here.

    python3 mapping_summaries.py <snapshot dir> <sample_data dir> <out json>
"""
import importlib.util
import json
import sys
from pathlib import Path

import pandas as pd

snap = Path(sys.argv[1])
sys.path.insert(0, str(snap / "scripts"))
spec = importlib.util.spec_from_file_location("mx", snap / "scripts" / "sample_data_module_matrix.py")
mx = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mx)
sample = Path(sys.argv[2])
out = {}
for dataset, files in mx.DATASETS.items():
    entry = {"layers": [], "metadata_tables": {}}
    for f in files:
        path = sample / f.get("dir", "") / f["name"]
        if f.get("root") == "examples":
            path = snap / "backend" / "examples" / f["name"]
        sep = "\t" if path.suffix in (".tsv", ".txt") else ","
        if f["file_type"] == "metadata":
            df = pd.read_csv(path, sep=sep, dtype=str, keep_default_na=False)
            cols = {}
            for c in df.columns:
                v = df[c]
                uniq = v.unique()
                cols[c] = {"n_distinct": int(len(uniq)), "examples": [str(x)[:40] for x in uniq[:8]],
                           "numeric_share": round(float(sum(1 for x in uniq if x.replace(".", "", 1).replace("-", "", 1).isdigit()) / max(1, len(uniq))), 2)}
            entry["metadata_tables"][f["name"]] = {"n_rows": int(len(df)), "columns": cols}
            entry["layers"].append({"name": f["name"], "type": "metadata", "shape": [int(df.shape[0]), int(df.shape[1])]})
        else:
            df = pd.read_csv(path, sep=sep, nrows=2, dtype=str, keep_default_na=False)
            n_feat = int(df.shape[0] if df.shape[0] == 2 else 0)
            with open(path) as fh:
                n_lines = sum(1 for _ in fh)
            entry["layers"].append({"name": f["name"], "type": f["file_type"], "shape": [max(0, n_lines - 1), int(df.shape[1])]})
    out[dataset] = entry
Path(sys.argv[3]).write_text(json.dumps(out, ensure_ascii=False, indent=1))
print({k: (len(v["layers"]), len(v["metadata_tables"])) for k, v in out.items()})
