import sys
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from services import vector_store
from services import embedding


def check_tesseract():
    return shutil.which('tesseract') is not None


def ocr_pdf_to_text(path: Path):
    from pdf2image import convert_from_path
    import pytesseract
    pages = convert_from_path(str(path), dpi=300)
    texts = []
    for img in pages:
        texts.append(pytesseract.image_to_string(img))
    return "\n".join(texts)


def rebuild_index(docs):
    import faiss
    import numpy as np
    new_index = faiss.IndexFlatL2(384)
    embs = []
    for d in docs:
        e = embedding.generate_embedding(d)
        embs.append(e)
    arr = np.array(embs).astype('float32')
    if len(arr) > 0:
        new_index.add(arr)
    vector_store.index = new_index


def main():
    if not check_tesseract():
        print('tesseract_missing')
        print('Install Tesseract OCR and ensure it is on PATH, then re-run this script.')
        return

    data_dir = Path(ROOT) / 'data'
    if not data_dir.exists():
        print('data_folder_missing')
        return

    vector_store.load_existing_store()
    pdfs = sorted([p for p in data_dir.rglob('*.pdf')])
    if not pdfs:
        print('no_pdfs')
        return

    updated = 0
    for i, p in enumerate(pdfs):
        if i < len(vector_store.documents):
            existing = vector_store.documents[i]
            if not existing or not existing.strip():
                print('OCRing', p.name)
                txt = ocr_pdf_to_text(p)
                vector_store.documents[i] = txt
                updated += 1
    if updated == 0:
        print('no_empty_docs_found')
        return

    print('rebuilding_index')
    rebuild_index(vector_store.documents)
    vector_store.save()
    print('ocr_complete', updated)


if __name__ == '__main__':
    main()
