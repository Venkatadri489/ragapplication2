from services.retriever import retrieve
from services.prompt_builder import build_prompt
from services.llm_service import ask_llm


def answer(question, docs=None, only_answer=False):
    if docs is None:
        docs = retrieve(question)
    prompt = build_prompt(docs, question, only_answer=only_answer)
    return ask_llm(prompt)
