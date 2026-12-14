"""Apply submission styling to the pandoc-generated manuscript DOCX.

Usage:
  python3 scripts/style_manuscript_docx.py <raw.docx> <styled-output.docx> [landscape] [table_pt]

"landscape" turns the page (for the wide supplementary tables); table_pt sets
the table font size (default 9).

Styles: Times New Roman 12pt body with 1.5 spacing; justified prose;
centered bold title block with the two-line author/affiliation block;
real Heading styles (bold, keep-with-next); 9pt table text with bold
header row; 1-inch margins; centered page-number footer.
"""
import sys

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


def style(src: str, dst: str, landscape: bool = False, table_pt: float = 9) -> None:
    d = Document(src)
    if landscape:
        from docx.enum.section import WD_ORIENT
        for sec in d.sections:
            sec.orientation = WD_ORIENT.LANDSCAPE
            sec.page_width, sec.page_height = Inches(11), Inches(8.5)   # letter, landscape

    st = d.styles['Normal']
    st.font.name = 'Times New Roman'
    st.font.size = Pt(12)
    st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
    st.paragraph_format.line_spacing = 1.5
    st.paragraph_format.space_after = Pt(6)

    for name, size, before in [('Heading 1', 14, 18), ('Heading 2', 12.5, 14),
                               ('Heading 3', 12, 12)]:
        try:
            h = d.styles[name]
            h.font.name = 'Times New Roman'
            h.font.size = Pt(size)
            h.font.bold = True
            h.font.color.rgb = RGBColor(0, 0, 0)
            h.element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
            h.paragraph_format.space_before = Pt(before)
            h.paragraph_format.space_after = Pt(6)
            h.paragraph_format.line_spacing = 1.3
            h.paragraph_format.keep_with_next = True
        except KeyError:
            pass

    paras = d.paragraphs
    # the title paragraph: the manuscript title, or the first heading (SI)
    ti = next((i for i, p in enumerate(paras) if p.text.strip().startswith('Meta2bAnalyst')), 0)
    for r in paras[ti].runs:
        r.font.size = Pt(15)
        r.font.bold = True
        r.font.name = 'Times New Roman'
    paras[ti].alignment = WD_ALIGN_PARAGRAPH.CENTER
    paras[ti].paragraph_format.space_after = Pt(14)
    for p in paras[ti + 1:]:
        if p.style.name.startswith('Heading'):
            break
        if p.text.strip():
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    for p in paras:
        if 'graphic' in p._p.xml:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(10)
            p.paragraph_format.space_after = Pt(4)
        elif p.style.name.startswith('Heading'):
            for r in p.runs:
                r.font.bold = True
                r.font.name = 'Times New Roman'
                r.font.color.rgb = RGBColor(0, 0, 0)
            p.paragraph_format.keep_with_next = True
        elif len(p.text.strip()) > 120:
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    for t in d.tables:
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        for i, row in enumerate(t.rows):
            for cell in row.cells:
                for p in cell.paragraphs:
                    p.paragraph_format.line_spacing = 1.0
                    p.paragraph_format.space_after = Pt(2)
                    for r in p.runs:
                        r.font.size = Pt(table_pt)
                        if i == 0:
                            r.font.bold = True

    for sec in d.sections:
        sec.top_margin = sec.bottom_margin = Inches(1)
        sec.left_margin = sec.right_margin = Inches(1)

    fp = d.sections[0].footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = fp.add_run()
    run.font.size = Pt(10)
    b = OxmlElement('w:fldChar')
    b.set(qn('w:fldCharType'), 'begin')
    i_ = OxmlElement('w:instrText')
    i_.set(qn('xml:space'), 'preserve')
    i_.text = ' PAGE \\* arabic \\* MERGEFORMAT '
    e = OxmlElement('w:fldChar')
    e.set(qn('w:fldCharType'), 'end')
    run._r.append(b)
    run._r.append(i_)
    run._r.append(e)

    d.save(dst)
    print('styled ->', dst)


if __name__ == '__main__':
    style(sys.argv[1], sys.argv[2],
          landscape=(len(sys.argv) > 3 and sys.argv[3] == 'landscape'),
          table_pt=float(sys.argv[4]) if len(sys.argv) > 4 else 9)
