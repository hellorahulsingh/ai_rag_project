from shared import EmbedRequest, EmbedResponse

from app.core.config import get_settings

# Lazy load model
_model = None


def _get_model():
    global _model
    if _model is None:
        from sentence_transformers import SentenceTransformer
        settings = get_settings()
        _model = SentenceTransformer(settings.embedding_model)
    return _model


async def embed(request: EmbedRequest) -> EmbedResponse:
    model = _get_model()
    embeddings = model.encode(request.texts).tolist()
    return EmbedResponse(embeddings=embeddings)


class SentenceTransformerEmbeddingRepo:
    async def embed(self, request: EmbedRequest) -> EmbedResponse:
        return await embed(request)
