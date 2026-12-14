"""Figure 2. Repair on a held-out set and transfer to unseen sets.

Reads results/planner_benchmark/transfer_analysis.json (written by
scripts/heldout_transfer_analysis.py from the frozen planner outputs and the
first labels).

a  Each iteration on the set its repair was derived from.
b  Each iteration on the sets strictly blind to both the earlier and the later
   version: requests gained and lost; the two qualified cells alongside.
c  Like-for-like pools: rule versions compared on sets blind to both.
d  Plan items of the sets blind to every version under the shipped planner and
   under the language-model planner, decomposed.
e  Language-model planner against the rule planners on the sets blind to each.

Run from the figures/src directory:  python3 make_fig2_transfer_v5.py
"""
from __future__ import annotations

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

from v5_common import (AMBER, AMBER_TINT, BLUE, GRAY, GREEN, GREEN_TINT, INK, LGRAY, MM, PB, PLANNERS, RED, RED_TINT,
                       W_DOUBLE, blind_to_all, load, panel_label, save, sets_in)

LABEL = {"base": "Baseline", "it1": "Iter. 1", "it2": "Iter. 2", "it3": "Iter. 3", "it4": "Iter. 4 (shipped)", "llmv0": "Language model"}
COLOUR = {"base": "#8A8A8A", "it1": "#9DB8D8", "it2": "#6E93C4", "it3": "#3E6FB0", "it4": "#1F3F6E", "llmv0": "#B8862B"}
DEC = [("exact", "exact", GREEN), ("extra only", "reference planned,\nextra modules only", "#A9D0B4"),
       ("part of reference", "part of the\nreference", AMBER_TINT), ("refused", "refused", RED),
       ("without reference", "planned without\nthe reference", LGRAY)]


def dots(ax, xs, rates, marker, colour, labels=True):
    for x, r in zip(xs, rates):
        if r is None:
            continue
        k, n = r["k"], r["n"]
        if not n:
            continue
        lo, hi = r["cluster_bootstrap95"] or r["wilson"] or (None, None)
        if lo is not None:
            ax.plot([x, x], [lo, hi], color=colour, linewidth=0.9, solid_capstyle="butt", zorder=2)
        ax.plot([x], [k / n], marker=marker, markersize=4.6, markerfacecolor=colour if marker == "o" else "white",
                markeredgecolor=colour, markeredgewidth=0.9, linestyle="none", zorder=3)
        if labels:
            ax.text(x, 1.045, f"{k}/{n}", ha="center", va="bottom", fontsize=5.2, color=colour)


def pool_rows(t: dict, names: list[str]) -> list[dict]:
    rows = []
    for name in names:
        p = t["pools"].get(f"first|{name}")
        if p:
            rows.append({"name": name, **p})
    return rows


def main() -> None:
    t = load(PB / "transfer_analysis.json")
    cells, tr = t["cells"]["first"], t["transfer"]["first"]
    sets = sets_in(t)
    everything = blind_to_all(t)                   # blind to every rule-planner version
    fig = plt.figure(figsize=(W_DOUBLE, 175 * MM))
    gs = fig.add_gridspec(3, 2, height_ratios=[1.0, 0.82, 0.86], hspace=0.62, wspace=0.30,
                          left=0.065, right=0.99, top=0.94, bottom=0.045)
    its = [k for k in ("it1", "it2", "it3", "it4") if k in tr]

    # ── a: on the set the repair was derived from ──────────────────
    ax = fig.add_subplot(gs[0, 0])
    panel_label(ax, "a", dx=-0.09, dy=0.03)
    for i, k in enumerate(its):
        d = tr[k]["sets"][tr[k]["repair_source"]]
        for off, b, a, n, colour, marker in ((-0.17, d["refusals_before"], d["refusals_after"], d["n_refusal"], BLUE, "s"),
                                             (0.17, d["exact_before"], d["exact_after"], d["n_plan"], GREEN, "o")):
            ax.plot([i + off, i + off], [100 * b / n, 100 * a / n], color=colour, linewidth=1.0, zorder=2)
            ax.plot([i + off], [100 * b / n], marker=marker, markersize=4.6, markerfacecolor="white", markeredgecolor=colour,
                    markeredgewidth=0.9, linestyle="none", zorder=3)
            ax.plot([i + off], [100 * a / n], marker=marker, markersize=4.6, markerfacecolor=colour, markeredgecolor=colour,
                    markeredgewidth=0.9, linestyle="none", zorder=3)
            ax.text(i + off, 100 * a / n + 3.5, f"{a}", ha="center", va="bottom", fontsize=5.4, color=colour)
            ax.text(i + off, 100 * b / n - 3.5, f"{b}", ha="center", va="top", fontsize=5.4, color=colour)
    ax.set_xlim(-0.6, len(its) - 0.4)
    ax.set_ylim(-3, 112)
    ax.set_xticks(range(len(its)))
    ax.set_xticklabels([f"Iteration {k[2:]}\nfrom set {tr[k]['repair_source']}" for k in its], fontsize=6)
    ax.tick_params(axis="x", length=0, pad=3)
    ax.set_yticks([0, 25, 50, 75, 100])
    ax.set_ylabel("% correct before → after the repair")
    ax.spines["bottom"].set_visible(False)
    def seq(key):
        return ", ".join(f"{tr[k]['sets'][tr[k]['repair_source']][key + '_before']}→{tr[k]['sets'][tr[k]['repair_source']][key + '_after']} of "
                         f"{tr[k]['sets'][tr[k]['repair_source']]['n_' + ('refusal' if key == 'refusals' else 'plan')]}" for k in its)
    ax.text(0, -0.235, "Before → after the repair. Squares: " + seq("refusals") + ".\nCircles: " + seq("exact") + ".",
            transform=ax.transAxes, fontsize=5.4, color=INK, ha="left", va="top", linespacing=1.4)
    ax.legend(handles=[Line2D([], [], marker="s", color=BLUE, markersize=4.2, linewidth=1.0, label="requests correctly refused (hollow, before; filled, after)"),
                       Line2D([], [], marker="o", color=GREEN, markersize=4.2, linewidth=1.0, label="requests planned exactly (hollow, before; filled, after)")],
              loc="lower left", bbox_to_anchor=(-0.02, 1.0), borderaxespad=0.0, fontsize=5.6, ncol=1, handlelength=1.6)

    # ── b: sets strictly blind to both versions ────────────────────
    ax = fig.add_subplot(gs[0, 1])
    panel_label(ax, "b", dx=-0.11, dy=0.03)
    w = 0.2
    for i, k in enumerate(its):
        e = tr[k]
        strict, wide = e["strict_blind_pool"], e["blind_pool"]
        eg = sum(len(e["sets"][s]["exact_gained"]) for s in strict["sets"])
        el = sum(len(e["sets"][s]["exact_lost"]) for s in strict["sets"])
        bars = [(-1.5 * w, strict["refusal_gained"], BLUE), (-0.5 * w, strict["exact_gained"] if "exact_gained" in strict else eg, GREEN),
                (0.5 * w, -strict["refusal_lost"], RED), (1.5 * w, -el, "#C98A5A")]
        qual = [s for s in wide["sets"] if s not in strict["sets"]]
        for off, val, colour in bars:
            ax.bar(i + off, val, width=w - 0.03, color=colour, linewidth=0)
            ax.text(i + off, val + (0.25 if val >= 0 else -0.25), f"{abs(val)}", ha="center", va="bottom" if val >= 0 else "top", fontsize=5.4, color=colour)
        rg = sum(len(e["sets"][s]["refusal_gained"]) for s in qual) - strict["refusal_gained"]
        rl = sum(len(e["sets"][s]["refusal_lost"]) for s in qual) - strict["refusal_lost"]
        qeg = sum(len(e["sets"][s]["exact_gained"]) for s in qual) - eg
        qel = sum(len(e["sets"][s]["exact_lost"]) for s in qual) - el
        for off, val, colour in ((-1.5 * w, rg, BLUE), (-0.5 * w, qeg, GREEN), (0.5 * w, -rl, RED), (1.5 * w, -qel, "#C98A5A")):
            if val:
                ax.bar(i + off, val, width=w - 0.03, color=colour, alpha=0.45, hatch="////", edgecolor=colour, linewidth=0)
        fixed, opened = strict["open_fixed"], strict["open_refusal_failures_before"]
    ax.axhline(0, color=INK, linewidth=0.6)
    ax.set_xlim(-0.6, len(its) - 0.4)
    ax.set_ylim(-9.5, 29)
    ax.set_yticks([-5, 0, 5, 10, 15, 20, 25])
    ax.set_xticks(range(len(its)))
    def rng(ss):
        return f"{ss[0]}–{ss[-1]}" if len(ss) > 2 else ", ".join(ss)
    ax.set_xticklabels([f"Iteration {k[2:]}\nsets {rng(tr[k]['strict_blind_pool']['sets'])}"
                        + (f" (+{', '.join(x for x in tr[k]['blind_pool']['sets'] if x not in tr[k]['strict_blind_pool']['sets'])})"
                           if len(tr[k]['blind_pool']['sets']) != len(tr[k]['strict_blind_pool']['sets']) else "") for k in its], fontsize=6)
    ax.tick_params(axis="x", length=0, pad=3)
    sb = {k: tr[k]["strict_blind_pool"] for k in its}
    ax.text(0, -0.17, "Open refusal failures fixed: " + ", ".join(f"{sb[k]['open_fixed']} of {sb[k]['open_refusal_failures_before']} ({100 * sb[k]['open_fixed'] / sb[k]['open_refusal_failures_before']:.0f}%)" for k in its)
            + ".\nExact planning: " + ", ".join(f"{sb[k]['exact_delta']:+d} of {sb[k]['n_plan']}" for k in its) + ".",
            transform=ax.transAxes, fontsize=5.4, color=INK, ha="left", va="top", linespacing=1.4)
    ax.set_ylabel("Requests gained (+) or lost (−)")
    ax.spines["bottom"].set_visible(False)
    ax.tick_params(axis="x", length=0, pad=3)
    ax.legend(handles=[Patch(facecolor=BLUE, label="refusal gained"), Patch(facecolor=GREEN, label="exact planning gained"),
                       Patch(facecolor=RED, label="refusal lost"), Patch(facecolor="#C98A5A", label="exact planning lost"),
                       Patch(facecolor="#BBBBBB", alpha=0.45, hatch="////", edgecolor=INK, linewidth=0, label="the same in the qualified cells")],
              loc="lower left", bbox_to_anchor=(-0.02, 1.0), borderaxespad=0.0, fontsize=5.4, ncol=3, handlelength=1.3, columnspacing=0.7, handleheight=0.9)

    # ── c: like-for-like pools, rule versions ──────────────────────
    ax = fig.add_subplot(gs[1, :])
    panel_label(ax, "c", dx=-0.045, dy=0.03)
    pairs = [(a, b) for a, b in (("base", "it1"), ("base", "it2"), ("base", "it3"), ("base", "it4"), ("it3", "it4")) if a in tr or b in tr]
    names = []
    for a, b in pairs:
        key = f"{a} vs {b}, both strictly blind" if f"first|{a} vs {b}, both strictly blind" in t["pools"] else f"{a} vs {b}, both blind"
        if key in names or f"first|{key}" not in t["pools"]:
            continue
        names.append(key)
    rows = pool_rows(t, names)
    x = 0.0
    xt, xl = [], []
    for r in rows:
        vs = list(r["versions"])
        for j, v in enumerate(vs):
            xx = x + j * 0.95
            dots(ax, [xx, xx + 0.45], [r["versions"][v]["plan"], r["versions"][v]["refusal"]], "o", COLOUR[v], labels=False)
            dots(ax, [xx + 0.45], [r["versions"][v]["refusal"]], "s", COLOUR[v], labels=False)
            d = r["versions"][v]
            ax.text(xx, -0.085, f"{d['plan']['k']}/{d['plan']['n']}", ha="center", va="top", fontsize=5.2, color=COLOUR[v])
            ax.text(xx + 0.45, -0.145, f"{d['refusal']['k']}/{d['refusal']['n']}", ha="center", va="top", fontsize=5.2, color=COLOUR[v])
        xt.append(x + 0.95 * (len(vs) - 1) / 2 + 0.225)
        xl.append(f"{LABEL[vs[0]]} against {LABEL[vs[1]]}\nsets {', '.join(r['sets'])}; {r['versions'][vs[0]]['n_papers']} papers")
        x += 0.95 * len(vs) + 0.8
        if r is not rows[-1]:
            ax.axvline(x - 0.4, color="#E6E6E6", linewidth=0.6)
    ax.set_xlim(-0.55, x - 0.35)
    ax.set_ylim(-0.25, 1.06)
    ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.set_xticks(xt)
    ax.set_xticklabels(xl, fontsize=5.8)
    ax.tick_params(axis="x", length=0, pad=17)
    ax.set_ylabel("Proportion correct\n(bars: 95% interval,\nbootstrap over papers)")
    ax.spines["bottom"].set_visible(False)
    ax.legend(handles=[Line2D([], [], marker="o", color=INK, linestyle="none", markersize=4.2, label="requests planned exactly"),
                       Line2D([], [], marker="s", color=INK, linestyle="none", markersize=4.2, label="requests correctly refused")],
              loc="lower left", bbox_to_anchor=(-0.01, 1.0), borderaxespad=0.0, fontsize=5.6, ncol=2, handlelength=1.0, columnspacing=1.2)

    # ── d: decomposition of the plan items on the sets blind to every version ──
    ax = fig.add_subplot(gs[2, 0])
    panel_label(ax, "d", dx=-0.12, dy=0.03)
    shown = [s for s in everything]
    planners = [p for p in ("it4", "llmv0") if all(f"{s}|{p}" in cells for s in shown)]
    y, yl = 0, []
    for s in shown:
        for p in planners:
            dec = cells[f"{s}|{p}"]["decomposition"]
            left = 0
            for key, _, colour in DEC:
                v = dec[key]
                if v:
                    ax.barh(y, v, left=left, height=0.66, color=colour, edgecolor="white", linewidth=0.6)
                    if v >= 2:
                        ax.text(left + v / 2, y, str(v), ha="center", va="center", fontsize=5.6, color=INK if key != "without reference" else INK)
                    left += v
            yl.append(f"Set {s}\n{LABEL[p]}")
            y += 1
        y += 0.5
    ax.set_yticks([i - 0.25 for i in range(len(yl))])
    ax.set_yticklabels(yl, fontsize=5.8)
    ax.invert_yaxis()
    ax.set_xlabel(f"Supported requests (first labels), by what the planner returned")
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.set_xlim(0, max(cells[f"{s}|{p}"]["n_plan"] for s in shown for p in planners) + 0.5)
    ax.legend(handles=[Patch(facecolor=c, label=l) for _, l, c in DEC], loc="lower left", bbox_to_anchor=(-0.02, 1.0), borderaxespad=0.0,
              fontsize=5.6, ncol=3, handlelength=1.3, columnspacing=0.8, handleheight=0.9)

    # ── e: language-model planner against the rule planners ────────
    ax = fig.add_subplot(gs[2, 1])
    panel_label(ax, "e", dx=-0.15, dy=0.03)
    groups = [("blind to base", "all sets"), (f"blind to {'it3' if 'it3' in tr else 'base'}", "blind to iteration 3"),
              ("blind to it4", "blind to every\nversion")]
    x = 0.0
    xt = []
    for key, title in groups:
        p = t["pools"].get(f"first|{key}")
        if not p or p["sets"] == (t["pools"]["first|blind to base"]["sets"] if key != "blind to base" else None):
            continue
        vs = [v for v in ("base", "it3", "it4", "llmv0") if v in p["versions"]]
        for j, v in enumerate(vs):
            xx = x + j * 0.66
            dots(ax, [xx, xx + 0.33], [p["versions"][v]["plan"], p["versions"][v]["refusal"]], "o", COLOUR[v], labels=False)
            dots(ax, [xx + 0.33], [p["versions"][v]["refusal"]], "s", COLOUR[v], labels=False)
            d = p["versions"][v]
            ax.text(xx, -0.085, f"{d['plan']['k']}/{d['plan']['n']}", ha="center", va="top", fontsize=5.2, color=COLOUR[v])
            ax.text(xx + 0.33, -0.145, f"{d['refusal']['k']}/{d['refusal']['n']}", ha="center", va="top", fontsize=5.2, color=COLOUR[v])
            ax.text(xx + 0.165, 1.05, LABEL[v].replace(" (shipped)", "\n(shipped)"), ha="center", va="bottom", fontsize=5.4, color=COLOUR[v])
        xt.append((x + 0.66 * (len(vs) - 1) / 2 + 0.165, f"{title}\nsets {', '.join(p['sets'])}"))
        x += 0.66 * len(vs) + 0.3
    ax.set_xlim(-0.35, x - 0.15)
    ax.set_ylim(-0.25, 1.17)
    ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.set_xticks([a for a, _ in xt])
    ax.set_xticklabels([b for _, b in xt], fontsize=5.8)
    ax.tick_params(axis="x", length=0, pad=17)
    ax.set_ylabel("Proportion correct\n(bars: 95% interval,\nbootstrap over papers)")
    ax.spines["bottom"].set_visible(False)
    save(fig, "Fig2_transfer")


if __name__ == "__main__":
    main()
