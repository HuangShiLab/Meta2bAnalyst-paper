"""Figure 5. Executed is not reconstructed.

Reads, all frozen:
  results/paper_plan_provenance/entities_table.json        (scripts/paper_plan_entities.py)
  results/paper_plan_provenance/coverage_summary.json      (scripts/paper_plan_coverage_summary.py)
  results/paper_plan_provenance/coverage_level_classification.json (scripts/paper_plan_coverage_level.py)
  results/paper_plan_provenance/own_data_comparison.json   (scripts/ibd_own_data_comparison.py)
  results/entity_cross_study_probes.json                   (software: scripts/entity_cross_study_probes.py)

a  Coverage of the four Methods sections by the frozen plans, by where each
   analysis sits: before an abundance table, or on a table.
b  Every metadata entity the plans name, and the tier it received, on the
   bundled gingival cohort; the IBD plan on its own cohort for comparison.
c  The IBD plan on its own cohort's data: four statements fixed in advance.
d  Cross-study entity-resolution probes: false hits by the schema probed and by
   the method that produced the hit.
e  Probes whose column has a counterpart in the target schema: right hits and misses.

Run from the figures/src directory:  python3 make_fig5_plans_entities_v5.py
"""
from __future__ import annotations

import json

import textwrap
from collections import Counter

import matplotlib.pyplot as plt
from matplotlib.patches import Patch

from v5_common import (AMBER, AMBER_MID, BLUE, GRAY, GREEN, INK, LGRAY, MM, PB, RED, RES, W_DOUBLE, load, panel_label, save)

PP = RES / "paper_plan_provenance"
NAME_TIER = {"alias", "normalized", "color_by", "formula_first_term"}
LAVENDER = "#B3A2D6"        # attached by name: a hue apart from the blue of the role-synonym tier, which it sat next to
TIER = {"exact": ("value is a column", GREEN), "synonym": ("attached by role synonym", BLUE),
        "name": ("attached by name", LAVENDER), "default_reference": ("reference level defaulted", AMBER),
        "unresolved": ("resolved to nothing", RED)}
# plan step counts read from the frozen plan fixtures (the coverage audit's
# plan_steps_analysis counts analysis-mapped steps, a different number)
_STEPS = {r: len(json.loads((PP / f"{r}.json").read_text())["steps"])
          for r in ("huang2021_mbio@huang2021_261", "lloydprice2019_ibd@hmp2_ibdmdb", "lloydprice2019_ibd@huang2021_261",
                    "zhou2019_prediabetes@huang2021_261", "shibl2025_oral_obesity@huang2021_261")}
RUNS = [(r, label.replace("N steps", f"{_STEPS[r]} steps")) for r, label in (
        ("huang2021_mbio@huang2021_261", "Huang 2021 plan\n(own cohort), N steps"),
        ("lloydprice2019_ibd@hmp2_ibdmdb", "IBD plan\n(own cohort), N steps"),
        ("lloydprice2019_ibd@huang2021_261", "IBD plan\n(gingival cohort), N steps"),
        ("zhou2019_prediabetes@huang2021_261", "Prediabetes plan\n(gingival cohort), N steps"),
        ("shibl2025_oral_obesity@huang2021_261", "Obesity plan\n(gingival cohort), N steps"))]
# the label is the name the plans go by in b and in the text; four names of the first author and
# year ran into one another at print size (Lloyd-Price 2019 is wider than one bar's slot)
PAPERS = [("huang2021_mbio", "Huang 2021"), ("lloydprice2019_ibd", "IBD"),
          ("zhou2019_prediabetes", "Prediabetes"), ("shibl2025_oral_obesity", "Obesity")]
CATS = [("planned, same", "planned with the paper's parameters", GREEN), ("planned, different", "planned differently", AMBER),
        ("planned, partial", "planned in part", AMBER_MID), ("not planned", "not planned", LGRAY)]
METHOD = {"exact": ("identical name", GREEN), "synonym": ("role synonym", BLUE), "normalized": ("name normalized", LAVENDER)}
FS = 7


def sci(p: float) -> str:
    m, e = f"{p:e}".split("e")
    return f"{float(m):.1f} × 10$^{{{int(e)}}}$"


def tier_of(r: dict) -> str:
    return "name" if r["tier"] in NAME_TIER else r["tier"]


def main(output: str = "Fig5_plans_entities") -> None:
    ent = load(PP / "entities_table.json")
    cov = load(PP / "coverage_summary.json")
    lvl = load(PP / "coverage_level_classification.json")
    own = load(PP / "own_data_comparison.json")
    pro = load(RES / "entity_cross_study_probes.json")
    fig = plt.figure(figsize=(W_DOUBLE, 240 * MM))
    gs = fig.add_gridspec(3, 2, height_ratios=[0.76, 1.10, 0.70], width_ratios=[1.22, 1.0], hspace=0.34, wspace=0.56, left=0.075, right=0.985, top=0.905, bottom=0.075)

    # ── a: coverage of each Methods section by its frozen plan ──────
    # one stacked bar per paper in four verdict classes; the four counts are repeated as text in
    # the label's last line (the legend's order), because at print size a two-unit green segment
    # beside a thirteen-unit amber one was read as the wrong class (round-3 review)
    ax = fig.add_subplot(gs[0, 0])
    panel_label(ax, "a", dx=-0.1, dy=0.03)
    verdict = {(p["paper"], it["n"]): it["verdict"] for p in cov["papers"] for it in p["items"]}
    cnt = Counter((r["paper"], verdict[(r["paper"], r["n"])]) for r in lvl)
    steps = {r.split("@")[0]: n for r, n in _STEPS.items()}          # the plan's own steps, from the fixtures
    n_an = {p["paper"]: p["analyses_in_methods"] for p in cov["papers"]}
    for i, (paper, name) in enumerate(PAPERS):
        bottom = 0
        for key, _, colour in CATS:
            v = cnt.get((paper, key), 0)
            if v:
                ax.bar(i, v, width=0.62, bottom=bottom, color=colour, edgecolor="white", linewidth=0.8)
                if v >= 4:
                    ax.text(i, bottom + v / 2, str(v), ha="center", va="center", fontsize=FS, color="white" if colour is GREEN else INK)
                bottom += v
        ax.text(i, bottom + 0.8, str(bottom), ha="center", va="bottom", fontsize=FS, color=INK)
    ax.set_xticks(range(len(PAPERS)))
    ax.set_xticklabels([f"{name}\n{n_an[p]} analyses\n{steps[p]}-step plan\n" + "/".join(str(cnt.get((p, k), 0)) for k, _, _ in CATS)
                        for p, name in PAPERS], fontsize=FS, linespacing=1.15)
    ax.tick_params(axis="x", length=0, pad=3)
    ax.set_xlim(-0.6, len(PAPERS) - 0.4)
    ax.set_ylabel("Analyses in the paper's Methods section")
    tot = Counter(verdict.values())
    # the pooled counts sit above the tallest bar, right-aligned: at the left they ran into the
    # total of the second bar
    ax.text(0.985, 0.985, f"All four Methods sections: {tot['planned, same']} with the paper's parameters,\n"
            f"{tot['planned, different'] + tot['planned, partial']} differently or in part, {tot['not planned']} not planned",
            transform=ax.transAxes, ha="right", va="top", fontsize=FS, color=GRAY, linespacing=1.3)
    ax.set_ylim(0, 71)
    ax.legend(handles=[Patch(facecolor=c, label=l) for _, l, c in (("planned, same", "with the paper's parameters", GREEN), ("planned, different", "differently", AMBER),
                                                                  ("planned, partial", "in part", AMBER_MID), ("planned, not planned" if False else "not planned", "not planned", LGRAY))],
              loc="lower left", bbox_to_anchor=(0.0, 1.0), borderaxespad=0.0, ncol=4, handlelength=1.0, handletextpad=0.3, columnspacing=0.8,
              title="bar from the bottom, and the label's last line:\nthe legend's order", title_fontsize=FS)

    # ── b: entity tiers per run ───────────────────────────────────
    ax = fig.add_subplot(gs[0, 1])
    panel_label(ax, "b", dx=-0.17, dy=0.03)
    # the row label carries both bases: the plan's steps and the entities its steps name (a step names
    # several entities, a plot step none), so that a step count is never read as a bar length
    totals = {run: sum(1 for r in ent["rows"] if r["run"] == run) for run, _ in RUNS}
    labels = []
    for run, label in RUNS:
        name, rest = label.split("\n")
        labels.append(f"{name}\n{rest.split(', ')[0]}\n{rest.split(', ')[1].split()[0]} steps, {totals[run]} entities")
    for y, (run, _) in enumerate(RUNS):
        counts = Counter(tier_of(r) for r in ent["rows"] if r["run"] == run)
        left = 0
        for key in ("exact", "name", "synonym", "default_reference", "unresolved"):
            label, colour = TIER[key]
            v = counts.get(key, 0)
            if v:
                ax.barh(y, v, left=left, height=0.66, color=colour, edgecolor="white", linewidth=0.6)
                if v >= 2:
                    ax.text(left + v / 2, y, str(v), ha="center", va="center", fontsize=FS, color="white" if colour in (GREEN, BLUE, RED) else INK)
                left += v
        ax.text(left + 0.35, y, f"{left}", ha="left", va="center", fontsize=FS, color=INK)
    ax.set_yticks(range(len(RUNS)))
    ax.set_yticklabels(labels, fontsize=FS)
    ax.invert_yaxis()
    ax.set_xlabel("Values the plan names for metadata entities; attached by name:\nalias, normalized form, colour variable or first term of a formula")
    ax.set_xlim(0, 18.6)
    ax.set_xticks([0, 5, 10, 15])
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    # a plain-language title over the tier names, which are the Methods' correction kinds (round-3 review)
    ax.legend(handles=[Patch(facecolor=TIER[k][1], label=TIER[k][0]) for k in ("exact", "name", "synonym", "default_reference", "unresolved")],
              loc="lower left", bbox_to_anchor=(-0.06, 1.0), borderaxespad=0.0, ncol=3, handlelength=1.0, handletextpad=0.3, columnspacing=0.8,
              title="what became of each named value", title_fontsize=FS)

    # ── c: own-data comparison ─────────────────────────────────────
    ax = fig.add_subplot(gs[1, :])
    ax.axis("off")
    panel_label(ax, "c", dx=-0.058, dy=-0.04)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    s1, s2, s3, s4 = own["S1"], own["S2"], own["S3"], own["S4"]
    FSC = FS - 0.5   # panel c's four columns are set a little smaller than the figure's size so that the quoted statement and both readings fit
    g = s1["independent"]["gini_simpson_mean"]
    n_sp = s3["independent_no_random_effect"]["n_species"]
    s4m = s4["independent_shannon_of_intensities"]["mean"]
    rows = [
        ("S1", "IBD samples, CD especially, weakly lower in Gini–Simpson diversity (Wald P 0.014 CD, 0.26 UC)",
         f"Kruskal–Wallis by diagnosis group, Shannon and Simpson (P = {sci(s1['platform_plan_as_generated']['shannon_p'])}, {sci(s1['platform_plan_as_generated']['simpson_p'])})",
         # each number is tied to its test (round-5 review, R2-m5): the omnibus Kruskal-Wallis across the three groups with its statistic, then the two pairwise tests
         f"Gini–Simpson means: CD {g['CD']:.3f}, UC {g['UC']:.3f}, non-IBD {g['nonIBD']:.3f}; Kruskal–Wallis across the three groups H = {s1['independent']['gini_simpson_kruskal_H']}, "
         f"P = {sci(s1['independent']['gini_simpson_kruskal_p'])}; Mann–Whitney against non-IBD P = {sci(s1['independent']['CD_vs_nonIBD_p'])} (CD), {s1['independent']['UC_vs_nonIBD_p']:.2f} (UC)",
         "agrees in direction only; the omnibus P is outside the range expected", AMBER),
        ("S2", "inter-individual variation is largest; IBD phenotype captures little variation",
         "the plan's PERMANOVA step failed (subject column not found); run again with the column named and one parameter set chosen by hand: "
         f"R² = {s2['platform_one_parameter_set_by_hand']['r_squared']:.3f}, P = {s2['platform_one_parameter_set_by_hand']['pvalue']:.2f}",
         f"unstratified, {s2['independent_unstratified']['n_samples']} samples: R² = {s2['independent_unstratified']['R2']:.3f} (P = {s2['independent_unstratified']['p']:.3f})",
         "agrees on the size of the effect; the plan's step failed", GREEN),
        ("S3", "no metagenomic species differs between IBD and controls after false-discovery-rate (FDR) control (mixed model, subject as random effect)",
         f"MaAsLin 3, no random effect: {s3['platform_plan_as_generated']['n_significant']} of {n_sp} species significant",
         f"Kruskal–Wallis per species on CLR profiles, no random effect: {s3['independent_no_random_effect']['n_FDR_below_0.05']} of {n_sp} below FDR 0.05",
         "differs: the module fits no random effect", RED),
        ("S4", "metabolite pools were less diverse in individuals with IBD",
         "metabolome α diversity on the 2,000 most abundant metabolites; no group statistic returned",
         f"Shannon of intensities: CD {s4m['CD']:.3f}, UC {s4m['UC']:.3f}, non-IBD {s4m['nonIBD']:.3f} (P = {sci(s4['independent_shannon_of_intensities']['kruskal_p'])})",
         "differs in direction: a different construct", RED),
    ]
    # columns are placed after measuring the wrapped texts, so that no column overlaps the next
    COLS = (("statement", "Statement in the paper"), ("platform", "Platform, plan as generated"), ("independent", "Independent computation"), ("reading", "Reading"))
    W = {"statement": 40, "platform": 34, "independent": 27, "reading": 19}
    GAP = 3.4
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    k = 100 / (ax.get_window_extent().width * 72 / fig.dpi)       # data units per point
    ky = 160 / (ax.get_window_extent().height * 72 / fig.dpi)     # provisional data units per point on y (relaid below)

    def laid_out(widths):
        """The four columns wrapped at `widths` and placed by their measured widths; None when they do not fit the panel."""
        cells_ = [{col: textwrap.wrap(text, widths[col]) for col, text in zip(("statement", "platform", "independent", "reading"), row[1:5])} for row in rows]
        X_, x_ = {"id": 0.0}, 3.2
        for col, head in COLS:
            X_[col] = x_
            w_pt = 0
            for c in cells_:
                t_ = ax.text(0, -50, "\n".join(c[col]), fontsize=FSC, style="italic" if col == "reading" else "normal")
                w_pt = max(w_pt, t_.get_window_extent(renderer=r).width * 72 / fig.dpi)
                t_.remove()
            x_ += w_pt * k + GAP
        return (cells_, X_) if x_ <= 100.5 else None
    cells = X = None
    for _ in range(30):   # the columns narrow, by measured widths, until the four of them fit the panel (round-6 review: the S1 statement now quotes the paper and is longer)
        cells, X = laid_out(W) or (None, None)
        if cells is not None:
            break
        W = {col: max(10, w - 2) for col, w in W.items()}
    assert cells is not None, W
    assert max(X.values()) < 100.5, X
    h_px = []
    for c in cells:                                               # measured, not estimated: real rendered heights
        hs = []
        for col, lines in c.items():
            t_ = ax.text(0, -2000, "\n".join(lines), fontsize=FSC, linespacing=1.3, style="italic" if col == "reading" else "normal")
            hs.append(t_.get_window_extent(renderer=r).height)
            t_.remove()
        h_px.append(max(hs))

    def layout(u):
        halves_ = [h / 2 * u for h in h_px]
        y_ = 100.0
        top_ = 100 + (h_px[0] / 2 + 14) * u
        placed_ = []
        for i in range(len(rows)):
            placed_.append(y_)
            y_ -= (h_px[i] / 2 + 10 + (h_px[i + 1] if i + 1 < len(h_px) else 0)) * u
        return halves_, top_, placed_, y_

    ax_h = ax.get_window_extent().height
    halves, top, placed, y_end = layout(160 / ax_h)
    for _ in range(12):                                           # the final y range fixes the true data units per pixel
        u = (top - (y_end - 3)) / ax_h
        halves, top, placed, y_end = layout(u)
    assert abs(u * ax_h - (top - y_end - 3)) < 1e-6 * max(1, abs(top)) or sum(h_px) + 10 * len(h_px) < ax_h, "panel c is taller than its axes"
    for col, head in COLS:                                        # headers sit just above the first row, now that its height is known
        ax.text(X[col], 100 + (h_px[0] / 2 + 4) * (top - (y_end + 3)) / ax_h, head, fontsize=FSC, color=GRAY, va="bottom")
    for i, ((key, statement, plat, ind, reading, colour), c) in enumerate(zip(rows, cells)):
        y = placed[i]
        ax.text(X["id"], y, key, fontsize=FSC, color=INK, fontweight="bold", va="center")
        for col, lines in c.items():
            ax.text(X[col], y, "\n".join(lines), fontsize=FSC, color=colour if col == "reading" else INK, va="center", linespacing=1.3,
                    style="italic" if col == "reading" else "normal")
        if i < len(rows) - 1:
            sep = (placed[i] - placed[i + 1]) / 2
            ax.plot([0, 100], [placed[i] - sep + (halves[i] - halves[i + 1]) / 2, placed[i] - sep + (halves[i] - halves[i + 1]) / 2], color="#E8E8E8", linewidth=0.6)
    ax.set_ylim(y_end + 3, top)
    ax.set_xticks([])
    ax.set_yticks([])       # the axes is off; its ticks would still be measured by the collision audit
    # ── d: probes without a counterpart ───────────────────────────
    ax = fig.add_subplot(gs[2, 0])
    panel_label(ax, "d", dx=-0.42, dy=0.03)
    pr = pro["probes"]
    sm = pro["summary"]
    n_name = sum(1 for x in pr if x["verdict"] == "false hit" and x["method"] == "exact")
    n_syn = sum(1 for x in pr if x["verdict"] == "false hit" and x["method"] == "synonym")
    n_norm = sum(1 for x in pr if x["verdict"] == "false hit" and x["method"] == "normalized")
    schemas = sorted({x["source"] for x in pr}, key=lambda s: (-sum(1 for x in pr if x["source"] == s and not x["counterpart_in_target"]), s))
    for y, s in enumerate(schemas):
        rows_s = [x for x in pr if x["source"] == s and not x["counterpart_in_target"]]
        left = 0
        for m in ("exact", "synonym", "normalized"):
            v = sum(1 for x in rows_s if x["verdict"] == "false hit" and x["method"] == m)
            if v:
                ax.barh(y, 100 * v / len(rows_s), left=left, height=0.62, color=METHOD[m][1], edgecolor="white", linewidth=0.6)
                if 100 * v / len(rows_s) >= 9:
                    ax.text(left + 50 * v / len(rows_s), y, str(v), ha="center", va="center", fontsize=FS, color="white" if m != "normalized" else INK)
                left += 100 * v / len(rows_s)
        k = sum(1 for x in rows_s if x["verdict"] == "false hit")
        ax.text(left + 1.6, y, f"{k} false hit{'s' if k != 1 else ''} in {len(rows_s)} probes ({100 * k / len(rows_s):.0f}%)", ha="left", va="center", fontsize=FS, color=INK)
    ax.set_yticks(range(len(schemas)))
    ax.set_yticklabels(schemas, fontsize=FS)
    ax.invert_yaxis()
    ax.set_ylim(len(schemas) - 0.5, -1.1)          # headroom so the first row clears the legend above
    ax.set_xlim(0, 80)
    ax.set_xticks([0, 25, 50])
    ax.set_xticklabels(["0", "25", "50"])
    ax.set_xlabel("% of the schema's probes without a counterpart in the\ntarget schema that returned a hit (8 bundled schemas)")
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.legend(handles=[Patch(facecolor=METHOD[m][1], label=METHOD[m][0]) for m in METHOD],
              loc="lower left", bbox_to_anchor=(-0.33, 1.0), borderaxespad=0.0, ncol=3, handlelength=1.0, handletextpad=0.3, columnspacing=0.8,
              # three short lines: a longer one ran under panel e's legend title (the builder's collision check)
              title=(f"{sm['false_hits']} false hits in {sm['probes_without_counterpart']} probes without a counterpart ({100 * sm['false_hit_rate']:.1f}%);\n"
                     # the name-only baseline: the tiers are tried in order, so the false hits a later tier adds are the ones it produced
                     f"cumulative {n_name} by exact name alone, {n_name + n_syn} with role synonyms,\n"
                     f"{n_name + n_syn + n_norm} with normalized forms; a number inside a segment counts it"),
              title_fontsize=FS)

    # ── e: probes with a counterpart ──────────────────────────────
    ax = fig.add_subplot(gs[2, 1])
    panel_label(ax, "e", dx=-0.42, dy=0.03)
    with_c = [x for x in pr if x["counterpart_in_target"]]
    schemas_c = sorted({x["source"] for x in with_c}, key=lambda s: (-sum(1 for x in with_c if x["source"] == s), s))
    for y, s in enumerate(schemas_c):
        rows_s = [x for x in with_c if x["source"] == s]
        right = sum(1 for x in rows_s if x["verdict"] == "right hit")
        ax.barh(y, 100 * right / len(rows_s), height=0.62, color=GREEN, edgecolor="white", linewidth=0.6)
        ax.barh(y, 100 * (len(rows_s) - right) / len(rows_s), left=100 * right / len(rows_s), height=0.62, color=AMBER, edgecolor="white", linewidth=0.6)
        ax.text(101, y, f"{right} right of {len(rows_s)}", ha="left", va="center", fontsize=FS, color=INK)
    ax.set_yticks(range(len(schemas_c)))
    ax.set_yticklabels(schemas_c, fontsize=FS)
    ax.invert_yaxis()
    ax.set_xlim(0, 128)
    ax.set_xticks([0, 50, 100])
    ax.set_xticklabels(["0", "50", "100"])
    ax.set_xlabel("% of the schema's probes whose column has a counterpart\nin the target schema that were resolved to it")
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    # the title carries the pooled counts: at print resolution a reader took five rows for six
    # and could not reconcile them with the text (round-3 review)
    n_right = sum(1 for x in with_c if x["verdict"] == "right hit")
    ax.legend(handles=[Patch(facecolor=GREEN, label="right hit"), Patch(facecolor=AMBER, label="miss")],
              loc="lower left", bbox_to_anchor=(-0.42, 1.0), borderaxespad=0.0, ncol=2, handlelength=1.0, handletextpad=0.3, columnspacing=1.0,
              title=(f"{sm['probes_with_counterpart']} probes with a counterpart: {n_right} right hits, {len(with_c) - n_right} misses;\n"
                     f"every right hit by exact name, every miss returns nothing"),
              title_fontsize=FS)
    save(fig, output)


if __name__ == "__main__":
    main()
