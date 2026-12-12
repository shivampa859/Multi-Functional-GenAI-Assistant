import os
from pathlib import Path

from core.config import (
    MAX_FILE_SIZE_MB,
    ALLOWED_DOCUMENT_EXTENSIONS,
    ALLOWED_RESUME_EXTENSIONS,
    ALLOWED_IMAGE_EXTENSIONS,
    ALLOWED_DATA_EXTENSIONS,
    GOOGLE_API_KEY
)


def validate_text(text, field_name="Text"):
    if text is None or not isinstance(text, str):
        raise ValueError(f"{field_name} must be a valid string.")

    if not text.strip():
        raise ValueError(f"{field_name} cannot be empty.")

    return True


def validate_file_extension(file, allowed_extensions):
    if file is None:
        raise ValueError("No file was uploaded.")

    extension = Path(file.name).suffix.lower().lstrip(".")

    if extension not in allowed_extensions:
        raise ValueError(
            f"Unsupported file format. Allowed formats: {', '.join(allowed_extensions)}"
        )

    return True


def validate_file_size(file):
    if file is None:
        raise ValueError("No file was uploaded.")

    file_size = len(file.getbuffer())
    max_size = MAX_FILE_SIZE_MB * 1024 * 1024

    if file_size == 0:
        raise ValueError("Uploaded file is empty.")

    if file_size > max_size:
        raise ValueError(
            f"File size exceeds the maximum limit of {MAX_FILE_SIZE_MB} MB."
        )

    return True


def validate_document_file(file):
    validate_file_extension(file, ALLOWED_DOCUMENT_EXTENSIONS)
    validate_file_size(file)
    return True


def validate_resume_file(file):
    validate_file_extension(file, ALLOWED_RESUME_EXTENSIONS)
    validate_file_size(file)
    return True


def validate_image_file(file):
    validate_file_extension(file, ALLOWED_IMAGE_EXTENSIONS)
    validate_file_size(file)
    return True


def validate_dataset_file(file):
    validate_file_extension(file, ALLOWED_DATA_EXTENSIONS)
    validate_file_size(file)
    return True


def validate_file_path(file_path):
    if not file_path:
        raise ValueError("File path cannot be empty.")

    if not os.path.isfile(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    return True


def validate_api_configuration():
    if not GOOGLE_API_KEY:
        raise ValueError(
            "GOOGLE_API_KEY is missing. Configure it in your .env file."
        )

    return True


def validate_numeric_value(value, field_name="Value", minimum=None, maximum=None):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{field_name} must be a numeric value.")

    if minimum is not None and value < minimum:
        raise ValueError(f"{field_name} must be at least {minimum}.")

    if maximum is not None and value > maximum:
        raise ValueError(f"{field_name} must not exceed {maximum}.")

    return True
