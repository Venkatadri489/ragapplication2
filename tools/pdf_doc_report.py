import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from services import vector_store
import json

def main():
    vector_store.load_existing_store()
    docs = vector_store.documents
    data_dir = Path(ROOT) / 'data'
    pdfs = sorted([p for p in data_dir.rglob('*.pdf')])
    print('pdf_count', len(pdfs), 'doc_count', len(docs))
    for i, p in enumerate(pdfs):
        doc_text = docs[i] if i < len(docs) else ''
        print(i, p.name, 'len=', len(doc_text))
        print(doc_text[:300].replace('\n',' '))

if __name__ == '__main__':
    main()
