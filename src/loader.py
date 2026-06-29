import os
from langchain_community.document_loaders import PyPDFLoader


def load_documents(data_folder="data"):
    documents = []

    for file in os.listdir(data_folder):
        if file.endswith(".pdf"):
            file_path = os.path.join(data_folder, file)

            loader = PyPDFLoader(file_path)
            docs = loader.load()

            documents.extend(docs)

    return documents


if __name__ == "__main__":
    docs = load_documents()

    print(f"Loaded {len(docs)} pages\n")

    for doc in docs[:3]:
        print("=" * 50)
        print("Source:", doc.metadata.get("source"))
        print("Page:", doc.metadata.get("page"))
        print(doc.page_content[:300])