from shared import RerankRequest, RerankResponse

from app.repositories.rerank_repo import RerankRepository


class RerankService:
    def __init__(self):
        self._repo = RerankRepository()

    async def rerank(self, request: RerankRequest) -> RerankResponse:
        return await self._repo.rerank(request)
