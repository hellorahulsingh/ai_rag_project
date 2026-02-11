from typing import Protocol

from shared import EmbedRequest, EmbedResponse


class EmbeddingRepository(Protocol):
    async def embed(self, request: EmbedRequest) -> EmbedResponse:
        ...
