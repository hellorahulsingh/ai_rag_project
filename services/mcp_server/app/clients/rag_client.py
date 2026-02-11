import httpx

from app.core.config import get_settings


async def rag_query(query: str, top_k: int = 5, rerank: bool = True) -> dict:
    settings = get_settings()
    async with httpx.AsyncClient(timeout=90.0) as client:
        r = await client.post(
            f"{settings.rag_url}/query",
            json={"query": query, "top_k": top_k, "rerank": rerank},
        )
        r.raise_for_status()
        return r.json()
