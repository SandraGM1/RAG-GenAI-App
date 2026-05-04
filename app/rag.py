from langchain_ollama import OllamaLLM, OllamaEmbeddings
from langchain_chroma import Chroma
from prompt import prompt

DB_PATH = "vectorstore/chroma"

# 1. Embeddings
embeddings = OllamaEmbeddings(model="mistral")

# 2. Vectorstore
vectorstore = Chroma(
    persist_directory=DB_PATH,
    embedding_function=embeddings
)

# 3. LLM
llm = OllamaLLM(model="mistral")


def ask_rag(question: str) -> str:
    """Simple RAG: returns only the answer string."""
    answer, _, _ = ask_rag_full(question)
    return answer


def ask_rag_full(question: str):
    """Full RAG: returns (answer, retrieved_docs, scores)."""
    # 1. Retrieve documents with similarity scores
    retrieved = vectorstore.similarity_search_with_score(question, k=4)

    docs = [doc for doc, score in retrieved]
    scores = [score for doc, score in retrieved]

    # 2. Build context
    context = "\n\n".join([doc.page_content for doc in docs])

    # 3. Format prompt
    formatted = prompt.format(context=context, question=question)

    # 4. Get model response
    answer = llm.invoke(formatted)

    return answer, docs, scores