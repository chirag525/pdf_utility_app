import os
from PyPDF2 import PdfReader, PdfWriter

OUTPUT_DIR = "utils/outputs"

def organize_pdf(input_pdf):
    reader = PdfReader(input_pdf)
    writer = PdfWriter()

    for page in reader.pages:
        if page.extract_text():  # removes blank pages
            writer.add_page(page)

    output_path = os.path.join(
        OUTPUT_DIR,
        "organized_" + os.path.basename(input_pdf)
    )

    with open(output_path, "wb") as f:
        writer.write(f)

    return output_path
