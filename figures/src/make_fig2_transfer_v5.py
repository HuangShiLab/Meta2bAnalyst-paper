"""Figure 2 (drawn as Figure 5 in v9). Revision of the rule planner on a held-out set and transfer to unseen studies.

a  Each rule-planner iteration on the set it was revised from: refusal
   accuracy and exact planning before (open) and after (filled) the revision.
   ("Repair" is kept in the code for the executor's single parameter retry; the planner's
   iterations are called revisions in the main text.)
b  The same iterations on the sets blind to both the earlier and the later
   version: requests gained and lost against the version before.
c  Every version against the others on one common basis, the sets blind to
   every rule-planner version: exact planning and refusal accuracy with
   cluster-bootstrap intervals over papers, and the paired difference of the
   last against the first.
d  Per paper, last against first: refusal accuracy and exact planning.
e  What became of the supported requests on those sets: decomposition of the
   plan items for the baseline and the last iteration.

Run from the figures/src directory:  python3 make_fig2_transfer_v5.py
"""
from __future__ import annotations

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

from v5_common import (AMBER, BLUE, GRAY, GREEN, INK, LGRAY, MM, PB, RED, VERSIONS, W_DOUBLE, load, panel_label, save)

LABEL = {"base": "Baseline", "it1": "Iteration 1", "it2": "Iteration 2", "it3": "Iteration 3", "it4": "Iteration 4"}
COLOUR = {"base": "#8A8A8A", "it1": "#9DB8D8", "it2": "#6E93C4", "it3": "#3E6FB0", "it4": "#1F3F6E"}
DEC = [("exact", "exact", GREEN), ("extra only", "reference planned,\nextra modules only", "#A9D0B4"),
       ("part of reference", "part of the\nreference", AMBER), ("refused", "refused", RED),
       ("without reference", "planned without\nthe reference", LGRAY)]
POOL = "blind to every rule-planner version"
FS = 7


def main(output: str = "Fig2_transfer") -> None:
    t = load(PB / "transfer_analysis.json")
    cells, tr = t["cells"]["first"], t["transfer"]["first"]
    sets = sorted({k.split("|")[0] for k in cells})
    every = [s for s in sets if all(t["status"].get(f"{s}|{v}") == "blind" for v in VERSIONS)]
    its = [k for k in ("it1", "it2", "it3", "it4") if k in tr]
    fig = plt.figure(figsize=(W_DOUBLE, 196 * MM))
    gs = fig.add_gridspec(3, 2, height_ratios=[1.0, 1.0, 0.95], hspace=0.62, wspace=0.30, left=0.075, right=0.99, top=0.94, bottom=0.05)

    # ── a: on the set the revision was derived from ────────────────
    ax = fig.add_subplot(gs[0, 0])
    panel_label(ax, "a", dx=-0.1, dy=0.03)
    for i, k in enumerate(its):
        d = tr[k]["sets"][tr[k]["repair_source"]]
        for off, b, a, n, colour, marker in ((-0.17, d["refusals_before"], d["refusals_after"], d["n_refusal"], BLUE, "s"),
                                             (0.17, d["exact_before"], d["exact_after"], d["n_plan"], GREEN, "o")):
            ax.plot([i + off, i + off], [100 * b / n, 100 * a / n], color=colour, linewidth=1.0, zorder=2)
            ax.plot([i + off], [100 * b / n], marker=marker, markersize=4.8, markerfacecolor="white", markeredgecolor=colour, markeredgewidth=0.9, linestyle="none", zorder=3)
            ax.plot([i + off], [100 * a / n], marker=marker, markersize=4.8, markerfacecolor=colour, markeredgecolor=colour, markeredgewidth=0.9, linestyle="none", zorder=3)
            ax.text(i + off, 100 * a / n + 3.0, f"{a}/{n}", ha="center", va="bottom", fontsize=FS, color=colour)
            # the count before the revision carries its denominator too (a bare count was read on another basis,
            # round-3 review); the plan count sits one label lower than the refusal count, so that two counts at
            # nearly the same height never run into one another
            ax.text(i + off, 100 * b / n - (3.0 if off < 0 else 10.0), f"{b}/{n}", ha="center", va="top", fontsize=FS, color=colour)
    ax.set_xlim(-0.6, len(its) - 0.4)
    ax.set_ylim(-6, 118)
    ax.set_xticks(range(len(its)))
    ax.set_xticklabels([f"Iteration {k[2:]}\nfrom set {tr[k]['repair_source']}" for k in its], fontsize=FS)
    ax.set_yticks([0, 25, 50, 75, 100])
    ax.set_ylabel("% correct before → after\non the revision set")
    ax.legend(handles=[Line2D([], [], marker="s", color=BLUE, linestyle="none", markersize=4.8, label="refusals correct"),
                       Line2D([], [], marker="o", color=GREEN, linestyle="none", markersize=4.8, label="supported requests planned exactly")],
              loc="lower right", handlelength=1.0, handletextpad=0.3, borderaxespad=0.0)

    # ── b: on the sets strictly blind to both versions ─────────────
    ax = fig.add_subplot(gs[0, 1])
    panel_label(ax, "b", dx=-0.1, dy=0.03)
    w = 0.36
    for i, k in enumerate(its):
        sb = tr[k]["strict_blind_pool"]
        for off, g, l, colour in ((-w / 2 - 0.01, sb["refusal_gained"], sb["refusal_lost"], BLUE), (w / 2 + 0.01, sum(len(tr[k]["sets"][s]["exact_gained"]) for s in sb["sets"]),
                                                                                                       sum(len(tr[k]["sets"][s]["exact_lost"]) for s in sb["sets"]), GREEN)):
            ax.bar(i + off, g, width=w, color=colour, linewidth=0)
            ax.bar(i + off, -l, width=w, color="white", edgecolor=colour, hatch="////", linewidth=0.6)
            ax.text(i + off, g + 0.8, f"+{g}", ha="center", va="bottom", fontsize=FS, color=colour)
            ax.text(i + off, -l - 0.8, f"−{l}" if l else "0", ha="center", va="top", fontsize=FS, color=colour)
    ax.axhline(0, color=INK, linewidth=0.6)
    ax.set_xlim(-0.6, len(its) - 0.4)
    ax.set_ylim(-14, 36)
    ax.set_xticks(range(len(its)))
    ax.set_xticklabels([f"Iteration {k[2:]}\nsets {tr[k]['strict_blind_pool']['sets'][0]} to {tr[k]['strict_blind_pool']['sets'][-1]}" for k in its], fontsize=FS)
    ax.set_ylabel("requests gained (+) and lost (−)\non sets blind to both versions")
    ax.legend(handles=[Patch(facecolor=BLUE, label="refusals correct"), Patch(facecolor=GREEN, label="supported requests planned exactly"),
                       Patch(facecolor="white", edgecolor=INK, hatch="//////", linewidth=0.6, label="lost")],
              loc="lower left", bbox_to_anchor=(0.0, 1.0), handlelength=1.0, handletextpad=0.3, borderaxespad=0.0, ncol=3, columnspacing=0.8)

    # ── c: one common basis ────────────────────────────────────────
    ax = fig.add_subplot(gs[1, 0])
    panel_label(ax, "c", dx=-0.1, dy=0.03)
    pool = t["pools"][f"first|{POOL}"]["versions"]
    xs = list(range(len(VERSIONS)))
    pct = {kind: {v: 100 * pool[v][kind]["k"] / pool[v][kind]["n"] for v in VERSIONS} for kind in ("plan", "refusal")}
    for kind, colour, marker in (("plan", GREEN, "o"), ("refusal", BLUE, "s")):
        for x, v in zip(xs, VERSIONS):
            r = pool[v][kind]
            lo, hi = r["cluster_bootstrap95"]
            ax.plot([x, x], [100 * lo, 100 * hi], color=colour, linewidth=0.9, solid_capstyle="butt", zorder=2)
            ax.plot([x], [100 * r["k"] / r["n"]], marker=marker, markersize=5, markerfacecolor=colour, markeredgecolor=colour, linestyle="none", zorder=3)
            # each value sits beside its own marker, clear of the bootstrap bar and of the line: the refusal
            # count above and left of the square, the plan count below and right of the circle
            if kind == "refusal":
                if x == xs[0]:        # the leftmost count goes below and left, clear of the axis, the bars and the rising line
                    ax.text(x - 0.07, pct[kind][v] - 2.0, f"{r['k']}/{r['n']}", ha="right", va="top", fontsize=FS, color=colour)
                else:
                    ax.text(x - 0.07, pct[kind][v] + 2.0, f"{r['k']}/{r['n']}", ha="right", va="bottom", fontsize=FS, color=colour)
            else:
                ax.text(x + 0.07, pct[kind][v] - 2.0, f"{r['k']}/{r['n']}", ha="left", va="top", fontsize=FS, color=colour)
        ax.plot(xs, [100 * pool[v][kind]["k"] / pool[v][kind]["n"] for v in VERSIONS], color=colour, linewidth=0.8, zorder=1)
    p = t["paired"][f"first|{POOL}|base>it4"]
    ax.text(0.98, 1.0, f"last against first, paired over papers:\nexact {p['plan']['difference_points']:+.1f} points ({p['plan']['paired_cluster_bootstrap95_points'][0]:+.1f} to {p['plan']['paired_cluster_bootstrap95_points'][1]:+.1f}); "
            f"up {p['plan']['papers_up']}, down {p['plan']['papers_down']}\nrefusals {p['refusal']['difference_points']:+.1f} points ({p['refusal']['paired_cluster_bootstrap95_points'][0]:+.1f} to "
            f"{p['refusal']['paired_cluster_bootstrap95_points'][1]:+.1f}); up {p['refusal']['papers_up']}, down {p['refusal']['papers_down']}".replace("-", "−"),
            transform=ax.transAxes, fontsize=FS - 0.4, va="top", ha="right", color=INK, linespacing=1.35)
    ax.set_xlim(-0.55, len(VERSIONS) - 0.35)
    ax.set_ylim(0, 128)
    ax.set_yticks([0, 25, 50, 75, 100])
    ax.set_xticks(xs)
    ax.set_xticklabels([LABEL[v].replace(" ", "\n") for v in VERSIONS], fontsize=FS)
    ax.set_ylabel("% correct on sets\nblind to every version")
    ax.set_title(f"Sets {', '.join(every)} ({pool['base']['n_papers']} papers); bars: cluster bootstrap over papers, 95%", fontsize=FS, color=GRAY, loc="left", pad=4)
    ax.legend(handles=[Line2D([], [], marker="o", color=GREEN, linestyle="none", markersize=5, label="supported requests planned exactly"),
                       Line2D([], [], marker="s", color=BLUE, linestyle="none", markersize=5, label="refusals correct")],
              loc="lower right", handlelength=1.0, handletextpad=0.3, borderaxespad=0.0)

    # ── d: per paper, last against first ───────────────────────────
    ax = fig.add_subplot(gs[1, 1])
    panel_label(ax, "d", dx=-0.1, dy=0.03)
    keys = sorted(k for k in p["refusal"]["per_paper"])
    for q, (kind, colour) in enumerate((("refusal", BLUE), ("plan", GREEN))):
        pp = p[kind]["per_paper"]
        for j, k in enumerate(keys):
            if k not in pp:
                continue
            x0, x1 = q * 3.4, q * 3.4 + 1
            b, a = pp[k]["before"], pp[k]["after"]
            ax.plot([x0, x1], [100 * b[0] / b[1], 100 * a[0] / a[1]], color=colour, linewidth=0.8, alpha=0.85)
            ax.plot([x0], [100 * b[0] / b[1]], marker="o", markersize=3.6, markerfacecolor="white", markeredgecolor=colour, linestyle="none")
            ax.plot([x1], [100 * a[0] / a[1]], marker="o", markersize=3.6, markerfacecolor=colour, markeredgecolor=colour, linestyle="none")
        ax.text(q * 3.4 + 0.5, 107, "refusals correct" if kind == "refusal" else "planned exactly", ha="center", va="bottom", fontsize=FS, color=colour)
    ys = sorted((100 * p["refusal"]["per_paper"][k]["before"][0] / p["refusal"]["per_paper"][k]["before"][1], k) for k in keys)
    gap, ly = 6.4, []
    for y, k in ys:
        ly.append(max(y, ly[-1] + gap) if ly else y)
    over = ly[-1] - 104
    if over > 0:
        ly = [v - over * i / (len(ly) - 1) for i, v in enumerate(ly)]
    for i, ((y, k), l) in enumerate(zip(ys, ly)):
        xt = -0.2 if i % 2 == 0 else -1.32          # two staggered columns of labels
        ax.plot([-0.5, xt + 0.08], [y, l], color="#BBBBBB", linewidth=0.5, zorder=1, clip_on=False)
        ax.text(xt, l, k.replace(":", " "), ha="right", va="center", fontsize=FS - 1.2, color=GRAY)
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.set_yticks([])
    ax.set_ylim(-4, 122)
    ax.set_xlim(-2.0, 4.7)
    ax.set_xticks([0.5, 3.9])
    ax.set_xticklabels(["baseline → iteration 4", "baseline → iteration 4"], fontsize=FS)
    ax.set_ylabel("per paper: % correct")

    # ── e: decomposition of the supported requests ──────────────────
    ax = fig.add_subplot(gs[2, :])
    panel_label(ax, "e", dx=-0.05, dy=0.03)
    groups = [(s, v) for s in every for v in ("base", "it4")]
    w = 0.36
    for i, (s, v) in enumerate(groups):
        d = cells[f"{s}|{v}"]["decomposition"]
        bottom = 0
        n = sum(d.values())
        for key, _, colour in DEC:
            val = 100 * d[key] / n
            ax.bar(i, val, width=w, bottom=bottom, color=colour, linewidth=0.4, edgecolor="white")
            if val >= 12:
                ax.text(i, bottom + val / 2, str(d[key]), ha="center", va="center", fontsize=FS, color="white" if colour in (GREEN, RED) else INK)
            bottom += val
    ax.set_xlim(-0.7, len(groups) - 0.3)
    ax.set_ylim(0, 100)
    ax.set_xticks(range(len(groups)))
    ax.set_xticklabels([f"Set {s}\n{'baseline' if v == 'base' else 'iteration 4'}" for s, v in groups], fontsize=FS)
    ax.set_ylabel("% of supported requests")
    ax.legend(handles=[Patch(facecolor=c, label=l) for _, l, c in DEC], loc="upper center", bbox_to_anchor=(0.5, -0.17), ncol=5, handlelength=1.0, handletextpad=0.3, columnspacing=1.0)
    save(fig, output)


if __name__ == "__main__":
    main()
