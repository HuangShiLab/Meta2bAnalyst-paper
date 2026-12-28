"""The relabelling figure: reference answers labelled again under one written rule.

The v8 Figure 4; since v9 Supplementary Figure 5, drawn by make_suppfig5_relabel_v9.py.
Planner versions are named as the text names them (Revision 1 to 4; see v5_common.VERSION_LABEL).

a  Requests to plan and to refuse per set under the first labels and under the
   labels agreed by two independent sessions (version 2).
b  Requests a labelling session flagged debatable, by set and label type.
c  Agreement between the two sessions and against the first labels, by set.
d  Every planner on the sets blind to it, under both label sets and without the
   debatable requests.

Run from the figures/src directory:  python3 make_fig4_relabel_v5.py
"""
from __future__ import annotations

import matplotlib.pyplot as plt
from matplotlib.patches import Patch

from v5_common import (BLUE, GRAY, GRAY_TINT, GREEN, INK, MM, PB, RED, VERSIONS, W_DOUBLE, load, panel_label, save)

RA = PB / "reference_adjudication"
LABEL = {"base": "Baseline", "it1": "Revision 1", "it2": "Revision 2", "it3": "Revision 3", "it4": "Revision 4",
         "llmv0": "Language\nmodel, v0", "llmv1": "Language\nmodel, v1"}
ROWS = [("first", "all", "First labels"), ("v2", "all", "Labels agreed by\nboth sessions"),
        ("first", "not_debatable", "First labels, without\nthe debatable requests"), ("v2", "not_debatable", "Agreed labels, without\nthe debatable requests")]
FS = 7


def main(output: str = "Fig4_relabel") -> None:
    s = load(RA / "summary.json")
    t = load(PB / "transfer_analysis.json")
    sets = sorted(s["sets"])
    rule_blind = [x for x in sets if all(t["status"].get(f"{x}|{v}") == "blind" for v in VERSIONS)]
    lm = [p for p in ("llmv0", "llmv1") if any(f"{x}|{p}" in t["cells"]["first"] for x in sets)]
    lm_blind = [x for x in sets if all(t["status"].get(f"{x}|{p}") == "blind" for p in lm)]
    fig = plt.figure(figsize=(W_DOUBLE, 172 * MM))
    gs = fig.add_gridspec(2, 3, height_ratios=[1.0, 1.0], width_ratios=[1.0, 1.0, 1.1], hspace=0.62, wspace=0.46, left=0.075, right=0.99, top=0.80, bottom=0.07)

    # ── a: plan / refusal per set under the two label sets ──────────
    ax = fig.add_subplot(gs[0, 0])
    panel_label(ax, "a", dx=-0.14, dy=0.03)
    w = 0.44
    for i, x in enumerate(sets):
        f, v = s["sets"][x]["first_labels"], s["sets"][x]["v2_labels"]
        un = s["sets"][x]["n_unresolved"]
        for off, d, unf, alpha in ((-w / 2 - 0.01, f, 0, 1.0), (w / 2 + 0.01, v, un, 0.62)):
            ax.bar(i + off, d["plan"], width=w, color=GREEN, alpha=alpha, linewidth=0)
            ax.bar(i + off, d["refusal"], bottom=d["plan"], width=w, color=GRAY, alpha=alpha, linewidth=0)
            if unf:
                ax.bar(i + off, unf, bottom=d["plan"] + d["refusal"], width=w, color="white", edgecolor=RED, hatch="////", linewidth=0.5)
            if d["plan"] >= 10:                      # both numerals sit inside their own bar: white on the solid bar, ink on the pale one
                inside = off < 0
                ax.text(i + off, d["plan"] / 2, str(d["plan"]), ha="center", va="center", fontsize=FS - 2.4,
                        color="white" if inside else INK, fontweight="bold")
    ax.set_xticks(range(len(sets)))
    ax.set_xticklabels([f"{x}\n({s['sets'][x]['n_items']})" for x in sets], fontsize=FS)
    ax.set_xlabel("Request set (requests)", labelpad=2)
    ax.tick_params(axis="x", length=0, pad=3)
    ax.set_ylabel("Requests")
    ax.set_ylim(0, max(s["sets"][x]["n_items"] for x in sets) * 1.12)
    ax.legend(handles=[Patch(facecolor=GREEN, label="to plan"), Patch(facecolor=GRAY, label="to refuse")], loc="lower left", bbox_to_anchor=(0.0, 1.0),
              borderaxespad=0.0, ncol=2, columnspacing=0.8, handletextpad=0.3, title="solid: first labels; pale: agreed labels; hatched: unresolved", title_fontsize=FS - 0.5)

    # ── b: debatable flags by label type ────────────────────────────
    ax = fig.add_subplot(gs[0, 1])
    panel_label(ax, "b", dx=-0.14, dy=0.03)
    w = 0.36
    for i, x in enumerate(sets):
        d = t.get("debatable", {}).get(x, {})
        for off, k, n, colour in ((-w / 2 - 0.02, "plan_flagged", "plan_total", GREEN), (w / 2 + 0.02, "refusal_flagged", "refusal_total", GRAY)):
            share = 100 * d.get(k, 0) / max(1, d.get(n, 1))
            ax.bar(i + off, share, width=w, color=colour, alpha=0.9, linewidth=0)
            ax.text(i + off, share + 2, f"{d.get(k, '–')}/{d.get(n, '–')}", ha="center", va="bottom", fontsize=FS - 1.8, color=INK)
    ax.set_xticks(range(len(sets)))
    ax.set_xticklabels([x for x in sets], fontsize=FS)
    ax.set_xlabel("Request set", labelpad=2)
    ax.tick_params(axis="x", length=0, pad=3)
    ax.set_ylim(0, 118)
    ax.set_yticks([0, 25, 50, 75, 100])
    ax.set_ylabel("% flagged debatable")
    ax.legend(handles=[Patch(facecolor=GREEN, label="to plan"), Patch(facecolor=GRAY, label="to refuse")], loc="lower right", bbox_to_anchor=(1.0, 1.0),
              borderaxespad=0.0, ncol=2, columnspacing=0.8, handletextpad=0.3)

    # ── c: agreement by set ────────────────────────────────────────
    ax = fig.add_subplot(gs[0, 2])
    panel_label(ax, "c", dx=-0.2, dy=0.03)
    pairs = [("r1_r2", INK), ("r1_first", BLUE), ("r2_first", BLUE)]
    w = 0.26
    for i, x in enumerate(sets):
        a = s["sets"][x]
        n = a["n_items"]
        for q, (key, colour) in enumerate(pairs):
            off = (q - 1) * (w + 0.03)
            dec, full = a["agreement"][f"decision_{key}"], a["agreement"][f"full_{key}"]
            ax.bar(i + off, 100 * dec / n, width=w, color=colour, alpha=1.0 if key == "r1_r2" else 0.45, linewidth=0)
            ax.bar(i + off, 100 * full / n, width=w * 0.5, color="white", edgecolor=colour, linewidth=0.6, hatch="....")
    ax.set_xticks(range(len(sets)))
    ax.set_xticklabels(list(sets), fontsize=FS)
    for i, x in enumerate(sets):
        a = s["sets"][x]["agreement"]
        ax.text(i, -0.13, f"κ {a['kappa_decision_r1_r2']:.2f}\n{a['kappa_decision_r1_first']:.2f}", transform=ax.get_xaxis_transform(),
                ha="center", va="top", fontsize=FS - 1.4, color=GRAY, linespacing=1.25)
    ax.set_xlabel("Request set; κ rows: the two sessions (upper),\na session and the first labels (lower)", labelpad=34)
    ax.tick_params(axis="x", length=0, pad=3)
    ax.set_ylim(30, 108)
    ax.set_yticks([40, 60, 80, 100])
    ax.set_ylabel("% of decisions that agree")
    ax.legend(handles=[Patch(facecolor=INK, label="the two sessions"), Patch(facecolor=BLUE, alpha=0.45, label="a session and the first labels")], loc="lower left",
              bbox_to_anchor=(0.0, 1.0), borderaxespad=0.0, ncol=1, columnspacing=1.0, handletextpad=0.3)

    # ── d: every planner on the sets blind to it, under label variants ─
    ax = fig.add_subplot(gs[1, :])
    panel_label(ax, "d", dx=-0.07, dy=0.03)
    blocks = [(rule_blind, VERSIONS, "Rule planner; sets blind to every rule-planner version"),
              (lm_blind, lm, "Language model; sets blind to every prompt")]
    j = 0
    ticks = []
    for ss, planners, title in blocks:
        if not planners or not ss:
            continue
        j0 = j
        for p in planners:
            for r, (labels, name, _) in enumerate(ROWS):
                cells = [t["variants"].get(labels, {}).get(f"{x}|{p}") for x in ss]
                if not all(cells):
                    continue
                e = (sum(c[name]["plan"][0] for c in cells), sum(c[name]["plan"][1] for c in cells))
                q = (sum(c[name]["refusal"][0] for c in cells), sum(c[name]["refusal"][1] for c in cells))
                cx = j + 0.5
                if (r + j) % 2 == 0:
                    ax.add_patch(plt.Rectangle((j, len(ROWS) - 1 - r), 1, 1, facecolor=GRAY_TINT, edgecolor="none", zorder=0))
                ax.text(cx, len(ROWS) - 1 - r + 0.70, f"{e[0]}/{e[1]}", ha="center", va="center", fontsize=FS, color=GREEN)
                ax.text(cx, len(ROWS) - 1 - r + 0.27, f"{q[0]}/{q[1]}", ha="center", va="center", fontsize=FS, color=BLUE)
                ax.plot([j + 0.12, j + 0.12 + 0.76 * e[0] / max(1, e[1])], [len(ROWS) - 1 - r + 0.55] * 2, color=GREEN, linewidth=1.4, solid_capstyle="butt")
                ax.plot([j + 0.12, j + 0.12 + 0.76 * q[0] / max(1, q[1])], [len(ROWS) - 1 - r + 0.12] * 2, color=BLUE, linewidth=1.4, solid_capstyle="butt")
            ticks.append((j + 0.5, LABEL[p].replace("\n", " ")))
            j += 1
        ax.text((j0 + j - 0.35) / 2, -0.55, f"{title}: {', '.join(ss)}", ha="center", va="top", fontsize=FS, color=GRAY, style="italic")
        j += 0.35
        ax.plot([j - 0.175, j - 0.175], [0, len(ROWS)], color="#DDDDDD", linewidth=0.6)
    ax.set_xlim(0, j - 0.35)
    ax.set_ylim(-1.0, len(ROWS))
    ax.set_yticks([len(ROWS) - 1 - r + 0.5 for r in range(len(ROWS))])
    ax.set_xticks([x for x, _ in ticks])
    short = {"Baseline": "Baseline", "Revision 1": "Revision\n1", "Revision 2": "Revision\n2", "Revision 3": "Revision\n3",
             "Revision 4": "Revision\n4", "Language model, v0": "Language\nmodel, v0", "Language model, v1": "Language\nmodel, v1"}
    ax.set_xticklabels([short.get(l, l) for _, l in ticks], fontsize=FS, linespacing=1.15)
    ax.xaxis.tick_top()
    ax.tick_params(axis="x", pad=4)
    ax.set_yticks([len(ROWS) - 1 - r + 0.5 for r in range(len(ROWS))])
    ax.set_yticklabels([v[2] for v in ROWS], fontsize=FS)
    ax.tick_params(length=0)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.text(0, -0.13, "Supported requests planned exactly (green) and requests correctly refused (blue); the bar under each count is the rate.",
            transform=ax.transAxes, fontsize=FS, color=GRAY, style="italic", ha="left", va="top")
    save(fig, output)


if __name__ == "__main__":
    main()
