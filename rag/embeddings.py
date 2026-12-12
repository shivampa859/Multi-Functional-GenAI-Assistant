from langchain_google_genai import GoogleGenerativeAIEmbeddings
from core.config import (
    GOOGLE_API_KEY,
    EMBEDDING_MODEL,
    validate_api_key
)
def get_embeddings():
    validate_api_key()

    embeddings = GoogleGenerativeAIEmbeddings(
        model=EMBEDDING_MODEL,
        google_api_key=GOOGLE_API_KEY
    )

    return embeddings


def generate_document_embeddings(texts):
    if not texts:
        raise ValueError("No text provided for embedding generation.")

    embeddings = get_embeddings()

    vectors = embeddings.embed_documents(texts)

    return vectors


def generate_query_embedding(query):
    if not query or not query.strip():
        raise ValueError("Query cannot be empty.")

    embeddings = get_embeddings()

    vector = embeddings.embed_query(query)

    return vector
