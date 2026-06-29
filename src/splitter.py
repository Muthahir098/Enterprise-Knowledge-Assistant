from langchain_text_splitters import RecursiveCharacterTextSplitter
from src.loader import load_documents


def split_documents():
    documents = load_documents()

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100,
        separators=["\n\n", "\n", " ", ""]
    )

    chunks = text_splitter.split_documents(documents)

    return chunks


if __name__ == "__main__":
    chunks = split_documents()

    print(f"Total Chunks: {len(chunks)}\n")

    for i, chunk in enumerate(chunks[:5]):
        print("=" * 50)
        print(f"Chunk {i+1}")
        print("Source:", chunk.metadata.get("source"))
        print("Page:", chunk.metadata.get("page"))
        print(chunk.page_content[:300])