from docx import Document
from fpdf import FPDF
import pyttsx3
import os

OUTPUT_DIR = "books"

def ensure_output_dir():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

def save_as_docx(title:str , text: str):
    ensure_output_dir()
    filename = os.path.join(OUTPUT_DIR, f"{title}.docx")
    doc = Document()
    doc.add_heading(title,0)
    for para in text.split("\n\n"):
        doc.add_paragraph(para)
    doc.save(filename)
    print("Doc saved")

def save_as_pdf(title: str, text: str):
    ensure_output_dir()
    filename = os.path.join(OUTPUT_DIR, f"{title}.pdf")
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial",size=12)
    pdf.set_title(title)

    pdf.multi_cell(0,10,title+"\n",align="C")
    for para in text.split("\n\n"):
        pdf.multi_cell(0, 10, para + "\n")
    pdf.output(filename)

    print("Pdf saved")


def save_as_audio(text: str, title: str ) -> str:
    if not text:
        raise ValueError("No proofread text found in state")

    ensure_output_dir()
    filename = os.path.join(OUTPUT_DIR, f"{title}.mp3")
    engine = pyttsx3.init()
    engine.setProperty("rate",150)
    engine.save_to_file(text , filename)
    engine.runAndWait()

    print("Audio book saved")
    return filename
    