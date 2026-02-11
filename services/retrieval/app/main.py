import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.routes import router
from app.repositories import vector_store

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        await vector_store.ensure_collection()
    except Exception as e:
        logger.warning("Could not ensure collection at startup (Qdrant may not be ready): %s. Will retry on first request.", e)
    yield


app = FastAPI(title="Retrieval Service", lifespan=lifespan)
app.include_router(router)


@app.get("/health")
async def health():
    return {"status": "ok", "service": "retrieval"}
