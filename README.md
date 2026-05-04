# MediCore AI — Document Assistant

RAG (Retrieval-Augmented Generation) application that answers questions about corporate documents using a local LLM. No cloud, no API keys, runs entirely on your machine.

---

## Stack

| Layer | Technology |
|---|---|
| LLM & Embeddings | Ollama + Mistral (local) |
| Vector Store | ChromaDB |
| RAG Framework | LangChain |
| API | FastAPI |
| Database | SQLite (via SQLAlchemy) |
| Frontend | Plain HTML — open in browser |

---

## Project Structure

```
GenAI_App/
├── app/
│   ├── main.py          # FastAPI app (all endpoints)
│   ├── rag.py           # RAG logic — retrieval + generation
│   ├── ingest.py        # PDF ingestion pipeline
│   ├── prompt.py        # Prompt template
│   ├── models.py        # SQLAlchemy models
│   ├── database.py      # DB connection
│   ├── config.py        # Configuration
│   ├── data/docs/       # PDF documents to index
│   └── vectorstore/     # ChromaDB (auto-generated)
├── requirements.txt
└── index.html           # Frontend — open in browser
```

---

## Setup

### 1. Prerequisites

- Python 3.10+
- [Ollama](https://ollama.com) installed and running

### 2. Pull the model

```bash
ollama pull mistral
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Ingest documents

Place your PDFs in `app/data/docs/` then run:

```bash
cd app
python ingest.py
```

This will chunk the PDFs, generate embeddings, and store them in ChromaDB. Only needs to run once (or when you add new documents).

### 5. Start the API

```bash
cd app
uvicorn main:app --reload
```

API is now running at `http://localhost:8000`.

### 6. Open the frontend

Open `index.html` in your browser. No server needed.

---

## API Endpoints

### `GET /ask`
Simple stateless query — no history saved.

```bash
curl "http://localhost:8000/ask?question=What are the parental leave policies?"
```

### `POST /chat`
Full query with conversation history saved to SQLite.

```bash
# Start a new conversation
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"question": "What was Q3 2024 revenue?"}'

# Continue the same conversation
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"conversation_id": 1, "question": "And what was the gross margin?"}'
```

### `GET /docs`
Auto-generated interactive API documentation — open in browser.

```
http://localhost:8000/docs
```

---

## Documents Included

The `data/docs/` folder contains 6 synthetic corporate documents for MediCore Health Systems:

| File | Content |
|---|---|
| `01_Employee_Handbook.pdf` | HR policies, values, benefits |
| `02_Onboarding_Guide.pdf` | 90-day plan, tools, contacts |
| `03_Q3_2024_Financial_Report.pdf` | Revenue, ARR, margins by segment |
| `04_KPI_Dashboard_FY2024.pdf` | 24 KPIs across all departments |
| `05_Product_Spec_Dx_Pro.pdf` | AI diagnostic platform spec & pricing |
| `06_Product_Roadmap_2025.pdf` | Quarterly initiatives & headcount plan |

To use your own documents, replace the PDFs in `data/docs/` and re-run `ingest.py`.

---

## Example Questions

- *What are the parental leave policies?*
- *What was Q3 2024 revenue by segment?*
- *What features does Dx Pro include?*
- *What are the Q1 2025 priorities?*
- *How long is the employee probationary period?*
- *What is the target NRR for FY2024?*

---

## Troubleshooting

**`ollama: command not found`** — Install Ollama from [ollama.com](https://ollama.com)

**`Connection refused` on `/chat`** — Make sure `uvicorn main:app --reload` is running

**Empty or bad answers** — Re-run `ingest.py` to make sure the vectorstore is populated

**Frontend shows red dot** — API is not reachable. Check the URL in the top-right input matches where your API is running

