from langchain_huggingface import HuggingFaceEmbeddings
from src.splitter import split_documents


def get_embedding_model():
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )


def create_embeddings():
    chunks = split_documents()
    embedding_model = get_embedding_model()

    print("Generating embeddings...")

    embeddings = embedding_model.embed_documents(
        [chunk.page_content for chunk in chunks]
    )

    print(f"Generated {len(embeddings)} embeddings.")

    return chunks, embedding_model


if __name__ == "__main__":
    create_embeddings()