from openai import APIError, AuthenticationError, RateLimitError

from fastapi import APIRouter, Depends, HTTPException

from shared import CompleteRequest, CompleteResponse

from app.services.generation_service import GenerationService

router = APIRouter(tags=["generation"])


def get_generation_service() -> GenerationService:
    return GenerationService()


@router.post("/complete", response_model=CompleteResponse)
async def complete(
    request: CompleteRequest,
    service: GenerationService = Depends(get_generation_service),
) -> CompleteResponse:
    try:
        return await service.complete(request)
    except RateLimitError as e:
        raise HTTPException(
            status_code=429,
            detail="OpenAI API quota exceeded or rate limited. Check your plan and billing at https://platform.openai.com/account/billing, or use a different model/API key.",
        ) from e
    except AuthenticationError as e:
        raise HTTPException(
            status_code=401,
            detail="OpenAI API key invalid or missing. Set OPENAI_API_KEY in the generation service.",
        ) from e
    except APIError as e:
        raise HTTPException(
            status_code=502,
            detail=f"OpenAI API error: {str(e)}",
        ) from e
