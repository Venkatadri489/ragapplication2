import sys
import os

# Ensure the repo root is on sys.path so `services` is importable when running
# this script directly.
ROOT = os.path.dirname(os.path.dirname(__file__))
sys.path.insert(0, ROOT)

from services import retriever, vector_store

queries = [
    "which college hari krishna completed his graduation?",
    "where did Ashok Reddy study?",
    "what skills does the candidate have in RAG and LLMs?",
    "which college completed B.Tech in Artificial Intelligence & Data Science in 2025?",
    "who has experience with Generative AI and LangChain?",
]

for q in queries:
    docs = retriever.retrieve(q)
    print('\nQuestion:', q)
    print('Retrieved:', len(docs))
    for i, d in enumerate(docs[:3]):
        try:
            idx = vector_store.documents.index(d)
        except ValueError:
            idx = -1
        excerpt = d.replace('\n', ' ')[:800]
        print(f'--- Doc {i+1} (idx {idx}) ---')
        print(excerpt)

print('\nBatch retrieval complete.')
