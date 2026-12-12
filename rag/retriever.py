from rag.vector_store import (
    load_vector_store,
    search_similar_documents
)


def get_retriever(vector_store, search_type="similarity", k=4):
    if vector_store is None:
        raise ValueError("Vector store is not initialized.")

    retriever = vector_store.as_retriever(
        search_type=search_type,
        search_kwargs={"k": k}
    )

    return retriever


def retrieve_documents(retriever, query):
    if retriever is None:
        raise ValueError("Retriever is not initialized.")

    if not query or not query.strip():
        raise ValueError("Query cannot be empty.")

    documents = retriever.invoke(query)

    return documents


def retrieve_from_saved_store(query, k=4):
    vector_store = load_vector_store()

    documents = search_similar_documents(
        vector_store=vector_store,
        query=query,
        k=k
    )

    return documents


def format_retrieved_documents(documents):
    if not documents:
        return ""

    formatted_context = []

    for index, document in enumerate(documents, start=1):
        source = document.metadata.get("source", "Unknown source")
        page = document.metadata.get("page", "Unknown page")

        formatted_context.append(
            f"Document {index}\n"
            f"Source: {source}\n"
            f"Page: {page}\n"
            f"Content: {document.page_content}"
        )

    return "\n\n".join(formatted_context)
