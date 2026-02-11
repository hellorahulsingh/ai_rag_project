from shared import EmbedRequest, EmbedResponse

from app.repositories.sentence_transformer_repo import SentenceTransformerEmbeddingRepo


class EmbeddingService:
    def __init__(self):
        self._repo = SentenceTransformerEmbeddingRepo()

    async def embed(self, request: EmbedRequest) -> EmbedResponse:
        return await self._repo.embed(request)
