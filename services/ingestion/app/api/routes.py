from fastapi import APIRouter, Depends, UploadFile, File
from pydantic import BaseModel

from app.services.ingestion_service import IngestionService

router = APIRouter(tags=["ingestion"])


def get_ingestion_service() -> IngestionService:
    return IngestionService()


class IngestTextBody(BaseModel):
    text: str
    collection: str = "default"


@router.post("/ingest/text")
async def ingest_text(
    body: IngestTextBody,
    service: IngestionService = Depends(get_ingestion_service),
):
    return await service.ingest_text(body.text, collection=body.collection)


@router.post("/ingest/file")
async def ingest_file(
    file: UploadFile = File(...),
    collection: str = "default",
    service: IngestionService = Depends(get_ingestion_service),
):
    content = await file.read()
    text = content.decode("utf-8", errors="replace")
    return await service.ingest_text(text, collection=collection)


@router.post("/ingest/documents")
async def ingest_documents(
    body: dict,
    service: IngestionService = Depends(get_ingestion_service),
):
    docs = body.get("documents", [body])
    return await service.ingest_documents(docs)
