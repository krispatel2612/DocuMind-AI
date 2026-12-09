
import streamlit as st

from config.settings import APP_NAME, APP_VERSION
from core.document_loader import load_document
from core.text_splitter import split_documents
from core.vector_store import add_documents, list_stored_documents
from core.rag_pipeline import ask_question


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title=APP_NAME,
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded",
)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "summary" not in st.session_state:
    st.session_state.summary = None


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown(
    """
    <style>
    .main-title {
        font-size: 2.5rem;
        font-weight: 750;
        margin-bottom: 0;
    }

    .subtitle {
        color: #888888;
        font-size: 1rem;
        margin-bottom: 1.5rem;
    }

    .stChatMessage {
        border-radius: 12px;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    f'<div class="main-title">📚 {APP_NAME}</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="subtitle">'
    'Your intelligent AI-powered document research assistant.'
    '</div>',
    unsafe_allow_html=True,
)

st.divider()


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.title("⚙️ Workspace")

    st.subheader("Upload Documents")

    uploaded_files = st.file_uploader(
        "Choose your documents",
        type=["pdf", "docx", "txt"],
        accept_multiple_files=True,
        help="Upload PDF, Word or text documents.",
    )

    if st.button(
        "Process Documents",
        use_container_width=True,
        disabled=not uploaded_files,
    ):

        successful_files = 0

        progress = st.progress(0)
        status = st.empty()

        for index, uploaded_file in enumerate(uploaded_files):

            try:
                status.write(
                    f"Processing: {uploaded_file.name}"
                )

                # Extract document content
                documents = load_document(
                    file_name=uploaded_file.name,
                    file_bytes=uploaded_file.getvalue(),
                )

                # Split document into chunks
                chunks = split_documents(documents)

                # Store embeddings
                add_documents(
                    chunks,
                    replace_existing=True,
                )

                successful_files += 1

            except Exception as error:
                st.error(
                    f"Could not process {uploaded_file.name}: {error}"
                )

            progress.progress(
                (index + 1) / len(uploaded_files)
            )

        status.empty()

        if successful_files:
            st.success(
                f"Successfully processed {successful_files} document(s)."
            )

        st.rerun()

    st.divider()

    # Document selection
    st.subheader("Your Documents")

    try:
        stored_documents = list_stored_documents()
    except Exception as error:
        stored_documents = []
        st.error(f"Could not load document list: {error}")

    if stored_documents:

        document_options = ["All documents"] + stored_documents

        selected_source = st.selectbox(
            "Select a document",
            options=document_options,
            key="selected_source",
        )

        st.caption(
            f"{len(stored_documents)} document(s) stored"
        )

    else:

        selected_source = "All documents"

        st.info(
            "No documents uploaded yet. Upload a document to get started."
        )

    st.divider()

    # Chat controls
    st.subheader("Chat Controls")

    if st.button(
        "Clear Chat History",
        use_container_width=True,
    ):
        st.session_state.messages = []
        st.session_state.summary = None
        st.rerun()

    st.divider()

    st.caption(
        f"{APP_NAME} v{APP_VERSION}"
    )


# --------------------------------------------------
# MAIN CONTENT
# --------------------------------------------------

if not stored_documents:

    st.info(
        "👈 Upload and process documents from the sidebar "
        "to start chatting with your files."
    )

    st.markdown("### What you can do with DocuMind AI")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 📄")
        st.markdown("**Upload documents**")
        st.caption(
            "Upload PDF, DOCX and TXT files."
        )

    with col2:
        st.markdown("### 💬")
        st.markdown("**Ask questions**")
        st.caption(
            "Get answers based on your documents."
        )

    with col3:
        st.markdown("### 🔍")
        st.markdown("**Source citations**")
        st.caption(
            "Find the documents and pages supporting answers."
        )


else:

    # --------------------------------------------------
    # DOCUMENT SUMMARY
    # --------------------------------------------------

    st.subheader("Document Assistant")

    summary_col, chat_col = st.columns([1, 1])

    with summary_col:

        if selected_source != "All documents":

            if st.button(
                "✨ Summarize Selected Document",
                use_container_width=True,
            ):

                with st.spinner("Generating document summary..."):

                    try:
                        result = ask_question(
                            query=(
                                "Provide a detailed summary of the "
                                "main subject, important sections, "
                                "key facts and conclusions in this document."
                            ),
                            k=10,
                            source=selected_source,
                        )

                        st.session_state.summary = {
                            "source": selected_source,
                            "answer": result["answer"],
                            "sources": result["sources"],
                        }

                    except Exception as error:
                        st.error(
                            f"Summary generation failed: {error}"
                        )

    if st.session_state.summary:

        if st.session_state.summary["source"] == selected_source:

            with st.expander(
                "📋 AI Document Summary",
                expanded=True,
            ):

                st.markdown(
                    st.session_state.summary["answer"]
                )

                st.caption("Summary sources:")

                for source in st.session_state.summary["sources"]:

                    citation = source["source"]

                    if source["page"] is not None:
                        citation += f" — Page {source['page']}"

                    st.write(f"• {citation}")

    st.divider()

    # --------------------------------------------------
    # CHAT HISTORY DISPLAY
    # --------------------------------------------------

    st.subheader("💬 Chat with Your Documents")

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            if message["role"] == "assistant":

                sources = message.get("sources", [])

                if sources:

                    with st.expander("📚 View Sources"):

                        for source in sources:

                            citation = source["source"]

                            if source["page"] is not None:
                                citation += (
                                    f" — Page {source['page']}"
                                )

                            st.markdown(f"- **{citation}**")

    # --------------------------------------------------
    # USER INPUT
    # --------------------------------------------------

    user_question = st.chat_input(
        "Ask a question about your documents..."
    )

    if user_question:

        # Display user question
        st.session_state.messages.append(
            {
                "role": "user",
                "content": user_question,
            }
        )

        with st.chat_message("user"):
            st.markdown(user_question)

        # Generate AI answer
        with st.chat_message("assistant"):

            with st.spinner("Searching documents and generating answer..."):

                try:

                    source_filter = (
                        None
                        if selected_source == "All documents"
                        else selected_source
                    )

                    result = ask_question(
                        query=user_question,
                        source=source_filter,
                    )

                    answer = result["answer"]
                    sources = result["sources"]

                    st.markdown(answer)

                    if sources:

                        with st.expander("📚 View Sources"):

                            for source in sources:

                                citation = source["source"]

                                if source["page"] is not None:
                                    citation += (
                                        f" — Page {source['page']}"
                                    )

                                st.markdown(f"- **{citation}**")

                    st.session_state.messages.append(
                        {
                            "role": "assistant",
                            "content": answer,
                            "sources": sources,
                        }
                    )

                except Exception as error:

                    error_message = (
                        f"Sorry, something went wrong: {error}"
                    )

                    st.error(error_message)

                    st.session_state.messages.append(
                        {
                            "role": "assistant",
                            "content": error_message,
                            "sources": [],
                        }
                    )
