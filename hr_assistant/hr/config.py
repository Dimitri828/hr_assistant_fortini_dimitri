
import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    DOCUMENTS_DIR = os.getenv("DOCUMENTS_DIR", "resumes")
    COLLECTION_NAME = os.getenv("COLLECTION_NAME", "CVs")
    PERSISTENT_DIR = os.getenv("PERSISTENT_DIR", "data/chromadb")

    # Ollama - Embeddings
    MODEL_NAME = os.getenv("EMBEDDING_MODEL", "nomic-embed-text")
    EMBEDDING_URL = os.getenv(
        "OLLAMA_EMBEDDING_URL",
        "http://localhost:11434/api/embeddings"
    )
    
    # Completamento
    ### ollama
    # LLM_MODEL = "llama3.2"  # "deepseek-r1:1.5b"  # "llama3.2" #  "deepseek-r1:1.5b"
    # LLM_MODEL_LOW = "llama3.2"  # "deepseek-r1:1.5b"  # "llama3.2" #  "deepseek-r1:1.5b"
    # AI_API_URL = "http://localhost:11434/v1"
    # AI_API_KEY = "ollama"
    
    # Ollama - Chat
    LLM_MODEL = os.getenv("LLM_MODEL", "llama3.2")
    AI_API_URL = os.getenv(
        "AI_API_URL",
        "http://localhost:11434/v1"
    )
    AI_API_KEY = os.getenv("AI_API_KEY", "ollama")
