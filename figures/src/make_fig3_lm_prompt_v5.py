"""Figure 3 (drawn as Supplementary Figure 4 in v9). A language-model prompt revised under the same protocol.

Reads results/planner_benchmark/transfer_analysis.json (scripts/heldout_transfer_analysis.py),
which reads the frozen, committed run files and the blinding record.

a  The revised prompt against the one it revises, on the set the revision was
   derived from: every run of each prompt (the first run is the one scored).
b  The same comparison on the sets blind to both prompts: requests gained and
   lost, per set and pooled, with the reading fixed before the run.
c  Rule planner and language-model planner on one common basis, the sets blind
   to every version of either: exact planning and refusal accuracy with
   cluster-bootstrap intervals over papers.
d  Run-to-run spread of the language-model planner: three independent runs of
   each prompt on each set, first run, repeat 2 and repeat 3.

Run from the figures/src directory:  python3 make_fig3_lm_prompt_v5.py
"""
from __future__ import annotations

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

from v5_common import BLUE, GRAY, GREEN, INK, MM, PB, RED, W_DOUBLE, load, panel_label, save

FS = 7
LM = ("llmv0", "llmv1")
NAME = {"llmv0": "prompt v0", "llmv1": "prompt v1", "base": "Rule planner\nbaseline", "it4": "Rule planner\niteration 4",
        "llmv0s": "Language\nmodel, v0", "llmv1s": "Language\nmodel, v1"}


def dumbbell(ax, x, before, after, n, colour, marker, off=0.0, label=True, size=4.6, ldx=0.0, foot=True):
    """One version against another on one count: open marker before, filled after. `ldx`
    nudges the value labels sideways so the two endpoints' labels cannot overprint.
    `foot` False draws a bare stem from zero (a value, not a "before": no open marker and
    no label at zero, which the eighth review read as an undefined data point)."""
    ax.plot([x + off, x + off], [100 * before / n, 100 * after / n], color=colour, linewidth=0.9, zorder=2)
    if foot:
        ax.plot([x + off], [100 * before / n], marker=marker, markersize=size, markerfacecolor="white", markeredgecolor=colour, markeredgewidth=0.9, linestyle="none", zorder=3)
    ax.plot([x + off], [100 * after / n], marker=marker, markersize=size, markerfacecolor=colour, markeredgecolor=colour, markeredgewidth=0.9, linestyle="none", zorder=3)
    if label:
        ha = "center" if not ldx else ("right" if ldx < 0 else "left")
        ax.text(x + off + ldx, 100 * after / n + 3.0, f"{after}/{n}", ha=ha, va="bottom", fontsize=FS, color=colour)
        if foot:
            ax.text(x + off + ldx, 100 * before / n - 3.0, f"{before}/{n}", ha=ha, va="top", fontsize=FS, color=colour)


def main(output: str = "Fig3_lm_prompt") -> None:
    t = load(PB / "transfer_analysis.json")
    cells, tr, rep = t["cells"]["first"], t["transfer"]["first"].get("llmv1"), t.get("repeats", {})
    if not tr:
        raise SystemExit("no run of the repaired prompt yet")
    sets = sorted({k.split("|")[0] for k in cells})
    both = [s for s in tr["sets"] if t["status"].get(f"{s}|llmv0") == "blind" and t["status"].get(f"{s}|llmv1") == "blind"]
    src = tr["repair_source"]
    common = t["pools"].get("first|blind to every rule-planner version and to every prompt")
    fig = plt.figure(figsize=(W_DOUBLE, 150 * MM))
    gs = fig.add_gridspec(2, 2, height_ratios=[1.0, 1.0], hspace=0.60, wspace=0.36, left=0.085, right=0.985, top=0.93, bottom=0.09)

    # ── a: on the set the prompt was revised from ───────────────────
    ax = fig.add_subplot(gs[0, 0])
    panel_label(ax, "a", dx=-0.1, dy=0.03)
    for x, v in enumerate(LM):
        runs = [r for r in rep.get(f"{src}|{v}", {}).get("runs", [])] or [None]
        for j, r in enumerate(runs):
            off = (j - (len(runs) - 1) / 2) * 0.24
            if r is None:
                c = cells[f"{src}|{v}"]
                r = {"exact": c["exact"], "n_plan": c["n_plan"], "refusals": c["refusals"], "n_refusal": c["n_refusal"]}
            for kind, colour, marker in (("refusals", BLUE, "s"), ("exact", GREEN, "o")):
                dumbbell(ax, x, 0, r[kind], r["n_refusal" if kind == "refusals" else "n_plan"], colour, marker, off,
                         label=(j == 0 and kind == "exact") or (j == 0 and kind == "refusals"), ldx=-0.15 if kind == "exact" else 0.15, foot=False)
    ax.set_xlim(-0.6, 1.6)
    ax.set_xticks([0, 1])
    ax.set_xticklabels([f"Prompt v0\n({len(rep.get(f'{src}|llmv0', {}).get('runs', [])) or 1} runs)", f"Prompt v1\n({len(rep.get(f'{src}|llmv1', {}).get('runs', [])) or 1} runs)"], fontsize=FS)
    ax.set_ylim(-8, 118)
    ax.set_yticks([0, 25, 50, 75, 100])
    ax.set_ylabel("% correct, set F\n(the revision source)")
    ax.legend(handles=[Line2D([], [], marker="s", color=BLUE, linestyle="none", markersize=4.6, label="refusals correct"),
                       Line2D([], [], marker="o", color=GREEN, linestyle="none", markersize=4.6, label="supported requests planned exactly")],
              loc="lower left", bbox_to_anchor=(0.0, 1.0), handlelength=1.0, handletextpad=0.3, borderaxespad=0.0, ncol=2, columnspacing=0.8)
    if len(rep.get(f"{src}|llmv1", {}).get("runs", [])) >= 2 and len(rep.get(f"{src}|llmv0", {}).get("runs", [])) >= 2:
        same = rep[f"{src}|llmv1"].get("requests_where_runs_differ")
        ax.text(0.02, 0.995, f"prompt v1: runs differ on {same} of {rep[f'{src}|llmv1']['n_requests']} requests", transform=ax.transAxes, ha="left", va="top", fontsize=FS, color=GRAY, style="italic")

    # ── b: on the sets blind to both prompts ───────────────────────
    ax = fig.add_subplot(gs[0, 1])
    panel_label(ax, "b", dx=-0.1, dy=0.03)
    groups = list(both) + (["+".join(both)] if len(both) > 1 else [])
    w = 0.36
    for i, g in enumerate(groups):
        ss = list(both) if g in ("G+H", "G+H pooled") else [g]
        for off, kind, colour in ((-w / 2 - 0.01, "refusal", BLUE), (w / 2 + 0.01, "plan", GREEN)):
            gkey = "refusal_gained" if kind == "refusal" else "exact_gained"
            lkey = "refusal_lost" if kind == "refusal" else "exact_lost"
            gained = sum(len(tr["sets"][s][gkey]) for s in ss)
            lost = sum(len(tr["sets"][s][lkey]) for s in ss)
            ax.bar(i + off, gained, width=w, color=colour, linewidth=0)
            ax.bar(i + off, -lost, width=w, color="white", edgecolor=colour, hatch="//////", linewidth=0.6)
            ax.text(i + off, gained + 0.7, f"+{gained}", ha="center", va="bottom", fontsize=FS, color=colour)
            ax.text(i + off, -lost - 0.7, f"−{lost}" if lost else "0", ha="center", va="top", fontsize=FS, color=colour)
    ax.axhline(0, color=INK, linewidth=0.6)
    ymax = max(12, int(ax.get_ylim()[1]) + 4)
    ax.set_ylim(-8, ymax + 9)                     # headroom: the top tick sat under the panel letter
    if groups:
        d = t["preregistered"]["first"].get(f"{'+'.join(both)}|llmv0>llmv1")
        ax.text(0.98, 0.96, ("reading fixed before the run: " + d["reading"]) if d else "", transform=ax.transAxes, ha="right", va="top", fontsize=FS, color=INK if d and d["reading"] == "transferred without loss" else GRAY)
    ax.set_xlim(-0.6, len(groups) - 0.4)
    ax.set_xticks(range(len(groups)))
    ax.set_xticklabels([("Sets G and H" if g.startswith("+") else f"Set {g}") for g in groups], fontsize=FS)
    ax.legend(handles=[Patch(facecolor=BLUE, label="refusals correct"), Patch(facecolor=GREEN, label="supported requests planned exactly"),
                       Patch(facecolor="white", edgecolor=INK, hatch="//////", linewidth=0.6, label="lost")],
              loc="lower left", bbox_to_anchor=(0.0, 1.0), handlelength=1.0, handletextpad=0.3, borderaxespad=0.0, ncol=3, columnspacing=0.8)
    ax.set_ylabel("requests gained (+) and lost (−)")

    # ── c: one common basis ────────────────────────────────────────
    ax = fig.add_subplot(gs[1, 0])
    panel_label(ax, "c", dx=-0.1, dy=0.03)
    if common:
        versions = [v for v in ("base", "it4", "llmv0", "llmv1") if v in common["versions"]]
        xs = list(range(len(versions)))
        pct = {kind: {v: 100 * common["versions"][v][kind]["k"] / common["versions"][v][kind]["n"] for v in versions} for kind in ("plan", "refusal")}
        for kind, colour, marker in (("plan", GREEN, "o"), ("refusal", BLUE, "s")):
            for x, v in zip(xs, versions):
                r = common["versions"][v][kind]
                lo, hi = r["cluster_bootstrap95"]
                ax.plot([x, x], [100 * lo, 100 * hi], color=colour, linewidth=0.9, solid_capstyle="butt", zorder=2)
                ax.plot([x], [100 * r["k"] / r["n"]], marker=marker, markersize=5, markerfacecolor=colour, markeredgecolor=colour, linestyle="none", zorder=3)
                y_ = 100 * r["k"] / r["n"]
                # each value sits beside its own marker (refusal count above left of the square, plan count
                # below right of the circle) so that no count can be read as its neighbour's
                if kind == "refusal":
                    if x == xs[0]:    # the leftmost count goes below and left, clear of the axis, the bars and the rising line
                        ax.text(x - 0.07, y_ - 2.0, f"{r['k']}/{r['n']}", ha="right", va="top", fontsize=FS, color=colour)
                    else:
                        ax.text(x - 0.07, y_ + 2.0, f"{r['k']}/{r['n']}", ha="right", va="bottom", fontsize=FS, color=colour)
                else:
                    ax.text(x + 0.07, y_ - 2.0, f"{r['k']}/{r['n']}", ha="left", va="top", fontsize=FS, color=colour)
            ax.plot(xs, [100 * common["versions"][v][kind]["k"] / common["versions"][v][kind]["n"] for v in versions], color=colour, linewidth=0.8, zorder=1)
        p = t["paired"].get(f"first|blind to every rule-planner version and to every prompt|llmv0>llmv1")
        if p:
            ax.text(0.98, 1.0, f"prompt v1 against v0, paired over papers:\nexact {p['plan']['difference_points']:+.1f} points ({p['plan']['paired_cluster_bootstrap95_points'][0]:+.1f} to {p['plan']['paired_cluster_bootstrap95_points'][1]:+.1f}); up {p['plan']['papers_up']}, down {p['plan']['papers_down']}\n"
                    f"refusals {p['refusal']['difference_points']:+.1f} points ({p['refusal']['paired_cluster_bootstrap95_points'][0]:+.1f} to {p['refusal']['paired_cluster_bootstrap95_points'][1]:+.1f}); up {p['refusal']['papers_up']}, down {p['refusal']['papers_down']}".replace("-", "−"),
                    transform=ax.transAxes, fontsize=FS, va="top", ha="right", color=INK, linespacing=1.35)
        ax.set_xlim(-0.55, len(versions) - 0.35)
        ax.set_ylim(0, 140)
        ax.set_yticks([0, 25, 50, 75, 100])
        ax.set_xticks(xs)
        ax.set_xticklabels([NAME[v] if v in ("base", "it4") else NAME[v + "s"] for v in versions], fontsize=FS, linespacing=1.2)
        ax.set_title(f"Sets {', '.join(common['sets'])} ({common['versions'][versions[0]]['n_papers']} papers); bars: cluster bootstrap over papers, 95%", fontsize=FS, color=GRAY, loc="left", pad=4)
        ax.set_ylabel("% correct on sets blind\nto every version")
    else:
        ax.text(0.5, 0.5, "no set is blind to every rule-planner version\nand to every prompt yet", ha="center", va="center", fontsize=FS, color=GRAY)
    ax.legend(handles=[Line2D([], [], marker="o", color=GREEN, linestyle="none", markersize=5, label="supported requests planned exactly"),
                       Line2D([], [], marker="s", color=BLUE, linestyle="none", markersize=5, label="refusals correct")],
              loc="lower right", handlelength=1.0, handletextpad=0.3, borderaxespad=0.0)

    # ── d: run to run ─────────────────────────────────────────────
    ax = fig.add_subplot(gs[1, 1])
    panel_label(ax, "d", dx=-0.1, dy=0.03)
    groups = [k for k in rep if rep[k].get("runs")]
    order = ["E|llmv0", "F|llmv0", "F|llmv1", "G|llmv0", "G|llmv1", "H|llmv0", "H|llmv1"]
    groups = [g for g in order if g in groups] + [g for g in groups if g not in order]
    w = 0.34
    for i, g in enumerate(groups):
        s, v = g.split("|")
        runs = rep[g]["runs"]
        r0 = runs[0]
        ref_up = 100 * r0["refusals"] / r0["n_refusal"] >= 100 * r0["exact"] / r0["n_plan"]
        for q, (kind, n_key, colour, marker) in enumerate((("refusals", "n_refusal", BLUE, "s"), ("exact", "n_plan", GREEN, "o"))):
            vals = [100 * r[kind] / r[n_key] for r in runs]
            ax.plot([i + q * w] * len(vals), vals, color=colour, linewidth=1.4, solid_capstyle="round", zorder=2, alpha=0.7)
            for j, val in enumerate(vals):
                ax.plot([i + q * w], [val], marker=marker, markersize=4.2, markerfacecolor=colour if j == 0 else "white", markeredgecolor=colour, linestyle="none", zorder=3)
            above = (q == 0) == ref_up            # the higher series is labelled above, the lower below
            ax.annotate(f"{r0[kind]}/{r0[n_key]}", (i + q * w, vals[0]), xytext=(0, 4.5 if above else -4.5), textcoords="offset points", ha="center",
                        va="bottom" if above else "top", fontsize=FS - 1, color=colour)
    ax.set_xlim(-0.6, len(groups) - 0.4)
    ax.set_ylim(25, 110)
    ax.set_xticks(range(len(groups)))
    ax.set_xticklabels([f"{g.split('|')[0]} \u00b7 {g.split('|')[1][-2:]}" for g in groups], fontsize=FS, rotation=35, ha="right", rotation_mode="anchor")
    ax.set_yticks([25, 50, 75, 100])
    ax.set_ylabel("% correct, by run")
    ax.legend(handles=[Line2D([], [], marker="s", color=BLUE, linestyle="none", markersize=4.2, label="refusals correct"),
                       Line2D([], [], marker="o", color=GREEN, linestyle="none", markersize=4.2, label="planned exactly"),
                       Line2D([], [], marker="o", color=INK, markerfacecolor="white", linestyle="none", markersize=4.2, label="repeat run")],
              loc="lower left", bbox_to_anchor=(0.0, 1.0), handlelength=1.0, handletextpad=0.3, borderaxespad=0.0, ncol=3, columnspacing=0.8)
    save(fig, output)


if __name__ == "__main__":
    main()
