from pydantic import BaseModel, Field


class RAGQueryRequest(BaseModel):
    query: str = Field(..., min_length=1, description="User question")
    top_k: int = Field(default=5, ge=1, le=50, description="Number of chunks to retrieve")
    rerank: bool = Field(default=True, description="Whether to re-rank results")


class SourceChunk(BaseModel):
    content: str
    score: float
    metadata: dict = Field(default_factory=dict)


class RAGQueryResponse(BaseModel):
    answer: str
    sources: list[SourceChunk] = Field(default_factory=list)
