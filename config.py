from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PDF_FOLDER = BASE_DIR / "data" / "resumes"
VECTOR_DB_PATH = BASE_DIR / "vector_db" / "faiss.index"
DOCUMENTS_PATH = BASE_DIR / "vector_db" / "documents.json"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
TOP_K = 3
