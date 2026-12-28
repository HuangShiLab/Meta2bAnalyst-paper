"""Figure 5 (v9): the natural-language planner under blind, run-once evaluation.

The drawing is that of make_fig2_transfer_v5.py (the v8 Figure 2), saved
under the v9 number; the timeline (v8 Figure 1a), the language-model prompt
(v8 Figure 3) and the re-labelling of the reference answers (v8 Figure 4) are
Supplementary Figures 3-5. Run from the figures/src directory:

    python3 make_fig5_blind_evaluation_v9.py
"""
from __future__ import annotations

import make_fig2_transfer_v5 as drawing


def main() -> None:
    drawing.main("Fig5_blind_evaluation")


if __name__ == "__main__":
    main()
