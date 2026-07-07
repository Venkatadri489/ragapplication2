import sys
from pathlib import Path

# Make project importable
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from services import vector_store, embedding


def extract_text_from_pdf(path: Path) -> str:
    try:
        import PyPDF2
    except Exception:
        raise RuntimeError("PyPDF2 is required to ingest PDF files. Install with: pip install PyPDF2")
    out = []
    with open(path, 'rb') as fh:
        reader = PyPDF2.PdfReader(fh)
        for p in reader.pages:
            try:
                out.append(p.extract_text() or '')
            except Exception:
                continue
    return "\n".join(out)


def ingest_file(path: Path):
    path = Path(path)
    if not path.exists():
        print('file not found:', path)
        return
    if path.suffix.lower() == '.pdf':
        text = extract_text_from_pdf(path)
    else:
        text = path.read_text(encoding='utf-8', errors='ignore')

    vector_store.load_existing_store()
    emb = embedding.generate_embedding(text)
    vector_store.add_document(text, emb)
    vector_store.save()
    print('ingested', path.name)


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python tools/ingest_resume.py <path-to-resume.pdf|.txt>')
        raise SystemExit(1)
    ingest_file(sys.argv[1])
