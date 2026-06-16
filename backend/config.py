import os
from dotenv import load_dotenv

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load_dotenv(os.path.join(BASE_DIR, '.env'))

class Config:
    """Application configuration loaded from environment variables."""

    UPLOAD_FOLDER = os.path.join(BASE_DIR, 'backend', 'uploads')
    CHROMA_DB_DIR = os.path.join(BASE_DIR, 'backend', 'database')
    OLLAMA_API_URL = os.getenv('OLLAMA_API_URL', 'http://localhost:11434')
    OLLAMA_MODEL = os.getenv('OLLAMA_MODEL', 'llama3.2')
    GROK_API_KEY = os.getenv('GROK_API_KEY', '')
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')
    EMBEDDING_MODEL = os.getenv('EMBEDDING_MODEL', 'text-embedding-3-small')
    FALLBACK_PROVIDER = os.getenv('FALLBACK_PROVIDER', 'grok')

    MAX_FILE_SIZE = 50 * 1024 * 1024
    CHUNK_SIZE = 700
    CHUNK_OVERLAP = 150
    TOP_K = 3
    ALLOWED_EXTENSIONS = {'pdf'}

    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    os.makedirs(CHROMA_DB_DIR, exist_ok=True)

config = Config()
