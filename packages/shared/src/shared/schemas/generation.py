from pydantic import BaseModel, Field


class Message(BaseModel):
    role: str  # "system" | "user" | "assistant"
    content: str


class CompleteRequest(BaseModel):
    messages: list[Message] = Field(..., description="Chat messages")
    context: str = Field(default="", description="Retrieved context for RAG")


class CompleteResponse(BaseModel):
    content: str = Field(..., description="LLM response")
