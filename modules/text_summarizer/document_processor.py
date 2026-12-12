import os
import uuid
from pathlib import Path

from core.config import (
    UPLOAD_FOLDER,
    ALLOWED_DOCUMENT_EXTENSIONS,
    MAX_FILE_SIZE_MB,
    create_directories
)


def validate_document(file):
    if file is None:
        raise ValueError("No document was uploaded.")

    file_extension = Path(file.name).suffix.lower().lstrip(".")

    if file_extension not in ALLOWED_DOCUMENT_EXTENSIONS:
        raise ValueError(
            f"Unsupported file format. Allowed formats: {', '.join(ALLOWED_DOCUMENT_EXTENSIONS)}"
        )

    file_size = len(file.getbuffer())
    max_size = MAX_FILE_SIZE_MB * 1024 * 1024

    if file_size > max_size:
        raise ValueError(
            f"File size exceeds the maximum limit of {MAX_FILE_SIZE_MB} MB."
        )

    if file_size == 0:
        raise ValueError("The uploaded document is empty.")

    return True


def save_uploaded_document(file):
    validate_document(file)
    create_directories()

    file_extension = Path(file.name).suffix.lower()
    unique_filename = f"{uuid.uuid4().hex}{file_extension}"

    file_path = os.path.join(UPLOAD_FOLDER, unique_filename)

    with open(file_path, "wb") as output_file:
        output_file.write(file.getbuffer())

    return file_path


def delete_uploaded_document(file_path):
    if not file_path:
        return False

    upload_directory = os.path.abspath(UPLOAD_FOLDER)
    target_path = os.path.abspath(file_path)

    if os.path.commonpath([upload_directory, target_path]) != upload_directory:
        raise ValueError("Cannot delete files outside the upload folder.")

    if os.path.isfile(target_path):
        os.remove(target_path)
        return True

    return False
