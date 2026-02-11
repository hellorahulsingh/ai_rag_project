from fastapi import APIRouter, Depends

from shared import RAGQueryRequest, RAGQueryResponse

from app.services.rag_service import RAGService

router = APIRouter(tags=["rag"])


def get_rag_service() -> RAGService:
    return RAGService()


@router.post("/query", response_model=RAGQueryResponse)
async def query(
    request: RAGQueryRequest,
    service: RAGService = Depends(get_rag_service),
) -> RAGQueryResponse:
    return await service.query(request)
