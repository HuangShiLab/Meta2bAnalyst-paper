"""Figure 3 (validation composite) for the Meta2bAnalyst manuscript.

Data source (frozen): results/fig3_validation_data.json -- four-paper
per-step outcomes, five-playbook executions, and the playbook x dataset
boundary matrix.

Panels:
  a  per-paper step outcomes (executed / failed / cascade-skipped)
  b  playbook executions and role resolution
  c  playbook x dataset boundary matrix (mapped runs + capture/reject)

Run from figures/src:  python3 make_fig3_validation.py
Style follows make_figures.py (restrained palette, 7 pt, MM units).
"""
import json
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]          # figures/
DATA = ROOT.parent / "results" / "fig3_validation_data.json"
OUT = ROOT / "numbered"
OUT.mkdir(parents=True, exist_ok=True)

mpl.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans", "sans-serif"],
    "svg.fonttype": "none",
    "pdf.fonttype": 42,
    "font.size": 7,
    "axes.spines.right": False,
    "axes.spines.top": False,
    "axes.linewidth": 0.8,
    "legend.frameon": False,
})
INK = "#3A3A3A"
GRAY = "#8A8A8A"
BLUE = "#3E6FB0"
BLUE_TINT = "#E9F0F8"
GREEN = "#3C8C55"
GREEN_TINT = "#EAF4EC"
AMBER_TINT = "#FBF3E2"
RED = "#B4544E"
RED_TINT = "#F6E7E5"
MM = 1 / 25.4


def main() -> None:
    d = json.loads(DATA.read_text())
    fig = plt.figure(figsize=(180 * MM, 132 * MM))
    gs = fig.add_gridspec(2, 2, height_ratios=[1.0, 1.25],
                          width_ratios=[0.42, 0.58],
                          hspace=0.62, wspace=0.42,
                          left=0.205, right=0.975, top=0.93, bottom=0.06)

    # ── a: per-paper step outcomes ───────────────────────────────────
    ax = fig.add_subplot(gs[0, :])
    papers = d["papers"][::-1]
    y = np.arange(len(papers))
    ex = np.array([p["executed"] for p in papers])
    fa = np.array([p["failed"] for p in papers])
    sk = np.array([p["skipped"] for p in papers])
    ax.barh(y, ex, 0.58, color=GREEN, zorder=3, label="Executed")
    ax.barh(y, fa, 0.58, left=ex, color=RED, zorder=3, label="Failed")
    ax.barh(y, sk, 0.58, left=ex + fa, color=RED_TINT, edgecolor=RED,
            linewidth=0.6, zorder=3, label="Cascade-skipped")
    for i, p in enumerate(papers):
        tot = p["executed"] + p["failed"] + p["skipped"]
        note = f"{p['executed']}/{tot}"
        if p["failed"]:
            note += f"  ({p['failed']} failed" + \
                    (f" + {p['skipped']} skipped" if p["skipped"] else "") \
                    + ", missing study columns)"
        ax.text(tot + 0.4, i, note, va="center", fontsize=6,
                color=INK if not p["failed"] else RED)
    ax.set_yticks(y)
    ax.set_yticklabels([p["label"] for p in papers], fontsize=6.5)
    ax.set_xlim(0, 30)
    ax.set_xticks([0, 5, 10, 15, 20])
    ax.set_xlabel("Planned steps")
    ax.legend(ncol=3, fontsize=6, loc="lower right",
              bbox_to_anchor=(1.0, -0.62))
    ax.set_title("a  paper2agent: four-paper step outcomes", loc="left",
                 fontsize=8, color=INK)

    # ── b: playbook executions ───────────────────────────────────────
    axb = fig.add_subplot(gs[1, 0])
    pb = d["playbooks"][::-1]
    yb = np.arange(len(pb))
    axb.barh(yb, [p["steps"] for p in pb], 0.55, color=BLUE, zorder=3)
    for i, p in enumerate(pb):
        axb.text(p["steps"] + 0.3, i,
                 f"{p.get('executed', p['steps'])}/{p['steps']}",
                 va="center", fontsize=6.5, color=INK)
    axb.set_yticks(yb)
    axb.set_yticklabels([f"{p['name']}\n({p['dataset']})" for p in pb],
                        fontsize=6.2, linespacing=1.2)
    axb.set_xlim(0, 17)
    axb.set_xlabel("Steps executed (all complete)")
    axb.set_title("b  Playbooks execute to completion", loc="left",
                  fontsize=8, color=INK)

    # ── c: boundary matrix ───────────────────────────────────────────
    import textwrap
    axc = fig.add_subplot(gs[1, 1])
    axc.axis("off")
    rows = d["boundary_matrix"]
    axc.set_xlim(0, 1)
    axc.set_ylim(-0.6, len(rows) + 0.4)
    axc.text(0.235, len(rows) + 0.12, "Dataset × template", fontsize=6,
             color=GRAY, style="italic", ha="center")
    axc.text(0.80, len(rows) + 0.12, "Behavior under contract", fontsize=6,
             color=GRAY, style="italic", ha="center")
    for i, r in enumerate(rows):
        yy = len(rows) - 1 - i
        good = r["cells"] > 0
        face = GREEN_TINT if good else AMBER_TINT
        edge = GREEN if good else "#B08A3C"
        axc.add_patch(plt.Rectangle((0.02, yy - 0.45), 0.40, 0.90,
                                    facecolor=face, edgecolor=edge,
                                    linewidth=0.6))
        n = f"{r['cells']}/{r['cells']}" if good else "no run"
        axc.text(0.22, yy,
                 f"{r['dataset']}\n{r['template']}\n{n}", fontsize=6,
                 va="center", ha="center", color=INK, linespacing=1.2)
        outcome = textwrap.fill(r["outcome"], 34)
        axc.text(0.45, yy, outcome, fontsize=6, va="center", ha="left",
                 color=INK, linespacing=1.3)
        if i < len(rows) - 1:
            axc.plot([0.02, 0.98], [yy - 0.46, yy - 0.46], lw=0.4,
                     color="#DDDDDD")
    axc.set_title("c  Boundary matrix (EMP/AGP/HMP2)", loc="left",
                  fontsize=8, color=INK)

    for ext in ("svg", "pdf", "tiff"):
        fig.savefig(OUT / f"fig3_validation.{ext}", dpi=450)
    print("fig3 ->", OUT / "fig3_validation.svg")
    # self-check: step totals reconcile with the manuscript
    tot_ex = sum(p["executed"] for p in d["papers"])
    tot_all = sum(p["executed"] + p["failed"] + p["skipped"] for p in d["papers"])
    assert (tot_ex, tot_all) == (49, 60), (tot_ex, tot_all)
    print(f"  four papers: {tot_ex}/{tot_all} steps executed (49/60 expected)")
    assert [p["steps"] for p in d["playbooks"]] == [13, 13, 13, 5, 9]
    assert all(p.get("executed", p["steps"]) == p["steps"] for p in d["playbooks"])
    print("  playbooks: 13/13, 13/13, 13/13, 5/5, 9/9")


if __name__ == "__main__":
    main()
