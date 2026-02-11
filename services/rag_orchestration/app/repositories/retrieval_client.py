import httpx

from shared import SearchRequest, SearchResponse

from app.core.config import get_settings


async def search(vector: list[float], top_k: int = 20) -> SearchResponse:
    settings = get_settings()
    async with httpx.AsyncClient(timeout=30.0) as client:
        r = await client.post(
            f"{settings.retrieval_url}/search",
            json=SearchRequest(vector=vector, top_k=top_k).model_dump(),
        )
        r.raise_for_status()
        return SearchResponse.model_validate(r.json())


class RetrievalClient:
    async def search(self, vector: list[float], top_k: int = 20) -> SearchResponse:
        return await search(vector, top_k)
