
from core.chains import create_chain, run_chain
from core.prompt_manager import (
    get_text_summarizer_prompt
)
from rag.document_loader import load_document
from rag.text_splitter import split_documents


def get_summarization_chain():
    system_prompt, human_prompt = get_text_summarizer_prompt()

    chain = create_chain(
        system_prompt=system_prompt,
        human_prompt=human_prompt,
        temperature=0.3
    )

    return chain


def summarize_text(
    text,
    summary_type="Medium",
    language="English",
    summary_format="Paragraphs"
):
    if not text or not text.strip():
        raise ValueError("Input text cannot be empty.")

    chain = get_summarization_chain()

    result = run_chain(
        chain,
        {
            "summary_type": summary_type,
            "summary_format": summary_format,
            "language": language,
            "text": text
        }
    )

    return result


def summarize_document(
    file_path,
    summary_type="Medium",
    language="English",
    summary_format="Paragraphs"
):
    documents = load_document(file_path)

    if not documents:
        raise ValueError("No content found in the uploaded document.")

    chunks = split_documents(documents)

    if not chunks:
        raise ValueError("Unable to generate document chunks.")

    chain = get_summarization_chain()

    chunk_summaries = []

    for index, chunk in enumerate(chunks, start=1):
        summary = run_chain(
            chain,
            {
                "summary_type": "Detailed",
                "summary_format": summary_format,
                "language": language,
                "text": chunk.page_content
            }
        )

        chunk_summaries.append(
            f"Section {index}:\n{summary}"
        )

    combined_summaries = "\n\n".join(chunk_summaries)

    final_summary = run_chain(
        chain,
        {
            "summary_type": summary_type,
            "summary_format": summary_format,
            "language": language,
            "text": combined_summaries
        }
    )

    return {
        "summary": final_summary,
        "total_pages": len(documents),
        "total_chunks": len(chunks)
    }


def get_document_statistics(file_path):
    documents = load_document(file_path)

    chunks = split_documents(documents)

    total_characters = sum(
        len(document.page_content)
        for document in documents
    )

    return {
        "total_pages": len(documents),
        "total_chunks": len(chunks),
        "total_characters": total_characters
    }
