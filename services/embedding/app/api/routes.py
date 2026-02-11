from fastapi import APIRouter, Depends

from shared import EmbedRequest, EmbedResponse

from app.services.embedding_service import EmbeddingService

router = APIRouter(prefix="/embed", tags=["embedding"])


def get_embedding_service() -> EmbeddingService:
    return EmbeddingService()


@router.post("", response_model=EmbedResponse)
async def embed(
    request: EmbedRequest,
    service: EmbeddingService = Depends(get_embedding_service),
) -> EmbedResponse:
    return await service.embed(request)
