from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os
import re

OUTPUT_DIR = "books"

def ensure_output_dir():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

def format_book_docx(title: str , chapters: list[str]):
    ensure_output_dir()
    doc = Document()

    for i in range(10):
        doc.add_paragraph()

    title_para = doc.add_paragraph(title , style="Title")
    title_para.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_page_break()

    doc.add_heading("Table of Contents", level=1)
    for idx, chapter in enumerate(chapters, 1):
        doc.add_paragraph(f"{idx}. Chapter {idx}")
    doc.add_page_break()

    for idx , raw_text in enumerate(chapters , 1):
        lines = raw_text.strip().splitlines()
        if not lines:
            continue
        chapter_title_match = re.match(r"\*\*(.*?)\*\*", lines[0].strip())
        if chapter_title_match:
            chapter_title= chapter_title_match.group(1)
            para = doc.add_paragraph()
            run  = para.add_run(chapter_title)
            run.font.size = Pt(18)
            run.bold = True
            run.alignment = WD_ALIGN_PARAGRAPH.CENTER
            doc.add_paragraph()
            lines = lines[1:]
        
        for line in lines:
            line = line.strip()
            if not line:
                continue

            if line.startswith("*") and line.endswith("*") and not "**" in line:
                subheading = line.strip("*").strip()
                para = doc.add_paragraph(subheading)
                para.style = "Heading 2"
                continue

            if line.startswith("- **") and ":" in line:
                match = re.match(r"- \*\*(.*?)\*\*:\s*(.*)", line)
                if match:
                    term, explanation = match.groups()
                    para = doc.add_paragraph(style="List Bullet")
                    run1 = para.add_run(term + ": ")
                    run1.bold = True
                    run1.font.size = Pt(12)
                    run2 = para.add_run(explanation)
                    run2.font.size = Pt(12)
                    continue
            
            if re.match(r"\d+\. ", line):
                doc.add_paragraph(line, style="List Number")
                continue

            if "**" in line:
                para = doc.add_paragraph()
                parts = re.split(r"(\*\*.*?\*\*)", line)
                for part in parts:
                    if part.startswith("**") and part.endswith("**"):
                        text = part[2:-2]
                        run = para.add_run(text)
                        run.bold = True
                        run.font.size = Pt(14)
                    else:
                        run = para.add_run(part)
                        run.font.size = Pt(12)
                para.paragraph_format.line_spacing = 1.5
                para.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                continue

            para = doc.add_paragraph()
            run = para.add_run(line)
            run.font.name = "Times New Roman"
            run.font.size = Pt(12)
            para.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            para.paragraph_format.line_spacing = 1.5

            
        
        doc.add_page_break()

    filepath = os.path.join(OUTPUT_DIR, f"{title}.docx")
    doc.save(filepath)
    print(f"Formatted DOCX saved to {filepath}")
