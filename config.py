import os
from dotenv import load_dotenv

load_dotenv()

# API Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")

# Model Configuration
MODEL_PROVIDER = os.getenv("MODEL_PROVIDER", "openai").lower()
LLM_MODEL = os.getenv("LLM_MODEL", "gpt-3.5-turbo")

# Embedding Configuration
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")

# Vector Store Configuration
VECTOR_STORE_PATH = "data/vector_store"
UPLOADED_DOCS_PATH = "data/uploaded_documents"
FAISS_INDEX_NAME = "rag_index"

# Streamlit Configuration
MAX_UPLOAD_SIZE_MB = 10
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# Create directories if they don't exist
os.makedirs(VECTOR_STORE_PATH, exist_ok=True)
os.makedirs(UPLOADED_DOCS_PATH, exist_ok=True)
