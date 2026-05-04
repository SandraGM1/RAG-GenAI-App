import os
from dotenv import load_dotenv

load_dotenv()

MODEL_NAME = "mistral"
CHROMA_DIR = "vectorstore/chroma"
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./app.db")