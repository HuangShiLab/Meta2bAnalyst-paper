"""Figure 3 (v9). The Workflow Builder round trip and the engine against itself.

a  The protocol (Methods, Workflow Builder round-trip protocol).
b  Per playbook (results/v9/workflow_builder_equivalence.json): steps executed
   and statistics compared, and whether the plan and the layout survived the
   round trip and whether outcomes and statistics were identical between two
   runs of the original plan and between the original and the reloaded plan.
   A playbook with a step that refused is drawn in amber: the step refused
   with its reason in all three runs alike.
c  Before and after the two fixes the protocol found
   (results/v9/determinism_before_after.json): left, the same Procrustes fit
   five times, each statistic's distance from the first fit; right, the
   frames of an execution stream that carry empty cells, parsed the way a
   browser parses them.

Run from the figures/src directory:  python3 make_fig3_builder_v9.py
"""
from __future__ import annotations

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

from v5_common import AMBER, AMBER_TINT, BLUE, BLUE_TINT, GRAY, GRAY_TINT, GREEN, INK, LGRAY, MM, RED, RES, W_DOUBLE, arrow, box, load, panel_label, save

FS = 6.5
NAME = {"case_control_16s": "Case–control, 16S", "case_control_shotgun": "Case–control, shotgun",
        "metabolome_case_control": "Metabolome, case–control", "longitudinal_multiomics": "Longitudinal, multi-omics",
        "multiomics_protocol_core": "Protocol, core (steps 1–5)", "multiomics_protocol_prediction": "Protocol, prediction (step 6a)",
        "multiomics_protocol_subtyping": "Protocol, subtyping (step 6b)", "multiomics_protocol_knowledge": "Protocol, knowledge (steps 7–8)",
        "paired_intervention_16s": "Paired intervention, 16S"}
FLAGS = [("plan", "Plan\nafter round trip"), ("layout", "Layout\nafter round trip"),
         ("outcomes_engine", "Outcomes\nA = B"), ("outcomes_round", "Outcomes\nA = C"),
         ("statistics_engine", "Statistics\nA = B"), ("statistics_round", "Statistics\nA = C")]
GROUPS = [(0, 2, "saved and loaded"), (2, 6, "two runs of the original plan (A = B); original against reloaded (A = C)")]
FLOOR = 1e-12


def value(row: dict, column: int) -> bool:
    key = FLAGS[column][0]
    if key == "plan":
        return bool(row["plan_identical_after_round_trip"])
    if key == "layout":
        return bool(row["layout_identical_after_round_trip"])
    comparison = row["engine_repeat"] if key.endswith("engine") else row["round_trip"]
    return bool(comparison["same_steps_and_outcomes"] if key.startswith("outcomes") else comparison["statistics_identical"])


def refused_steps(row: dict) -> list:
    return [s for s in row["direct_steps"].values() if s["outcome"] != "step_complete"]


def main() -> None:
    ev = load(RES / "v9" / "workflow_builder_equivalence.json")
    da = load(RES / "v9" / "determinism_before_after.json")
    rows = ev["round_trips"]
    n = len(rows)
    fig = plt.figure(figsize=(W_DOUBLE, 138 * MM))
    gs = fig.add_gridspec(3, 2, height_ratios=[0.42, 1.3, 0.74], hspace=0.34, wspace=0.5, left=0.005, right=0.995, top=0.97, bottom=0.03)

    # ── a: the protocol ───────────────────────────────────────────────
    ax = fig.add_subplot(gs[0, :])
    ax.set_axis_off(); ax.set_xlim(0, 100); ax.set_ylim(2, 30)
    panel_label(ax, "a", dx=0.0, dy=0.0)
    box(ax, 1, 18, 17, 9, "Instantiate\na playbook", BLUE_TINT, fs=FS)
    box(ax, 23, 18, 17, 9, "Save\nPOST /workflows", BLUE_TINT, fs=FS)
    box(ax, 45, 18, 17, 9, "Load\nGET /workflows/{id}", BLUE_TINT, fs=FS)
    box(ax, 67, 18, 17, 9, "Reloaded plan\nrun C", GRAY_TINT, edge=GRAY, fs=FS)
    box(ax, 45, 4, 39, 9, "Original plan: run A, then run B", GRAY_TINT, edge=GRAY, fs=FS)
    box(ax, 87, 5, 12.5, 21, "Compare, exactly:\nplan, layout,\nper-step outcome\nand statistics", AMBER_TINT, edge=AMBER, fs=FS - 0.7)
    arrow(ax, 18, 22.5, 23, 22.5); arrow(ax, 40, 22.5, 45, 22.5); arrow(ax, 62, 22.5, 67, 22.5)
    arrow(ax, 84, 22.5, 87, 22.5); arrow(ax, 84, 8.5, 87, 8.5)
    ax.plot([9.5, 9.5], [18, 8.5], color=INK, linewidth=0.8)
    arrow(ax, 9.5, 8.5, 45, 8.5)
    ax.text(31.5, 15.6, "saved with its canvas layout", ha="center", va="center", fontsize=FS - 0.7, color=GRAY)
    ax.text(27, 5.6, "the plan before saving", ha="center", va="center", fontsize=FS - 0.7, color=GRAY)

    # ── b: per playbook ───────────────────────────────────────────────
    ax = fig.add_subplot(gs[1, :])
    panel_label(ax, "b", dx=-0.075, dy=0.0)
    ys = list(range(n))[::-1]
    top = n - 0.5
    ax.set_xlim(0, 13.3); ax.set_ylim(-0.7, top + 3.0)
    cols = [4.6 + 0.95 * i for i in range(len(FLAGS))]
    for i, (_, label) in enumerate(FLAGS):
        ax.text(cols[i], top + 1.25, label, ha="center", va="center", fontsize=FS - 1.1, color=INK, linespacing=1.15)
    for col0, col1, name in GROUPS:
        ax.plot([cols[col0] - 0.46, cols[col1 - 1] + 0.46], [top + 2.0] * 2, color=GRAY, linewidth=0.6)
        ax.text((cols[col0] + cols[col1 - 1]) / 2, top + 2.2, name, ha="center", va="bottom", fontsize=FS - 1.0, color=GRAY)
    ax.text(11.0, top + 1.25, "Steps run\n(statistics compared)", ha="center", va="center", fontsize=FS - 1.1, color=INK, linespacing=1.15)
    widest = max(r["n_steps"] for r in rows)
    base = 10.15
    for y, row in zip(ys, rows):
        refused = refused_steps(row)
        colour = AMBER if refused else INK
        ax.text(0.1, y, NAME.get(row["playbook"], row["playbook"]), ha="left", va="center", fontsize=FS, color=colour)
        for i in range(len(FLAGS)):
            ax.add_patch(Rectangle((cols[i] - 0.27, y - 0.27), 0.54, 0.54, facecolor=(GREEN if value(row, i) else RED), edgecolor="none"))
        compared = row["engine_repeat"]["statistics_compared_steps"]
        width = 1.55 * row["n_steps"] / widest
        ax.barh(y, width, left=base, height=0.56, color=(AMBER if refused else BLUE), edgecolor="none")
        ax.text(base + width + 0.12, y, str(row["n_steps"]) if compared == row["n_steps"] else f"{row['n_steps']} ({compared})",
                ha="left", va="center", fontsize=FS - 1.0, color=INK)
    ax.plot([base - 0.25, base - 0.25], [-0.6, top], color=LGRAY, linewidth=0.5, linestyle=(0, (2, 2)))
    ax.set_yticks([]); ax.set_xticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    n_ref = sum(1 for r in rows if refused_steps(r))
    handles = [Rectangle((0, 0), 1, 1, facecolor=GREEN), Rectangle((0, 0), 1, 1, facecolor=RED), Rectangle((0, 0), 1, 1, facecolor=AMBER)]
    ax.legend(handles, ["identical", "different", f"a step refused, with its reason, in all three runs alike ({n_ref} of {n} playbooks)"],
              fontsize=FS - 1.0, frameon=False, ncol=3, loc="upper left", bbox_to_anchor=(0.0, -0.03), handlelength=0.8, handleheight=0.8,
              columnspacing=1.4, borderaxespad=0.0)

    # ── c: the engine against itself, before and after the two fixes ──
    for j, title in enumerate(("Same Procrustes fit, five times\nstatistic against the first fit", "Execution stream with empty cells\nframes a browser's parser rejects")):
        ax = fig.add_subplot(gs[2, j])
        panel_label(ax, "c", dx=(-0.16 if j == 0 else 0.0), dy=0.0) if j == 0 else None
        if j == 0:
            for k, label in enumerate(("before", "after")):
                vals = da["procrustes"][label]["m2"]
                colour = RED if k == 0 else GREEN
                for i, v in enumerate(vals[1:], start=1):
                    dev = abs(v - vals[0])
                    x = k + 1 + (i - 2.5) * 0.17
                    if dev == 0:
                        ax.plot(x, FLOOR, marker="s", markersize=3.0, color=colour, markeredgecolor="white", markeredgewidth=0.4, linestyle="none")
                    else:
                        ax.plot(x, dev, marker="o", markersize=3.8, color=colour, markeredgecolor="white", markeredgewidth=0.4, linestyle="none")
            ax.set_yscale("log"); ax.set_ylim(FLOOR / 2.5, 6e-6)
            ax.yaxis.set_minor_locator(plt.NullLocator())
            ax.set_yticks([1e-11, 1e-9, 1e-7])
            ax.set_xticks([1, 2]); ax.set_xticklabels(["before the fixes", "shipped"], fontsize=FS - 0.5)
            ax.set_ylabel("Distance of m2 from the first fit", fontsize=FS - 0.5)
            ax.text(2, 4e-7, "fits two to five identical to the first\n(squares identical to the first fit to machine precision)", ha="center", va="bottom", fontsize=FS - 1.0, color=GRAY, linespacing=1.15)
        else:
            for k, label in enumerate(("before", "after")):
                rej = da["event_stream"][label]["frames_the_browser_rejects"]
                ax.bar(k, rej, color=(RED if k == 0 else GREEN), width=0.5)
                ax.text(k, rej + 0.12, f"{rej} of {da['event_stream'][label]['frames']}", ha="center", va="bottom", fontsize=FS - 0.5, color=INK)
            ax.set_xticks([0, 1]); ax.set_xticklabels(["before the fixes", "shipped"], fontsize=FS - 0.5)
            ax.set_ylim(0, 3.6); ax.set_yticks([0, 1, 2, 3]); ax.set_ylabel("Frames a browser's parser rejects (count)", fontsize=FS - 0.5)
        ax.set_title(title, fontsize=FS - 0.5, color=INK, pad=3, linespacing=1.2)
        ax.tick_params(axis="y", labelsize=FS - 0.5)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
    save(fig, "Fig3_builder")


if __name__ == "__main__":
    main()
