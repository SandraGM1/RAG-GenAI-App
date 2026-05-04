from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "sqlite:///./app.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False}) #fastapi, concurence eror
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# IMPORTANTE: importar los modelos para que SQLAlchemy los registre
from models import Conversation, ConversationMessage, SearchLog

# Crear las tablas si no existen
Base.metadata.create_all(bind=engine)
