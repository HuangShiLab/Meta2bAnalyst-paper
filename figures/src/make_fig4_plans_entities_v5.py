"""Figure 4. Executed is not reconstructed.

Reads, all frozen:
  results/paper_plan_provenance/entities_table.json   (scripts/paper_plan_entities.py)
  results/paper_plan_provenance/coverage_summary.json (scripts/paper_plan_coverage_summary.py)
  results/paper_plan_provenance/own_data_comparison.json (scripts/ibd_own_data_comparison.py)
  results/entity_cross_study_probes.json              (software: scripts/entity_cross_study_probes.py)

a  Every metadata entity the four paper plans name, and the tier it received,
   on the bundled gingival cohort; the IBD plan on its own cohort for comparison.
b  Coverage: analyses in each paper's Methods against its frozen plan.
c  The IBD plan on its own cohort's data: four pre-specified statements.
d  Cross-study entity-resolution probes: false hits by tier, misses.

Run from the figures/src directory:  python3 make_fig4_plans_entities_v5.py
"""
from __future__ import annotations

import textwrap
from collections import Counter

import matplotlib.pyplot as plt
from matplotlib.patches import Patch

from v5_common import (AMBER, BLUE, GREEN, GRAY, INK, LGRAY, MM, RED, RES, W_DOUBLE, load, panel_label, save)

PP = RES / "paper_plan_provenance"
TIERS = [("exact", "value is a column", GREEN),
         ("synonym", "attached by role synonym", BLUE),
         ("normalized", "attached by name (normalized, alias,\ncolour variable, first formula term)", "#9DB8D8"),
         ("default_reference", "no value generated;\nreference level defaulted", AMBER),
         ("unresolved", "resolved to nothing", RED)]
RUNS = [("huang2021_mbio@huang2021_261", "The cohort's own paper\n(Huang 2021), 11 steps"),
        ("lloydprice2019_ibd@hmp2_ibdmdb", "IBD plan on its own\ncohort's data, 17 steps"),
        ("lloydprice2019_ibd@huang2021_261", "IBD plan on the\ngingival cohort, 17 steps"),
        ("zhou2019_prediabetes@huang2021_261", "Prediabetes plan on the\ngingival cohort, 11 steps"),
        ("shibl2025_oral_obesity@huang2021_261", "Obesity plan on the\ngingival cohort, 15 steps")]
PAPER = {"huang2021_mbio": "Huang 2021", "lloydprice2019_ibd": "Lloyd-Price 2019", "zhou2019_prediabetes": "Zhou 2019",
         "shibl2025_oral_obesity": "Shibl 2025"}


def sci(p: float) -> str:
    m, e = f"{p:e}".split("e")
    return f"{float(m):.1f} × 10$^{{-{int(e)}}}$"


def short(reading: str) -> str:
    head = reading
    for cut in (" (", ";", ":"):
        head = head.split(cut)[0]
    return {"agrees in direction": "agrees in\ndirection", "agrees on the size of the effect": "agrees on\neffect size",
            "differs": "differs", "differs in direction": "differs"}.get(head.strip(), head.strip())


def main() -> None:
    ent = load(PP / "entities_table.json")
    cov = load(PP / "coverage_summary.json")
    own = load(PP / "own_data_comparison.json")
    pro = load(RES / "entity_cross_study_probes.json")
    fig = plt.figure(figsize=(W_DOUBLE, 168 * MM))
    gs = fig.add_gridspec(3, 2, height_ratios=[1.0, 0.46, 0.66], hspace=0.62, wspace=0.40, left=0.175, right=0.985, top=0.905, bottom=0.05)

    # ── a: entity tiers per run ─────────────────────────────────────
    ax = fig.add_subplot(gs[0, 0])
    panel_label(ax, "a", dx=-0.36, dy=0.03)
    for y, (run, _) in enumerate(RUNS):
        counts = Counter(r["tier"] for r in ent["rows"] if r["run"] == run)
        left = 0
        for key, _, colour in TIERS:
            v = counts.get(key, 0)
            if v:
                ax.barh(y, v, left=left, height=0.68, color=colour, edgecolor="white", linewidth=0.7)
                if v >= 2:
                    ax.text(left + v / 2, y, str(v), ha="center", va="center", fontsize=5.8, color="white" if colour in (GREEN, BLUE, RED) else INK)
                left += v
        ax.text(left + 0.4, y, f"{left}", ha="left", va="center", fontsize=6, color=INK)
    ax.set_yticks(range(len(RUNS)))
    ax.set_yticklabels([l for _, l in RUNS], fontsize=5.8)
    ax.invert_yaxis()
    ax.set_xlabel("Values the plan names for metadata entities")
    ax.set_xlim(0, 19)
    ax.set_xticks([0, 5, 10, 15])
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.legend(handles=[Patch(facecolor=c, label=l) for _, l, c in TIERS], loc="lower left", bbox_to_anchor=(-0.395, 1.0), borderaxespad=0.0,
              fontsize=5.4, ncol=2, handlelength=1.3, columnspacing=0.8, handleheight=0.9)

    # ── b: coverage ─────────────────────────────────────────────────
    ax = fig.add_subplot(gs[0, 1])
    panel_label(ax, "b", dx=-0.19, dy=0.03)
    cats = [("planned_same", "planned with the paper's parameters", GREEN), ("planned_different_or_partial", "planned differently or in part", AMBER),
            ("not_planned", "not planned", LGRAY)]
    for y, p in enumerate(cov["papers"]):
        left = 0
        for key, _, colour in cats:
            v = p[key]
            ax.barh(y, v, left=left, height=0.68, color=colour, edgecolor="white", linewidth=0.7)
            if v >= 3:
                ax.text(left + v / 2, y, str(v), ha="center", va="center", fontsize=5.8, color="white" if colour == GREEN else INK)
            left += v
        ax.text(left + 1.2, y, f"{left} analyses;\n{len(p['unmatched_steps'])} plan steps with no analysis", ha="left", va="center", fontsize=5.4, color=GRAY)
    ax.set_yticks(range(len(cov["papers"])))
    ax.set_yticklabels([f"{PAPER[p['paper']]}\n({p['plan_steps_analysis']} analysis steps)" for p in cov["papers"]], fontsize=5.8)
    ax.invert_yaxis()
    ax.set_xlim(0, 82)
    ax.set_xticks([0, 10, 20, 30, 40, 50])
    ax.set_xlabel("Analyses in the paper's Methods section")
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.legend(handles=[Patch(facecolor=c, label=l) for _, l, c in cats], loc="lower left", bbox_to_anchor=(-0.225, 1.0), borderaxespad=0.0,
              fontsize=5.4, ncol=1, handlelength=1.3, handleheight=0.9)

    # ── c: own-data comparison as a table ───────────────────────────
    ax = fig.add_subplot(gs[1, :])
    ax.axis("off")
    panel_label(ax, "c", dx=-0.245, dy=0.0)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    s1, s2, s3, s4 = own["S1"], own["S2"], own["S3"], own["S4"]
    g = s1["independent"]["gini_simpson_mean"]
    rows = [
        ("S1", "α diversity lower in CD than in non-IBD",
         f"Kruskal–Wallis on Shannon and Simpson by diagnosis group (P = {sci(s1['platform_plan_as_generated']['shannon_p'])}, {sci(s1['platform_plan_as_generated']['simpson_p'])})",
         f"Gini–Simpson: CD {g['CD']:.3f}, UC {g['UC']:.3f}, non-IBD {g['nonIBD']:.3f}", s1["reading"], GREEN),
        ("S2", "IBD phenotype captures little variation", "the plan's PERMANOVA step failed (subject column not found)",
         f"R² = {s2['independent_unstratified']['R2']:.3f}; with participants as strata, P = {s2['platform_one_parameter_set_by_hand']['pvalue']:.2f}",
         s2["reading"], GREEN),
        ("S3", "no species differs after FDR", f"{s3['platform_plan_as_generated']['n_significant']} significant species (MaAsLin 3)",
         f"{s3['independent_no_random_effect']['n_FDR_below_0.05']} of {s3['independent_no_random_effect']['n_species']} species below FDR, no random effect", s3["reading"], RED),
        ("S4", "metabolite pools less diverse in IBD", "no group statistic returned",
         f"Shannon of intensities higher in CD and UC (P = {sci(s4['independent_shannon_of_intensities']['kruskal_p'])})", s4["reading"], RED),
    ]
    X = {"id": 0, "statement": 4.5, "platform": 37, "independent": 64, "reading": 91}
    ax.text(X["statement"], 101, "Statement in the paper", fontsize=5.8, color=GRAY, va="bottom")
    ax.text(X["platform"], 101, "Platform, plan as generated", fontsize=5.8, color=GRAY, va="bottom")
    ax.text(X["independent"], 101, "Independent computation on the same tables", fontsize=5.8, color=GRAY, va="bottom")
    ax.text(X["reading"], 101, "Reading", fontsize=5.8, color=GRAY, va="bottom")
    top, h = 86, 21
    for k, (key, statement, plat, ind, reading, colour) in enumerate(rows):
        y = top - h * k
        ax.text(X["id"], y, key, fontsize=6.2, color=INK, fontweight="bold", va="center")
        ax.text(X["statement"], y, "\n".join(textwrap.wrap(statement, 34)), fontsize=5.6, color=INK, va="center", linespacing=1.3)
        ax.text(X["platform"], y, "\n".join(textwrap.wrap(plat, 40)), fontsize=5.4, color=INK, va="center", linespacing=1.3)
        ax.text(X["independent"], y, "\n".join(textwrap.wrap(ind, 40)), fontsize=5.4, color=INK, va="center", linespacing=1.3)
        ax.text(X["reading"], y, short(reading), fontsize=5.7, color=colour, va="center", style="italic", linespacing=1.3)
        ax.plot([0, 100], [y - h / 2 + 0.5, y - h / 2 + 0.5], color="#E8E8E8", linewidth=0.6)
    ax.text(0, -4, "IBD plan on its own cohort's data (HMP2/IBDMDB); the four statements were fixed before the run. "
            "S2: the platform was run once more with the subject column named.", fontsize=5.3, color=GRAY, style="italic", va="top")

    # ── d: cross-study entity-resolution probes ─────────────────────
    ax = fig.add_subplot(gs[2, 0])
    panel_label(ax, "d", dx=-0.36, dy=0.03)
    sm, pr = pro["summary"], pro["probes"]
    no = sum(1 for x in pr if x["verdict"] == "no hit")
    bars = [(f"without a counterpart\n({sm['probes_without_counterpart']} probes)", [("no hit", no, LGRAY), ("false hit", sm["false_hits"], RED)]),
            (f"with a counterpart\n({sm['probes_with_counterpart']} probes)", [("right hit", sm["right_hits"], GREEN), ("miss", sm["misses"], AMBER)])]
    for y, (label, parts) in enumerate(bars):
        left = 0
        for name, v, colour in parts:
            ax.barh(y, v, left=left, height=0.6, color=colour, edgecolor="white", linewidth=0.7)
            if v > 60:
                ax.text(left + v / 2, y, str(v), ha="center", va="center", fontsize=6, color=INK)
            left += v
    ax.text(sm["probes_without_counterpart"] + 8, 0, f"false hits {sm['false_hits']}\n({100 * sm['false_hit_rate']:.1f}%)", ha="left", va="center", fontsize=5.6, color=RED, linespacing=1.25)
    ax.text(sm["probes_with_counterpart"] + 8, 1, f"misses {sm['misses']} of {sm['probes_with_counterpart']}", ha="left", va="center", fontsize=5.6, color=AMBER)
    ax.set_yticks([0, 1])
    ax.set_yticklabels([b[0] for b in bars], fontsize=5.6)
    ax.set_xlim(0, 620)
    ax.set_ylim(-0.6, 1.6)
    ax.set_xticks([0, 100, 200, 300, 400])
    ax.set_xlabel(f"Probes ({sm['n_probes']}: every grouping column of each of {sm['n_schemas']} bundled schemas against every other schema)")
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.legend(handles=[Patch(facecolor=LGRAY, label="no hit"), Patch(facecolor=RED, label="false hit"), Patch(facecolor=GREEN, label="right hit"),
                       Patch(facecolor=AMBER, label="miss")], loc="lower left", bbox_to_anchor=(-0.395, 1.0), borderaxespad=0.0, fontsize=5.4, ncol=4,
              handlelength=1.3, columnspacing=0.8, handleheight=0.9)
    ax2 = fig.add_subplot(gs[2, 1])
    fh_rows = [x for x in pr if x["verdict"] == "false hit"]
    fh = Counter(x["method"] for x in fh_rows)
    miss = Counter(x["class"] for x in pr if x["verdict"] == "miss")
    parts = [("false hit:\nrole synonym", fh["synonym"], BLUE), ("false hit:\nexact name", fh["exact"], GREEN), ("false hit:\nname normalized", fh["normalized"], "#9DB8D8")] + \
            [(f"miss:\n{k} class", v, AMBER) for k, v in sorted(miss.items(), key=lambda q: -q[1])]
    for x, (name, v, colour) in enumerate(parts):
        ax2.bar(x, v, width=0.7, color=colour, linewidth=0)
        ax2.text(x, v + 0.6, str(v), ha="center", va="bottom", fontsize=6, color=INK)
    ax2.set_xticks(range(len(parts)))
    ax2.set_xticklabels([p[0] for p in parts], fontsize=5.6)
    ax2.tick_params(axis="x", length=0, pad=2)
    ax2.set_ylim(0, 30)
    ax2.set_yticks([0, 10, 20])
    ax2.set_ylabel("Probes")
    ax2.set_xlim(-0.7, len(parts) - 0.3)
    ax2.spines["bottom"].set_bounds(-0.5, len(parts) - 0.5)

    def pairs(rows):
        c = Counter((x["column"], x["hit"]) for x in rows)
        return "; ".join(f"{a} as {b} ({n})" for (a, b), n in c.most_common())
    lines = ["Role-synonym false hits: " + pairs([x for x in fh_rows if x["method"] == "synonym"]) + ".",
             "Exact and normalized false hits: " + pairs([x for x in fh_rows if x["method"] != "synonym"]) + ".",
             "Misses: " + pairs([x for x in pr if x["verdict"] == "miss"]) + " (column probed as its true counterpart)."]
    ax.text(0, -0.36, "\n".join(textwrap.fill(l, 232) for l in lines), transform=ax.transAxes, ha="left", va="top", fontsize=5.3, color=INK, linespacing=1.35)
    save(fig, "Fig4_plans_entities")


if __name__ == "__main__":
    main()
