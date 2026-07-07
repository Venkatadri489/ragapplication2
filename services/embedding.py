from sentence_transformers import SentenceTransformer
from config import EMBEDDING_MODEL

_model = None


def _get_model():
    global _model
    if _model is None:
        _model = SentenceTransformer(EMBEDDING_MODEL)
    return _model


def generate_embedding(text):
    model = _get_model()
    return model.encode(text)
