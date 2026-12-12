from pathlib import Path
from pypdf import PdfReader


def validate_pdf(file_path):
    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError(f"PDF file not found: {file_path}")

    if path.suffix.lower() != ".pdf":
        raise ValueError("The provided file must be a PDF.")

    try:
        reader = PdfReader(str(path))

        if reader.is_encrypted:
            raise ValueError("Password-protected PDFs are not supported.")

        if len(reader.pages) == 0:
            raise ValueError("The PDF contains no pages.")

    except ValueError:
        raise

    except Exception as error:
        raise ValueError("Unable to read the PDF file.") from error

    return True


def extract_pdf_text(file_path):
    validate_pdf(file_path)

    reader = PdfReader(str(file_path))
    extracted_text = []

    for page in reader.pages:
        page_text = page.extract_text() or ""

        if page_text.strip():
            extracted_text.append(page_text.strip())

    text = "\n\n".join(extracted_text)

    if not text:
        raise ValueError(
            "No readable text found in the PDF. "
            "The document may contain scanned images."
        )

    return text


def extract_pdf_pages(file_path):
    validate_pdf(file_path)

    reader = PdfReader(str(file_path))
    pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        page_text = page.extract_text() or ""

        pages.append({
            "page_number": page_number,
            "text": page_text.strip(),
            "character_count": len(page_text)
        })

    return pages


def get_pdf_page_count(file_path):
    validate_pdf(file_path)

    reader = PdfReader(str(file_path))

    return len(reader.pages)


def get_pdf_metadata(file_path):
    validate_pdf(file_path)

    reader = PdfReader(str(file_path))
    metadata = reader.metadata

    return {
        "file_name": Path(file_path).name,
        "total_pages": len(reader.pages),
        "title": str(metadata.title or "") if metadata else "",
        "author": str(metadata.author or "") if metadata else "",
        "subject": str(metadata.subject or "") if metadata else "",
        "creator": str(metadata.creator or "") if metadata else ""
    }


def is_scanned_pdf(file_path):
    validate_pdf(file_path)

    reader = PdfReader(str(file_path))

    for page in reader.pages:
        text = page.extract_text() or ""

        if text.strip():
            return False

    return True


def get_pdf_statistics(file_path):
    text = extract_pdf_text(file_path)

    return {
        "total_pages": get_pdf_page_count(file_path),
        "total_characters": len(text),
        "total_words": len(text.split()),
        "total_lines": len(text.splitlines())
    }