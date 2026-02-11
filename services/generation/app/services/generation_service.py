from shared import CompleteRequest, CompleteResponse

from app.repositories.llm_repo import LLMRepository


class GenerationService:
    def __init__(self):
        self._repo = LLMRepository()

    async def complete(self, request: CompleteRequest) -> CompleteResponse:
        return await self._repo.complete(request)
