
from pathlib import Path
from PIL import Image, UnidentifiedImageError

from core.config import (
    ALLOWED_IMAGE_EXTENSIONS,
    MAX_FILE_SIZE_MB
)


def validate_image(file):
    if file is None:
        raise ValueError("No image was uploaded.")

    file_extension = Path(file.name).suffix.lower().lstrip(".")

    if file_extension not in ALLOWED_IMAGE_EXTENSIONS:
        raise ValueError(
            f"Unsupported image format. Allowed formats: {', '.join(ALLOWED_IMAGE_EXTENSIONS)}"
        )

    file_size = len(file.getbuffer())
    max_size = MAX_FILE_SIZE_MB * 1024 * 1024

    if file_size == 0:
        raise ValueError("The uploaded image is empty.")

    if file_size > max_size:
        raise ValueError(
            f"Image size exceeds the maximum limit of {MAX_FILE_SIZE_MB} MB."
        )

    try:
        file.seek(0)

        with Image.open(file) as image:
            image.verify()

        file.seek(0)

    except (UnidentifiedImageError, OSError):
        raise ValueError("The uploaded file is not a valid image.")

    return True


def load_image(file):
    validate_image(file)

    try:
        file.seek(0)

        with Image.open(file) as image:
            image = image.convert("RGB")
            return image.copy()

    except (UnidentifiedImageError, OSError) as error:
        raise ValueError("Unable to process the uploaded image.") from error
