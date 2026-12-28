"""Where the two calibrated modules depart from the nominal null: the shape of the null P values.

scripts/null_calibration.py records, for four inferential modules, the type-I rate at 0.05 and the
Kolmogorov-Smirnov distance from the uniform. A reader who is told that a module "departs" needs the
direction and the place of the departure, which two numbers cannot give (round-4 review, R2-M5: the
manuscript said the two modules departed "in opposite directions" while both were below the nominal
rate). This script repeats designs A and B of that script with the same seeds and the same real
service functions, keeps every null P value, and records the shape: the share below 0.01, 0.05, 0.10
and 0.25, the share in each decile, the number of distinct values (a discrete test statistic gives a
discrete null distribution) and the largest point masses. Designs C and D are not repeated: the
envfit permutation P values did not depart (D 0.048, p 0.12) and the causal-effect module is
assessed by coverage, not by a P-value distribution.

Run inside the backend image with the commit's app mounted read-only:

    docker run --rm --network none -e BACKEND_ROOT=/app/app -e PAPER_RESULTS=/out \
        -v <snapshot>/backend/app:/app/app:ro -v <paper>/scripts:/paper-scripts:ro -v <out>:/out \
        -w /paper-scripts meta2banalyst-backend:local python null_calibration_shape.py

Writes <PAPER_RESULTS>/null_calibration_shape.json; the manuscript reads it through scripts/paper_numbers.py.
"""
import json
import os
import sys
import time

RESULTS_DIR = os.environ.get("PAPER_RESULTS", "/paper_results")

import numpy as np
import pandas as pd

sys.path.insert(0, os.environ.get("BACKEND_ROOT", "/app"))
from app.services.differential_prevalence import run_differential_prevalence  # noqa: E402
from app.services.metabolite_enrichment import run_metabolite_class_enrichment  # noqa: E402

CUTS = (0.01, 0.05, 0.10, 0.25, 0.50)


def shape(p) -> dict:
    p = np.asarray(p, dtype=float)
    hist, _ = np.histogram(p, bins=np.linspace(0, 1, 11))
    values, counts = np.unique(np.round(p, 6), return_counts=True)
    top = sorted(zip(counts.tolist(), values.tolist()), reverse=True)[:6]
    return {
        "n": int(p.size),
        "share_below": {str(c): round(float((p < c).mean()), 4) for c in CUTS},
        "share_equal_1": round(float((p >= 1).mean()), 4),
        "deciles": [round(float(h) / p.size, 4) for h in hist],
        "n_distinct": int(values.size),
        "largest_point_masses": [{"value": v, "share": round(c / p.size, 4)} for c, v in top],
    }


OUT = {"_designs": "designs A and B of scripts/null_calibration.py, same seeds, same real service functions"}

# ── A. differential prevalence: 200 null replicates x 30 features (20 + 20 samples, equal prevalence)
t0 = time.time()
N_FEAT, N_PER_GROUP, REPS = 30, 20, 200
prevs = np.linspace(0.1, 0.9, N_FEAT)
p_null = []
for rep in range(REPS):
    rng = np.random.default_rng(7000 + rep)
    det = rng.random((N_FEAT, 2 * N_PER_GROUP)) < np.repeat(prevs[:, None], 2 * N_PER_GROUP, axis=1)
    df = pd.DataFrame(det.astype(float), index=[f"f{i}" for i in range(N_FEAT)],
                      columns=[f"s{j}" for j in range(2 * N_PER_GROUP)])
    meta = pd.DataFrame({"grp": ["A"] * N_PER_GROUP + ["B"] * N_PER_GROUP}, index=df.columns)
    res = run_differential_prevalence(df, meta, group_column="grp", n_draws=4000, random_state=rep)
    p_null += [r["p_two_sided"] for r in res["table"]]
OUT["differential_prevalence"] = shape(p_null)
OUT["differential_prevalence"]["design"] = f"{REPS} null replicates x {N_FEAT} features ({N_PER_GROUP}+{N_PER_GROUP} samples, equal prevalence)"
OUT["differential_prevalence"]["seconds"] = round(time.time() - t0, 1)
print("A", OUT["differential_prevalence"], flush=True)

# ── B. metabolite class enrichment: 1,000 draws of 12 significant from 60 features, 6 balanced classes
t0 = time.time()
UNIVERSE = [f"M{i:03d}" for i in range(60)]
CLASSES = [f"C{k}" for k in range(6)]
annotation = {f: CLASSES[i // 10] for i, f in enumerate(UNIVERSE)}
p_target, p_all = [], []
REPS_B = 1000
for rep in range(REPS_B):
    rng = np.random.default_rng(9000 + rep)
    sig = list(rng.choice(UNIVERSE, size=12, replace=False))
    res = run_metabolite_class_enrichment(sig, UNIVERSE, annotation)
    rows = res.get("enrichment_table") or []
    if isinstance(rows, dict):
        rows = list(rows.values())
    prow = {r.get("class", r.get("category")): r for r in rows}
    if "C3" in prow:
        p_target.append(prow["C3"].get("pvalue", prow["C3"].get("p")))
    p_all += [r.get("pvalue", r.get("p")) for r in rows if r.get("pvalue", r.get("p")) is not None]
OUT["metabolite_class_enrichment"] = shape([p for p in p_target if p is not None])
OUT["metabolite_class_enrichment"]["design"] = f"{REPS_B} draws of 12 significant from 60 features, 6 balanced classes (no planted enrichment); the P of one fixed class per draw, as in the record"
OUT["metabolite_class_enrichment"]["all_classes"] = shape(p_all)
OUT["metabolite_class_enrichment"]["all_classes"]["design"] = "the same draws, the P of every class (six per draw)"
OUT["metabolite_class_enrichment"]["seconds"] = round(time.time() - t0, 1)
print("B", OUT["metabolite_class_enrichment"], flush=True)

os.makedirs(RESULTS_DIR, exist_ok=True)
with open(f"{RESULTS_DIR}/null_calibration_shape.json", "w") as f:
    json.dump(OUT, f, indent=1)
print("wrote", f"{RESULTS_DIR}/null_calibration_shape.json")
