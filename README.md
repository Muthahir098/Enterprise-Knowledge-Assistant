# 🤖 Enterprise Knowledge Assistant

An AI-powered **Retrieval-Augmented Generation (RAG)** application that enables employees to ask natural language questions about internal company documents and receive accurate, context-aware answers with source citations.

---

## 📌 Overview

The Enterprise Knowledge Assistant helps organizations quickly retrieve information from internal documents such as:

- 📄 HR Policies
- 📘 Employee Handbooks
- 🛠 Technical Guides
- ❓ Customer FAQs
- 📑 Process Documents

Instead of manually searching through PDFs, users can ask questions in plain English and receive AI-generated answers grounded in the uploaded documents.

---

## ✨ Features

- 📂 PDF Document Ingestion
- 📖 Automatic Text Extraction
- ✂️ Intelligent Text Chunking
- 🧠 Semantic Search using FAISS
- 🔎 Retrieval-Augmented Generation (RAG)
- 🤖 AI-powered Question Answering (Groq LLM)
- 📑 Source Citation with Document Name & Page Number
- 💬 Streamlit Chat Interface
- ⚡ FastAPI REST API
- 📚 Interactive Swagger Documentation
- 🚫 Hallucination Reduction using Context Retrieval

---

## 🏗️ Architecture

```
                User Question
                      │
                      ▼
             Streamlit / FastAPI
                      │
                      ▼
               RAG Pipeline
                      │
      ┌───────────────┴───────────────┐
      ▼                               ▼
 FAISS Vector Store           Groq LLM (Llama)
      ▲                               ▲
      │                               │
 Sentence Transformers         Retrieved Context
      ▲
      │
 PDF Loader → Text Chunking → Embeddings
```

---

## 🛠️ Tech Stack

| Category | Technology |
|----------|------------|
| Language | Python |
| Frontend | Streamlit |
| Backend | FastAPI |
| LLM | Groq (Llama Model) |
| Framework | LangChain |
| Embeddings | Sentence Transformers |
| Vector Database | FAISS |
| PDF Processing | PyMuPDF |
| API Docs | Swagger UI |

---

## 📂 Project Structure

```
Enterprise-Knowledge-Assistant/
│
├── app.py
├── api.py
├── requirements.txt
├── README.md
│
├── data/
├── faiss_index/
│
└── src/
    ├── loader.py
    ├── splitter.py
    ├── embeddings.py
    ├── vector_store.py
    ├── retriever.py
    ├── llm.py
    └── rag_pipeline.py
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone <your-github-repository-url>
cd Enterprise-Knowledge-Assistant
```

Create a virtual environment

```bash
python -m venv venv
```

Activate it

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root.

```
GROQ_API_KEY=your_groq_api_key
```

---

## ▶️ Running the Application

### Streamlit

```bash
streamlit run app.py
```

Application URL

```
http://localhost:8501
```

---

### FastAPI

```bash
uvicorn api:app --reload
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```

---

## 💬 Example Questions

- What is the employee leave policy?
- How many paid leaves are provided?
- What are the office working hours?
- Is work from home allowed?
- Summarize the HR Policy.
- What benefits are available for employees?

---

## 📊 RAG Workflow

1. Load PDF documents
2. Extract text
3. Split text into chunks
4. Generate embeddings
5. Store vectors in FAISS
6. Retrieve relevant chunks
7. Send context to the LLM
8. Generate an answer with source citations

---

## 🚀 Future Improvements

- Hybrid Search (BM25 + Semantic Search)
- Conversation Memory
- Authentication & User Management
- Multi-document Reasoning
- Feedback Collection
- Re-ranking
- Cloud Deployment (AWS/Azure/GCP)
- Support for DOCX, TXT & HTML

---

## 📸 Demo

Include:

- Streamlit UI screenshots
- Swagger API screenshots
- Demo video link

---

## 👨‍💻 Author

**MUTHAHIR KHAN**

AI & Machine Learning Engineer

GitHub: https://github.com/your-username

LinkedIn: https://linkedin.com/in/your-profile

---

## 📄 License

This project is developed for educational and assessment purposes.