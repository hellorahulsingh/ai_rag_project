from fastapi import APIRouter, Depends

from shared import RerankRequest, RerankResponse

from app.services.rerank_service import RerankService

router = APIRouter(tags=["rerank"])


def get_rerank_service() -> RerankService:
    return RerankService()


@router.post("/rerank", response_model=RerankResponse)
async def rerank(
    request: RerankRequest,
    service: RerankService = Depends(get_rerank_service),
) -> RerankResponse:
    return await service.rerank(request)
