from sentence_transformers import SentenceTransformer # pyright: ignore[reportMissingImports]
from app.core.config import settings

model = SentenceTransformer(settings.MODEL_NAME)

def embed(texts):
    return model.encode(texts)