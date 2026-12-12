
from pathlib import Path

from pypdf import PdfReader
from docx import Document


def extract_text_from_pdf(file_path):
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Resume not found: {file_path}")

    if path.suffix.lower() != ".pdf":
        raise ValueError("The uploaded file must be a PDF.")

    reader = PdfReader(str(path))
    extracted_text = []

    for page in reader.pages:
        page_text = page.extract_text() or ""
        extracted_text.append(page_text)

    text = "\n".join(extracted_text).strip()

    if not text:
        raise ValueError(
            "No readable text found in the PDF. It may be a scanned image."
        )

    return text


def extract_text_from_docx(file_path):
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Resume not found: {file_path}")

    if path.suffix.lower() != ".docx":
        raise ValueError("The uploaded file must be a DOCX document.")

    document = Document(str(path))
    extracted_text = []

    for paragraph in document.paragraphs:
        if paragraph.text.strip():
            extracted_text.append(paragraph.text)

    for table in document.tables:
        for row in table.rows:
            row_text = [
                cell.text.strip()
                for cell in row.cells
                if cell.text.strip()
            ]
            if row_text:
                extracted_text.append(" | ".join(row_text))

    text = "\n".join(extracted_text).strip()

    if not text:
        raise ValueError("No readable text found in the DOCX resume.")

    return text


def extract_resume_text(file_path):
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Resume not found: {file_path}")

    extension = path.suffix.lower()

    if extension == ".pdf":
        return extract_text_from_pdf(path)

    if extension == ".docx":
        return extract_text_from_docx(path)

    raise ValueError("Unsupported resume format. Upload a PDF or DOCX file.")
