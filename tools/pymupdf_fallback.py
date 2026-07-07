import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import fitz
from services import vector_store, embedding


def extract_with_pymupdf(path: Path) -> str:
    doc = fitz.open(str(path))
    texts = []
    for page in doc:
        texts.append(page.get_text())
    return "\n".join(texts)


def main():
    data_dir = Path(ROOT) / 'data'
    if not data_dir.exists():
        print('data_folder_missing')
        return
    vector_store.load_existing_store()
    pdfs = sorted([p for p in data_dir.rglob('*.pdf')])
    updated = 0
    for i, p in enumerate(pdfs):
        if i < len(vector_store.documents):
            existing = vector_store.documents[i]
            if not existing or not existing.strip():
                print('trying pymupdf on', p.name)
                try:
                    txt = extract_with_pymupdf(p)
                except Exception as e:
                    print('error', p.name, str(e))
                    continue
                if txt and txt.strip():
                    vector_store.documents[i] = txt
                    updated += 1
    if updated:
        print('rebuilding index with', updated, 'updates')
        import faiss
        import numpy as np
        embs = [embedding.generate_embedding(d) for d in vector_store.documents]
        arr = np.array(embs).astype('float32')
        idx = faiss.IndexFlatL2(384)
        if len(arr) > 0:
            idx.add(arr)
        vector_store.index = idx
        vector_store.save()
    print('done updated=', updated)


if __name__ == '__main__':
    main()
