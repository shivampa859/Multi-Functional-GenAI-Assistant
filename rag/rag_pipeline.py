from rag.document_loader import load_document
from rag.text_splitter import split_documents
from rag.vector_store import (
    create_vector_store,
    save_vector_store,
    load_vector_store
)
from rag.retriever import (
    get_retriever,
    retrieve_documents,
    format_retrieved_documents
)

from core.chains import create_chain, run_chain
from core.prompt_manager import (
    TEXT_SUMMARIZER_SYSTEM_PROMPT,
    TEXT_SUMMARIZER_HUMAN_PROMPT
)


def process_document(file_path):
    documents = load_document(file_path)

    chunks = split_documents(documents)

    if not chunks:
        raise ValueError("No text chunks generated from the document.")

    vector_store = create_vector_store(chunks)

    save_vector_store(vector_store)

    return {
        "documents": documents,
        "chunks": chunks,
        "vector_store": vector_store
    }


def generate_document_summary(
    vector_store,
    summary_type="Detailed"
):
    retriever = get_retriever(
        vector_store=vector_store,
        search_type="similarity",
        k=4
    )

    query = "Find the main topics, important information, findings and conclusions of this document."

    documents = retrieve_documents(
        retriever=retriever,
        query=query
    )

    context = format_retrieved_documents(documents)

    chain = create_chain(
        system_prompt=TEXT_SUMMARIZER_SYSTEM_PROMPT,
        human_prompt=TEXT_SUMMARIZER_HUMAN_PROMPT
    )

    result = run_chain(
        chain,
        {
            "summary_type": summary_type,
            "text": context
        }
    )

    return {
        "summary": result,
        "retrieved_documents": documents
    }


def retrieve_document_context(
    vector_store,
    query,
    k=4
):
    retriever = get_retriever(
        vector_store=vector_store,
        search_type="similarity",
        k=k
    )

    documents = retrieve_documents(
        retriever=retriever,
        query=query
    )

    context = format_retrieved_documents(documents)

    return {
        "context": context,
        "documents": documents
    }


def summarize_uploaded_document(
    file_path,
    summary_type="Detailed"
):
    result = process_document(file_path)

    summary_result = generate_document_summary(
        vector_store=result["vector_store"],
        summary_type=summary_type
    )

    return {
        "summary": summary_result["summary"],
        "total_pages": len(result["documents"]),
        "total_chunks": len(result["chunks"]),
        "retrieved_documents": summary_result["retrieved_documents"]
    }


def load_existing_document_store():
    vector_store = load_vector_store()

    return vector_store
