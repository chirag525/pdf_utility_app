import os
from PyPDF2 import PdfReader, PdfWriter  # keep this import

OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def rotate_pdf(input_path, page_number, angle):
    reader = PdfReader(input_path)
    writer = PdfWriter()

    for i, page in enumerate(reader.pages):
        if i == page_number - 1:
            # ✅ NEW method in PyPDF v3
            page.rotate(angle)

        writer.add_page(page)

    output_path = os.path.join(OUTPUT_DIR, f"rotated_page_{page_number}.pdf")

    with open(output_path, "wb") as f:
        writer.write(f)

    return output_path
