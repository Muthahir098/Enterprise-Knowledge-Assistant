import os
import streamlit as st
from src.rag_pipeline import EnterpriseKnowledgeAssistant
from src.vector_store import create_vector_store

st.set_page_config(
    page_title="Enterprise Knowledge Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Enterprise Knowledge Assistant")
st.write("Upload a PDF and ask questions about its content.")

# Upload PDF
uploaded_file = st.file_uploader(
    "Upload a PDF",
    type=["pdf"]
)

if uploaded_file is not None:

    os.makedirs("data", exist_ok=True)

    file_path = os.path.join("data", uploaded_file.name)

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success(f"{uploaded_file.name} uploaded successfully!")

    if st.button("Process PDF"):

        with st.spinner("Creating Knowledge Base..."):

            create_vector_store()

        st.success("Knowledge Base Created Successfully!")

assistant = EnterpriseKnowledgeAssistant()

st.divider()

question = st.text_input("Ask a Question")

if st.button("Ask Question"):

    if question.strip() == "":
        st.warning("Please enter a question.")

    else:

        with st.spinner("Searching documents..."):

            response = assistant.ask(question)

        st.subheader("Answer")

        st.success(response["answer"])

        st.subheader("Sources")

        for source in response["sources"]:
            st.write(
                f"📄 **{source['document']}** (Page {source['page']})"
            )