import os
from PIL import Image

OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def image_to_pdf(image_path):
    img = Image.open(image_path).convert("RGB")

    name = os.path.splitext(os.path.basename(image_path))[0]
    output_path = os.path.join(OUTPUT_DIR, f"{name}.pdf")

    img.save(output_path)
    return output_path
#just git check