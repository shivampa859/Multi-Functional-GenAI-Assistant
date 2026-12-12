import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env", override=True)

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "").strip()

GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-2.5-flash"
)

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "models/gemini-embedding-001"
)

TEMPERATURE = float(os.getenv("TEMPERATURE", "0.3"))

MAX_OUTPUT_TOKENS = int(
    os.getenv("MAX_OUTPUT_TOKENS", "4096")
)

CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "1000"))

CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "200"))

VECTOR_DB_PATH = os.getenv(
    "VECTOR_DB_PATH",
    "data/vector_db"
)

UPLOAD_FOLDER = os.getenv(
    "UPLOAD_FOLDER",
    "data/uploads"
)

PROCESSED_FOLDER = os.getenv(
    "PROCESSED_FOLDER",
    "data/processed"
)

MAX_FILE_SIZE_MB = 20

ALLOWED_DOCUMENT_EXTENSIONS = ["pdf", "docx", "txt"]

ALLOWED_RESUME_EXTENSIONS = ["pdf", "docx"]

ALLOWED_IMAGE_EXTENSIONS = ["jpg", "jpeg", "png"]

ALLOWED_DATA_EXTENSIONS = ["csv", "xlsx", "xls", "zip"]


def validate_api_key():
    if not GOOGLE_API_KEY:
        raise ValueError(
            "GOOGLE_API_KEY is missing. Configure it in your .env file."
        )


def create_directories():
    directories = [
        VECTOR_DB_PATH,
        UPLOAD_FOLDER,
        PROCESSED_FOLDER
    ]

    for directory in directories:
        os.makedirs(BASE_DIR / directory, exist_ok=True)
