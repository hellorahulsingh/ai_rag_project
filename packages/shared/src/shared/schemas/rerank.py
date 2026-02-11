from pydantic import BaseModel, Field


class RerankRequest(BaseModel):
    query: str = Field(..., min_length=1)
    documents: list[str] = Field(..., min_length=1)


class RerankResponse(BaseModel):
    indices: list[int] = Field(..., description="Reordered indices (best first)")
    scores: list[float] = Field(default_factory=list, description="Relevance scores")
