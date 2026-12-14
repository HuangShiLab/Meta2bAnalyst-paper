"""Build the submission DOCX files from the built markdown.

  manuscript/meta2banalyst_manuscript_numbered.md -> manuscript/meta2banalyst_manuscript.docx
  manuscript/SUPPLEMENTARY_INFORMATION.md        -> manuscript/SUPPLEMENTARY_INFORMATION.docx
  results/supplementary_tables.md                -> manuscript/SUPPLEMENTARY_TABLES.docx (landscape)

pandoc converts (superscript citation numbers, pipe tables, figures at the
width given in the markdown); scripts/style_manuscript_docx.py applies the
submission styling. Figures are embedded after their legends.

Usage:  python3 scripts/build_docx.py
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MS = ROOT / "manuscript"


def build(src: Path, dst: Path, extra_style=()) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        raw = Path(tmp) / "raw.docx"
        subprocess.run(["pandoc", str(src), "-f", "markdown", "-t", "docx", "-o", str(raw),
                        "--resource-path", str(MS)], check=True)
        subprocess.run([sys.executable, str(ROOT / "scripts" / "style_manuscript_docx.py"), str(raw), str(dst), *extra_style],
                       check=True)
    n_img = subprocess.run(["unzip", "-l", str(dst)], capture_output=True, text=True).stdout.count("word/media/")
    print(f"{dst.relative_to(ROOT)}: {dst.stat().st_size // 1024} KB, {n_img} embedded images")


if __name__ == "__main__":
    build(MS / "meta2banalyst_manuscript_numbered.md", MS / "meta2banalyst_manuscript.docx")
    build(MS / "SUPPLEMENTARY_INFORMATION.md", MS / "SUPPLEMENTARY_INFORMATION.docx")
    # the tables themselves, landscape, small type
    build(ROOT / "results" / "supplementary_tables.md", MS / "SUPPLEMENTARY_TABLES.docx", ("landscape", "7"))
