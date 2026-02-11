import hashlib
import uuid
from langchain_text_splitters import RecursiveCharacterTextSplitter

from shared import IngestChunkRequest

from app.core.config import get_settings
from app.repositories.embedding_client import EmbeddingClient
from app.repositories.retrieval_client import RetrievalClient


def chunk_text(text: str) -> list[str]:
    s = get_settings()
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=s.chunk_size,
        chunk_overlap=s.chunk_overlap,
        length_function=len,
    )
    return splitter.split_text(text)


class IngestionService:
    def __init__(self):
        self._embed = EmbeddingClient()
        self._retrieval = RetrievalClient()

    async def ingest_text(self, text: str, collection: str = "default", doc_id: str | None = None) -> dict:
        chunks = chunk_text(text)
        if not chunks:
            return {"status": "ok", "chunks_ingested": 0}
        embeddings = await self._embed.embed(chunks)
        base_id = doc_id or str(uuid.uuid4())
        requests = []
        for i, (content, emb) in enumerate(zip(chunks, embeddings)):
            # Qdrant requires point IDs to be UUID or integer; use UUID format from hash
            h = hashlib.sha256(f"{base_id}_{i}".encode()).hexdigest()
            chunk_id = f"{h[:8]}-{h[8:12]}-{h[12:16]}-{h[16:20]}-{h[20:32]}"
            requests.append(
                IngestChunkRequest(
                    id=chunk_id,
                    content=content,
                    embedding=emb,
                    metadata={"doc_id": base_id, "chunk_index": i},
                    collection=collection,
                )
            )
        await self._retrieval.ingest_batch(requests)
        return {"status": "ok", "chunks_ingested": len(requests)}

    async def ingest_documents(self, documents: list[dict]) -> dict:
        total = 0
        for doc in documents:
            text = doc.get("text", doc.get("content", ""))
            doc_id = doc.get("id")
            collection = doc.get("collection", "default")
            result = await self.ingest_text(text, collection=collection, doc_id=doc_id)
            total += result.get("chunks_ingested", 0)
        return {"status": "ok", "chunks_ingested": total}
