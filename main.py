from pdf_extractor import extract_text_from_pdf, extract_parameters
from ocr_engine import ocr_pdf

from validator import validate_parameter
from interpreter import interpret_parameter


pdf_path = "blood_report.pdf"


# -------------------------
# 1. Extract text
# -------------------------

text = extract_text_from_pdf(pdf_path)


# If PDF has little/no text → OCR
if len(text.strip()) < 50:

    print("Using OCR...")
    text = ocr_pdf(pdf_path)

else:

    print("Using PDF text extraction...")


# -------------------------
# 2. Extract parameters
# -------------------------

data = extract_parameters(text)


# -------------------------
# 3. Validate + Standardize
# -------------------------

print("\nBLOOD REPORT ANALYSIS")
print("-" * 65)


for name, parameter in data.items():

    valid, message, standardized = validate_parameter(
        name,
        parameter
    )

    if not valid:

        print(
            f"{name:15} ERROR - {message}"
        )

        continue


    # -------------------------
    # 4. Model 1
    # -------------------------

    status = interpret_parameter(
        name,
        standardized["value"]
    )


    print(
        f"{name:15} "
        f"{standardized['value']:10.2f} "
        f"{standardized['unit']:8} "
        f"{status}"
    )