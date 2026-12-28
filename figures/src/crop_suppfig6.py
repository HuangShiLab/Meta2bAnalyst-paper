"""Crop the capture of the plan card (Supplementary Figure 6) to the card itself.

The capture script (``suppfig6_capture.spec.ts``) clips the Agent page from the card's first line to its Confirm
button; this removes 36 pixels at the top (the edge of the previous message) and 44 at the bottom (the
timestamp) and writes the PNG and a TIFF, both at 300 dpi. Nothing in the content is changed.

    python3 figures/src/crop_suppfig6.py /tmp/plan_card.png
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image

OUT = Path(__file__).resolve().parents[1] / "submission"
TOP, BOTTOM = 36, 44


def main() -> int:
    im = Image.open(sys.argv[1]).convert("RGB")
    w, h = im.size
    card = im.crop((0, TOP, w, h - BOTTOM))
    card.save(OUT / "SupplementaryFig6_plan_card.png", dpi=(300, 300))
    card.save(OUT / "SupplementaryFig6_plan_card.tiff", dpi=(300, 300), compression="tiff_lzw")
    print(f"SupplementaryFig6_plan_card: {card.size[0]} x {card.size[1]} px (capture {w} x {h})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
