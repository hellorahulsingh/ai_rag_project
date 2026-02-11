from fastapi import APIRouter, Depends, UploadFile, File
from pydantic import BaseModel

from app.services.proxy_service import proxy_rag_query, proxy_ingest_text, proxy_ingest_documents

router = APIRouter(prefix="/v1", tags=["gateway"])


class RAGQueryBody(BaseModel):
    query: str
    top_k: int = 5
    rerank: bool = True


class IngestTextBody(BaseModel):
    text: str
    collection: str = "default"


@router.post("/rag/query")
async def rag_query(body: RAGQueryBody):
    return await proxy_rag_query(body.model_dump())


@router.post("/ingest/text")
async def ingest_text(body: IngestTextBody):
    return await proxy_ingest_text(body.model_dump())


@router.post("/ingest/file")
async def ingest_file(
    file: UploadFile = File(...),
    collection: str = "default",
):
    content = await file.read()
    text = content.decode("utf-8", errors="replace")
    return await proxy_ingest_text({"text": text, "collection": collection})


@router.post("/ingest/documents")
async def ingest_documents(body: dict):
    return await proxy_ingest_documents(body)
