import os
from langchain_community.document_loaders import (
    PyPDFLoader,
    Docx2txtLoader,
    TextLoader
)


def load_pdf(file_path):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    loader = PyPDFLoader(file_path)
    documents = loader.load()

    return documents


def load_docx(file_path):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    loader = Docx2txtLoader(file_path)
    documents = loader.load()

    return documents


def load_txt(file_path):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    loader = TextLoader(file_path, encoding="utf-8")
    documents = loader.load()

    return documents


def load_document(file_path):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    file_extension = os.path.splitext(file_path)[1].lower()

    if file_extension == ".pdf":
        return load_pdf(file_path)

    elif file_extension == ".docx":
        return load_docx(file_path)

    elif file_extension == ".txt":
        return load_txt(file_path)

    else:
        raise ValueError(
            f"Unsupported file format: {file_extension}. "
            "Supported formats are PDF, DOCX and TXT."
        )
