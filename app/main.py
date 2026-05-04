from fastapi import FastAPI, Depends, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Conversation, ConversationMessage, SearchLog
from rag import ask_rag, ask_rag_full

app = FastAPI(title="GenAI RAG App")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    conversation_id: int | None = None
    question: str


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"status": "ok", "message": "GenAI App funcionando"}


@app.get("/ask")
def ask(question: str = Query(..., description="Pregunta del usuario")):
    """Simple stateless endpoint — returns only the answer."""
    answer = ask_rag(question)
    return {"answer": answer}


@app.post("/chat")
def chat(request: ChatRequest, db: Session = Depends(get_db)):
    """Full endpoint with conversation history and search logs."""
    user_msg = request.question

    # 1. Run RAG
    answer, retrieved_docs, scores = ask_rag_full(user_msg)

    # 2. Create conversation if needed
    if request.conversation_id is None:
        conversation = Conversation(title=user_msg[:40])
        db.add(conversation)
        db.commit()
        db.refresh(conversation)
    else:
        conversation = db.query(Conversation).filter_by(id=request.conversation_id).first()
        if conversation is None:
            conversation = Conversation(title=user_msg[:40])
            db.add(conversation)
            db.commit()
            db.refresh(conversation)

    # 3. Save user message
    db.add(ConversationMessage(
        conversation_id=conversation.id,
        role="user",
        content=user_msg
    ))

    # 4. Save search log
    db.add(SearchLog(
        user_query=user_msg,
        retrieved_chunks=[doc.page_content for doc in retrieved_docs],
        similarity_scores=scores
    ))

    # 5. Save assistant response
    db.add(ConversationMessage(
        conversation_id=conversation.id,
        role="assistant",
        content=answer
    ))

    db.commit()

    return {
        "conversation_id": conversation.id,
        "answer": answer,
        "context": [doc.page_content for doc in retrieved_docs]
    }


# Run with: uvicorn main:app --reload
