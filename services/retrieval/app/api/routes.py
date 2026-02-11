from fastapi import APIRouter, Depends

from shared import IngestChunkRequest, SearchRequest, SearchResponse

from app.services.retrieval_service import RetrievalService

router = APIRouter(tags=["retrieval"])


def get_retrieval_service() -> RetrievalService:
    return RetrievalService()


@router.post("/search", response_model=SearchResponse)
async def search(
    request: SearchRequest,
    service: RetrievalService = Depends(get_retrieval_service),
) -> SearchResponse:
    return await service.search(request)


@router.post("/ingest")
async def ingest(
    request: IngestChunkRequest,
    service: RetrievalService = Depends(get_retrieval_service),
) -> None:
    await service.ingest_chunk(request)
    return {"status": "ok"}
