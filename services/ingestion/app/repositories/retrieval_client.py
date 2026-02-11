import httpx

from shared import IngestChunkRequest

from app.core.config import get_settings


async def ingest_batch(requests: list[IngestChunkRequest]) -> None:
    settings = get_settings()
    async with httpx.AsyncClient(timeout=60.0) as client:
        for req in requests:
            r = await client.post(
                f"{settings.retrieval_url}/ingest",
                json=req.model_dump(),
            )
            r.raise_for_status()


class RetrievalClient:
    async def ingest_batch(self, requests: list[IngestChunkRequest]) -> None:
        return await ingest_batch(requests)
