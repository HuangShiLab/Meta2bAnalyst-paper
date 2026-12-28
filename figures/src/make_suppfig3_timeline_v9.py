"""Supplementary Figure 3 (v9): the timeline of the planner evaluation.

The panel is the timeline of make_fig1_protocol_v5.py (the v8 Figure 1a),
alone on a page. Run from the figures/src directory:

    python3 make_suppfig3_timeline_v9.py
"""
from __future__ import annotations

import matplotlib.pyplot as plt

import make_fig1_protocol_v5 as protocol
from v5_common import MM, PB, RES, W_DOUBLE, load


def main() -> None:
    tl = load(PB / "blinding_timeline.json")
    t = load(PB / "transfer_analysis.json")
    fig = plt.figure(figsize=(W_DOUBLE, 92 * MM))
    ax = fig.add_subplot(111)
    fig.subplots_adjust(left=0.118, right=0.99, top=0.80, bottom=0.11)
    protocol.timeline(ax, tl, t, sorted(tl["sets"]), list(tl["versions"]), label=None)
    protocol.save(fig, "SupplementaryFig3_timeline")


if __name__ == "__main__":
    main()
