"""Independent computation of the four pre-specified statistics on the bundled
HMP2/IBDMDB tables (results/paper_plan_provenance/PRESPECIFIED_COMPARISON.md).

This script does not use the platform. It reads the three bundled tables with
pandas and computes S1 to S4 with numpy and scipy, so that the paper's
statements, an ordinary analysis of the same data and the platform's own
outputs can be put side by side.

Usage:  python3 scripts/ibd_own_data_comparison.py
Writes results/paper_plan_provenance/ibd_own_data_independent.json
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
SOFTWARE = ROOT.parent
DATA = SOFTWARE / "sample_data" / "collections" / "hmp2_ibdmdb_2019"
OUT = ROOT / "results" / "paper_plan_provenance" / "ibd_own_data_independent.json"
N_PERM = 999
SEED = 20261214


def bray_curtis(a: np.ndarray) -> np.ndarray:
    """Dissimilarity matrix of rows of ``a`` (samples x features), chunked."""
    n = a.shape[0]
    d = np.zeros((n, n))
    s = a.sum(axis=1)
    for i in range(0, n, 256):
        block = a[i:i + 256]
        num = np.abs(block[:, None, :] - a[None, :, :]).sum(axis=2)
        d[i:i + 256] = num / (s[i:i + 256, None] + s[None, :])
    return d


def permanova(d: np.ndarray, groups: np.ndarray, n_perm: int = N_PERM, seed: int = SEED) -> dict:
    """One-factor PERMANOVA on a dissimilarity matrix (Anderson 2001)."""
    n = d.shape[0]
    labels = sorted(set(groups))
    def ss(g):
        within = 0.0
        for lab in labels:
            idx = np.where(g == lab)[0]
            m = len(idx)
            if m > 1:
                within += d[np.ix_(idx, idx)].sum() / (2.0 * m)
        total = d.sum() / (2.0 * n)
        return total - within, within
    among, within = ss(groups)
    a, b = len(labels) - 1, n - len(labels)
    f_stat = (among / a) / (within / b) if within > 0 else float("nan")
    r2 = among / (among + within)
    rng = np.random.default_rng(seed)
    count = 0
    for _ in range(n_perm):
        am, wi = ss(rng.permutation(groups))
        if wi <= 0 or (am / a) / (wi / b) >= f_stat:
            count += 1
    return {"pseudo_F": round(float(f_stat), 3), "R2": round(float(r2), 4),
            "p": round((count + 1) / (n_perm + 1), 4), "n_permutations": n_perm,
            "n_samples": int(n), "group_sizes": {str(l): int((groups == l).sum()) for l in labels}}


def bh(p: np.ndarray) -> np.ndarray:
    m = len(p)
    order = np.argsort(p)
    q = np.empty(m)
    prev = 1.0
    for rank in range(m - 1, -1, -1):
        i = order[rank]
        prev = min(prev, p[i] * m / (rank + 1))
        q[i] = prev
    return q


def diversities(mat: np.ndarray) -> dict:
    p = mat / mat.sum(axis=1, keepdims=True)
    shannon = -(np.where(p > 0, p * np.log(p), 0.0)).sum(axis=1)
    gini_simpson = 1.0 - (p ** 2).sum(axis=1)
    return {"Shannon": shannon, "Gini-Simpson": gini_simpson}


def by_group(values: dict, groups: np.ndarray) -> dict:
    out = {}
    for name, v in values.items():
        # the omnibus test across the groups with its statistic (round-5 review, R2-m5: the figure printed the
        # platform's Kruskal-Wallis P and the independent pairwise tests, so a reader could not tell which
        # test each number answered)
        h, p_kw = stats.kruskal(*[v[groups == g] for g in sorted(set(groups))])
        res = {"mean": {str(g): round(float(v[groups == g].mean()), 4) for g in sorted(set(groups))},
               "median": {str(g): round(float(np.median(v[groups == g])), 4) for g in sorted(set(groups))},
               "kruskal_H": round(float(h), 2), "kruskal_p": float(p_kw)}
        for g in ("CD", "UC"):
            if g in set(groups) and "nonIBD" in set(groups):
                res[f"{g}_below_nonIBD"] = bool(v[groups == g].mean() < v[groups == "nonIBD"].mean())
                res[f"{g}_vs_nonIBD_mannwhitney_p"] = float(stats.mannwhitneyu(v[groups == g], v[groups == "nonIBD"]).pvalue)
        out[name] = res
    return out


def main() -> None:
    meta = pd.read_csv(DATA / "data" / "hmp2_metadata_mgx_mbx.tsv", sep="\t")
    mgx = pd.read_csv(DATA / "hmp2_mgx_upload.tsv", sep="\t", index_col=0)
    mbx = pd.read_csv(DATA / "hmp2_mbx_upload.tsv", sep="\t", index_col=0)
    diag = meta.set_index("External ID")["diagnosis"]

    out = {"tables": {"mgx": {"features": int(mgx.shape[0]), "samples": int(mgx.shape[1])},
                      "mbx": {"features": int(mbx.shape[0]), "samples": int(mbx.shape[1])},
                      "metadata_rows": int(len(meta))}}

    # ---- S1 and S2: metagenomic species profiles by diagnosis
    X = mgx.T  # samples x features
    groups = diag.reindex(X.index).values
    keep = ~pd.isna(groups)
    X, groups = X.values[keep], groups[keep]
    out["S1_alpha_diversity_microbiome"] = {"n_samples": int(keep.sum()),
                                            "group_sizes": {str(g): int((groups == g).sum()) for g in sorted(set(groups))},
                                            **by_group(diversities(X), groups)}
    # S3: per-species Kruskal-Wallis by diagnosis on CLR values, BH-FDR
    p = X / X.sum(axis=1, keepdims=True)
    clr = np.log(p + 1e-6) - np.log(p + 1e-6).mean(axis=1, keepdims=True)
    pvals = np.array([stats.kruskal(*[clr[groups == g, j] for g in sorted(set(groups))]).pvalue for j in range(clr.shape[1])])
    q = bh(pvals)
    out["S3_species_by_diagnosis"] = {"model": "Kruskal-Wallis per species on CLR profiles; no random effect, no covariates",
                                      "n_species": int(clr.shape[1]), "n_FDR_below_0.05": int((q < 0.05).sum()),
                                      "n_FDR_below_0.10": int((q < 0.10).sum()),
                                      "top_species": [{"species": str(mgx.index[i]), "q": float(q[i])} for i in np.argsort(q)[:10]]}
    # S2: PERMANOVA on Bray-Curtis
    sub = np.random.default_rng(SEED).choice(len(groups), size=min(len(groups), 800), replace=False)
    out["S2_permanova_microbiome"] = {"note": "computed on a random subset of 800 samples for speed" if len(sub) < len(groups) else "all samples",
                                      **permanova(bray_curtis(X[sub]), groups[sub])}

    # ---- S4: metabolome diversity by diagnosis
    M = mbx.T
    gm = diag.reindex(M.index).values
    keepm = ~pd.isna(gm)
    out["S4_alpha_diversity_metabolome"] = {"n_samples": int(keepm.sum()),
                                            "group_sizes": {str(g): int((gm[keepm] == g).sum()) for g in sorted(set(gm[keepm]))},
                                            **by_group(diversities(M.values[keepm]), gm[keepm])}
    out["shared_sample_ids_mgx_mbx"] = int(len(set(mgx.columns) & set(mbx.columns)))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1))
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
