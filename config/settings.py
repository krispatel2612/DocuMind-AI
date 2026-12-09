
import os
from pathlib import Path
from dotenv import load_dotenv

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables
load_dotenv(BASE_DIR / ".env")

# Application
APP_NAME = "DocuMind AI"
APP_VERSION = "1.0.0"

# API configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")

# LLM configuration
LLM_MODEL = os.getenv("LLM_MODEL", "openai/gpt-oss-120b")

# Embedding configuration
EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "sentence-transformers/all-MiniLM-L6-v2"
)

# Storage paths
CHROMA_DB_PATH = BASE_DIR / os.getenv(
    "CHROMA_DB_PATH",
    "./data/chroma_db"
)

DATABASE_PATH = BASE_DIR / os.getenv(
    "DATABASE_PATH",
    "./data/documind.db"
)

UPLOAD_DIR = BASE_DIR / "data" / "uploads"

# RAG configuration
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 1000))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", 200))
RETRIEVER_K = int(os.getenv("RETRIEVER_K", 5))

# Create required directories
for directory in [
    CHROMA_DB_PATH,
    UPLOAD_DIR,
    DATABASE_PATH.parent
]:
    directory.mkdir(parents=True, exist_ok=True)

# Validate configuration
if CHUNK_SIZE <= 0:
    raise ValueError("CHUNK_SIZE must be positive.")

if CHUNK_OVERLAP < 0 or CHUNK_OVERLAP >= CHUNK_SIZE:
    raise ValueError("Invalid CHUNK_OVERLAP.")

if RETRIEVER_K <= 0:
    raise ValueError("RETRIEVER_K must be positive.")
