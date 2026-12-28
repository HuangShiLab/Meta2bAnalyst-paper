"""Supplementary Figure 4 (v9): a language-model prompt repaired under the same protocol.

The drawing is that of make_fig3_lm_prompt_v5.py (the v8 Figure 3), saved as
a supplementary figure. Run from the figures/src directory:

    python3 make_suppfig4_language_model_v9.py
"""
from __future__ import annotations

import make_fig3_lm_prompt_v5 as drawing


def main() -> None:
    drawing.main("SupplementaryFig4_language_model")


if __name__ == "__main__":
    main()
