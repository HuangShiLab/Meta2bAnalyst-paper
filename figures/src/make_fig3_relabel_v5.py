"""Figure 3. Reference answers labelled again under one written rule.

Reads results/planner_benchmark/reference_adjudication/summary.json (written
by scripts/reference_adjudication_score.py).

a  Requests to plan and to refuse per set under the first labels and under the
   labels agreed by two independent sessions (version 2).
b  Every planner on the sets blind to every version, under both label sets and
   without the disputed requests.
c  Agreement between the two sessions and against the first labels, by set.

Run from the figures/src directory:  python3 make_fig3_relabel_v5.py
"""
from __future__ import annotations

import matplotlib.pyplot as plt
from matplotlib.patches import Patch

from v5_common import (AMBER, BLUE, BLUE_TINT, GRAY, GRAY_TINT, GREEN, INK, LGRAY, MM, PB, PLANNERS, RED, VERSIONS,
                       W_DOUBLE, load, panel_label, save)

RA = PB / "reference_adjudication"
LABEL = {"base": "Baseline", "it1": "Iteration 1", "it2": "Iteration 2", "it3": "Iteration 3", "it4": "Iteration 4\n(shipped)",
         "llmv0": "Language\nmodel"}
VARIANTS = [("first", "first labels"), ("v2", "labels agreed by\nboth sessions"),
            ("first_minus_disputed", "first labels, without\nthe disputed requests"),
            ("v2_minus_disputed", "agreed labels, without\nthe disputed requests")]


def main() -> None:
    s = load(RA / "summary.json")
    sets = sorted(s["sets"])
    t = load(PB / "transfer_analysis.json")
    blind_all = [x for x in sets if all(t["status"].get(f"{x}|{v}") == "blind" for v in VERSIONS) and f"{x}|llmv0" in t["status"]]
    fig = plt.figure(figsize=(W_DOUBLE, 104 * MM))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.0, 1.5, 1.1], wspace=0.50, left=0.06, right=0.99, top=0.80, bottom=0.16)

    # ── a: plan / refusal per set under the two label sets ──────────
    ax = fig.add_subplot(gs[0, 0])
    panel_label(ax, "a", dx=-0.16, dy=0.02)
    w = 0.36
    for i, x in enumerate(sets):
        f, v = s["sets"][x]["first_labels"], s["sets"][x]["v2_labels"]
        un = s["sets"][x]["n_unresolved"]
        for off, d, unf, alpha in ((-w / 2 - 0.02, f, 0, 1.0), (w / 2 + 0.02, v, un, 0.62)):
            ax.bar(i + off, d["plan"], width=w, color=GREEN, alpha=alpha, linewidth=0)
            ax.bar(i + off, d["refusal"], bottom=d["plan"], width=w, color=GRAY, alpha=alpha, linewidth=0)
            if unf:
                ax.bar(i + off, unf, bottom=d["plan"] + d["refusal"], width=w, color="white", edgecolor=RED, hatch="////", linewidth=0.5)
                ax.text(i + off, d["plan"] + d["refusal"] + unf + 1.2, str(un), ha="center", va="bottom", fontsize=5.4, color=RED)
            ax.text(i + off, d["plan"] / 2 if d["plan"] > 9 else d["plan"] + 1.2, str(d["plan"]), ha="center", va="center" if d["plan"] > 9 else "bottom",
                    fontsize=5.6, color="white" if d["plan"] > 9 else GREEN, fontweight="bold" if d["plan"] > 9 else "normal")
            ax.text(i + off, d["plan"] + d["refusal"] / 2, str(d["refusal"]), ha="center", va="center", fontsize=5.6,
                    color="white" if d["refusal"] > 9 else INK)
    ax.set_xticks(range(len(sets)))
    ax.set_xticklabels([f"Set {x}\n({s['sets'][x]['n_items']})" for x in sets], fontsize=6)
    ax.tick_params(axis="x", length=0, pad=3)
    ax.set_ylabel("Requests")
    ax.set_ylim(0, max(s["sets"][x]["n_items"] for x in sets) * 1.1)
    fig.legend(handles=[Patch(facecolor=GREEN, label="to plan, first labels"), Patch(facecolor=GRAY, label="to refuse, first labels"),
                        Patch(facecolor=GREEN, alpha=0.62, label="to plan, labels agreed by both sessions"), Patch(facecolor=GRAY, alpha=0.62, label="to refuse, labels agreed by both sessions"),
                        Patch(facecolor="white", edgecolor=RED, hatch="////", linewidth=0.5, label="the sessions disagree (unresolved)")],
               loc="upper left", bbox_to_anchor=(0.05, 1.005), borderaxespad=0.0, fontsize=5.5, ncol=5, handlelength=1.3, columnspacing=1.0, handleheight=0.9)

    # ── b: every planner on the sets blind to every version ────────
    ax = fig.add_subplot(gs[0, 1])
    panel_label(ax, "b", dx=-0.13, dy=0.02)
    planners = [p for p in PLANNERS if all(f"{x}_{p}|first" in s["runs"] for x in blind_all)]
    for r_, (key, _) in enumerate(VARIANTS):
        r = len(VARIANTS) - 1 - r_
        for j, p in enumerate(planners):
            ex = [s["runs"][f"{x}_{p}|{key}"] for x in blind_all]
            e_k, e_n = sum(a["exact"] for a in ex), sum(a["n_exact"] for a in ex)
            r_k, r_n = sum(a["refusals"] for a in ex), sum(a["n_refusals"] for a in ex)
            cx = j + 0.5
            if (r + j) % 2 == 0:
                ax.add_patch(plt.Rectangle((j, r), 1, 1, facecolor=GRAY_TINT, edgecolor="none", zorder=0))
            ax.text(cx, r + 0.70, f"{e_k}/{e_n}", ha="center", va="center", fontsize=6.2, color=GREEN)
            ax.text(cx, r + 0.27, f"{r_k}/{r_n}", ha="center", va="center", fontsize=6.2, color=BLUE)
            ax.plot([j + 0.12, j + 0.12 + 0.76 * e_k / e_n], [r + 0.55, r + 0.55], color=GREEN, linewidth=1.4, solid_capstyle="butt")
            ax.plot([j + 0.12, j + 0.12 + 0.76 * r_k / r_n], [r + 0.12, r + 0.12], color=BLUE, linewidth=1.4, solid_capstyle="butt")
    ax.set_xlim(0, len(planners))
    ax.set_ylim(0, len(VARIANTS))
    ax.set_xticks([j + 0.5 for j in range(len(planners))])
    ax.set_xticklabels([LABEL[p] for p in planners], fontsize=6)
    ax.xaxis.tick_top()
    ax.set_yticks([r + 0.5 for r in range(len(VARIANTS))])
    ax.set_yticklabels([v[1] for v in VARIANTS], fontsize=5.8)
    ax.tick_params(length=0)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.text(0, -0.2, f"Sets {', '.join(blind_all)}: supported requests planned exactly (green) and requests correctly refused (blue); bar length is the rate.",
            transform=ax.transAxes, fontsize=5.5, color=GRAY, style="italic", ha="left", va="top")

    # ── c: agreement by set ────────────────────────────────────────
    ax = fig.add_subplot(gs[0, 2])
    panel_label(ax, "c", dx=-0.42, dy=0.02)
    pairs = [("r1_r2", "session 1 against session 2", INK), ("r1_first", "session 1 against the first labels", BLUE), ("r2_first", "session 2 against the first labels", BLUE)]
    w = 0.26
    for i, x in enumerate(sets):
        a = s["sets"][x]
        n = a["n_items"]
        for q, (key, _, colour) in enumerate(pairs):
            off = (q - 1) * (w + 0.03)
            dec, full = a["agreement"][f"decision_{key}"], a["agreement"][f"full_{key}"]
            ax.bar(i + off, 100 * dec / n, width=w, color=colour, alpha=1.0 if key == "r1_r2" else 0.45, linewidth=0)
            ax.bar(i + off, 100 * full / n, width=w * 0.5, color="white", edgecolor=colour, linewidth=0.6, hatch="....")
            ax.text(i + off, 100 * dec / n + 1.5, f"{dec}", ha="center", va="bottom", fontsize=5.2, color=colour)
    ax.set_xticks(range(len(sets)))
    ax.set_xticklabels([f"Set {x} ({s['sets'][x]['n_items']})\nκ {s['sets'][x]['agreement']['kappa_decision_r1_r2']:.2f} · "
                        f"{s['sets'][x]['agreement']['kappa_decision_r1_first']:.2f}" for x in sets], fontsize=5.8)
    ax.tick_params(axis="x", length=0, pad=3)
    ax.set_ylim(30, 104)
    ax.set_yticks([40, 60, 80, 100])
    ax.set_ylabel("% of requests")
    ax.spines["bottom"].set_bounds(0, len(sets) - 1)
    ax.text(0, -0.24, "Under each set: κ of the decisions.\nLeft: the two sessions. Right: session 1 against the first labels.",
            transform=ax.transAxes, fontsize=5.3, color=GRAY, style="italic", ha="left", va="top")
    fig.legend(handles=[Patch(facecolor=INK, label="c: decision agrees, the two sessions"),
                        Patch(facecolor=BLUE, alpha=0.45, label="decision agrees, a session and the first labels"),
                        Patch(facecolor="white", edgecolor=INK, hatch="....", linewidth=0.6, label="decision and module set agree (inner bar)")],
               loc="upper left", bbox_to_anchor=(0.05, 0.935), borderaxespad=0.0, fontsize=5.5, ncol=3, handlelength=1.3, columnspacing=1.4, handleheight=0.9)
    save(fig, "Fig3_relabel")


if __name__ == "__main__":
    main()
