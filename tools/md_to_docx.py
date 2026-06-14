#!/usr/bin/env python3
"""Convert a markdown resume/cover letter to a clean .docx file."""

import sys
import os
import re
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BODY_FONT   = 'Times New Roman'
BODY_SIZE   = Pt(11)           # may be overridden per document type
H1_SIZE     = Pt(20)
H2_SIZE     = Pt(12)
H3_SIZE     = Pt(11)
TABLE_SIZE  = Pt(10)
H2_COLOR    = RGBColor(0x1F, 0x4E, 0x79)   # dark navy
H3_COLOR    = RGBColor(0x00, 0x00, 0x00)


def set_font(run, size=None, bold=False, italic=False, color=None):
    run.font.name = BODY_FONT
    run.font.size = size if size is not None else BODY_SIZE
    run.font.bold = bold
    run.font.italic = italic
    if color:
        run.font.color.rgb = color


def add_horizontal_rule(doc):
    p = doc.add_paragraph()
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '6')
    bottom.set(qn('w:space'), '1')
    bottom.set(qn('w:color'), 'AAAAAA')
    pBdr.append(bottom)
    pPr.append(pBdr)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4)


def add_inline(paragraph, text, size=None, base_bold=False, color=None):
    """Parse **bold** and *italic* and add styled runs."""
    parts = re.split(r'(\*\*[^*]+\*\*|\*[^*]+\*)', text)
    for part in parts:
        if part.startswith('**') and part.endswith('**'):
            run = paragraph.add_run(part[2:-2])
            set_font(run, size=size, bold=True, color=color)
        elif part.startswith('*') and part.endswith('*') and len(part) > 2:
            run = paragraph.add_run(part[1:-1])
            set_font(run, size=size, bold=base_bold, italic=True, color=color)
        elif part:
            run = paragraph.add_run(part)
            set_font(run, size=size, bold=base_bold, color=color)


def parse_table(lines, start_idx):
    rows = []
    i = start_idx
    while i < len(lines):
        line = lines[i].strip()
        if not line.startswith('|'):
            break
        if re.match(r'^\|[-| :]+\|$', line):
            i += 1
            continue
        cells = [c.strip() for c in line.strip('|').split('|')]
        rows.append(cells)
        i += 1
    return rows, i


def md_to_docx(input_path, output_path):
    global BODY_SIZE

    is_cover = os.path.basename(input_path).startswith('coverletter')

    if is_cover:
        BODY_SIZE   = Pt(12)
        margin      = Inches(1.0)
        para_after  = Pt(10)   # breathing room between body paragraphs
        blank_space = Pt(8)    # blank lines in body → visible vertical space
    else:
        BODY_SIZE   = Pt(11)
        margin      = Inches(0.5)
        para_after  = Pt(3)
        blank_space = None     # resume: skip blank lines

    past_hr = False  # cover letter: tracks whether we've passed the --- divider

    doc = Document()

    # Page margins
    for section in doc.sections:
        section.top_margin    = margin
        section.bottom_margin = margin
        section.left_margin   = margin
        section.right_margin  = margin

    # Base Normal style
    normal = doc.styles['Normal']
    normal.font.name = BODY_FONT
    normal.font.size = BODY_SIZE

    with open(input_path, 'r') as f:
        lines = f.readlines()

    i = 0
    while i < len(lines):
        raw     = lines[i].rstrip('\n')
        stripped = raw.strip()

        # H1 — name / document title
        if stripped.startswith('# '):
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(2)
            run = p.add_run(stripped[2:])
            set_font(run, size=H1_SIZE, bold=True)
            i += 1

        # H2 — section header
        elif stripped.startswith('## '):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after  = Pt(2)
            run = p.add_run(stripped[3:].upper())
            set_font(run, size=H2_SIZE, bold=True, color=H2_COLOR)
            i += 1

        # H3 — role title / sub-header
        elif stripped.startswith('### '):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after  = Pt(1)
            run = p.add_run(stripped[4:])
            set_font(run, size=H3_SIZE, bold=True, color=H3_COLOR)
            i += 1

        # Horizontal rule
        elif stripped == '---':
            add_horizontal_rule(doc)
            past_hr = True
            i += 1

        # Table
        elif stripped.startswith('|'):
            rows, i = parse_table(lines, i)
            if rows:
                max_cols = max(len(r) for r in rows)
                table = doc.add_table(rows=len(rows), cols=max_cols)
                table.style = 'Table Grid'
                for r_idx, row in enumerate(rows):
                    for c_idx, cell_text in enumerate(row):
                        if c_idx < max_cols:
                            cell = table.cell(r_idx, c_idx)
                            cell.text = ''
                            add_inline(cell.paragraphs[0], cell_text, size=TABLE_SIZE)

        # Sub-bullet
        elif re.match(r'^  +[-*] ', raw):
            content = re.sub(r'^  +[-*] ', '', raw)
            p = doc.add_paragraph(style='List Bullet 2')
            p.paragraph_format.left_indent = Inches(0.5)
            p.paragraph_format.space_after = Pt(1)
            add_inline(p, content)
            i += 1

        # Top-level bullet
        elif stripped.startswith('- ') or stripped.startswith('* '):
            p = doc.add_paragraph(style='List Bullet')
            p.paragraph_format.space_after = Pt(2)
            add_inline(p, stripped[2:])
            i += 1

        # Blank line
        elif stripped == '':
            if blank_space is not None and past_hr:
                # body section: add visible spacer
                p = doc.add_paragraph()
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after  = blank_space
                run = p.add_run('')
                set_font(run)
            # header section (before ---) and resume: skip blank lines
            i += 1

        # Regular paragraph
        else:
            p = doc.add_paragraph()
            # cover letter header block: tight spacing; body: full spacing
            p.paragraph_format.space_after = para_after if (not is_cover or past_hr) else Pt(1)
            add_inline(p, stripped)
            i += 1

    doc.save(output_path)
    print(f"Written: {output_path}")


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("Usage: md_to_docx.py input.md output.docx")
        sys.exit(1)
    md_to_docx(sys.argv[1], sys.argv[2])
