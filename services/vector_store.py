import json
from pathlib import Path

import faiss
import numpy as np

from config import DOCUMENTS_PATH, VECTOR_DB_PATH


index = faiss.IndexFlatL2(384)
documents = []


def _ensure_storage():
    VECTOR_DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    DOCUMENTS_PATH.parent.mkdir(parents=True, exist_ok=True)


def load_existing_store():
    global index, documents
    _ensure_storage()
    if VECTOR_DB_PATH.exists():
        index = faiss.read_index(str(VECTOR_DB_PATH))
    else:
        index = faiss.IndexFlatL2(384)
    if DOCUMENTS_PATH.exists():
        with DOCUMENTS_PATH.open("r", encoding="utf-8") as fh:
            documents = json.load(fh)
    else:
        documents = []


def add_document(text, embedding):
    global documents
    documents.append(text)
    index.add(np.array([embedding]).astype("float32"))


def save():
    _ensure_storage()
    faiss.write_index(index, str(VECTOR_DB_PATH))
    with DOCUMENTS_PATH.open("w", encoding="utf-8") as fh:
        json.dump(documents, fh, ensure_ascii=False, indent=2)
