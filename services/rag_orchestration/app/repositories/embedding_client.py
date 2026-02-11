import httpx

from shared import EmbedRequest, EmbedResponse

from app.core.config import get_settings


async def embed(texts: list[str]) -> list[list[float]]:
    settings = get_settings()
    async with httpx.AsyncClient(timeout=60.0) as client:
        r = await client.post(
            f"{settings.embedding_url}/embed",
            json=EmbedRequest(texts=texts).model_dump(),
        )
        r.raise_for_status()
        data = r.json()
        return data["embeddings"]


class EmbeddingClient:
    async def embed(self, texts: list[str]) -> list[list[float]]:
        return await embed(texts)
