"""Figure 1 (v9). The platform: four plan sources, one reliability layer.

a  Deployment: browser, backend (accounts gate the API), workers, store, and
   the MCP endpoint with its own token requirement and one execution tool.
b  The four plan sources produce one object, a plan; the executor layer
   validates it against the registry, reconciles it with the user's data,
   retries a failing step at most once and, in the web interface, shows every
   correction before anything runs.

The module registry by category and fidelity record is Figure 2a.

Run from the figures/src directory:  python3 make_fig1_architecture_v9.py
"""
from __future__ import annotations

import matplotlib.pyplot as plt

from v5_common import AMBER, AMBER_TINT, BLUE_TINT, GRAY, GRAY_TINT, GREEN, GREEN_TINT, INK, MM, W_DOUBLE, arrow, box, panel_label, save

FS = 6.5


def main() -> None:
    fig = plt.figure(figsize=(W_DOUBLE, 118 * MM))
    gs = fig.add_gridspec(2, 1, height_ratios=[0.42, 1.1], hspace=0.17, left=0.01, right=0.99, top=0.97, bottom=0.01)

    # ── a: deployment ─────────────────────────────────────────────────
    ax = fig.add_subplot(gs[0])
    ax.set_axis_off()
    ax.set_xlim(0, 100); ax.set_ylim(0, 31)
    panel_label(ax, "a", dx=0.0, dy=0.0)
    box(ax, 1, 8, 14, 12, "Browser\npages, canvas,\nplan review", BLUE_TINT, fs=FS)
    box(ax, 20, 8, 16, 12, "Backend API\naccounts gate /api/\nowner or admin", BLUE_TINT, fs=FS)
    box(ax, 41, 8, 14, 12, "Workers\nCelery + Redis\nqueue", GRAY_TINT, edge=GRAY, fs=FS)
    box(ax, 60, 8, 14, 12, "Store\nsessions, files,\nworkflows", GRAY_TINT, edge=GRAY, fs=FS)
    box(ax, 76, 8, 23, 12, "MCP endpoint /mcp\nlogin token: runs as that caller\nadmin token: runs as administrator", AMBER_TINT, edge=AMBER, fs=FS - 0.4)
    arrow(ax, 15, 14, 20, 14); arrow(ax, 36, 14, 41, 14); arrow(ax, 55, 14, 60, 14)
    arrow(ax, 36, 17, 76, 17, rad=-0.22)
    ax.text(57.5, 28.2, "sessions, files and one analysis tool for AI clients", ha="center", va="center", fontsize=FS - 0.5, color=GRAY)
    ax.text(37, 3.0, "sessions, saved workflows, agent and MCP endpoints: one ownership rule", ha="center", va="center", fontsize=FS - 0.5, color=INK)

    # ── b: four sources, one plan, one layer ───────────────────────────
    ax = fig.add_subplot(gs[1])
    ax.set_axis_off(); ax.set_xlim(0, 100); ax.set_ylim(0, 44)
    panel_label(ax, "b", dx=0.0, dy=0.0)
    sources = [("Natural-language request", "rules over the registry;\nlanguage model only on a\nplain clarification"),
               ("A paper's Methods", "paper-to-plan: analyses as\nsteps in the paper's\nwords, each with its quote"),
               ("Playbooks", "study designs and the\neight-step protocol;\nroles bound at instantiation"),
               ("Workflow Builder", "modules on a canvas;\nsaved, listed, loaded\nthrough /workflows")]
    for i, (title, sub) in enumerate(sources):
        y = 33 - i * 10.5
        box(ax, 1, y, 27, 9, f"{title}\n{sub}", BLUE_TINT, fs=FS - 0.7)
        arrow(ax, 28, y + 4.5, 38, 22)
    box(ax, 38, 16, 13, 12, "A plan\nsteps, modules,\nparameters", GREEN_TINT, edge=GREEN, fs=FS)
    arrow(ax, 51, 22, 57, 22)
    box(ax, 57, 4, 24, 37,
        "Executor layer\n\nvalidate against\nthe registry\n\nresolve each parameter\nby name, then by role\n\nretry a failing step\nat most once: reference\nlevel or covariate list\n\nthe interface shows every\ncorrection; runs on\nconfirmation\n\na step that cannot run\nstops with its error text;\nindependent branches\ncontinue",
        AMBER_TINT, edge=AMBER, fs=FS - 0.9)
    arrow(ax, 81, 22, 86, 22)
    box(ax, 86, 14, 13, 16, "Results\nwith each step's\ncorrections\nrecorded", GRAY_TINT, edge=GRAY, fs=FS - 0.7)
    save(fig, "Fig1_architecture")


if __name__ == "__main__":
    main()
