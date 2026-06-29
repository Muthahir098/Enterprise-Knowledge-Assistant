import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from src.retriever import retrieve_documents

load_dotenv()


def get_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0,
        api_key=os.getenv("GROQ_API_KEY")
    )


def generate_answer(question):
    docs = retrieve_documents(question)

    context = "\n\n".join(doc.page_content for doc in docs)

    prompt = f"""
You are an Enterprise Knowledge Assistant.

Answer ONLY using the information below.

If the answer is not present, reply:
"I couldn't find this information in the provided documents."

Context:
{context}

Question:
{question}

Answer:
"""

    llm = get_llm()
    response = llm.invoke(prompt)

    sources = []

    for doc in docs:
        sources.append({
            "document": os.path.basename(doc.metadata["source"]),
            "page": doc.metadata["page"] + 1
        })

    return response.content, sources


if __name__ == "__main__":
    question = input("Ask a question: ")

    answer, sources = generate_answer(question)

    print("\nAnswer:\n")
    print(answer)

    print("\nSources:")
    for source in sources:
        print(f"{source['document']} - Page {source['page']}")