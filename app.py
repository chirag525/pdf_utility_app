import streamlit as st
import os

# -------- Utils Imports --------
from utils.pdf_to_word import pdf_to_word
from utils.pdf_to_excel import pdf_to_excel
from utils.pdf_to_ppt import pdf_to_ppt
from utils.compress_pdf import compress_pdf
from utils.image_to_pdf import image_to_pdf
from utils.organize_pdf import organize_pdf
from utils.rotate_pdf import rotate_pdf
from utils.pdf_preview import generate_page_images

# -------- Directories --------
UPLOAD_DIR = "uploads"
OUTPUT_DIR = "outputs"

os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

# -------- Streamlit Config --------
st.set_page_config(page_title="PDF Utility App", layout="wide")
st.title("📄 PDF Utility Web App")

# -------- Sidebar Feature Selector --------
operation = st.sidebar.selectbox(
    "Choose Feature",
    [
        "PDF to Word",
        "PDF to Excel",
        "PDF to PowerPoint",
        "Rotate PDF",
        "Compress PDF",
        "Image to PDF",
        "Organize PDF"
    ]
)

# -------- File Upload --------
file_types = ["pdf"] if operation != "Image to PDF" else ["png", "jpg", "jpeg"]
uploaded_file = st.file_uploader("Upload File", type=file_types)

# -------- Save Upload --------
def save_file(uploaded_file):
    path = os.path.join(UPLOAD_DIR, uploaded_file.name)
    with open(path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    return path


# -------- SESSION STATE --------
if "output_file" not in st.session_state:
    st.session_state.output_file = None

# -------- OPERATIONS --------
if uploaded_file:
    input_path = save_file(uploaded_file)
    st.success("File uploaded successfully ✅")

    # ---- PDF to Word ----
    if operation == "PDF to Word":
        if st.button("Convert to Word"):
            st.session_state.output_file = pdf_to_word(input_path)

    # ---- PDF to Excel ----
    elif operation == "PDF to Excel":
        if st.button("Convert to Excel"):
            st.session_state.output_file = pdf_to_excel(input_path)

    # ---- PDF to PPT ----
    elif operation == "PDF to PowerPoint":
        if st.button("Convert to PowerPoint"):
            st.session_state.output_file = pdf_to_ppt(input_path)

    # ---- ROTATE PDF ----
    elif operation == "Rotate PDF":
        st.subheader("Select Page Visually")
        angle = st.selectbox("Rotation Angle", [90, 180, 270])

        page_images = generate_page_images(input_path)
        cols = st.columns(4)

        for idx, (page_num, img_path) in enumerate(page_images):
            with cols[idx % 4]:
                st.image(img_path, caption=f"Page {page_num}", use_container_width=True)
                if st.button("Rotate", key=f"rotate_{page_num}"):
                    st.session_state.output_file = rotate_pdf(input_path, page_num, angle)
                    st.success(f"Page {page_num} rotated successfully ✅")

    # ---- Compress PDF ----
    elif operation == "Compress PDF":
        if st.button("Compress PDF"):
            st.session_state.output_file = compress_pdf(input_path)

    # ---- Image to PDF ----
    elif operation == "Image to PDF":
        if st.button("Convert Image to PDF"):
            st.session_state.output_file = image_to_pdf(input_path)

    # ---- Organize PDF ----
    elif operation == "Organize PDF":
        if st.button("Organize PDF"):
            st.session_state.output_file = organize_pdf(input_path)

# -------- Download Section --------
if st.session_state.output_file:
    with open(st.session_state.output_file, "rb") as f:
        st.download_button(
            "⬇ Download Output",
            f,
            file_name=os.path.basename(st.session_state.output_file)
        )

# nothing just git check        
