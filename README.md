# Multimodel AI Agent: Blood Report Analyzer

A Python command-line tool that reads a blood report PDF, extracts key values and marks each one as LOW, NORMAL or HIGH.

> **Disclaimer:** This is an educational project, not a medical device. Consult a qualified doctor about your results.

## Features

- Extracts text from PDF reports with PyMuPDF
- Falls back to OCR (Tesseract) for scanned reports
- Validates values and units
- Compares each value with a reference range

## Supported parameters

| Parameter | Reference range | Unit |
|---|---|---|
| Hemoglobin | 12 – 16 | g/dL |
| Glucose | 70 – 99 | mg/dL |
| Platelets | 150,000 – 450,000 | /µL |
| WBC | 4,000 – 11,000 | /µL |

## How it works

PDF → text extraction (or OCR) → parameter extraction → validation → interpretation → console output

## Project structure

| File | Purpose |
|---|---|
| `main.py` | Runs the whole pipeline |
| `pdf_extractor.py` | Extracts PDF text and finds parameters |
| `ocr_engine.py` | OCR for scanned PDFs |
| `validator.py` | Checks values and standardizes units |
| `interpreter.py` | Classifies values as LOW, NORMAL or HIGH |
| `reference_ranges.py` | Reference ranges |
| `input.json` | Sample parameter values (not read by `main.py`) |

## Setup

Requires Python 3 and [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) on your PATH.

```bash
pip install pymupdf pytesseract pillow
```

## Usage

Place your report in the project folder as `blood_report.pdf`, then run:

```bash
python main.py
```

## Limitations

- Only four parameters are supported.
- Reference ranges are fixed and do not account for age or gender.
- Values written with commas (such as 250,000) are not detected.
- Glucose is only detected when reported in mg/dL.

## Future work

- Pattern recognition across parameters
- Age and gender context
- Recommendations and a web interface
