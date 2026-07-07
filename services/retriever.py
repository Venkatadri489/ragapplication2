import faiss
import numpy as np

from config import TOP_K, VECTOR_DB_PATH
from services.embedding import generate_embedding
import services.vector_store as vector_store
import re
import difflib


vector_store.load_existing_store()


def retrieve(question):
    if not vector_store.documents:
        return []
    # Broad token-matching heuristic (hybrid retrieval):
    # - extract meaningful tokens from the question
    # - count token occurrences per document
    # - if any document contains tokens, rank by match count and return top-K
    # - otherwise fall back to FAISS semantic search
    q_lower = question.lower()
    GENERIC = set(["which", "what", "where", "when", "who", "how",
                   "did", "do", "the", "a", "an", "is", "are", "in",
                   "on", "his", "her", "he", "she", "completed",
                   "graduation", "college", "degree", "year", "of", "and",
                   "student", "students", "please", "show"])
    words = re.findall(r"[A-Za-z]+", q_lower)
    tokens = [w for w in words if w not in GENERIC and len(w) > 2]
    # track last retrieval details for debugging/inspection
    global last_info
    last_info = {"method": None, "ids": [], "tokens": tokens}

    if tokens:
        scores = []
        for i, doc in enumerate(vector_store.documents):
            doc_l = doc.lower()
            # prepare a set of unique words for fuzzy matching
            doc_words = list(set(re.findall(r"[A-Za-z]+", doc_l)))
            cnt = 0
            for t in tokens:
                if t in doc_l:
                    cnt += 1
                else:
                    # fuzzy match token against words in the document
                    close = difflib.get_close_matches(t, doc_words, n=1, cutoff=0.85)
                    if close:
                        cnt += 1
            if cnt > 0:
                scores.append((i, cnt))
        if scores:
            scores.sort(key=lambda x: (-x[1], x[0]))
            ids = [i for i, _ in scores[:TOP_K]]
            last_info.update({"method": "token_match", "ids": ids})
            results = [vector_store.documents[i] for i in ids]
            return results
    index = faiss.read_index(str(VECTOR_DB_PATH))
    embedding = generate_embedding(question)
    distance, ids = index.search(np.array([embedding]).astype("float32"), TOP_K)
    results = []
    for i in ids[0]:
        if i < len(vector_store.documents):
            results.append(vector_store.documents[i])
    last_info.update({"method": "faiss", "ids": ids[0].tolist()})
    return results
