"""Figure 2 (v9). The module library and the acceptance matrix.

a  Modules by fidelity record and category (results/v9/module_registry_dump.json).
b  Every module on every bundled dataset (results/v9/sample_data_matrix.json):
   cells that completed, refused with a reason, or crashed, by dataset.
c  Refusals by the condition the module named, over all datasets.

Run from the figures/src directory:  python3 make_fig2_library_matrix_v9.py
"""
from __future__ import annotations

import matplotlib.pyplot as plt

from v5_common import AMBER, AMBER_TINT, BLUE, BLUE_TINT, GRAY, GRAY_TINT, GREEN, GREEN_TINT, INK, LGRAY, MM, RED, RED_TINT, RES, W_DOUBLE, load, panel_label, save

CAT = [("preprocessing", "Preprocessing"), ("individual_omics", "Single-omics analysis"), ("marker", "Marker discovery"),
       ("integration", "Multi-omics integration"), ("visualization", "Visualization and reporting")]
FID = [("published software", "Published software", BLUE), ("reimplementation", "Reimplementation", GREEN),
       ("in the style of", "In the style of", AMBER), ("approximation", "Approximation", RED), ("not stated", "No record", LGRAY)]
LABEL = {"microbiome": "Gingival cohort, genus table", "metabolome": "Gingival cohort, metabolome", "multi-omics": "Gingival cohort, both layers",
         "multi-site-multi-omics": "Saliva + urine; saliva metabolome", "hmp2-ibd-multi-omics": "HMP2/IBDMDB (public)", "metacardis-cardiometabolic": "MetaCardis (public)",
         "crc-shotgun": "Colorectal cancer (public)", "2brad-m-example": "Upload example: 2bRAD-M", "humann3-page-example": "Upload example: HUMAnN3"}
ORDER = ["microbiome", "metabolome", "multi-omics", "multi-site-multi-omics", "hmp2-ibd-multi-omics", "metacardis-cardiometabolic", "crc-shotgun", "2brad-m-example", "humann3-page-example"]
FS = 6.5


def main() -> None:
    reg = load(RES / "v9" / "module_registry_dump.json")
    mx = load(RES / "v9" / "sample_data_matrix.json")
    fig = plt.figure(figsize=(W_DOUBLE, 118 * MM))
    gs = fig.add_gridspec(2, 2, width_ratios=[1.0, 1.15], height_ratios=[1.0, 1.0], hspace=0.62, wspace=0.55, left=0.075, right=0.985, top=0.93, bottom=0.14)

    # ── a: fidelity record by category ────────────────────────────────
    ax = fig.add_subplot(gs[0, 0])
    panel_label(ax, "a", dx=-0.16, dy=0.03)
    counts = {c: {f: 0 for f, _, _ in FID} for c, _ in CAT}
    for m in reg["modules"].values():
        counts[m["category"]][m["fidelity"]] += 1
    xs = range(len(CAT))
    left = [0] * len(CAT)
    for f, label, colour in FID:
        vals = [counts[c].get(f, 0) for c, _ in CAT]
        ax.bar(xs, vals, bottom=left, color=colour, width=0.62, edgecolor="white", linewidth=0.5, label=label)
        left = [l + v for l, v in zip(left, vals)]
    for i in range(len(CAT)):
        ax.text(i, left[i] + 0.6, str(left[i]), ha="center", va="bottom", fontsize=FS, color=INK)
    ax.set_xticks(list(xs)); ax.set_xticklabels(["Preproc.", "Single-\nomics", "Marker", "Multi-\nomics", "Visual."], fontsize=FS)
    ax.set_ylabel("Modules", fontsize=FS); ax.tick_params(axis="y", labelsize=FS - 0.5)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_ylim(0, max(left) * 1.5)
    ax.legend(fontsize=FS - 1.0, frameon=False, ncol=3, loc="upper center", bbox_to_anchor=(0.5, 1.17), handlelength=0.9, columnspacing=0.8)

    # ── b: outcomes by dataset ────────────────────────────────────────
    ax = fig.add_subplot(gs[0, 1])
    panel_label(ax, "b", dx=-0.13, dy=0.03)
    ds = [d for d in ORDER if d in mx["by_dataset"]] + [d for d in mx["by_dataset"] if d not in ORDER]
    ys = list(range(len(ds)))[::-1]
    comp = [mx["by_dataset"][d]["complete"] for d in ds]
    ref = [mx["by_dataset"][d]["refused"] for d in ds]
    cr = [mx["by_dataset"][d]["crash"] for d in ds]
    ax.barh(ys, comp, color=GREEN, height=0.66, label="Completed with a result")
    ax.barh(ys, ref, left=comp, color=AMBER, height=0.66, label="Refused, with a reason")
    ax.barh(ys, cr, left=[a + b for a, b in zip(comp, ref)], color=RED, height=0.66, label="Crashed or timed out")
    for y, c_, r_ in zip(ys, comp, ref):
        ax.text(c_ + r_ + 1.0, y, f"{c_} / {r_}", va="center", fontsize=FS - 1.0, color=INK)
    ax.set_yticks(ys); ax.set_yticklabels([LABEL.get(d, d) for d in ds], fontsize=FS)
    ax.set_xlim(0, mx["n_modules"] + 14); ax.set_xlabel("Modules", fontsize=FS)
    ax.tick_params(axis="x", labelsize=FS - 0.5)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(fontsize=FS - 1.0, frameon=False, ncol=3, loc="upper center", bbox_to_anchor=(0.5, 1.17), handlelength=0.9, columnspacing=0.8)

    # ── c: refusals by condition named ────────────────────────────────
    ax = fig.add_subplot(gs[1, :])
    panel_label(ax, "c", dx=-0.065, dy=0.03)
    reasons = mx["all_reasons"][:9][::-1]
    names = [n for n, _ in reasons]; vals = [v for _, v in reasons]
    ax.barh(range(len(names)), vals, color=AMBER, height=0.62)
    for i, v in enumerate(vals):
        ax.text(v + 1.5, i, str(v), va="center", fontsize=FS, color=INK)
    ax.set_yticks(range(len(names))); ax.set_yticklabels(names, fontsize=FS)
    ax.set_xlabel(f"Refused cells, by the condition the module named ({mx['refused']} of {mx['cells']} cells; {mx['complete']} completed, {mx['crash']} crashed)", fontsize=FS)
    ax.tick_params(axis="x", labelsize=FS - 0.5)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_xlim(0, max(vals) * 1.18)
    save(fig, "Fig2_library_matrix")


if __name__ == "__main__":
    main()
