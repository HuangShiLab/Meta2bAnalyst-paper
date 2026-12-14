"""Figure 2 (development versus held-out planning evaluation) for the
Meta2bAnalyst manuscript.

Every number is read from frozen evidence; nothing is typed into the figure:
  results/planner_benchmark/aggregate.json                 development set (3 configurations)
  results/planner_benchmark/heldout_{A,B}_{prefix,postfix}_aggregate.json
                                                           held-out sets, measured before / after the planner fix
  results/planner_registry_parity_{prefix,postfix}.json    planner-registry parity probes
  results/planner_benchmark/heldout_A_defect_taxonomy.json  pre-fix defect classes on set A

Panels:
  a  macro-F1 of the rule planner on each set, before and after the fix; the
     context-blind single model is shown for the development set only (it was
     not re-run on the held-out sets)
  b  exact-item rate with Wilson 95% intervals
  c  honest-refusal correctness
  d  planner-registry parity before / after the fix
  e  pre-fix defect classes on held-out set A
  f  exact-item rate by request language

Run from figures/src:  python3 make_fig2_heldout.py [--require-b]
Style follows make_fig4_benchmark.py (restrained palette, 7 pt, MM units).
"""
import argparse
import json
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]          # figures/
RES = ROOT.parent / "results"
PB = RES / "planner_benchmark"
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
BLUE_TINT = "#C9D9EE"
GREEN = "#3C8C55"
RED = "#B4544E"
AMBER = "#C08A2E"
MM = 1 / 25.4


def load(path):
    return json.loads(Path(path).read_text())


def flat(agg, mode=None):
    """Accept the nested development aggregate or a single-set aggregate."""
    return agg[mode] if mode else agg


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--require-b", action="store_true",
                    help="fail if held-out set B or the post-fix files are missing")
    a = ap.parse_args()

    dev = load(PB / "aggregate.json")
    sets = [("Development\n(50 items)", flat(dev, "rule_final"), flat(dev, "llm_only_glm47"), None)]
    A_pre = load(PB / "heldout_A_prefix_aggregate.json")
    A_post = load(PB / "heldout_A_postfix_aggregate.json") if (PB / "heldout_A_postfix_aggregate.json").exists() else None
    B_pre = load(PB / "heldout_B_prefix_aggregate.json") if (PB / "heldout_B_prefix_aggregate.json").exists() else None
    B_post = load(PB / "heldout_B_postfix_aggregate.json") if (PB / "heldout_B_postfix_aggregate.json").exists() else None
    if a.require_b and not all([A_post, B_pre, B_post]):
        raise SystemExit("post-fix / set-B aggregates missing")
    if A_pre:
        sets.append(("Held-out A\npre-fix", A_pre, None, "pre"))
    if A_post:
        sets.append(("Held-out A\nafter fix", A_post, None, "post"))
    if B_pre:
        sets.append(("Held-out B\npre-fix", B_pre, None, "pre"))
    if B_post:
        sets.append(("Held-out B\nafter fix", B_post, None, "post"))
    par_pre = load(RES / "planner_registry_parity_prefix.json")
    par_post = (load(RES / "planner_registry_parity_postfix.json")
                if (RES / "planner_registry_parity_postfix.json").exists() else None)
    tax = load(PB / "heldout_A_defect_taxonomy.json")

    n = len(sets)
    x = np.arange(n)
    labels = [s[0] for s in sets]
    rule = [s[1] for s in sets]
    pre_mask = np.array([s[3] == "pre" if len(s) > 3 else False for s in sets])

    fig = plt.figure(figsize=(180 * MM, 112 * MM))
    gs = fig.add_gridspec(2, 3, hspace=0.62, wspace=0.42,
                          left=0.075, right=0.985, top=0.93, bottom=0.10)

    # ── a  macro-F1 ──────────────────────────────────────────────────────
    ax = fig.add_subplot(gs[0, 0])
    f1 = [r["macro"]["f1"] for r in rule]
    bars = ax.bar(x - 0.19, f1, 0.36, color=[BLUE_TINT if m else BLUE for m in pre_mask],
                  edgecolor=BLUE, linewidth=0.8, zorder=3)
    for xi, v in zip(x - 0.19, f1):
        ax.text(xi, v + 0.025, f"{v:.2f}", ha="center", va="bottom", fontsize=6.5, color=INK)
    sm = sets[0][2]
    ax.bar(x[0] + 0.19, sm["macro"]["f1"], 0.36, color=GRAY, zorder=3)
    ax.text(x[0] + 0.19, sm["macro"]["f1"] + 0.025, f"{sm['macro']['f1']:.2f}",
            ha="center", va="bottom", fontsize=6.5, color=INK)
    ax.set_xticks(x, labels, fontsize=6.3)
    ax.set_ylim(0, 1.18)
    ax.set_yticks([0, 0.5, 1.0])
    ax.set_ylabel("Macro-F1 (module items)")
    ax.set_title("a  Planning accuracy, rule planner", loc="left", fontweight="bold")
    ax.text(x[0] + 0.19, -0.215, "single model", ha="center", va="top", fontsize=5.6,
            color=GRAY, transform=ax.transData)

    # ── b  exact rate with Wilson interval ───────────────────────────────
    ax = fig.add_subplot(gs[0, 1])
    rate = [r["exact_items"] / r["n_module_items"] for r in rule]
    lo = [r["exact_rate_wilson95"][0] for r in rule]
    hi = [r["exact_rate_wilson95"][1] for r in rule]
    ax.bar(x, rate, 0.56, color=[BLUE_TINT if m else BLUE for m in pre_mask],
           edgecolor=BLUE, linewidth=0.8, zorder=3)
    ax.errorbar(x, rate, yerr=[np.array(rate) - np.array(lo), np.array(hi) - np.array(rate)],
                fmt="none", ecolor=INK, elinewidth=0.8, capsize=2.5, zorder=4)
    for xi, r in zip(x, rule):
        ax.text(xi, min(r["exact_rate_wilson95"][1], 1.0) + 0.03,
                f"{r['exact_items']}/{r['n_module_items']}", ha="center", va="bottom",
                fontsize=6.5, color=INK)
    ax.axhline(0.5, color=GRAY, linewidth=0.6, linestyle=(0, (2, 3)), zorder=2)
    ax.set_xticks(x, labels, fontsize=6.3)
    ax.set_ylim(0, 1.2)
    ax.set_yticks([0, 0.5, 1.0])
    ax.set_ylabel("Exact module sets")
    ax.set_title("b  Requests answered exactly", loc="left", fontweight="bold")

    # ── c  refusals ──────────────────────────────────────────────────────
    ax = fig.add_subplot(gs[0, 2])
    ref_rate = [(r["refusals_correct"] / r["refusals_total"]) if r["refusals_total"] else np.nan
                for r in rule]
    ax.bar(x, ref_rate, 0.56, color=[BLUE_TINT if m else BLUE for m in pre_mask],
           edgecolor=BLUE, linewidth=0.8, zorder=3)
    if sm and sm.get("refusals_total"):
        ax.bar(x[0] + 0.38, sm["refusals_correct"] / sm["refusals_total"], 0.22,
               color=GRAY, zorder=3)
    for xi, r in zip(x, rule):
        if r["refusals_total"]:
            ax.text(xi, ref_rate[xi] + 0.03, f"{r['refusals_correct']}/{r['refusals_total']}",
                    ha="center", va="bottom", fontsize=6.5, color=INK)
    if sm and sm.get("refusals_total"):
        v = sm["refusals_correct"] / sm["refusals_total"]
        ax.text(x[0] + 0.38, v + 0.03, f"{sm['refusals_correct']}/{sm['refusals_total']}",
                ha="center", va="bottom", fontsize=5.8, color=GRAY)
    ax.set_xticks(x, labels, fontsize=6.3)
    ax.set_ylim(0, 1.2)
    ax.set_yticks([0, 0.5, 1.0])
    ax.set_ylabel("Refusals correct")
    ax.set_title("c  Requests that must be refused", loc="left", fontweight="bold")

    # ── d  parity ────────────────────────────────────────────────────────
    ax = fig.add_subplot(gs[1, 0])
    fam = [("canonical", "en"), ("canonical", "zh"), ("description", None)]
    flabels = ["Module name\n(English)", "Module name\n(Chinese)", "Description\nterms"]
    xp = np.arange(len(fam))
    for i, (agg, color, hatch) in enumerate([(par_pre, BLUE_TINT, "///"), (par_post, BLUE, None)]):
        if agg is None:
            continue
        vals, txt = [], []
        for f, lang in fam:
            rows = [r for r in agg["rows"] if r["family"] == f and (lang is None or r["lang"] == lang)]
            vals.append(sum(1 for r in rows if r["pass"]) / len(rows))
            txt.append(f"{sum(1 for r in rows if r['pass'])}/{len(rows)}")
        ax.bar(xp + (i - 0.5) * 0.36, vals, 0.34, color=color, edgecolor=BLUE,
               linewidth=0.8, hatch=hatch, zorder=3)
        for xi, v, t in zip(xp + (i - 0.5) * 0.36, vals, txt):
            ax.text(xi, v + 0.03, t, ha="center", va="bottom", fontsize=6, color=INK)
    ax.set_xticks(xp, flabels, fontsize=6.3)
    ax.set_ylim(0, 1.2)
    ax.set_yticks([0, 0.5, 1.0])
    ax.set_ylabel("Probes routed to their module")
    ax.set_title("d  Planner–registry parity", loc="left", fontweight="bold")
    fail_pre = [r for r in par_pre["rows"] if not r["pass"]]
    sil_pre = sum(1 for r in fail_pre if r["planned"])
    line = f"unrequested plans among\nfailed probes: {sil_pre}/{len(fail_pre)}"
    if par_post is not None:
        fail_post = [r for r in par_post["rows"] if not r["pass"]]
        sil_post = sum(1 for r in fail_post if r["planned"])
        line = f"unrequested plans among failed probes\npre-fix {sil_pre}/{len(fail_pre)}  →  after fix {sil_post}/{len(fail_post)}"
    ax.text(0.0, -0.40, line, transform=ax.transAxes, fontsize=5.8, color=INK, va="top")

    # ── e  defect classes on set A (pre-fix) ─────────────────────────────
    ax = fig.add_subplot(gs[1, 1])
    cc = tax["class_counts"]
    order = ["silent_substitution", "missed_refusal", "false_refusal", "mis_routing",
             "generic_template_substitution", "over_planning", "reference_ambiguity"]
    pretty = {"silent_substitution": "Silent substitution", "missed_refusal": "  …of which missed refusals",
              "false_refusal": "False refusal", "mis_routing": "Mis-routing",
              "generic_template_substitution": "Generic template", "over_planning": "Over-planning",
              "reference_ambiguity": "Reference ambiguity"}
    ye = np.arange(len(order))[::-1]
    vals = [cc[k] for k in order]
    cols = [RED if k in ("silent_substitution", "missed_refusal", "false_refusal") else AMBER
            for k in order]
    cols[-1] = GRAY
    ax.barh(ye, vals, 0.62, color=cols, zorder=3)
    for yi, v in zip(ye, vals):
        ax.text(v + 0.08, yi, str(v), va="center", fontsize=6.5, color=INK)
    ax.set_yticks(ye, [pretty[k] for k in order], fontsize=6.2)
    ax.set_xlim(0, 3.8)
    ax.set_xticks([0, 1, 2, 3])
    ax.set_xlabel("Held-out items (set A, pre-fix)")
    ax.set_title("e  What the held-out set exposed", loc="left", fontweight="bold")

    # ── f  by language ───────────────────────────────────────────────────
    ax = fig.add_subplot(gs[1, 2])
    series = []
    for name, agg in [("A", A_pre), ("B", B_pre)]:
        if agg:
            series.append((f"{name} pre", agg))
    for name, agg in [("A", A_post), ("B", B_post)]:
        if agg:
            series.append((f"{name} post", agg))
    xl = np.arange(len(series))
    for j, (lang, color) in enumerate([("en", BLUE), ("zh", AMBER)]):
        vals, txt = [], []
        for _, agg in series:
            blk = agg["by_language"].get(lang)
            vals.append(blk["exact_items"] / blk["n_module_items"] if blk else np.nan)
            txt.append(f"{blk['exact_items']}/{blk['n_module_items']}" if blk else "–")
        ax.bar(xl + (j - 0.5) * 0.36, vals, 0.34, color=color, zorder=3)
        for xi, v, t in zip(xl + (j - 0.5) * 0.36, vals, txt):
            ax.text(xi, (0 if np.isnan(v) else v) + 0.03, t, ha="center", va="bottom",
                    fontsize=6, color=INK)
    ax.set_xticks(xl, [s[0] for s in series], fontsize=6.3)
    ax.set_ylim(0, 1.2)
    ax.set_yticks([0, 0.5, 1.0])
    ax.set_ylabel("Exact module sets")
    ax.set_title("f  By request language", loc="left", fontweight="bold")
    ax.text(0.0, -0.27, "■ English   ■ Chinese", transform=ax.transAxes, fontsize=5.8,
            color=INK, va="top")

    for ext in ("pdf", "svg", "tiff", "png"):
        fig.savefig(OUT / f"fig2_development_vs_heldout.{ext}", dpi=450)
    print("wrote", OUT / "fig2_development_vs_heldout.{pdf,svg,tiff,png}")
    print("sets plotted:", [s[0].replace(chr(10), " ") for s in sets],
          "| parity post-fix present:", par_post is not None)


if __name__ == "__main__":
    main()
