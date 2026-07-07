from fastapi import FastAPI

from query import answer

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Resume RAG API is running", "docs": "/docs"}


@app.post("/ask")
def ask(question: str):
    response = answer(question)
    return {"answer": response}
