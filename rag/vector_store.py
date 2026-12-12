import os

from langchain_community.vectorstores import FAISS

from rag.embeddings import get_embeddings
from core.config import VECTOR_DB_PATH


def create_vector_store(chunks):
    if not chunks:
        raise ValueError("No document chunks provided.")

    embeddings = get_embeddings()

    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings
    )

    return vector_store


def save_vector_store(vector_store, path=VECTOR_DB_PATH):
    if vector_store is None:
        raise ValueError("Vector store cannot be empty.")

    os.makedirs(path, exist_ok=True)

    vector_store.save_local(path)


def load_vector_store(path=VECTOR_DB_PATH):
    if not os.path.exists(path):
        raise FileNotFoundError(
            f"Vector database not found at: {path}"
        )

    index_file = os.path.join(path, "index.faiss")

    if not os.path.exists(index_file):
        raise FileNotFoundError(
            f"FAISS index not found at: {index_file}"
        )

    embeddings = get_embeddings()

    vector_store = FAISS.load_local(
        folder_path=path,
        embeddings=embeddings,
        allow_dangerous_deserialization=False
    )

    return vector_store


def search_similar_documents(vector_store, query, k=4):
    if vector_store is None:
        raise ValueError("Vector store is not initialized.")

    if not query or not query.strip():
        raise ValueError("Search query cannot be empty.")

    results = vector_store.similarity_search(
        query=query,
        k=k
    )

    return results
