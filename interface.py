import pandas as pd
import plotly.express as px
import streamlit as st

from frontend.styles import load_css

from backend.document_processor import extract_text
from backend.retrieval import retrieve_documents
from backend.ai_engine import generate_answer
from backend.memory import load_documents, save_documents


# ==========================================
# NAVIGATION CALLBACK
# ==========================================

def navigate_to(page):
    st.session_state.navigation_radio = page


# ==========================================
# DATA VISUALIZATION FUNCTION
# ==========================================

def show_document_visualizations():

    documents = st.session_state.documents

    if not documents:
        st.info("Upload documents to view analytics.")
        return

    data = []

    for doc in documents:

        name = doc.get("name", "Unknown")
        content = doc.get("content", "")

        word_count = len(content.split())

        file_type = (
            name.split(".")[-1].upper()
            if "." in name else "UNKNOWN"
        )

        data.append({
            "Document": name,
            "Word Count": word_count,
            "File Type": file_type
        })

    df = pd.DataFrame(data)

    # CHART 1: WORD DISTRIBUTION

    st.subheader("📊 Document Word Distribution")

    fig1 = px.bar(
        df,
        x="Document",
        y="Word Count",
        color="Word Count",
        text="Word Count",
        title="Words Across Uploaded Documents",
        template="plotly_dark",
        color_continuous_scale="Purples"
    )

    fig1.update_layout(
        xaxis_title="Documents",
        yaxis_title="Number of Words",
        showlegend=False,
        xaxis_tickangle=-30
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

    # CHART 2: FILE TYPE DISTRIBUTION

    st.subheader("🥧 Document Format Distribution")

    file_counts = (
        df["File Type"]
        .value_counts()
        .reset_index()
    )

    file_counts.columns = ["File Type", "Count"]

    fig2 = px.pie(
        file_counts,
        names="File Type",
        values="Count",
        title="Uploaded File Formats",
        hole=0.5,
        template="plotly_dark"
    )

    fig2.update_traces(
        textposition="inside",
        textinfo="percent+label"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    # CHART 3: ANALYTICS TABLE

    st.subheader("📋 Detailed Document Analytics")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )


# ==========================================
# MAIN INTERFACE
# ==========================================

def display_interface():

    # LOAD CSS

    load_css()

    # ==========================================
    # SESSION STORAGE
    # ==========================================

    if "documents" not in st.session_state:

        try:
            st.session_state.documents = load_documents() or []

        except Exception as e:
            st.error(f"Unable to load documents: {str(e)}")
            st.session_state.documents = []

    if "query_count" not in st.session_state:
        st.session_state.query_count = 0

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    if "navigation_radio" not in st.session_state:
        st.session_state.navigation_radio = "Dashboard"

    # ==========================================
    # SIDEBAR NAVIGATION
    # ==========================================

    st.sidebar.markdown(
        "<h1 style='color:#a78bfa;'>🧠 ECHOMIND</h1>",
        unsafe_allow_html=True
    )

    st.sidebar.caption("BEYOND KNOWLEDGE")

    menu_options = [
        "Dashboard",
        "Upload Documents",
        "Ask AI",
        "Knowledge Base"
    ]

    menu = st.sidebar.radio(
        "NAVIGATION",
        menu_options,
        key="navigation_radio"
    )

    st.sidebar.divider()

    st.sidebar.caption("Powered by Generative AI")

    # ==========================================
    # DASHBOARD
    # ==========================================

    if menu == "Dashboard":

        st.markdown("""
        <div class="hero-title">🧠 ECHOMIND</div>

        <div class="hero-subtitle">
            BEYOND KNOWLEDGE • POWERED BY GENERATIVE AI
        </div>

        <h2>Welcome to your Knowledge Space.</h2>

        <p style="color:#a5afd1;">
            Your intelligent workspace for document analysis,
            knowledge discovery and AI-powered conversations.
        </p>
        """, unsafe_allow_html=True)

        st.divider()

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "📚 Total Documents",
                len(st.session_state.documents)
            )

        with col2:
            st.metric(
                "💬 Questions Asked",
                st.session_state.query_count
            )

        with col3:
            st.metric(
                "🧠 AI Status",
                "Active"
            )

        st.divider()

        st.subheader("📈 Knowledge Analytics")

        show_document_visualizations()

        st.divider()

        st.subheader("Your Knowledge Workspace")

        st.write(
            "Choose a workspace to explore ECHOMIND."
        )

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("""
            <div class="custom-card">
                <h3>📁 Document Management</h3>
                <p>Upload and process your documents.</p>
            </div>
            """, unsafe_allow_html=True)

            st.button(
                "Open Document Upload →",
                key="open_upload",
                use_container_width=True,
                on_click=navigate_to,
                args=("Upload Documents",)
            )

            st.markdown("""
            <div class="custom-card">
                <h3>🔍 Semantic Search</h3>
                <p>Discover relevant information from your files.</p>
            </div>
            """, unsafe_allow_html=True)

            st.button(
                "Explore AI Search →",
                key="open_search",
                use_container_width=True,
                on_click=navigate_to,
                args=("Ask AI",)
            )

            st.markdown("""
            <div class="custom-card">
                <h3>📚 Knowledge Library</h3>
                <p>Access and manage stored documents.</p>
            </div>
            """, unsafe_allow_html=True)

            st.button(
                "Open Knowledge Base →",
                key="open_library",
                use_container_width=True,
                on_click=navigate_to,
                args=("Knowledge Base",)
            )

        with col2:

            st.markdown("""
            <div class="custom-card">
                <h3>🤖 Gemini AI</h3>
                <p>Generate intelligent answers using AI.</p>
            </div>
            """, unsafe_allow_html=True)

            st.button(
                "Start AI Assistant →",
                key="open_ai",
                use_container_width=True,
                on_click=navigate_to,
                args=("Ask AI",)
            )

            st.markdown("""
            <div class="custom-card">
                <h3>💬 Conversational Memory</h3>
                <p>Continue your conversations with AI.</p>
            </div>
            """, unsafe_allow_html=True)

            st.button(
                "Continue Conversation →",
                key="open_chat",
                use_container_width=True,
                on_click=navigate_to,
                args=("Ask AI",)
            )

            st.markdown("""
            <div class="custom-card">
                <h3>⚡ Smart Knowledge Discovery</h3>
                <p>Explore information from uploaded documents.</p>
            </div>
            """, unsafe_allow_html=True)

            st.button(
                "Explore Knowledge →",
                key="open_knowledge",
                use_container_width=True,
                on_click=navigate_to,
                args=("Knowledge Base",)
            )

    # ==========================================
    # DOCUMENT UPLOAD
    # ==========================================

    elif menu == "Upload Documents":

        st.markdown(
            '<div class="hero-title">📁 Upload Documents</div>',
            unsafe_allow_html=True
        )

        st.write(
            "Upload PDF, TXT or DOCX documents "
            "to build your knowledge library."
        )

        uploaded_files = st.file_uploader(
            "Choose your documents",
            type=["pdf", "txt", "docx"],
            accept_multiple_files=True
        )

        if st.button("⚡ Process Documents"):

            if uploaded_files:

                added = 0

                for file in uploaded_files:

                    existing = any(
                        doc.get("name") == file.name
                        for doc in st.session_state.documents
                    )

                    if existing:
                        st.warning(
                            f"{file.name} already exists."
                        )
                        continue

                    try:

                        file.seek(0)

                        extracted_text = extract_text(file)

                        if (
                            not extracted_text
                            or not extracted_text.strip()
                        ):

                            st.warning(
                                f"No readable text found in {file.name}."
                            )
                            continue

                        document = {
                            "name": file.name,
                            "content": extracted_text
                        }

                        st.session_state.documents.append(document)

                        added += 1

                        st.success(
                            f"Successfully processed: {file.name}"
                        )

                    except Exception as e:

                        st.error(
                            f"Error processing {file.name}: {str(e)}"
                        )

                if added > 0:

                    try:

                        save_documents(
                            st.session_state.documents
                        )

                        st.success(
                            f"🎉 {added} document(s) added successfully!"
                        )

                        st.rerun()

                    except Exception as e:

                        st.error(
                            f"Unable to save documents: {str(e)}"
                        )

            else:

                st.warning(
                    "Please upload a document first."
                )

    # ==========================================
    # ASK AI
    # ==========================================

    elif menu == "Ask AI":

        st.markdown(
            '<div class="hero-title">💬 ECHOMIND AI</div>',
            unsafe_allow_html=True
        )

        st.caption(
            "Ask questions and explore your knowledge base."
        )

        if not st.session_state.documents:

            st.warning(
                "Please upload documents before starting a conversation."
            )

        else:

            if st.button("🗑️ Clear Conversation"):

                st.session_state.chat_history = []

                st.rerun()

            st.divider()

            for message in st.session_state.chat_history:

                with st.chat_message(message["role"]):
                    st.write(message["content"])

            question = st.chat_input(
                "Ask something about your documents..."
            )

            if question:

                st.session_state.chat_history.append({
                    "role": "user",
                    "content": question
                })

                with st.chat_message("user"):
                    st.write(question)

                try:

                    with st.spinner("🔍 Searching documents..."):

                        results = retrieve_documents(
                            question,
                            st.session_state.documents
                        )

                    if results:

                        context = "\n\n".join(
                            [
                                f"DOCUMENT: {doc['name']}\n"
                                f"CONTENT: {doc['content']}"
                                for doc in results
                            ]
                        )

                    else:

                        context = (
                            "No matching document content was found. "
                            "Do not invent information from documents."
                        )

                    with st.chat_message("assistant"):

                        with st.spinner(
                            "🤖 ECHOMIND is thinking..."
                        ):

                            answer = generate_answer(
                                question,
                                context,
                                st.session_state.chat_history[:-1]
                            )

                        st.write(answer)

                        if results:

                            source_names = list(
                                dict.fromkeys(
                                    doc["name"]
                                    for doc in results
                                )
                            )

                            st.caption(
                                "📚 Sources: "
                                + ", ".join(source_names)
                            )

                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": answer
                    })

                    st.session_state.query_count += 1

                except Exception as e:

                    st.error(
                        "Unable to generate an AI response."
                    )

                    st.exception(e)

                    # Remove the failed user message
                    if (
                        st.session_state.chat_history
                        and st.session_state.chat_history[-1]["role"] == "user"
                    ):
                        st.session_state.chat_history.pop()

    # ==========================================
    # KNOWLEDGE BASE
    # ==========================================

    elif menu == "Knowledge Base":

        st.markdown(
            '<div class="hero-title">📚 Knowledge Library</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<p style="color:#a5afd1;">'
            'Explore and manage your stored documents.'
            '</p>',
            unsafe_allow_html=True
        )

        st.divider()

        if st.session_state.documents:

            total_documents = len(
                st.session_state.documents
            )

            total_words = sum(
                len(doc.get("content", "").split())
                for doc in st.session_state.documents
            )

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "📄 Total Documents",
                    total_documents
                )

            with col2:
                st.metric(
                    "📝 Total Words",
                    total_words
                )

            st.divider()

            st.subheader("📊 Library Insights")

            show_document_visualizations()

            st.divider()

            # DELETE ALL DOCUMENTS

            st.subheader("🗑️ Manage Documents")

            with st.expander(
                "Delete All Uploaded Documents"
            ):

                st.warning(
                    "This action will permanently clear all "
                    "documents from your stored knowledge library."
                )

                confirm_delete = st.checkbox(
                    "I confirm that I want to delete all documents.",
                    key="confirm_delete_all"
                )

                if st.button(
                    "🗑️ Delete All Documents",
                    type="primary",
                    use_container_width=True,
                    disabled=not confirm_delete
                ):

                    try:

                        save_documents([])

                        st.session_state.documents = []

                        st.session_state.chat_history = []

                        st.success(
                            "All documents deleted successfully!"
                        )

                        st.rerun()

                    except Exception as e:

                        st.error(
                            f"Unable to delete documents: {str(e)}"
                        )

            st.divider()

            # INDIVIDUAL DOCUMENT MANAGEMENT

            st.subheader("Your Uploaded Documents")

            for index, doc in enumerate(
                st.session_state.documents
            ):

                with st.container():

                    word_count = len(
                        doc.get("content", "").split()
                    )

                    st.markdown(
                        f"""
                        <div class="custom-card">
                            <h3>📄 {doc['name']}</h3>
                            <p>Document {index + 1}</p>
                            <p>Words: {word_count}</p>
                            <p style="color:#a78bfa;">
                                ● Successfully Stored
                            </p>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    with st.expander(
                        "View Document Content"
                    ):

                        st.write(
                            doc.get("content", "")[:3000]
                        )

                    if st.button(
                        "🗑️ Delete Document",
                        key=f"delete_document_{index}"
                    ):

                        try:

                            updated_documents = (
                                st.session_state.documents.copy()
                            )

                            deleted_doc = updated_documents.pop(index)

                            save_documents(updated_documents)

                            st.session_state.documents = updated_documents

                            st.success(
                                f"{deleted_doc['name']} deleted successfully!"
                            )

                            st.rerun()

                        except Exception as e:

                            st.error(
                                f"Unable to delete document: {str(e)}"
                            )

        else:

            st.info(
                "Your knowledge library is currently empty."
            )

            st.markdown("""
            <div class="custom-card">
                <h3>🧠 Build Your Knowledge Space</h3>
                <p>
                    Upload PDF, DOCX or TXT files and let
                    ECHOMIND organize your information.
                </p>
            </div>
            """, unsafe_allow_html=True)
