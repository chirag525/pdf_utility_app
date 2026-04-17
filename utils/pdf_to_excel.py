import os
import pdfplumber
import pandas as pd

OUTPUT_DIR = "utils/outputs"

def pdf_to_excel(input_pdf):
    rows = []

    with pdfplumber.open(input_pdf) as pdf:
        for page in pdf.pages:
            table = page.extract_table()
            if table:
                rows.extend(table)

    df = pd.DataFrame(rows)

    output_path = os.path.join(
        OUTPUT_DIR,
        "converted.xlsx"
    )

    df.to_excel(output_path, index=False)
    return output_path
