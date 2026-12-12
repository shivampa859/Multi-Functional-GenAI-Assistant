
from langchain_google_genai import ChatGoogleGenerativeAI

from core.config import (
    GOOGLE_API_KEY,
    GEMINI_MODEL,
    TEMPERATURE,
    MAX_OUTPUT_TOKENS,
    validate_api_key
)


def get_llm(
    temperature=TEMPERATURE,
    max_output_tokens=MAX_OUTPUT_TOKENS
):
    validate_api_key()

    llm = ChatGoogleGenerativeAI(
        model=GEMINI_MODEL,
        google_api_key=GOOGLE_API_KEY,
        temperature=temperature,
        max_output_tokens=max_output_tokens
    )

    return llm
