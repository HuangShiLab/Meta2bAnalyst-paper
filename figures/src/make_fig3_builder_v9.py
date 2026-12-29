"""Figure 3 (v9). The Workflow Builder round trip, through the API and through the page's own controls.

a  The protocol (Methods, Workflow Builder round-trip protocol).
b  Per playbook (results/v9/workflow_builder_equivalence.json): steps executed
   and statistics compared, and whether the plan and the layout survived the
   round trip and whether outcomes and statistics were identical between two
   runs of the original plan and between the original and the reloaded plan.
   A playbook with a step that refused is drawn in amber: the step refused
   with its reason in all three runs alike.
c  Plans drawn on the canvas (results/v9/workflow_builder_canvas_roundtrip.json):
   per plan, whether the plan and the layout the page posted after a load equal
   what it posted before, whether the server keeps what was posted, whether one
   edit is carried and nothing else changed, and whether two runs of the loaded
   plan from the Run button give the same outcomes and the same statistics, on
   each of two sessions. Every cell of the table is drawn; a cell is never
   empty (a plan with no completed step would be drawn in amber with its count).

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
CANVAS_NAME = {"diversity": "Diversity and PERMANOVA", "metabolome": "Metabolome: PCA, diversity, markers", "markers": "Volcano, heatmap, UMAP",
               "coupled": "Cross-correlation, Mantel, Procrustes", "adjusted": "Layer association, partial Mantel, adjusted association",
               "taxa": "Rarefaction, taxonomy bar, enterotype, dysbiosis index"}
CFLAGS = [("plan", "Plan\nA = B"), ("layout", "Layout\nA = B"), ("stored", "Server\nkeeps it"), ("edit", "Edit carried\nexactly"),
          ("out1", "Outcomes\nrun 2 = run 1"), ("stat1", "Statistics\nrun 2 = run 1"), ("out2", "Outcomes\nrun 2 = run 1"), ("stat2", "Statistics\nrun 2 = run 1")]
CGROUPS = [(0, 2, "saved and loaded"), (2, 4, "one edit"),
           (4, 6, "run twice: Multi-omics"), (6, 8, "run twice: HMP2/IBDMDB")]
CSESSIONS = ["multi-omics", "hmp2-ibd-multi-omics"]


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

    # ── c: plans drawn on the canvas, saved and loaded through the page's own controls ──
    cv = load(RES / "v9" / "workflow_builder_canvas_roundtrip.json")
    ax = fig.add_subplot(gs[2, :])
    panel_label(ax, "c", dx=-0.075, dy=0.0)
    crows = cv["plans"]
    nc = len(crows)
    cys = list(range(nc))[::-1]
    ctop = nc - 0.5
    ax.set_xlim(0, 12.6); ax.set_ylim(-1.7, ctop + 3.0)
    ccols = [4.75 + 0.8 * i for i in range(len(CFLAGS))]
    for i, (_, label) in enumerate(CFLAGS):
        ax.text(ccols[i], ctop + 1.25, label, ha="center", va="center", fontsize=FS - 1.1, color=INK, linespacing=1.15)
    for col0, col1, name in CGROUPS:
        ax.plot([ccols[col0] - 0.4, ccols[col1 - 1] + 0.4], [ctop + 2.0] * 2, color=GRAY, linewidth=0.6)
        ax.text((ccols[col0] + ccols[col1 - 1]) / 2, ctop + 2.2, name, ha="center", va="bottom", fontsize=FS - 1.0, color=GRAY)
    ax.text(11.75, ctop + 1.25, "Steps\n(statistics compared)", ha="center", va="center", fontsize=FS - 1.1, color=INK, linespacing=1.15)
    for y, row in zip(cys, crows):
        per = row["runs"]["per_session"]
        n_id = [sum(1 for x in per[s]["steps"] if x.get("summary_identical")) for s in CSESSIONS]
        n_cmp = [sum(1 for x in per[s]["steps"] if "summary_identical" in x) for s in CSESSIONS]
        vals = [row["identity"]["plan_equal"], row["identity"]["layout_equal"], row["stored_equals_posted"],
                row["edit"]["expected_plan_equals"] and row["edit"]["expected_layout_equals"],
                per[CSESSIONS[0]]["outcomes_equal"], n_cmp[0] > 0 and n_id[0] == n_cmp[0],
                per[CSESSIONS[1]]["outcomes_equal"], n_cmp[1] > 0 and n_id[1] == n_cmp[1]]
        refused = any(x.get("outcome_1") != "step_complete" for s in CSESSIONS for x in per[s]["steps"])
        colour = AMBER if refused else INK
        ax.text(0.1, y, CANVAS_NAME.get(row["plan"], row["plan"]), ha="left", va="center", fontsize=FS, color=colour)
        for i, v in enumerate(vals):
            ax.add_patch(Rectangle((ccols[i] - 0.24, y - 0.24), 0.48, 0.48, facecolor=(GREEN if v else RED), edgecolor="none"))
        ax.text(11.75, y, f"{row['n_steps']}  ({n_cmp[0]}; {n_cmp[1]})", ha="center", va="center", fontsize=FS - 0.8, color=INK)
    ax.text(12.5, -1.6, "in parentheses: steps whose statistics were compared, Multi-omics; HMP2/IBDMDB", ha="right", va="bottom", fontsize=FS - 1.1, color=GRAY)
    ax.set_yticks([]); ax.set_xticks([])
    for sp in ax.spines.values():
        sp.set_visible(False)
    handles = [Rectangle((0, 0), 1, 1, facecolor=GREEN), Rectangle((0, 0), 1, 1, facecolor=RED), Rectangle((0, 0), 1, 1, facecolor=AMBER)]
    ax.legend(handles, ["identical", "different", "a step refused, with its reason, in both runs alike"],
              fontsize=FS - 1.0, frameon=False, ncol=3, loc="upper left", bbox_to_anchor=(0.0, -0.04), handlelength=0.8, handleheight=0.8,
              columnspacing=1.4, borderaxespad=0.0)
    save(fig, "Fig3_builder")


if __name__ == "__main__":
    main()
