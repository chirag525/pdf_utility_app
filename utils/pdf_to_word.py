import os
import fitz
from docx import Document

OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def pdf_to_word(input_pdf):
    doc = fitz.open(input_pdf)
    word = Document()

    for page in doc:
        text = page.get_text()
        word.add_paragraph(text)

    output_path = os.path.join(OUTPUT_DIR, "converted.docx")
    word.save(output_path)

    doc.close()
    return output_path
