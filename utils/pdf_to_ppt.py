import os
import pdfplumber
from pptx import Presentation

OUTPUT_DIR = "utils/outputs"

def pdf_to_ppt(input_pdf):
    prs = Presentation()

    with pdfplumber.open(input_pdf) as pdf:
        for page in pdf.pages:
            slide = prs.slides.add_slide(prs.slide_layouts[1])
            text = page.extract_text()
            if text:
                slide.shapes.title.text = "PDF Content"
                slide.placeholders[1].text = text[:1000]

    output_path = os.path.join(
        OUTPUT_DIR,
        "converted.pptx"
    )

    prs.save(output_path)
    return output_path
