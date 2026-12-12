
from pathlib import Path
from docx import Document


def validate_docx(file_path):
    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError(f"DOCX file not found: {file_path}")

    if path.suffix.lower() != ".docx":
        raise ValueError("The provided file must be a DOCX document.")

    try:
        Document(str(path))
    except Exception as error:
        raise ValueError("Unable to read the DOCX document.") from error

    return True


def extract_docx_text(file_path):
    validate_docx(file_path)

    document = Document(str(file_path))
    extracted_text = []

    for paragraph in document.paragraphs:
        text = paragraph.text.strip()

        if text:
            extracted_text.append(text)

    for table in document.tables:
        for row in table.rows:
            row_text = [
                cell.text.strip()
                for cell in row.cells
                if cell.text.strip()
            ]

            if row_text:
                extracted_text.append(" | ".join(row_text))

    text = "\n".join(extracted_text)

    if not text.strip():
        raise ValueError("No readable text found in the DOCX document.")

    return text


def extract_docx_paragraphs(file_path):
    validate_docx(file_path)

    document = Document(str(file_path))
    paragraphs = []

    for index, paragraph in enumerate(document.paragraphs, start=1):
        text = paragraph.text.strip()

        if text:
            paragraphs.append({
                "paragraph_number": index,
                "text": text,
                "style": paragraph.style.name
            })

    return paragraphs


def extract_docx_tables(file_path):
    validate_docx(file_path)

    document = Document(str(file_path))
    extracted_tables = []

    for table_number, table in enumerate(document.tables, start=1):
        table_data = []

        for row in table.rows:
            table_data.append([
                cell.text.strip()
                for cell in row.cells
            ])

        extracted_tables.append({
            "table_number": table_number,
            "rows": table_data
        })

    return extracted_tables


def get_docx_metadata(file_path):
    validate_docx(file_path)

    document = Document(str(file_path))
    properties = document.core_properties

    return {
        "file_name": Path(file_path).name,
        "title": properties.title or "",
        "author": properties.author or "",
        "subject": properties.subject or "",
        "keywords": properties.keywords or "",
        "created": str(properties.created or ""),
        "modified": str(properties.modified or ""),
        "paragraph_count": len(document.paragraphs),
        "table_count": len(document.tables)
    }


def get_docx_statistics(file_path):
    text = extract_docx_text(file_path)

    return {
        "total_characters": len(text),
        "total_words": len(text.split()),
        "total_lines": len(text.splitlines()),
        "total_paragraphs": len(extract_docx_paragraphs(file_path)),
        "total_tables": len(extract_docx_tables(file_path))
    }
