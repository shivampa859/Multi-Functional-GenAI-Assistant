import streamlit as st
import os

from modules.text_summarizer.summarizer import (
    summarize_text,
    summarize_document,
    get_document_statistics
)
from modules.text_summarizer.document_processor import (
    save_uploaded_document,
    delete_uploaded_document
)


st.title("Text Summarizer")

st.sidebar.header("Summarizer Settings")

language = st.sidebar.selectbox(
    "Output Language",
    [
        "English",
        "Hindi",
        "Spanish",
        "French",
        "German",
        "Arabic",
        "Chinese",
        "Japanese",
        "Portuguese"
    ],
    index=0
)

summary_type = st.sidebar.selectbox(
    "Summary Length",
    ["Short", "Medium", "Detailed"],
    index=1
)

summary_format = st.sidebar.selectbox(
    "Summary Format",
    ["Paragraphs", "Bullet Points", "Key Takeaways"],
    index=0
)

input_type = st.radio(
    "Choose input type",
    ["Enter Text", "Upload Document"],
    horizontal=True
)

if input_type == "Enter Text":
    input_text = st.text_area(
        "Enter text to summarize",
        height=250,
        placeholder="Paste your text here..."
    )

    if st.button("Generate Summary", type="primary"):
        if not input_text.strip():
            st.error("Please enter some text.")
        else:
            try:
                with st.spinner("Generating summary..."):
                    summary = summarize_text(
                        text=input_text,
                        summary_type=summary_type,
                        language=language,
                        summary_format=summary_format
                    )

                st.subheader("Generated Summary")
                st.write(summary)

                st.download_button(
                    label="Download Summary",
                    data=summary,
                    file_name=f"text_summary_{language.lower()}.txt",
                    mime="text/plain"
                )

            except Exception as error:
                st.error(f"Unable to generate summary: {error}")


else:
    uploaded_file = st.file_uploader(
        "Upload your document",
        type=["pdf", "docx", "txt"]
    )

    if uploaded_file is not None:
        st.write(f"Uploaded file: {uploaded_file.name}")

        if st.button("Generate Summary", type="primary"):
            file_path = None

            try:
                with st.spinner("Processing document and generating summary..."):
                    file_path = save_uploaded_document(uploaded_file)

                    statistics = get_document_statistics(file_path)

                    result = summarize_document(
                        file_path=file_path,
                        summary_type=summary_type,
                        language=language,
                        summary_format=summary_format
                    )

                st.subheader("Document Statistics")

                col1, col2, col3 = st.columns(3)

                col1.metric("Pages", statistics["total_pages"])
                col2.metric("Chunks", statistics["total_chunks"])
                col3.metric(
                    "Characters",
                    f"{statistics['total_characters']:,}"
                )

                st.subheader("Generated Summary")
                st.write(result["summary"])

                st.download_button(
                    label="Download Summary",
                    data=result["summary"],
                    file_name=f"document_summary_{language.lower()}.txt",
                    mime="text/plain"
                )

            except Exception as error:
                st.error(f"Unable to process document: {error}")

            finally:
                if file_path and os.path.exists(file_path):
                    delete_uploaded_document(file_path)
