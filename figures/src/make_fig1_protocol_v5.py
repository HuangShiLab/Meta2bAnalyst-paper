"""Figure 1. The protocol, its record and the instrument.

a  Timeline from the two repositories' commit histories
   (results/planner_benchmark/blinding_timeline.json, written by
   scripts/heldout_timeline.py): when each planner version's content is first
   evidenced, when each request set was committed, pre-registered and first run.
b  Status of every set x version cell with its counts
   (results/planner_benchmark/transfer_analysis.json).
c  Architecture: three plan sources, one executor normalization; the module
   registry by category (results/module_registry_dump.json).

Run from the figures/src directory:  python3 make_fig1_protocol_v5.py
"""
from __future__ import annotations

from collections import Counter
from datetime import datetime, timedelta

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

from v5_common import (AMBER, AMBER_MID, AMBER_TINT, BLUE, BLUE_TINT, GRAY, GREEN, GREEN_TINT, GRAY_TINT, INK, MM,
                       OUT, PB, PLANNERS, RES, STATUS_STYLE, VERSION_LABEL, VERSIONS, W_DOUBLE, arrow, box, load,
                       panel_label, save)

SOURCE = {"it1": "A", "it2": "B", "it3": "C", "it4": "D"}
CAT = {"preprocessing": "Preprocessing", "individual_omics": "Individual omics", "integration": "Integration",
       "marker": "Marker", "visualization": "Visualization and reporting"}


def T(s: str) -> datetime:
    return datetime.strptime(s, "%Y-%m-%d %H:%M:%S")


def main() -> None:
    tl = load(PB / "blinding_timeline.json")
    t = load(PB / "transfer_analysis.json")
    reg = load(RES / "module_registry_dump.json")
    sets = sorted(tl["sets"])
    nv, ns = len(VERSIONS), len(sets)
    fig = plt.figure(figsize=(W_DOUBLE, 188 * MM))
    gs = fig.add_gridspec(3, 2, height_ratios=[1.0, 1.0, 0.7], hspace=0.75, wspace=0.22,
                          width_ratios=[1.25, 1.0], left=0.075, right=0.99, top=0.935, bottom=0.035)

    # ── a: timeline ────────────────────────────────────────────────
    ax = fig.add_subplot(gs[0, :])
    panel_label(ax, "a", dx=-0.055, dy=0.04)
    day = max(T(e["time"]) for e in tl["first_run_of_any_version"].values()).date()
    on = [T(e["time"]) for v in VERSIONS for k, e in tl["versions"][v].items() if isinstance(e, dict) and "time" in e]
    on += [T(e["time"]) for s in sets for e in tl["sets"][s].values()] + [T(e["time"]) for e in tl["first_run_of_any_version"].values()]
    on = [x for x in on if x.date() == day]
    x0 = min(on).replace(minute=0, second=0) - timedelta(minutes=5)
    x1 = max(on) + timedelta(minutes=22)
    y_set = {s: nv + ns - 1 - i for i, s in enumerate(sets)}
    y_ver = {v: nv - 1 - j for j, v in enumerate(VERSIONS)}

    def mark(y, when, marker, colour, size=4.6, face=True, z=3):
        """Marker at its time; events before the axis start sit at its left edge."""
        off = when < x0
        ax.plot([max(when, x0)], [y], marker=marker, markersize=size, linestyle="none",
                markerfacecolor=colour if face else "white", markeredgecolor=colour, markeredgewidth=0.8, zorder=z)
        return off

    labels = []
    for v in VERSIONS:
        e, y = tl["versions"][v], y_ver[v]
        frozen = T(tl["frozen_at"][v])
        off = mark(y, frozen, "D", INK, 4.8)
        lab = f"frozen {frozen:%d %b %H:%M}" if off else ""
        sw = T(e["software_commit_time"]["time"]) if isinstance(e["software_commit_time"], dict) else T(e["software_commit_time"])
        if sw != frozen:
            mark(y, sw, "D", INK, 4.2, face=False)
        rec = e["hash_first_recorded_in_paper"]
        if rec and T(rec["time"]) != frozen and T(rec["time"]) >= x0:
            ax.plot([T(rec["time"])], [y], marker="|", markersize=7, markeredgewidth=1.1, color=AMBER, linestyle="none", zorder=4)
        if v in SOURCE:
            ax.annotate(f"from set {SOURCE[v]}{' · ' + lab if lab else ''}", (max(frozen, x0), y), xytext=(5, 4),
                        textcoords="offset points", fontsize=5.5, color=GRAY, style="italic", ha="left", va="bottom")
        elif lab:
            ax.annotate(lab, (x0, y), xytext=(5, 4), textcoords="offset points", fontsize=5.5, color=GRAY, style="italic", va="bottom")
        labels.append((y, "Baseline (unrepaired)" if v == "base" else f"Iteration {v[2:]}"))
    for s in sets:
        y, r = y_set[s], tl["sets"][s]
        if "items" in r:
            off = mark(y, T(r["items"]["time"]), "^", BLUE, 5.2)
            if off:
                ax.annotate(f"items {T(r['items']['time']):%d %b %H:%M}", (x0, y), xytext=(5, -9), textcoords="offset points",
                            fontsize=5.5, color=GRAY, style="italic", va="top")
        if "authoring brief" in r:
            mark(y, T(r["authoring brief"]["time"]), "*", GRAY, 7)
        if "preregistration" in r:
            mark(y, T(r["preregistration"]["time"]), "o", AMBER, 4.6)
        mark(y, T(tl["first_run_of_any_version"][s]["time"]), "s", BLUE, 3.4)
        n = t["cells"]["first"][f"{s}|base"]
        labels.append((y, f"Set {s}  ({n['n_items']} requests)"))
    ax.set_yticks([y for y, _ in labels])
    ax.set_yticklabels([lab for _, lab in labels], fontsize=6)
    for sp in ("left",):
        ax.spines[sp].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.set_ylim(-0.7, nv + ns - 0.3)
    ax.axhline(nv - 0.5, color="#DDDDDD", linewidth=0.6, zorder=0)
    ax.set_xlim(x0, x1)
    ax.xaxis.set_major_locator(mdates.MinuteLocator(byminute=range(0, 60, 30)))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
    ax.set_xlabel(f"Local time (UTC+8), {x0:%d} %B %Y; events before that day sit at the left edge with their date", labelpad=2)
    ax.grid(axis="x", color="#EEEEEE", linewidth=0.5, zorder=0)
    handles = [Line2D([], [], marker="D", color=INK, linestyle="none", markersize=4.6, label="version frozen (content evidenced)"),
               Line2D([], [], marker="D", color=INK, markerfacecolor="white", linestyle="none", markersize=4.2, label="version committed (software repository)"),
               Line2D([], [], marker="|", color=AMBER, linestyle="none", markersize=7, markeredgewidth=1.1, label="hash recorded (paper repository)"),
               Line2D([], [], marker="^", color=BLUE, linestyle="none", markersize=5.2, label="set items committed"),
               Line2D([], [], marker="o", color=AMBER, linestyle="none", markersize=4.6, label="pre-registration committed (decision rule fixed)"),
               Line2D([], [], marker="s", color=BLUE, linestyle="none", markersize=3.4, label="first run of any version committed"),
               Line2D([], [], marker="*", color=GRAY, linestyle="none", markersize=7, label="authoring brief committed")]
    ax.legend(handles=handles, loc="lower left", bbox_to_anchor=(0.0, 1.0), ncol=4, handletextpad=0.3, columnspacing=0.9,
              borderaxespad=0.15, fontsize=5.5)

    # ── b: status of every cell ────────────────────────────────────
    ax = fig.add_subplot(gs[1, 0])
    panel_label(ax, "b", dx=-0.075, dy=0.03)
    cols = [p for p in PLANNERS if any(f"{s}|{p}" in t["cells"]["first"] for s in sets)]
    for i, s in enumerate(sets):
        for j, p in enumerate(cols):
            st = t["status"][f"{s}|{p}"]
            sty = STATUS_STYLE[st]
            ax.add_patch(plt.Rectangle((j, len(sets) - 1 - i), 1, 1, facecolor=sty["face"], edgecolor=sty["edge"],
                                       hatch=sty["hatch"], linewidth=0.6))
            c = t["cells"]["first"][f"{s}|{p}"]
            ax.text(j + 0.5, len(sets) - 1 - i + 0.5, f"{c['exact']}/{c['n_plan']}\n{c['refusals']}/{c['n_refusal']}",
                    ha="center", va="center", fontsize=5.6, color=INK, linespacing=1.25)
    ax.set_xlim(0, len(cols))
    ax.set_ylim(0, len(sets))
    ax.set_xticks([j + 0.5 for j in range(len(cols))])
    ax.set_xticklabels([VERSION_LABEL[p].replace("\n", " ") for p in cols], fontsize=5.8, rotation=30, ha="left", rotation_mode="anchor")
    ax.xaxis.tick_top()
    ax.set_yticks([len(sets) - 1 - i + 0.5 for i in range(len(sets))])
    ax.set_yticklabels([f"Set {s}" for s in sets])
    ax.tick_params(length=0)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.text(0.0, -0.047, "Each cell: requests planned exactly / requests correctly refused", transform=ax.transAxes, fontsize=5.6,
            color=GRAY, style="italic", ha="left", va="top")
    leg = [Patch(facecolor=STATUS_STYLE[k]["face"], edgecolor=STATUS_STYLE[k]["edge"], hatch=STATUS_STYLE[k]["hatch"], label=STATUS_STYLE[k]["label"].replace("\n", " "))
           for k in ("blind", "blind, freeze recorded with the run", "blind, partly exposed", "in-distribution", "repair source")]
    ax.legend(handles=leg, loc="upper left", bbox_to_anchor=(-0.13, -0.105), ncol=2, fontsize=5.6, handlelength=1.6, handleheight=0.9,
              handletextpad=0.5, borderaxespad=0.0, columnspacing=1.0)

    # ── c1: module registry ────────────────────────────────────────
    ax = fig.add_subplot(gs[1, 1])
    panel_label(ax, "c", dx=-0.06, dy=0.03)
    counts = Counter(m["category"] for m in reg["modules"].values())
    assert sum(counts.values()) == reg["n_modules"]
    names = [CAT[k] for k in CAT][::-1]
    vals = [counts.get(k, 0) for k in CAT][::-1]
    bars = ax.barh(names, vals, height=0.62, color=BLUE, alpha=0.9)
    for b_, v in zip(bars, vals):
        ax.text(v + 0.5, b_.get_y() + b_.get_height() / 2, str(v), va="center", fontsize=6, color=INK)
    ax.set_xlim(0, max(vals) * 1.18)
    ax.set_xlabel(f"Modules in the registry (total {reg['n_modules']})")
    ax.tick_params(axis="y", labelsize=6)
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)

    # ── c2: architecture ───────────────────────────────────────────
    ax = fig.add_subplot(gs[2, :])
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")
    W, H, ys = 21, 30, 56
    srcs = [("Natural-language\nplanner\n(rules first,\nmodel fallback)", 2),
            ("Paper to plan\n(Methods section,\nconfirmed by the user)", 27.5),
            ("Playbooks\n(study-type\ntemplates)", 53)]
    for text, x in srcs:
        box(ax, x, ys, W, H, text, BLUE_TINT, fs=5.8)
        arrow(ax, x + W / 2, ys, x + W / 2, 40, style="-")
    ax.text(38, 93, "three plan sources", fontsize=6, color=GRAY, ha="center", style="italic")
    box(ax, 2, 13, 62, 27,
        "One executor normalization for every plan\n"
        "name normalization · entity resolution (exact → normalized → subset → role synonym → fuzzy)\n"
        "one-shot repair · refusal finality · cascade on failure",
        AMBER_TINT, edge=AMBER, fs=5.6)
    ax.text(33, 5, "one reliability layer", fontsize=6, color=AMBER, ha="center", style="italic")
    arrow(ax, 64, 26.5, 67, 26.5)
    box(ax, 67, 13, 13, 27, "User\nconfirms\nthe plan", GREEN_TINT, edge=GREEN, fs=5.8)
    arrow(ax, 80, 26.5, 83, 26.5)
    box(ax, 83, 13, 15, 27, "Modules\nexecute\nthe plan", GREEN_TINT, edge=GREEN, fs=5.8)
    save(fig, "Fig1_protocol")


if __name__ == "__main__":
    main()
