"""Figure 2 (planner evaluation: development, blind held-out sets, parity) for
the Meta2bAnalyst manuscript.

Every number is read from frozen evidence; nothing is typed into the figure:
  results/planner_benchmark/aggregate.json                         development set
  results/planner_benchmark/heldout_{A..E}_<run>_aggregate.json     held-out sets, per planner version
  results/planner_benchmark/heldout_E_<run>_taxonomy.json           failure classes of the final planner
  results/planner_registry_parity_<run>.json                       planner-registry parity probes

Planner versions and the run tag of each set x version come from
scripts/heldout_report.py (SETS, VERSIONS), so the figure and the comparison
table cannot disagree. A cell is BLIND when that planner version was frozen
before the set's first run.

Panels
  a  refusals correct on the blind sets: one slot per set, one marker per
     planner version that was frozen before the set's first run
  b  exact module sets on the blind sets, same layout
  c  the same iteration measured on its repair source (in-distribution) and on
     the next blind set: change in refusal correctness, percentage points
  d  planner-registry parity probes by version
  e  what the final planner still gets wrong on the last blind set
  f  development benchmark: rule planner versus the context-blind single model

Run from figures/src:  python3 make_fig2_heldout.py [--require-e]
Style follows make_fig4_benchmark.py (restrained palette, 7 pt, MM units).
"""
import argparse
import importlib.util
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
    "xtick.major.width": 0.8,
    "ytick.major.width": 0.8,
    "xtick.major.size": 3,
    "ytick.major.size": 3,
})
INK = "#3A3A3A"
GRAY = "#8A8A8A"
BLUE = "#3E6FB0"
BLUE_TINT = "#C9D9EE"
GREEN = "#3C8C55"
RED = "#B4544E"
AMBER = "#C08A2E"
SET_COLORS = {"B": "#3E6FB0", "C": "#3C8C55", "D": "#C08A2E", "E": "#B4544E"}
MM = 1 / 25.4

spec = importlib.util.spec_from_file_location("heldout_report", ROOT.parent / "scripts" / "heldout_report.py")
report = importlib.util.module_from_spec(spec)
spec.loader.exec_module(report)


def load(path):
    return json.loads(Path(path).read_text()) if Path(path).exists() else None


def pct(k, n):
    return 100.0 * k / n if n else float("nan")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--require-e", action="store_true", help="fail if set E has not been measured")
    a = ap.parse_args()

    dev = load(PB / "aggregate.json")
    cells = {}        # (set, version) -> aggregate or None
    for name, (items_file, role, runs) in report.SETS.items():
        if not load(PB / items_file):
            continue
        for key, label, sha in report.VERSIONS:
            if key not in runs:
                continue
            tag, blind = runs[key]
            agg = load(PB / f"heldout_{name}_{tag}_aggregate.json")
            if agg:
                cells[(name, key)] = (agg, blind, tag)
    versions = [v for v in report.VERSIONS if any((s, v[0]) in cells for s in "ABCDE")]
    keys = [v[0] for v in versions]
    labels = [v[1].replace("Iteration ", "Iter. ") for v in versions]
    blind_sets = [s for s in "BCDE" if any((s, k) in cells for k in keys)]
    last_blind = blind_sets[-1]
    if a.require_e and "E" not in blind_sets:
        raise SystemExit("set E has not been measured")
    # the last version measured blind on the last blind set = the shipped planner
    final_key = [k for k in keys if (last_blind, k) in cells and cells[(last_blind, k)][1]][-1]

    fig = plt.figure(figsize=(180 * MM, 168 * MM))
    gs = fig.add_gridspec(3, 2, hspace=0.62, wspace=0.34,
                          left=0.125, right=0.975, top=0.955, bottom=0.05,
                          height_ratios=[1, 1, 1.05])

    def style(ax, title):
        ax.set_title(title, loc="left", fontweight="bold", pad=6)
        for sp in ax.spines.values():
            sp.set_color(INK)
        ax.tick_params(colors=INK, labelsize=6.5)
        ax.set_axisbelow(True)
        ax.yaxis.grid(True, color="#E3E3E3", linewidth=0.5)

    # ── a, b  blind sets in slots, one marker per version frozen before the
    #          set's first run (shades run from the baseline to iteration 4);
    #          only the first and the last count of a slot are written, so no
    #          label can sit on another set's line
    shades = ["#E1E9F5", "#BAD0EA", "#8FB0DA", "#5F8CC6", "#2F66A8"]

    def slot_panel(ax, metric, noun, title, markersize):
        for j, st in enumerate(blind_sets):
            pts = [(k, cells[(st, k)][0]) for k in keys if (st, k) in cells and cells[(st, k)][1]]
            if not pts:
                continue
            xs = j + np.linspace(-0.3, 0.3, len(pts))
            ys = [pct(*metric(a)) for _, a in pts]
            ax.plot(xs, ys, color=INK, linewidth=0.8, zorder=2)
            ax.scatter(xs, ys, s=markersize ** 2, c=[shades[keys.index(k)] for k, _ in pts],
                       edgecolors=INK, linewidths=0.7, zorder=3)
            k0, a0 = pts[0]
            k1, a1 = pts[-1]
            # placed on the side of the point away from its neighbour, so no
            # label sits under a line
            first = dict(xytext=(0, -7), ha="center") if len(ys) < 2 or ys[1] >= ys[0] else \
                dict(xytext=(0, 7), ha="center")
            if len(ys) < 2 or ys[-2] < ys[-1]:
                last = dict(xytext=(0, 7), ha="center")
            elif ys[-2] > ys[-1]:
                last = dict(xytext=(5, 0), ha="left")
            else:
                last = dict(xytext=(0, -7), ha="center")
            ax.annotate(f"{metric(a0)[0]}/{metric(a0)[1]}", (xs[0], ys[0]), textcoords="offset points",
                        va="center", fontsize=5.6, color=INK, **first)
            ax.annotate(f"{metric(a1)[0]}/{metric(a1)[1]}", (xs[-1], ys[-1]), textcoords="offset points",
                        va="center", fontsize=5.6, color=INK, **last)
        ax.set_xticks(range(len(blind_sets)))
        handles = [plt.Line2D([], [], marker="o", linestyle="", markersize=3.6,
                              markerfacecolor=shades[keys.index(k)], markeredgecolor=INK, markeredgewidth=0.7,
                              label=lab) for k, lab in zip(keys, labels)]
        ax.legend(handles=handles, loc="upper left" if noun == "refuse" else "upper right", ncol=2, fontsize=5.4,
                  handletextpad=0.3, labelspacing=0.25, borderaxespad=0.2)
        ax.set_xlim(-0.55, len(blind_sets) - 0.45)

    ax = fig.add_subplot(gs[0, 0])
    refusals = lambda a: (a["refusals_correct"], a["refusals_total"])
    slot_panel(ax, refusals, "refuse", "", 3.6)
    ax.set_xticklabels([f"Set {st}\n{refusals(cells[(st, keys[0])][0])[1]} to refuse" for st in blind_sets],
                       fontsize=6.3)
    ax.set_ylim(40, 100)
    ax.set_yticks([40, 60, 80, 100])
    ax.set_ylabel("Refusals correct (% of refusal items)")
    style(ax, "a  Requests that must be refused, blind sets")

    ax = fig.add_subplot(gs[0, 1])
    exact = lambda a: (a["exact_items"], a["n_module_items"])
    slot_panel(ax, exact, "plan", "", 3.4)
    ax.set_xticklabels([f"Set {st}\n{exact(cells[(st, keys[0])][0])[1]} to plan" for st in blind_sets],
                       fontsize=6.3)
    ax.set_ylim(-4, 100)
    ax.set_yticks([0, 25, 50, 75, 100])
    ax.set_ylabel("Exact module sets (% of routed items)")
    style(ax, "b  Requests answered exactly, blind sets")

    # ── c  in-distribution gain versus blind gain ────────────────────────
    ax = fig.add_subplot(gs[1, 0])
    source = {"it1": "A", "it2": "B", "it3": "C", "it4": "D"}
    next_blind = {"it1": ("B", "it2"), "it2": ("C", "it3"), "it3": ("D", "it4"), "it4": ("E", None)}
    pairs = []
    for k in keys[1:]:
        if k not in source or (source[k], k) not in cells:
            continue
        prev_key = keys[keys.index(k) - 1]
        # both gains are "previous version -> this version": on the set this
        # iteration was derived from, and on the next blind set
        before = cells.get((source[k], prev_key))
        src_after = cells[(source[k], k)][0]
        if before is None:
            continue
        in_dist = pct(src_after["refusals_correct"], src_after["refusals_total"]) - pct(
            before[0]["refusals_correct"], before[0]["refusals_total"])
        nb = next_blind[k][0]
        blind_gain = None
        if (nb, k) in cells and (nb, prev_key) in cells:
            blind_gain = pct(cells[(nb, k)][0]["refusals_correct"], cells[(nb, k)][0]["refusals_total"]) - pct(
                cells[(nb, prev_key)][0]["refusals_correct"], cells[(nb, prev_key)][0]["refusals_total"])
        pairs.append((k, source[k], in_dist, nb, blind_gain))
    x = np.arange(len(pairs))
    w = 0.36
    in_d = [p[2] for p in pairs]
    bl = [p[4] if p[4] is not None else np.nan for p in pairs]
    ax.bar(x - w / 2, in_d, w, color=BLUE_TINT, edgecolor=BLUE, linewidth=0.8, zorder=3,
           label="on the repair source (in-distribution)")
    ax.bar(x + w / 2, [0 if np.isnan(v) else v for v in bl], w, color=[GRAY if np.isnan(v) else BLUE for v in bl],
           edgecolor=[GRAY if np.isnan(v) else BLUE for v in bl], linewidth=0.8, zorder=3,
           label="on the next blind set")
    for xi, p, v1, v2 in zip(x, pairs, in_d, bl):
        ax.text(xi - w / 2, max(v1, 0) + 1.5, f"{v1:+.0f}", ha="center", va="bottom", fontsize=6, color=INK)
        if not np.isnan(v2):
            ax.text(xi + w / 2, max(v2, 0) + 1.5, f"{v2:+.0f}", ha="center", va="bottom", fontsize=6, color=INK)
        else:
            ax.text(xi + w / 2, 1.5, "not yet", ha="center", va="bottom", fontsize=5.4, color=GRAY, rotation=90)
    ax.axhline(0, color=INK, linewidth=0.8)
    ax.set_xticks(x, [f"{report.VERSIONS[keys.index(p[0])][1]}\n{p[1]} → {p[3]}" for p in pairs], fontsize=6.2)
    ax.set_xlabel("iteration: repair source → test set", labelpad=2)
    ax.set_ylim(-4, max(in_d + [12]) + 22)
    ax.set_yticks([0, 20, 40])
    ax.set_ylabel("Refusals correct (percentage points)")
    style(ax, "c  Gain in refusal correctness after each iteration")
    ax.legend(loc="upper center", ncol=2, fontsize=5.6, handlelength=1.0, columnspacing=1.0,
              borderaxespad=0.1, labelspacing=0.3)

    # ── d  parity probes by version ──────────────────────────────────────
    ax = fig.add_subplot(gs[1, 1])
    fam = [("canonical", "en"), ("canonical", "zh"), ("description", None)]
    flabels = ["Module name\n(English)", "Module name\n(Chinese)", "Registry-\ndescription terms"]
    xp = np.arange(len(fam))
    w = 0.8 / max(len(keys), 1)
    shades = ["#E4ECF7", "#C9D9EE", "#9DB9DF", "#6F94CC", BLUE][:len(keys)]
    for i, k in enumerate(keys):
        par = load(RES / f"planner_registry_parity_{('prefix' if k == 'base' else {'it1': 'postfix', 'it2': 'post2', 'it3': 'post3', 'it4': 'post4'}[k])}.json")
        if not par:
            continue
        vals = []
        for f, lang in fam:
            rows = [r for r in par["rows"] if r["family"] == f and (lang is None or r["lang"] == lang)]
            vals.append(pct(sum(1 for r in rows if r["pass"]), len(rows)))
        ax.bar(xp + (i - (len(keys) - 1) / 2) * w, vals, w * 0.9, color=shades[i], edgecolor=BLUE,
               linewidth=0.6, zorder=3, label=report.VERSIONS[keys.index(k)][1])
    ax.set_xticks(xp, flabels, fontsize=6.3)
    ax.set_ylim(40, 150)
    ax.set_yticks([40, 60, 80, 100])
    ax.set_ylabel("Probes routed to their module (%)")
    style(ax, "d  Planner–registry parity probes")
    ax.legend(loc="upper center", ncol=3, fontsize=5.6, handlelength=1.0, columnspacing=1.0,
              borderaxespad=0.0, labelspacing=0.3)

    # ── e  what the final planner still gets wrong (last blind set) ──────
    ax = fig.add_subplot(gs[2, 0])
    tag = cells[(last_blind, final_key)][2]
    tax = load(PB / f"heldout_{last_blind}_{tag}_taxonomy.json")
    agg = cells[(last_blind, final_key)][0]
    order = [("missed_refusal: default pipeline returned", "Default pipeline", RED),
             ("missed_refusal: unrelated plan returned", "Another plan", "#D08A85"),
             ("missed_refusal: scaffolding-only plan", "Scaffolding only", "#E4B7B3"),
             ("false refusal", "Refused (valid)", AMBER),
             ("over-planning (extra modules)", "Modules added", BLUE_TINT),
             ("under-planning (modules missing)", "Modules missing", "#9DB9DF"),
             ("wrong module set (missing and extra)", "Added, missing", BLUE)]
    present = [(lab, col, tax["class_counts"][k]) for k, lab, col in order if k in tax["class_counts"]]
    present.sort(key=lambda t: -t[2])
    ye = np.arange(len(present))[::-1]
    ax.barh(ye, [t[2] for t in present], 0.62, color=[t[1] for t in present], edgecolor=INK, linewidth=0.4, zorder=3)
    for yi, t in zip(ye, present):
        ax.text(t[2] + 0.15, yi, str(t[2]), va="center", fontsize=6.5, color=INK)
    ax.set_yticks(ye, [t[0] for t in present], fontsize=6.1)
    ax.set_xlim(0, max(t[2] for t in present) + 1.6)
    ax.xaxis.grid(True, color="#E3E3E3", linewidth=0.5)
    ax.yaxis.grid(False)
    ax.set_xlabel(f"Items of set {last_blind} ({tax['n_failures']} of {tax['n_items']})")
    style(ax, f"e  What iteration {final_key[-1]} still gets wrong on blind set {last_blind}")
    ax.text(1.0, 1.0, "red: should have been refused", transform=ax.transAxes, ha="right", va="bottom",
            fontsize=5.4, color=RED)

    # ── f  development benchmark: rule planner versus single model ───────
    ax = fig.add_subplot(gs[2, 1])
    rule, single = dev["rule_final"], dev["llm_only_glm47"]
    groups = [("Macro-F1\n(module items)", rule["macro"]["f1"] * 100, single["macro"]["f1"] * 100, 100),
              ("Exact\nmodule sets", pct(rule["exact_items"], rule["n_module_items"]),
               pct(single["exact_items"], single["n_module_items"]), 100),
              ("Refusals\ncorrect", pct(rule["refusals_correct"], rule["refusals_total"]),
               pct(single["refusals_correct"], single["refusals_total"]), 100)]
    xg = np.arange(len(groups))
    ax.bar(xg - 0.19, [g[1] for g in groups], 0.36, color=BLUE, zorder=3, label="Rule planner (no LLM calls)")
    ax.bar(xg + 0.19, [g[2] for g in groups], 0.36, color=GRAY, zorder=3, label="Context-blind single model")
    for xi, g in zip(xg, groups):
        ax.text(xi - 0.19, g[1] + 1.5, f"{g[1]:.0f}", ha="center", va="bottom", fontsize=6, color=INK)
        ax.text(xi + 0.19, g[2] + 1.5, f"{g[2]:.0f}", ha="center", va="bottom", fontsize=6, color=INK)
    ax.set_xticks(xg, [g[0] for g in groups], fontsize=6.3)
    ax.set_ylim(0, 150)
    ax.set_yticks([0, 50, 100])
    ax.set_ylabel("Per cent")
    style(ax, "f  Development set (planner tuned on it)")
    ax.legend(loc="upper center", ncol=1, fontsize=5.6, handlelength=1.0, borderaxespad=0.0, labelspacing=0.3)

    for ext in ("pdf", "svg", "tiff", "png"):
        fig.savefig(OUT / f"fig2_planner_evaluation.{ext}", dpi=450)
    print("wrote", OUT / "fig2_planner_evaluation.{pdf,svg,tiff,png}")
    print("blind sets plotted:", blind_sets, "| final version:", final_key)


if __name__ == "__main__":
    main()
