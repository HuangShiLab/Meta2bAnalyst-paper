"""Figure 4 (planning-accuracy benchmark) for the Meta2bAnalyst manuscript.

Data sources (frozen): results/planner_benchmark/{rule_final,production_
final,llm_only_glm47}.json -- raw per-item outputs of the 50-request
benchmark in three planner configurations.

Panels:
  a  per-tier precision / recall / F1 for the three configurations
  b  honest-refusal correctness (3+1 items)
  c  over-planning example: modules planned for one cross-omics request
  d  measured LLM cost per configuration

Run from figures/src:  python3 make_fig4_benchmark.py
Style follows make_figures.py (restrained palette, 7 pt, MM units).
"""
import json
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]          # figures/
DATA = ROOT.parent / "results" / "planner_benchmark"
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
MM = 1 / 25.4

MODES = [("rule_final.json", "Rule planner\n(zero LLM)"),
         ("production_final.json", "Production\n(rule + guarded fallback)"),
         ("llm_only_glm47.json", "Single model\n(glm-4.7, no context)")]


def load(fname):
    return json.loads((DATA / fname).read_text())


def tier_stats(rows, tier):
    sub = [r for r in rows if r.get("tier") == tier
           and r.get("kind") == "modules"]
    n = len(sub)
    if not n:
        return None
    return {
        "precision": sum(r["precision"] for r in sub) / n,
        "recall": sum(r["recall"] for r in sub) / n,
        "f1": sum(r["f1"] for r in sub) / n,
        "n": n,
    }


def main() -> None:
    all_rows = {label: load(f) for f, label in MODES}
    fig = plt.figure(figsize=(180 * MM, 78 * MM))
    gs = fig.add_gridspec(2, 3, height_ratios=[1.2, 1],
                          hspace=0.95, wspace=0.46,
                          left=0.115, right=0.985, top=0.90, bottom=0.16)

    # ── a: per-tier P/R/F1 grouped bars ──────────────────────────────
    ax = fig.add_subplot(gs[0, :2])
    tiers = ["low", "mid", "high"]
    tier_labels = ["Single intent\n(n=11)", "Pipeline\n(n=16)",
                   "Cross-omics / longitudinal\n(n=19)"]
    metrics = [("precision", "Precision", GRAY),
               ("recall", "Recall", BLUE),
               ("f1", "F1", GREEN)]
    x = np.arange(len(tiers))
    w = 0.11
    for mi, (mode_label, rows) in enumerate(all_rows.items()):
        short = ["Rule", "Production", "Single model"][mi]
        for ti, tier in enumerate(tiers):
            st = tier_stats(rows, tier)
            if st is None:
                continue
            base = x[ti] + (mi - 1) * 3 * w
            for ki, (key, _lab, color) in enumerate(metrics):
                ax.bar(base + ki * w, st[key], w * 0.92,
                       color=color if mi == 1 else
                       (BLUE_TINT if mi == 0 else AMBER_TINT),
                       edgecolor=color if mi == 1 else
                       (BLUE if mi == 0 else RED),
                       linewidth=0.6, zorder=3)
    ax.set_xticks(x)
    ax.set_xticklabels(tier_labels)
    ax.set_ylim(0, 1.12)
    ax.set_yticks([0, 0.5, 1.0])
    ax.set_ylabel("Module-set score")
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch
    ax.legend(handles=[
        Patch(facecolor=BLUE_TINT, edgecolor=BLUE, linewidth=0.6,
              label="Rule (0 LLM calls)"),
        Patch(facecolor=GREEN, label="Production (0 LLM calls)"),
        Patch(facecolor=AMBER_TINT, edgecolor=RED, linewidth=0.6,
              label="Single model (50 calls)"),
        Line2D([0], [0], color=GRAY, lw=1.2, label="Precision (tint edge)"),
        Line2D([0], [0], color=BLUE, lw=1.2, label="Recall"),
        Line2D([0], [0], color=GREEN, lw=1.2, label="F1"),
    ], ncol=3, fontsize=5.5, loc="upper center",
        bbox_to_anchor=(0.5, -0.34), columnspacing=1.0, handlelength=1.4)
    ax.set_title("a  Planning accuracy by request tier", loc="left",
                 fontsize=8, color=INK)

    # ── b: refusal correctness ──────────────────────────────────────
    axb = fig.add_subplot(gs[0, 2])
    labels = ["Rule", "Production", "Single\nmodel"]
    refuse_ok = []
    for mi, (_ml, rows) in enumerate(all_rows.items()):
        ref = [r for r in rows if r.get("kind") == "refusal"]
        refuse_ok.append(sum(1 for r in ref if r.get("ok")))
    axb.bar(range(3), refuse_ok, 0.55,
            color=[BLUE_TINT, GREEN, AMBER_TINT],
            edgecolor=[BLUE, GREEN, RED], linewidth=0.8, zorder=3)
    for i, v in enumerate(refuse_ok):
        axb.text(i, v + 0.06, f"{v}/4", ha="center", fontsize=6.5,
                 color=INK)
    axb.set_xticks(range(3))
    axb.set_xticklabels(labels)
    axb.set_ylim(0, 4.6)
    axb.set_yticks([0, 2, 4])
    axb.set_ylabel("Honest refusals correct (of 4)")
    axb.set_title("b  Refusal correctness", loc="left", fontsize=8,
                  color=INK)

    # ── c: over-planning example (item H01) ──────────────────────────
    axc = fig.add_subplot(gs[1, 0])
    prod_h01 = next(r for r in all_rows["Production\n(rule + guarded fallback)"]
                    if r["item_id"] == "H01")
    llm_h01 = next(r for r in all_rows["Single model\n(glm-4.7, no context)"]
                   if r["item_id"] == "H01")
    n_extra = len(llm_h01.get("extra", []))
    bars = [1, 1 + n_extra]
    axc.barh([0, 1], bars, 0.5, color=[GREEN, RED], zorder=3)
    axc.set_yticks([0, 1])
    axc.set_yticklabels(["Production", "Single\nmodel"], fontsize=6)
    axc.set_xlabel("Modules planned for one\n'associate the layers' request")
    axc.text(bars[1] - 0.25, 1, f"{n_extra} extra", va="center", ha="right",
             fontsize=6, color="white")
    axc.set_xlim(0, max(bars) * 1.12)
    axc.set_title("c  Over-planning (benchmark item H01)", loc="left",
                  fontsize=8, color=INK)

    # ── d: measured cost (from frozen cost.json) ────────────────────
    axd = fig.add_subplot(gs[1, 1])
    cost = json.loads((DATA / "cost.json").read_text())
    calls = [cost["rule"]["calls"], cost["production"]["calls"],
             cost["llm_only_glm47"]["calls"]]
    tokens = [cost["rule"]["tokens"], cost["production"]["tokens"],
              cost["llm_only_glm47"]["tokens"]]
    assert tokens[2] > 0 and calls[0] == calls[1] == 0, cost
    axd.bar([0, 1, 2], tokens, 0.55,
            color=[BLUE_TINT, GREEN, AMBER_TINT],
            edgecolor=[BLUE, GREEN, RED], linewidth=0.8, zorder=3)
    for i, (c, t) in enumerate(zip(calls, tokens)):
        label = f"{c} calls\n{t:,} tok" if c else "0 calls"
        axd.text(i, t + 3000, label, ha="center", fontsize=6, color=INK)
    axd.set_xticks(range(3))
    axd.set_xticklabels(labels)
    axd.set_ylim(0, 165000)
    axd.set_yticks([0, 50000, 100000, 150000])
    axd.yaxis.set_major_formatter(
        mpl.ticker.FuncFormatter(lambda v, _p: f"{int(v/1000)}k"))
    axd.set_ylabel("Measured LLM tokens")
    axd.set_title("d  Measured cost (benchmark run)", loc="left",
                  fontsize=8, color=INK)

    # ── watermark of overall numbers ─────────────────────────────────
    axe = fig.add_subplot(gs[1, 2])
    axe.axis("off")
    def _agg(label):
        rows = all_rows[label]
        m = [r for r in rows if r.get("kind") == "modules"]
        ex = sum(1 for r in m if r.get("ok"))
        f1 = sum(r["f1"] for r in m) / len(m)
        ref = [r for r in rows if r.get("kind") == "refusal"]
        nok = sum(1 for r in ref if r.get("ok"))
        return ex, len(m), f1, f"{nok}/{len(ref)}"

    rows_llm = all_rows["Single model\n(glm-4.7, no context)"]
    mods = [r for r in rows_llm if r.get("kind") == "modules"]
    prec = sum(r["precision"] for r in mods) / len(mods)
    r_ex, r_n, r_f1, r_ref = _agg("Rule planner\n(zero LLM)")
    p_ex, p_n, p_f1, p_ref = _agg("Production\n(rule + guarded fallback)")
    l_ex, l_n, l_f1, l_ref = _agg("Single model\n(glm-4.7, no context)")
    lines = [
        f"Overall ({l_n} module items):",
        f"  Rule            {r_ex}/{r_n}   F1 {r_f1:.3f}",
        f"  Production      {p_ex}/{p_n}   F1 {p_f1:.3f}",
        f"  Single model    {l_ex}/{l_n}   F1 {l_f1:.3f}",
        "",
        f"Single-model precision {prec:.3f}:",
        "it plans what was asked plus",
        "what was not, and fabricates",
        "plans for sessions without",
        f"feature data (refusals {l_ref}).",
    ]
    axe.text(0.0, 1.00, "\n".join(lines), va="top", ha="left",
             fontsize=6.0, family=["DejaVu Sans Mono"], color=INK,
             linespacing=1.38)
    axe.set_title("e  Summary", loc="left", fontsize=8, color=INK)

    for ext in ("svg", "pdf", "tiff"):
        fig.savefig(OUT / f"fig4_planning_benchmark.{ext}", dpi=450)
    print("fig4 ->", OUT / "fig4_planning_benchmark.svg")
    # quick numeric self-check against the frozen JSONs
    for label, rows in all_rows.items():
        mods = [r for r in rows if r.get("kind") == "modules"]
        f1 = sum(r["f1"] for r in mods) / len(mods)
        print(f"  {label.splitlines()[0]:24s} overall F1 {f1:.3f}")


if __name__ == "__main__":
    main()
