import httpx

from shared import RerankRequest, RerankResponse

from app.core.config import get_settings


async def rerank(query: str, documents: list[str]) -> RerankResponse:
    settings = get_settings()
    async with httpx.AsyncClient(timeout=60.0) as client:
        r = await client.post(
            f"{settings.rerank_url}/rerank",
            json=RerankRequest(query=query, documents=documents).model_dump(),
        )
        r.raise_for_status()
        return RerankResponse.model_validate(r.json())


class RerankClient:
    async def rerank(self, query: str, documents: list[str]) -> RerankResponse:
        return await rerank(query, documents)
