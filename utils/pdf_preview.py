import fitz
import os

PREVIEW_DIR = "previews"
os.makedirs(PREVIEW_DIR, exist_ok=True)

def generate_page_images(pdf_path):
    doc = fitz.open(pdf_path)
    image_paths = []

    for i in range(len(doc)):
        page = doc[i]
        pix = page.get_pixmap(dpi=150)

        img_path = os.path.join(PREVIEW_DIR, f"page_{i+1}.png")

        # If file exists, remove safely
        if os.path.exists(img_path):
            try:
                os.remove(img_path)
            except PermissionError:
                pass  # Skip if Windows still using it

        pix.save(img_path)
        image_paths.append((i + 1, img_path))

    doc.close()
    return image_paths
