import httpx

from shared import CompleteRequest, CompleteResponse, Message

from app.core.config import get_settings


async def complete(messages: list[Message], context: str) -> CompleteResponse:
    settings = get_settings()
    async with httpx.AsyncClient(timeout=90.0) as client:
        r = await client.post(
            f"{settings.generation_url}/complete",
            json=CompleteRequest(messages=messages, context=context).model_dump(),
        )
        r.raise_for_status()
        return CompleteResponse.model_validate(r.json())


class GenerationClient:
    async def complete(self, messages: list[Message], context: str) -> CompleteResponse:
        return await complete(messages, context)
