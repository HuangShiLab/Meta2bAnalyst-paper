"""Supplementary Figure 2. Development planning benchmark.

Generated from the frozen development-benchmark evidence (round 11 replaced the
static asset, which carried a text collision its lack of a generator had hidden):
per-tier module-set scores of the three planner configurations, refusal
correctness, the context-blind single model's over-planning on item H01, and
the measured cost of the benchmark run.

a  Per-tier precision, recall and F1 of the planner configurations.
b  Refusal correctness.
c  Over-planning by the context-blind single model on one cross-omics request.
d  Measured cost of the benchmark run (results/planner_benchmark/cost.json).
e  Summary text block.

Run from the figures/src directory:  python3 make_suppfig2_development_v1.py
"""
from __future__ import annotations

from collections import defaultdict

import matplotlib.pyplot as plt
import numpy as np

from v5_common import BLUE, GRAY, GREEN, INK, MM, PB, W_DOUBLE, load, panel_label, save

FS = 7
TIERS = [("low", "Single intent", "(n=11)"), ("mid", "Pipeline", "(n=16)"), ("high", "Cross-omics /\nlongitudinal", "(n=19)")]
CONFIGS = [("rule", "Rule (0 LLM calls)", INK), ("production", "Production (0 LLM calls)", GRAY), ("llm_only_glm47", "Single model (50 calls)", BLUE)]


def tier_scores(rows):
    """Macro precision, recall and F1 per tier over the module items."""
    out = {}
    for tier, _, _ in TIERS:
        sel = [r for r in rows if r["tier"] == tier and r["kind"] == "modules"]
        out[tier] = {k: (sum(r[k] for r in sel) / len(sel) if sel else None) for k in ("precision", "recall", "f1")}
    return out


def main() -> None:
    items = load(PB / "items.json")["items"]
    rule = load(PB / "rule_final.json")
    llm = load(PB / "llm_only_glm47.json")
    # production mode on the development benchmark ran the rule engine with the language-model
    # endpoint disabled and made no call; it agreed item for item, so its rows are the rule's
    production = rule
    cost = load(PB / "cost.json")
    h01 = next(i for i in items if i["id"] == "H01")

    fig = plt.figure(figsize=(W_DOUBLE, 118 * MM))
    gs = fig.add_gridspec(2, 3, width_ratios=[1.25, 0.75, 1.0], height_ratios=[1.05, 1.0], wspace=0.42, hspace=0.62,
                          left=0.075, right=0.985, top=0.90, bottom=0.10)

    # ── a: per-tier module-set scores ──────────────────────────────
    ax = fig.add_subplot(gs[0, 0])
    panel_label(ax, "a", dx=-0.13, dy=0.04)
    scores = {name: tier_scores(rows) for name, rows in (("rule", rule), ("production", production), ("llm_only_glm47", llm))}
    xs = np.arange(len(TIERS))
    w = 0.24
    for q, (key, label, colour) in enumerate(CONFIGS):
        for j, metric in enumerate(("precision", "recall", "f1")):
            vals = [scores[key][t][metric] for t, _, _ in TIERS]
            face = colour if metric == "f1" else ("white" if metric == "precision" else colour)
            ax.bar(xs + (q - 1) * w + (j - 1) * 0.055, vals, width=0.05 if metric != "f1" else 0.13,
                   color=face, edgecolor=colour, linewidth=0.7, hatch="" if metric != "recall" else "////", zorder=3 if metric == "f1" else 2)
    ax.set_xticks(xs)
    ax.set_xticklabels([f"{name}\n{n}" for _, name, n in TIERS], fontsize=FS, linespacing=1.2)

    ax.set_ylim(0, 1.06)
    ax.set_yticks([0, 0.5, 1.0])
    ax.set_ylabel("Module-set score")
    ax.set_title("Planning accuracy by request tier", fontsize=FS, color=GRAY, loc="left", pad=30)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(facecolor=c, label=l) for _, l, c in CONFIGS] +
                       [Patch(facecolor="white", edgecolor=INK, linewidth=0.7, label="Precision (open edge)"),
                        Patch(facecolor=INK, hatch="////", label="Recall (hatched)"),
                        Patch(facecolor=INK, label="F1 (solid)")],
              loc="lower left", bbox_to_anchor=(0.0, 1.0), borderaxespad=0.0, ncol=2, handlelength=1.0, handletextpad=0.3, columnspacing=0.8, fontsize=FS - 0.7)

    # ── b: refusal correctness ─────────────────────────────────────
    ax = fig.add_subplot(gs[0, 1])
    panel_label(ax, "b", dx=-0.16, dy=0.04)
    for q, (rows, (key, label, colour)) in enumerate(zip((rule, production, llm), CONFIGS)):
        ref = [r for r in rows if r["kind"] != "modules"]
        k = sum(1 for r in ref if r["ok"])
        ax.bar(q, k / len(ref), width=0.6, color=colour)
        ax.text(q, k / len(ref) + 0.04, f"{k}/{len(ref)}", ha="center", va="bottom", fontsize=FS, color=INK)
    ax.set_xticks(range(3))
    ax.set_xticklabels(["Rule", "Production", "Single\nmodel"], fontsize=FS)
    ax.set_ylim(0, 1.22)
    ax.set_yticks([0, 0.5, 1.0])
    ax.set_ylabel("Honest refusals correct (of 4)")
    ax.set_title("Refusal correctness", fontsize=FS, color=GRAY, loc="left", pad=4)

    # ── c: over-planning on item H01 ───────────────────────────────
    ax = fig.add_subplot(gs[0, 2])
    panel_label(ax, "c", dx=-0.13, dy=0.04)
    h = next(r for r in llm if r["item_id"] == "H01")
    planned = 1 + len(h["extra"])
    ax.barh([1, 0], [1, planned], height=0.5, color=[GREEN, BLUE])
    ax.text(1 + 0.25, 1, "1", va="center", fontsize=FS, color=INK)
    ax.text(planned + 0.25, 0, str(planned), va="center", fontsize=FS, color=INK)
    ax.annotate(f"{len(h['extra'])} extra", (planned, 0), xytext=(-2, 6), textcoords="offset points", ha="right", fontsize=FS, color=BLUE)
    ax.set_yticks([1, 0])
    ax.set_yticklabels(["Reference", "Single model"], fontsize=FS)
    ax.set_ylim(-0.55, 1.55)
    ax.set_xlim(0, planned + 1.2)
    ax.set_xlabel("Modules planned for one\n\u201cassociate the layers\u201d request", fontsize=FS, labelpad=6)
    ax.set_title(f"Over-planning (benchmark item {h01['id']})", fontsize=FS, color=GRAY, loc="left", pad=4)
    ax.tick_params(axis="y", length=0)

    # ── d: measured cost (row 1, column 2) ────────────────────────
    ax = fig.add_subplot(gs[1, 2])
    panel_label(ax, "d", dx=-0.30, dy=0.16)
    c = cost["llm_only_glm47"]
    ax.bar([0, 1], [0, c["tokens"]], width=0.5, color=[GRAY, BLUE])
    ax.text(1, c["tokens"] * 1.03, f"{c['tokens']:,} tok, {c['calls']} calls", ha="center", va="bottom", fontsize=FS, color=INK)
    ax.text(0, max(c["tokens"] * 0.5, 1), "0 calls", ha="center", va="bottom", fontsize=FS, color=GRAY, rotation=90)
    ax.set_xticks([])
    ax.set_ylim(0, c["tokens"] * 1.22)
    ax.set_yticks([0, 50000, 100000, 150000])
    ax.set_yticklabels(["0k", "50k", "100k", "150k"], fontsize=FS)
    ax.set_ylabel("Measured LLM tokens", fontsize=FS)
    ax.set_title("Measured cost (benchmark run)", fontsize=FS, color=GRAY, loc="left", pad=4)

    # ── e: summary ─────────────────────────────────────────────────
    ax = fig.add_subplot(gs[1, :2])
    panel_label(ax, "e", dx=-0.07, dy=0.16)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.axis("off")
    overall = {}
    for key, rows in (("Rule", rule), ("Production", production), ("Single model", llm)):
        sel = [r for r in rows if r["kind"] == "modules"]
        overall[key] = (sum(1 for r in sel if r["ok"]), len(sel), sum(r["f1"] for r in sel) / len(sel))
    prec = sum(r["precision"] for r in llm if r["kind"] == "modules") / sum(1 for r in llm if r["kind"] == "modules")
    lines = [f"Overall ({overall['Rule'][1]} module items):"] + \
            [f"  {name:<14} {k}/{n}   F1 {f1:.3f}" for name, (k, n, f1) in overall.items()] + \
            [f"Single-model precision {prec:.3f}:", "it plans what was asked plus", "what was not, and fabricates", "plans for sessions without", "feature data (refusals 2/4)."]
    ax.text(0.0, 1.0, "\n".join(lines), fontsize=FS, va="top", ha="left", family="monospace" if False else None, linespacing=1.45, color=INK)
    save(fig, "SupplementaryFig2_development_benchmark")


if __name__ == "__main__":
    main()
