import pymupdf
import re


def extract_text_from_pdf(pdf_path):

    doc = pymupdf.open(pdf_path)

    text = ""

    for page in doc:
        text += page.get_text()

    doc.close()

    return text


def extract_parameters(text):

    data = {}

    match = re.search(
        r'(?i)hemoglobin\s*[:\-]?\s*(\d+(?:\.\d+)?)\s*(g/dL)',
        text
    )

    if match:
        data["hemoglobin"] = {
            "value": float(match.group(1)),
            "unit": match.group(2)
        }

    match = re.search(
        r'(?i)glucose\s*[:\-]?\s*(\d+(?:\.\d+)?)\s*(mg/dL)',
        text
    )

    if match:
        data["glucose"] = {
            "value": float(match.group(1)),
            "unit": match.group(2)
        }

    match = re.search(
        r'(?i)platelets\s*[:\-]?\s*(\d+(?:\.\d+)?)\s*(/[µμu]L)',
        text
    )

    if match:
        data["platelets"] = {
            "value": float(match.group(1)),
            "unit": "/µL"
        }

    match = re.search(
        r'(?i)(?:wbc|white blood cells?)\s*[:\-]?\s*(\d+(?:\.\d+)?)\s*(/[µμu]L)',
        text
    )

    if match:
        data["wbc"] = {
            "value": float(match.group(1)),
            "unit": "/µL"
        }

    return data