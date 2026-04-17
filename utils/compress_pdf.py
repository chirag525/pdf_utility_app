import os
import fitz

OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def compress_pdf(input_path):
    doc = fitz.open(input_path)

    output_path = os.path.join(
        OUTPUT_DIR,
        "compressed_" + os.path.basename(input_path)
    )

    doc.save(output_path, garbage=4, deflate=True)
    doc.close()
    return output_path
