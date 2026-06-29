import os
from langchain_community.vectorstores import FAISS
from src.embeddings import create_embeddings, get_embedding_model

INDEX_PATH = "faiss_index"


def create_vector_store():
    chunks, embedding_model = create_embeddings()

    print("Creating FAISS vector store...")

    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=embedding_model
    )

    os.makedirs(INDEX_PATH, exist_ok=True)
    vector_store.save_local(INDEX_PATH)

    print("✅ Vector store created successfully!")

    return vector_store


def load_vector_store():
    embedding_model = get_embedding_model()

    return FAISS.load_local(
        INDEX_PATH,
        embedding_model,
        allow_dangerous_deserialization=True
    )


if __name__ == "__main__":
    create_vector_store()