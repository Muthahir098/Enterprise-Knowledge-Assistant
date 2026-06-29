from src.llm import generate_answer


class EnterpriseKnowledgeAssistant:

    def ask(self, question):
        answer, sources = generate_answer(question)

        return {
            "question": question,
            "answer": answer,
            "sources": sources
        }


if __name__ == "__main__":

    assistant = EnterpriseKnowledgeAssistant()

    while True:

        question = input("\nAsk a question (type 'exit' to quit): ")

        if question.lower() == "exit":
            break

        response = assistant.ask(question)

        print("\nAnswer:\n")
        print(response["answer"])

        print("\nSources:")

        for source in response["sources"]:
            print(f"{source['document']} (Page {source['page']})")