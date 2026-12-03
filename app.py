import re

import streamlit as st

from document_reader import extract_text
from summarizer import summarize


MAX_FILE_SIZE = 25 * 1024 * 1024


st.set_page_config(
    page_title="Document Summarizer",
    page_icon="📄",
    layout="centered",
)

st.markdown(
    """
    <style>
    .stApp { background: #f5f7fb; }
    .block-container { max-width: 880px; padding-top: 3rem; padding-bottom: 4rem; }
    .hero { padding: 1.5rem 0 1rem; }
    .hero h1 { color: #17233c; letter-spacing: -0.04em; font-size: 2.7rem; }
    .hero p { color: #5b6880; font-size: 1.08rem; }
    .stButton > button { border-radius: 10px; font-weight: 600; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero">
      <h1>Document Summarizer</h1>
      <p>Turn lengthy documents into clear, concise takeaways — free, with no paid AI API.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.caption(
    "Uploaded files are processed by this app's server for your session; "
    "the app does not send them to an AI service or save them."
)

with st.sidebar:
    st.header("Summary settings")
    summary_percent = st.slider(
        "Summary length",
        min_value=10,
        max_value=40,
        value=25,
        step=5,
        format="%d%% of sentences",
    )
    st.divider()
    st.caption("Supported formats: PDF, DOCX, TXT · Maximum file size: 25 MB")

uploaded_file = st.file_uploader(
    "Choose a document",
    type=["pdf", "docx", "txt"],
    help="Upload a PDF, Word document, or plain-text file.",
)

if uploaded_file is None:
    st.info("Upload a document to get started.")
else:
    file_bytes = uploaded_file.getvalue()
    if len(file_bytes) > MAX_FILE_SIZE:
        st.error("This file is larger than 25 MB. Choose a smaller document.")
    else:
        try:
            document_text = extract_text(uploaded_file.name, file_bytes)
        except (ValueError, UnicodeDecodeError) as error:
            st.error(f"Could not read this document: {error}")
        else:
            document_text = re.sub(r"\s+", " ", document_text).strip()
            if not document_text:
                st.warning("No readable text was found. Scanned PDFs need OCR before they can be summarized.")
            else:
                summary = summarize(document_text, summary_percent)
                word_count = len(document_text.split())
                summary_word_count = len(summary.split())

                st.markdown("### Your summary")
                st.write(summary)
                st.caption(
                    f"{word_count:,} words in document · "
                    f"{summary_word_count:,} words in summary"
                )
                st.download_button(
                    "Download summary",
                    data=summary,
                    file_name=f"{uploaded_file.name.rsplit('.', 1)[0]}-summary.txt",
                    mime="text/plain",
                )
