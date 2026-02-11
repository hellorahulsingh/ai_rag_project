import httpx

from app.core.config import get_settings


async def proxy_rag_query(body: dict) -> dict:
    settings = get_settings()
    async with httpx.AsyncClient(timeout=90.0) as client:
        r = await client.post(f"{settings.rag_url}/query", json=body)
        r.raise_for_status()
        return r.json()


async def proxy_ingest_text(body: dict) -> dict:
    settings = get_settings()
    async with httpx.AsyncClient(timeout=120.0) as client:
        r = await client.post(f"{settings.ingestion_url}/ingest/text", json=body)
        r.raise_for_status()
        return r.json()


async def proxy_ingest_documents(body: dict) -> dict:
    settings = get_settings()
    async with httpx.AsyncClient(timeout=120.0) as client:
        r = await client.post(f"{settings.ingestion_url}/ingest/documents", json=body)
        r.raise_for_status()
        return r.json()
