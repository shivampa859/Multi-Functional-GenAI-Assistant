
import os
import uuid
from pathlib import Path

from core.config import (
    UPLOAD_FOLDER,
    MAX_FILE_SIZE_MB,
    ALLOWED_DOCUMENT_EXTENSIONS,
    ALLOWED_RESUME_EXTENSIONS,
    ALLOWED_IMAGE_EXTENSIONS,
    ALLOWED_DATA_EXTENSIONS,
    create_directories
)


def validate_file(file, allowed_extensions):
    if file is None:
        raise ValueError("No file was uploaded.")

    extension = Path(file.name).suffix.lower().lstrip(".")

    if extension not in allowed_extensions:
        allowed_formats = ", ".join(allowed_extensions)
        raise ValueError(
            f"Unsupported file format. Allowed formats: {allowed_formats}"
        )

    file_size = len(file.getbuffer())
    max_size = MAX_FILE_SIZE_MB * 1024 * 1024

    if file_size == 0:
        raise ValueError("The uploaded file is empty.")

    if file_size > max_size:
        raise ValueError(
            f"File size exceeds the maximum limit of {MAX_FILE_SIZE_MB} MB."
        )

    return True


def save_uploaded_file(file, allowed_extensions):
    validate_file(file, allowed_extensions)
    create_directories()

    extension = Path(file.name).suffix.lower()
    unique_filename = f"{uuid.uuid4().hex}{extension}"

    file_path = os.path.join(UPLOAD_FOLDER, unique_filename)

    file.seek(0)

    with open(file_path, "wb") as output_file:
        output_file.write(file.getbuffer())

    file.seek(0)

    return file_path


def delete_uploaded_file(file_path):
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


def save_document(file):
    return save_uploaded_file(file, ALLOWED_DOCUMENT_EXTENSIONS)


def save_resume(file):
    return save_uploaded_file(file, ALLOWED_RESUME_EXTENSIONS)


def save_image(file):
    return save_uploaded_file(file, ALLOWED_IMAGE_EXTENSIONS)


def save_dataset(file):
    return save_uploaded_file(file, ALLOWED_DATA_EXTENSIONS)
