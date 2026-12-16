"""Shared drawing helpers for the v5 main-text figures (Fig. 1-4).

Every figure script reads frozen result files under results/ and writes
figures/submission/<name>.{pdf,svg,png,tiff}. Nothing is typed by hand.
Run from the figures/src directory:  python3 make_fig<N>_<name>_v5.py
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]          # paper repository
RES = ROOT / "results"
PB = RES / "planner_benchmark"
OUT = ROOT / "figures" / "submission"
OUT.mkdir(parents=True, exist_ok=True)

mpl.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans", "sans-serif"],
    "svg.fonttype": "none",
    "pdf.fonttype": 42,
    "font.size": 7.5,
    "axes.titlesize": 8,
    "axes.labelsize": 7.5,
    "xtick.labelsize": 7,
    "ytick.labelsize": 7,
    "axes.spines.right": False,
    "axes.spines.top": False,
    "axes.linewidth": 0.6,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "xtick.major.size": 2.5,
    "ytick.major.size": 2.5,
    "legend.frameon": False,
    "legend.fontsize": 7,
    "hatch.linewidth": 0.5,
})

INK = "#2B2B2B"
GRAY = "#7A7A7A"
LGRAY = "#C9C9C9"
BLUE = "#3E6FB0"
BLUE_TINT = "#E6EEF7"
GRAY_TINT = "#F1F1F1"
GREEN = "#3C8C55"
GREEN_TINT = "#E7F2EA"
AMBER = "#B8862B"
AMBER_TINT = "#FBF1DC"
AMBER_MID = "#EFD49A"
RED = "#B4473C"
RED_TINT = "#F6E3E0"

MM = 1 / 25.4
W_DOUBLE = 183 * MM            # Nature double-column width

STATUS_STYLE = {
    "blind": {"face": BLUE_TINT, "edge": BLUE, "hatch": None, "label": "blind"},
    "blind, freeze recorded with the items": {"face": BLUE_TINT, "edge": BLUE, "hatch": "////", "label": "qualified: freeze recorded\nwith the set's items"},
    "in-distribution": {"face": AMBER_TINT, "edge": AMBER, "hatch": None, "label": "in-distribution"},
    "repair source": {"face": AMBER_MID, "edge": AMBER, "hatch": None, "label": "repair\nsource"},
}
VERSIONS = ["base", "it1", "it2", "it3", "it4"]
PLANNERS = VERSIONS + ["llmv0", "llmv1"]
VERSION_LABEL = {"base": "Baseline", "it1": "Iteration 1", "it2": "Iteration 2", "it3": "Iteration 3",
                 "it4": "Iteration 4", "llmv0": "Language\nmodel, v0", "llmv1": "Language\nmodel, v1"}


def load(path: Path):
    return json.loads(path.read_text())


def sets_in(t: dict, labels: str = "first") -> list[str]:
    return sorted({k.split("|")[0] for k in t["cells"][labels]})


def blind_to_all(t: dict) -> list[str]:
    """Sets on which every rule-planner version has the unqualified status blind."""
    return [s for s in sets_in(t) if all(t["status"].get(f"{s}|{v}") == "blind" for v in VERSIONS)]


def panel_label(ax, letter, dx: float = 0.0, dy: float = 0.0):
    ax.text(dx, 1 + dy, letter, transform=ax.transAxes, fontsize=8, fontweight="bold",
            va="bottom", ha="left", color=INK)


def box(ax, x, y, w, h, text, face, edge=BLUE, fs=6, lw=0.8, ha="center"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.5,rounding_size=1.2",
                                facecolor=face, edgecolor=edge, linewidth=lw))
    if ha == "center":
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=INK, linespacing=1.3)
    else:
        ax.text(x + 1.2, y + h / 2, text, ha="left", va="center", fontsize=fs, color=INK, linespacing=1.3)


def arrow(ax, x1, y1, x2, y2, color=INK, dashed=False, lw=0.8, rad=0.0, style="-|>", ms=6):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=ms, linewidth=lw,
                                 color=color, linestyle=(0, (3, 2)) if dashed else "solid",
                                 connectionstyle=f"arc3,rad={rad}", shrinkA=1.0, shrinkB=1.0))


def _text_boxes(fig):
    """Window-extent bboxes of every drawn text: in-axes texts, annotations, tick labels and legend texts."""
    fig.canvas.draw()
    out = []

    def add(artist, label):
        try:
            bb = artist.get_window_extent(fig.canvas.get_renderer())
        except Exception:
            return
        if bb.width > 0 and bb.height > 0:
            out.append((label, bb))

    for n, ax in enumerate(fig.axes):
        for t in ax.texts:
            add(t, f"axes{n} text {t.get_text()[:26]!r}")
        for t in ax.get_xticklabels() + ax.get_yticklabels():
            if t.get_text():
                add(t, f"axes{n} tick {t.get_text()[:26]!r}")
        for t in (ax.xaxis.label, ax.yaxis.label, ax.title,
                  getattr(ax, "_left_title", None), getattr(ax, "_right_title", None)):
            if t is not None and t.get_text():
                add(t, f"axes{n} label {t.get_text()[:26]!r}")
        lg = ax.get_legend()
        if lg:
            for t in lg.get_texts():
                add(t, f"legend {t.get_text()[:26]!r}")
            if lg.get_title().get_text():
                add(lg.get_title(), f"legendtitle {lg.get_title().get_text()[:26]!r}")
    for t in fig.texts:
        add(t, f"fig.text {t.get_text()[:26]!r}")
    return out


def audit_collisions(fig, name: str) -> list[str]:
    """Fail on any two drawn texts whose bounding boxes overlap (round-8 review: a regression
    like Fig 3d's unreadable x labels must stop the build, not ship)."""
    boxes = _text_boxes(fig)
    bad = []
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            (la, a), (lb, b) = boxes[i], boxes[j]
            if a.overlaps(b):
                bad.append(f"{name}: {la} overlaps {lb}")
    return bad


def save(fig, name: str, dpi: int = 600):
    """Vector PDF/SVG, a 600-dpi TIFF and a 300-dpi PNG (the raster a reader is shown)."""
    clashes = audit_collisions(fig, name)
    if clashes:
        raise SystemExit("text collisions:\n  " + "\n  ".join(clashes))
    paths = []
    for ext, kw in (("pdf", {}), ("svg", {}), ("png", {"dpi": 300}), ("tiff", {"dpi": dpi})):
        p = OUT / f"{name}.{ext}"
        fig.savefig(p, bbox_inches="tight", pad_inches=0.02, **kw, **({"pil_kwargs": {"compression": "tiff_lzw"}} if ext == "tiff" else {}))
        paths.append(p)
    w = fig.get_size_inches()[0] / MM
    print(f"{name}: width {w:.0f} mm -> " + ", ".join(p.name for p in paths))
    plt.close(fig)
    return paths
