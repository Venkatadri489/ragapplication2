import os

from config import PDF_FOLDER
from services.pdf_loader import load_pdf
from services.preprocessing import clean_text
from services.chunking import create_chunk
from services.embedding import generate_embedding
from services.vector_store import add_document, load_existing_store, save


def ingest_documents():
    load_existing_store()
    for file in sorted(os.listdir(PDF_FOLDER)):
        if not file.lower().endswith(".pdf"):
            continue
        path = os.path.join(PDF_FOLDER, file)
        text = load_pdf(path)
        text = clean_text(text)
        chunk = create_chunk(text)
        embedding = generate_embedding(chunk)
        add_document(chunk, embedding)
    save()
    print("Vector DB Created")


if __name__ == "__main__":
    ingest_documents()
