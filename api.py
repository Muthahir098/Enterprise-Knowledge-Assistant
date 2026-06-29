from fastapi import FastAPI
from pydantic import BaseModel
from src.rag_pipeline import EnterpriseKnowledgeAssistant

app = FastAPI(title="Enterprise Knowledge Assistant API")

assistant = EnterpriseKnowledgeAssistant()


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {"message": "Enterprise Knowledge Assistant API is running."}


@app.post("/ask")
def ask_question(request: QuestionRequest):
    response = assistant.ask(request.question)

    return {
        "answer": response["answer"],
        "sources": response["sources"]
    }