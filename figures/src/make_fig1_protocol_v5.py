"""Figure 1. The protocol, its record and the platform.

a  Timeline derived by scripts/heldout_timeline.py from the commit histories
   of both repositories: when every planner version (five rule-planner versions
   and the language-model prompts) is first evidenced, and when each request
   set's authoring brief, items, pre-registration and first run were committed.
b  The module registry by category.
c  Architecture of the platform.

Run from the figures/src directory:  python3 make_fig1_protocol_v5.py
"""
from __future__ import annotations

from collections import Counter
from datetime import datetime, timedelta

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

from v5_common import (AMBER, AMBER_TINT, BLUE, BLUE_TINT, GRAY, GREEN, GREEN_TINT, INK, MM, PB, RES, VERSIONS, W_DOUBLE, arrow, box,
                       load, panel_label, save)

SOURCE = {"it1": "A", "it2": "B", "it3": "C", "it4": "D", "llmv1": "F"}
CAT = {"preprocessing": "Preprocessing", "individual_omics": "Individual omics", "integration": "Integration",
       "marker": "Marker discovery", "visualization": "Visualization and reporting"}
FS = 7


def T(s: str) -> datetime:
    return datetime.strptime(s, "%Y-%m-%d %H:%M:%S")


def main() -> None:
    tl = load(PB / "blinding_timeline.json")
    t = load(PB / "transfer_analysis.json")
    reg = load(RES / "module_registry_dump.json")
    sets = sorted(tl["sets"])
    versions = list(tl["versions"])
    lm = [v for v in versions if v not in VERSIONS]
    fig = plt.figure(figsize=(W_DOUBLE, 196 * MM))
    gs = fig.add_gridspec(2, 3, height_ratios=[1.0, 0.82], hspace=0.42, wspace=0.42, left=0.118, right=0.99, top=0.925, bottom=0.03)

    # ── a: timeline ──────────────────────────────────────────────────
    timeline(fig.add_subplot(gs[0, :]), tl, t, sets, versions)
    # ── b: module registry ───────────────────────────────────────────
    ax = fig.add_subplot(gs[1, 0])
    panel_label(ax, "b", dx=-0.2, dy=0.03)
    counts = Counter(m["category"] for m in reg["modules"].values())
    assert sum(counts.values()) == reg["n_modules"]
    names = [CAT[k] for k in CAT][::-1]
    vals = [counts.get(k, 0) for k in CAT][::-1]
    bars = ax.barh(names, vals, height=0.6, color=BLUE, alpha=0.9)
    for b_, v in zip(bars, vals):
        ax.text(v + 0.6, b_.get_y() + b_.get_height() / 2, str(v), va="center", fontsize=FS, color=INK)
    ax.set_xlim(0, max(vals) * 1.22)
    ax.set_xlabel(f"Modules in the registry (total {reg['n_modules']})")
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)

    # ── c: architecture ──────────────────────────────────────────────
    ax = fig.add_subplot(gs[1, 1:])
    panel_label(ax, "c", dx=-0.07, dy=0.03)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")
    W, H, ys = 27, 30, 56
    for text, x in (("Natural-language\nplanner\n(rules first,\nmodel fallback)", 1), ("Paper to plan\n(Methods section,\nconfirmed by\nthe user)", 35.5), ("Playbooks\n(study-type\ntemplates)", 70)):
        box(ax, x, ys, W, H, text, BLUE_TINT, fs=FS)
        arrow(ax, x + W / 2, ys, x + W / 2, 41, style="-")
    ax.text(50, 94, "three plan sources", fontsize=FS, color=GRAY, ha="center", style="italic")
    box(ax, 1, 8, 59, 33,
        "One executor normalization for every plan\n"
        "name normalization · entity resolution (exact,\n"
        "normalized, subset, role synonym, fuzzy)\n"
        "one retry of a failing step · refusal finality · cascade on failure",
        AMBER_TINT, edge=AMBER, fs=FS)
    ax.text(30.5, 2.5, "one reliability layer", fontsize=FS, color=AMBER, ha="center", style="italic")
    arrow(ax, 60, 24.5, 64, 24.5)
    box(ax, 64, 8, 15, 33, "User\nconfirms\nthe plan", GREEN_TINT, edge=GREEN, fs=FS)
    arrow(ax, 79, 24.5, 82, 24.5)
    box(ax, 82, 8, 16, 33, "Modules\nexecute\nthe plan", GREEN_TINT, edge=GREEN, fs=FS)
    save(fig, "Fig1_protocol")



def timeline(ax, tl, t, sets, versions, label: str | None = "a") -> None:
    """The timeline panel: when every planner version is first evidenced and when each set's brief, items,
    pre-registration and first run were committed (scripts/heldout_timeline.py)."""
    if label:
        panel_label(ax, label, dx=-0.068, dy=0.035)
    on = [T(e["time"]) for s in sets for k, e in tl["sets"][s].items()] + [T(e["time"]) for e in tl["first_run_of_any_version"].values()] + [T(x) for x in tl["frozen_at"].values()]
    main_day = max(T(e["time"]) for e in tl["first_run_of_any_version"].values() if T(e["time"]).day == 14).date()
    on_main = [x for x in on if x.date() == main_day]
    later = [x for x in on if x.date() > main_day]
    x0 = (min(on_main).replace(minute=0, second=0) - timedelta(minutes=8))
    x1 = (max(later).replace(minute=0, second=0) + timedelta(minutes=40)) if later else max(on_main) + timedelta(minutes=25)
    nver, nset = len(versions), len(sets)
    y_ver = {v: nver - 1 - j for j, v in enumerate(versions)}
    y_set = {s: nver + nset - 1 - i for i, s in enumerate(sets)}
    top = nver + nset + 1

    def mark(y, when, marker, colour, size=4.8, face=True):
        ax.plot([max(when, x0)], [y], marker=marker, markersize=size, linestyle="none",
                markerfacecolor=colour if face else "white", markeredgecolor=colour, markeredgewidth=0.8, zorder=3)
        return when < x0

    labels = []
    for v in versions:
        e, y = tl["versions"][v], y_ver[v]
        frozen = T(tl["frozen_at"][v])
        off = mark(y, frozen, "D", INK, 5)
        name = "Baseline rule planner" if v == "base" else (f"Revision {v[2:]}" if v.startswith("it") else ("Language-model prompt v0" if v == "llmv0" else "Language-model prompt v1"))
        note = ""
        if e.get("kind") == "rule planner":
            sw = T(e["software_commit_time"])
            if sw != frozen:
                mark(y, sw, "D", INK, 4.4, face=False)
            rec = e["hash_first_recorded_in_paper"]
            if rec and T(rec["time"]) != frozen and T(rec["time"]) >= x0:
                ax.plot([T(rec["time"])], [y], marker="|", markersize=8, markeredgewidth=1.2, color=AMBER, linestyle="none", zorder=4)
            if off:
                note = f"frozen {frozen:%d %b %H:%M}"
        if v in SOURCE:
            note = (note + " · " if note else "") + f"revised on set {SOURCE[v]}"
        if note:
            # the note sits clear of the row's markers, which cluster at the left edge
            ax.annotate(note, (x0 + timedelta(hours=5, minutes=45), y), xytext=(0, 0), textcoords="offset points", fontsize=FS, color=GRAY, style="italic", va="center", ha="left")
        labels.append((y, name))
    for s in sets:
        y, r = y_set[s], tl["sets"][s]
        note = ""
        if "items" in r:
            off = mark(y, T(r["items"]["time"]), "^", BLUE, 5.4)
            if off:
                note = f"items {T(r['items']['time']):%d %b %H:%M}"
        if "authoring brief" in r:
            mark(y, T(r["authoring brief"]["time"]), "*", GRAY, 7.5)
        if "preregistration" in r:
            mark(y, T(r["preregistration"]["time"]), "o", AMBER, 4.8)
        mark(y, T(tl["first_run_of_any_version"][s]["time"]), "s", BLUE, 3.6)
        if note:
            ax.annotate(note, (x0 + timedelta(hours=5, minutes=45), y), xytext=(0, 0), textcoords="offset points", fontsize=FS, color=GRAY, style="italic", va="center", ha="left")
        n = t["cells"]["first"][f"{s}|base"]
        labels.append((y, f"Set {s}  ({n['n_items']} requests)"))
    ax.set_yticks([y for y, _ in labels])
    ax.set_yticklabels([lab for _, lab in labels], fontsize=FS)
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.set_ylim(-0.8, top - 0.2)
    ax.axhline(nset - 0.5, color="#DDDDDD", linewidth=0.6, zorder=0)
    ax.set_xlim(x0, x1)
    ticks = [x0 + timedelta(hours=h) for h in range(0, int((max(on_main) - x0).total_seconds() // 3600) + 2, 2)]
    ticks = [t_ for t_ in ticks if t_ <= max(on_main) + timedelta(minutes=20)]
    if later:
        ticks += [later[0].replace(minute=0, second=0), max(later).replace(minute=0, second=0)]
    # 2-hour ticks overlap once the axis spans two days: keep >= 6 hours between ticks
    ticks = sorted(set(ticks))
    while len(ticks) > 2 and min((b - a).total_seconds() for a, b in zip(ticks, ticks[1:])) < 6 * 3600:
        thinner = ticks[::2]
        keep = thinner if thinner[-1] == ticks[-1] else thinner[:-1] + [ticks[-1]]   # keep the last (later-day) tick
        ticks = keep
    ax.set_xticks(ticks)
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d %b %H:%M" if later else "%H:%M"))
    ax.set_xlabel("Local time (UTC+8); events before the first day sit at the left edge with their date", labelpad=2)
    ax.grid(axis="x", color="#EEEEEE", linewidth=0.5, zorder=0)
    for name, ys in (("planner versions", [y_ver[v] for v in versions]), ("request sets", [y_set[s] for s in sets])):
        ax.annotate(name, (x1, sum(ys) / len(ys)), ha="right", va="center", fontsize=FS, color=GRAY, style="italic", xytext=(-4, 0), textcoords="offset points")
    handles = [Line2D([], [], marker="D", color=INK, linestyle="none", markersize=4.8, label="version frozen (content evidenced)"),
               Line2D([], [], marker="D", color=INK, markerfacecolor="white", linestyle="none", markersize=4.4, label="committed to the software repository"),
               Line2D([], [], marker="|", color=AMBER, linestyle="none", markersize=8, markeredgewidth=1.2, label="hash recorded in the paper repository"),
               Line2D([], [], marker="^", color=BLUE, linestyle="none", markersize=5.4, label="set items committed"),
               Line2D([], [], marker="o", color=AMBER, linestyle="none", markersize=4.8, label="pre-registration committed"),
               Line2D([], [], marker="s", color=BLUE, linestyle="none", markersize=3.6, label="first run committed"),
               Line2D([], [], marker="*", color=GRAY, linestyle="none", markersize=7.5, label="authoring brief committed")]
    ax.legend(handles=handles, loc="lower left", bbox_to_anchor=(0.0, 1.0), ncol=4, handletextpad=0.3, columnspacing=1.0, borderaxespad=0.2)


if __name__ == "__main__":
    main()
