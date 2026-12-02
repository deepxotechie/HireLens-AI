
import fitz
from docx import Document
from io import BytesIO


def extract_pdf_text(file):
    try:
        pdf = fitz.open(stream=file.getvalue(), filetype="pdf")

        text = ""

        for page in pdf:
            text += page.get_text() + "\n"

        pdf.close()

        return text.strip()

    except Exception as e:
        raise ValueError(f"Unable to read PDF: {e}")


def extract_docx_text(file):
    try:
        document = Document(BytesIO(file.getvalue()))

        text = ""

        for paragraph in document.paragraphs:
            text += paragraph.text + "\n"

        for table in document.tables:
            for row in table.rows:
                for cell in row.cells:
                    text += cell.text + " "

        return text.strip()

    except Exception as e:
        raise ValueError(f"Unable to read DOCX: {e}")


def extract_resume_text(file):

    filename = file.name.lower()

    if filename.endswith(".pdf"):
        text = extract_pdf_text(file)

    elif filename.endswith(".docx"):
        text = extract_docx_text(file)

    else:
        raise ValueError("Only PDF and DOCX files are supported.")

    if not text:
        raise ValueError(
            "No readable text found. The resume may be scanned or empty."
        )

    return text
