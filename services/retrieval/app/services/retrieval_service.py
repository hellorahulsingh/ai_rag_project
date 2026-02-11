from shared import IngestChunkRequest, SearchRequest, SearchResponse

from app.repositories import vector_store


class RetrievalService:
    async def search(self, request: SearchRequest) -> SearchResponse:
        return await vector_store.search(request)

    async def ingest_chunk(self, request: IngestChunkRequest) -> None:
        await vector_store.ingest_chunk(request)

    async def ingest_batch(self, requests: list[IngestChunkRequest]) -> None:
        await vector_store.ingest_batch(requests)
