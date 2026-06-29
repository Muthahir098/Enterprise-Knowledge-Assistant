from src.vector_store import load_vector_store


def retrieve_documents(query, k=4):
    vector_store = load_vector_store()

    results = vector_store.similarity_search(
        query=query,
        k=k
    )

    return results


if __name__ == "__main__":
    question = input("Enter your question: ")

    docs = retrieve_documents(question)

    print("\nTop Relevant Results:\n")

    for i, doc in enumerate(docs, start=1):
        print("=" * 60)
        print(f"Result {i}")
        print(f"Source : {doc.metadata.get('source')}")
        print(f"Page   : {doc.metadata.get('page')}")
        print("\nContent:\n")
        print(doc.page_content)
        print()