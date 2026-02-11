from pydantic import BaseModel, Field


class SearchRequest(BaseModel):
    vector: list[float] = Field(..., description="Query embedding")
    top_k: int = Field(default=5, ge=1, le=100)
    collection: str = Field(default="default", description="Collection name")
    filter_metadata: dict = Field(default_factory=dict)


class SearchResultItem(BaseModel):
    id: str
    content: str
    score: float
    metadata: dict = Field(default_factory=dict)


class SearchResponse(BaseModel):
    results: list[SearchResultItem] = Field(default_factory=list)


class IngestChunkRequest(BaseModel):
    id: str
    content: str
    embedding: list[float]
    metadata: dict = Field(default_factory=dict)
    collection: str = Field(default="default")
