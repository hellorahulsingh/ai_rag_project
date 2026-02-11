from openai import AsyncOpenAI

from shared import CompleteRequest, CompleteResponse

from app.core.config import get_settings

RAG_SYSTEM = """You are a helpful assistant. Answer the user's question using ONLY the provided context. If the context does not contain enough information, say so. Cite the relevant parts of the context when possible."""


async def complete(request: CompleteRequest) -> CompleteResponse:
    settings = get_settings()
    client = AsyncOpenAI(
        api_key=settings.openai_api_key or "sk-placeholder",
        base_url=settings.openai_base_url,
    )
    messages = [{"role": m.role, "content": m.content} for m in request.messages]
    if request.context:
        # Prepend context to the last user message or add as system
        content = f"Context:\n{request.context}\n\nUser: " + (messages[-1]["content"] if messages else "")
        if messages and messages[-1]["role"] == "user":
            messages[-1] = {"role": "user", "content": content}
        else:
            messages.append({"role": "user", "content": content})
    if not any(m.get("role") == "system" for m in messages):
        messages.insert(0, {"role": "system", "content": RAG_SYSTEM})
    resp = await client.chat.completions.create(
        model=settings.openai_model,
        messages=messages,
        max_tokens=1024,
    )
    content = resp.choices[0].message.content or ""
    return CompleteResponse(content=content)


class LLMRepository:
    async def complete(self, request: CompleteRequest) -> CompleteResponse:
        return await complete(request)
