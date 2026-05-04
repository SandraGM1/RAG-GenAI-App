import os
from langchain_community.document_loaders import PyPDFLoader  # noqa: community loader, no replacement yet
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

DATA_PATH = "data/docs"
DB_PATH = "vectorstore/chroma"

def ingest():
    docs = []

    for file in os.listdir(DATA_PATH):
        if file.endswith(".pdf"):
            loader = PyPDFLoader(os.path.join(DATA_PATH, file))
            docs.extend(loader.load())

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(docs)

    embeddings = OllamaEmbeddings(model="mistral")

    Chroma.from_documents(
        chunks,
        embedding=embeddings,
        persist_directory=DB_PATH
    )

    print("Ingesta completada. Base vectorial creada.")

if __name__ == "__main__":
    ingest()