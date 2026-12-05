"""Figure 1 (platform architecture / paper2agent loop) and Figure 2
(Zhang 2026 bidirectional-mediation reproduction) for the Meta2bAnalyst
manuscript.

Data sources:
- Fig 1b: module counts from the software repo module registry (frozen below,
  verified 2026-12-05: 66 modules; see results/module_registry_dump.json).
- Fig 2: results/zhang2026_mediation/ (real service output, seed 42).

Run from the figures/src directory:
    python make_figures.py
"""
import json
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import pandas as pd

from audit_panel_alignment import require_matplotlib_panel_alignment

ROOT = Path(__file__).resolve().parents[1]          # figures/
DATA = ROOT.parent / "results" / "zhang2026_mediation"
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

# Restrained palette: one neutral, one signal, one gain accent.
INK = "#3A3A3A"
GRAY = "#8A8A8A"
BLUE = "#3E6FB0"
BLUE_TINT = "#E9F0F8"
GRAY_TINT = "#F2F2F2"
GREEN = "#3C8C55"
GREEN_TINT = "#EAF4EC"
AMBER_TINT = "#FBF3E2"

MM = 1 / 25.4


def panel_label(ax, letter):
    ax.text(0, 1, letter, transform=ax.transAxes, fontsize=8,
            fontweight="bold", va="bottom", ha="right", color=INK)


def box(ax, x, y, w, h, text, face, edge=BLUE, fs=6):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.6,rounding_size=1.4",
                                facecolor=face, edgecolor=edge, linewidth=0.9))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
            fontsize=fs, color=INK, linespacing=1.35)


def arrow(ax, x1, y1, x2, y2, color=INK, dashed=False, lw=1.1, rad=0.0):
    ax.add_patch(FancyArrowPatch(
        (x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=7,
        linewidth=lw, color=color,
        linestyle=(0, (4, 2.4)) if dashed else "solid",
        connectionstyle=f"arc3,rad={rad}",
        shrinkA=1.5, shrinkB=1.5))


# ───────────────────────────────────────────────────────────────
# Figure 1 — paper2agent closed loop + module registry coverage
# ───────────────────────────────────────────────────────────────

def fig1():
    import json as _json
    from collections import Counter as _Counter
    _dump = _json.loads((ROOT.parent / "results" /
                         "module_registry_dump.json").read_text())

    fig = plt.figure(figsize=(183 * MM, 142 * MM))
    gs = fig.add_gridspec(2, 2, height_ratios=[1.0, 0.72],
                          hspace=0.42, wspace=0.34,
                          left=0.015, right=0.995, top=0.955, bottom=0.03)
    ax_a = fig.add_subplot(gs[0, 0])
    ax_b = fig.add_subplot(gs[0, 1])
    ax_c = fig.add_subplot(gs[1, :])

    # Panel a: workflow schematic
    ax = ax_a
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")
    panel_label(ax, "a")

    W, H = 20.5, 15
    y_top, y_bot = 72, 26
    box(ax, 1, y_top, W, H, "Paper PDF /\nmethods text", GRAY_TINT, edge=GRAY)
    box(ax, 27, y_top, W, H, "LLM methods\nanalyst", BLUE_TINT)
    box(ax, 53, y_top, W, H,
        f"Plan over module\nregistry (n = {_dump['n_modules']})", BLUE_TINT)
    box(ax, 78.5, y_top, W, H, "User review &\nconfirmation", BLUE_TINT)
    box(ax, 78.5, y_bot, W, H, "Executor on user\nomics data", BLUE_TINT)
    box(ax, 53, y_bot, W, H, "Figures · tables ·\nPDF report", GREEN_TINT, edge=GREEN)
    box(ax, 27, y_bot, W, H, "Unmatched\nanalyses", AMBER_TINT, edge="#B08A3C")
    box(ax, 1, y_bot, W, H, "Feature-request\npool", AMBER_TINT, edge="#B08A3C")

    ym_top, ym_bot = y_top + H / 2, y_bot + H / 2
    arrow(ax, 1 + W, ym_top, 27, ym_top)
    arrow(ax, 27 + W, ym_top, 53, ym_top)
    arrow(ax, 53 + W, ym_top, 78.5, ym_top)
    arrow(ax, 78.5 + W / 2, y_top, 78.5 + W / 2, y_bot + H)
    arrow(ax, 78.5, ym_bot, 53 + W, ym_bot)
    # unmatched loop: plan -> unmatched -> pool -> (new modules) registry
    arrow(ax, 58, y_top, 40, y_bot + H, dashed=True, color="#B08A3C", rad=0.18)
    arrow(ax, 27, ym_bot, 1 + W, ym_bot, color="#B08A3C")
    # feedback routed between the left columns, then over the top
    ax.plot([18, 24.3, 24.3, 63], [y_bot + H + 0.3, y_bot + H + 0.3, 95, 95],
            color="#B08A3C", linewidth=1.1, linestyle=(0, (4, 2.4)),
            solid_capstyle="round")
    arrow(ax, 63, 95, 63, y_top + H, dashed=True, color="#B08A3C")
    ax.text(40, 96.5, "new modules", fontsize=5.5, color="#B08A3C",
            ha="center", va="bottom", style="italic")
    ax.text(59.5, 56, "analyses with no\nplatform module", fontsize=5.5,
            color="#B08A3C", ha="left", va="center", style="italic")

    # Panel b: module registry by category (read from the frozen dump)
    ax = ax_b
    panel_label(ax, "b")
    _cat = {"individual_omics": "Individual omics", "integration":
            "Integration", "marker": "Marker", "visualization":
            "Viz & report", "preprocessing": "Preprocessing"}
    _counts = _Counter(m["category"] for m in _dump["modules"].values())
    cats = [(lbl, _counts.get(key, 0)) for key, lbl in _cat.items()]
    assert sum(v for _, v in cats) == _dump["n_modules"] == 66, cats
    names = [c[0] for c in cats][::-1]
    vals = [c[1] for c in cats][::-1]
    bars = ax.barh(names, vals, height=0.62, color=BLUE, alpha=0.85)
    for b_, v in zip(bars, vals):
        ax.text(v + 0.4, b_.get_y() + b_.get_height() / 2, str(v),
                va="center", fontsize=6.5, color=INK)
    ax.set_xlim(0, 27)
    ax.set_xlabel("Registered modules")
    ax.set_title(f"Module registry by category (total n = {_dump['n_modules']})", fontsize=7,
                 color=INK, pad=6)
    ax.tick_params(labelsize=6.5)
    for s in ("left",):
        ax.spines[s].set_linewidth(0.8)

    # ── Panel c: two-pillar overview — every plan source passes one
    # deterministic reliability layer before execution ──────────────
    ax = ax_c
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")
    panel_label(ax, "c")

    srcs = [("Natural-language\nplanner (rule-first,\nLLM fallback)", 8),
            ("paper2agent\n(PDF Methods →\nconfirmed plan)", 36),
            ("Playbooks\n(study-type\ntemplates)", 64)]
    y_src = 66
    for label, x in srcs:
        box(ax, x, y_src, 26, 24, label, BLUE_TINT, fs=6)
        arrow(ax, x + 13, y_src, x + 13, 46)
    box(ax, 4, 26, 40, 20,
        "Shared deterministic layer: normalization · entity\n"
        "resolution · one-shot repair · refusal finality", AMBER_TINT,
        edge="#B08A3C", fs=6)
    arrow(ax, 44, 36, 56, 36)
    box(ax, 56, 26, 18, 20, "Executor\n(honest\nfailure)", BLUE_TINT, fs=6)
    arrow(ax, 74, 36, 80, 36)
    box(ax, 80, 26, 16, 20, "Figures ·\nreport", GREEN_TINT, edge=GREEN,
        fs=6)
    ax.text(24, 14, "three acquisition paths (pillar 1)", fontsize=6,
            color=GRAY, ha="center", style="italic")
    ax.text(24, 8, "one reliability contract (pillar 2)", fontsize=6,
            color="#B08A3C", ha="center", style="italic")

    require_matplotlib_panel_alignment(
        fig, json_out=OUT / "fig1.alignment.json",
        overlay_svg=OUT / "fig1.alignment.svg",
        panel_ids={ax_a: "a", ax_b: "b"},
        tolerance_pt=1.5, gutter_tolerance_pt=1.5, strict=True)
    fig.savefig(OUT / "fig1_paper2agent_architecture.svg", bbox_inches="tight")
    fig.savefig(OUT / "fig1_paper2agent_architecture.pdf", bbox_inches="tight")
    fig.savefig(OUT / "fig1_paper2agent_architecture.tiff", dpi=600,
                bbox_inches="tight")
    plt.close(fig)


# ───────────────────────────────────────────────────────────────
# Figure 2 — bidirectional mediation reproduction (Zhang 2026 module)
# ───────────────────────────────────────────────────────────────

def fig2():
    med = pd.read_csv(DATA / "mediation_table.csv")
    coefs = json.loads((DATA / "path_coefs.json").read_text())
    stats = json.loads((DATA / "statistics.json").read_text())

    fig, (ax_a, ax_b) = plt.subplots(
        1, 2, figsize=(140 * MM, 66 * MM), width_ratios=[1, 1])
    fig.subplots_adjust(left=0.02, right=0.98, top=0.90, bottom=0.13,
                        wspace=0.30)

    # Panel a: mediation path diagram of the recovered forward chain
    ax = ax_a
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")
    panel_label(ax, "a")

    box(ax, 2, 40, 26, 20, "g__Genus0\n(microbiome)", BLUE_TINT, fs=6)
    box(ax, 68, 70, 28, 20, "Met0\n(metabolome)", BLUE_TINT, fs=6)
    box(ax, 68, 10, 28, 20, "phenotype\n(outcome)", GREEN_TINT, edge=GREEN, fs=6)
    arrow(ax, 28, 55, 68, 76, lw=1.2)
    ax.text(40, 72, f"a = {coefs['a']:.2f}", fontsize=6.5, color=INK)
    arrow(ax, 82, 70, 82, 30, lw=1.2)
    ax.text(84.5, 50, f"b = {coefs['b']:.2f}", fontsize=6.5, color=INK)
    arrow(ax, 28, 44, 68, 18, dashed=True, color=GRAY, rad=-0.12)
    ax.text(40, 24, f"c′ = {coefs['c_prime']:.2f}", fontsize=6.5, color=GRAY)
    ax.text(2, 5, f"indirect a×b = {coefs['ab']:.2f} (95% CI 0.95–2.40)\n"
            "bootstrap P < 0.002, FDR q < 0.01",
            fontsize=5.5, ha="left", va="bottom", color=INK)
    ax.set_title("Recovered forward mediation (planted chain, n = 24)",
                 fontsize=7, color=INK, pad=4)

    # Panel b: forest plot of every tested direction
    ax = ax_b
    panel_label(ax, "b")
    rows = med.copy()
    rows["label"] = rows.apply(
        lambda r: f"{r.exposure} → {r.mediator}\n({r.direction})", axis=1)
    rows = rows.iloc[::-1].reset_index(drop=True)   # most significant on top
    colors = [GREEN if s else GRAY for s in rows["significant"]]
    for i, r in rows.iterrows():
        ax.errorbar(r["indirect_effect"], i,
                    xerr=[[r["indirect_effect"] - r["ci_low"]],
                          [r["ci_high"] - r["indirect_effect"]]],
                    fmt="none", ecolor=colors[i], elinewidth=1.1, capsize=2.4)
    ax.scatter(rows["indirect_effect"], rows.index, c=colors, s=18, zorder=3)
    ax.axvline(0, color=INK, linewidth=0.8, linestyle=(0, (3, 2)))
    ax.set_yticks(rows.index)
    ax.set_yticklabels(rows["label"], fontsize=5.5)
    for i, r in rows.iterrows():
        q = "q < 0.01" if r["padj"] < 0.01 else f"q = {r['padj']:.2f}"
        ax.text(2.85, i, q, fontsize=5.5, va="center",
                color=GREEN if r["significant"] else GRAY)
    ax.set_xlim(-0.35, 3.4)
    ax.set_xlabel("Indirect effect (a×b), 95% bootstrap CI", fontsize=6.5)
    ax.set_title("All screened triplets, both directions", fontsize=7,
                 color=INK, pad=4)
    ax.tick_params(axis="x", labelsize=6.5)
    _ns = med[(~med["significant"]) & (med["ci_low"] > 0)]
    _q = float(_ns["padj"].min()) if len(_ns) else float("nan")
    ax.text(-0.30, len(rows) - 0.25,
            f"g__Genus4 forward: CI excludes 0 but q = {_q:.3f} —\n"
            "dual criterion (FDR + CI) keeps it non-significant",
            fontsize=5.5, color=GRAY, va="top", style="italic")

    require_matplotlib_panel_alignment(
        fig, json_out=OUT / "fig2.alignment.json",
        overlay_svg=OUT / "fig2.alignment.svg",
        panel_ids={ax_a: "a", ax_b: "b"},
        tolerance_pt=1.5, gutter_tolerance_pt=1.5, strict=True)
    fig.savefig(OUT / "fig2_mediation_reproduction.svg", bbox_inches="tight")
    fig.savefig(OUT / "fig2_mediation_reproduction.pdf", bbox_inches="tight")
    fig.savefig(OUT / "fig2_mediation_reproduction.tiff", dpi=600,
                bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    fig1()
    fig2()
    print("figures written to", OUT)
