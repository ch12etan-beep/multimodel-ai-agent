import pymupdf
import pytesseract
from PIL import Image
import io


def ocr_pdf(pdf_path):

    doc = pymupdf.open(pdf_path)

    full_text = ""

    for page in doc:

        pix = page.get_pixmap(matrix=pymupdf.Matrix(2, 2))

        image = Image.open(
            io.BytesIO(pix.tobytes("png"))
        )

        text = pytesseract.image_to_string(image)

        full_text += text + "\n"

    doc.close()

    return full_text