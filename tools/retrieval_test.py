import sys
from pathlib import Path

# Ensure project root is on sys.path when running as a script
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from services.retriever import retrieve

q = ' '.join(sys.argv[1:]) if len(sys.argv) > 1 else "What are the candidate's skills?"
print('Question:', q)
docs = retrieve(q)
print('Retrieved documents:', len(docs))
for i, d in enumerate(docs, start=1):
    print(f'--- Doc {i} (first 800 chars) ---')
    print(d[:800])
