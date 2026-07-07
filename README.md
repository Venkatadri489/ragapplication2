# Resume RAG App

This project implements a simple resume retrieval pipeline using PDFs, embeddings, FAISS, and an LLM.

## Structure
- `config.py`: project configuration
- `ingest.py`: loads PDFs, cleans text, creates embeddings, and builds the FAISS index
- `query.py`: retrieves relevant documents and calls the LLM
- `app.py`: FastAPI endpoint for answering questions

## Setup
1. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
2. Place your PDF resumes in `data/resumes/`.
3. Build the vector store:
   ```bash
   python ingest.py
   ```
4. Start the API:
   ```bash
   uvicorn app:app --reload
   ```

## API
Send a POST request to `/ask` with a query parameter:
```bash
curl -X POST "http://127.0.0.1:8000/ask?question=What%20skills%20does%20this%20candidate%20have?"
```
