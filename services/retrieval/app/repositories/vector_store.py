from qdrant_client import QdrantClient
from qdrant_client.models import Distance, PointStruct, VectorParams

from shared import IngestChunkRequest, SearchRequest, SearchResponse, SearchResultItem

from app.core.config import get_settings

_client: QdrantClient | None = None


def _get_client() -> QdrantClient:
    global _client
    if _client is None:
        s = get_settings()
        _client = QdrantClient(host=s.qdrant_host, port=s.qdrant_port)
    return _client


def _collection() -> str:
    return get_settings().collection_name


def _vector_size() -> int:
    return get_settings().vector_size


async def ensure_collection():
    client = _get_client()
    coll = _collection()
    try:
        client.get_collection(coll)
    except Exception:
        client.create_collection(
            collection_name=coll,
            vectors_config=VectorParams(size=_vector_size(), distance=Distance.COSINE),
        )


async def search(request: SearchRequest) -> SearchResponse:
    await ensure_collection()
    client = _get_client()
    # qdrant-client 1.16+ uses query_points() instead of search()
    response = client.query_points(
        collection_name=_collection(),
        query=request.vector,
        limit=request.top_k,
        with_payload=True,
    )
    points = response.points if hasattr(response, "points") else []
    items = [
        SearchResultItem(
            id=str(p.id),
            content=(getattr(p, "payload") or {}).get("content", ""),
            score=getattr(p, "score", 0.0) or 0.0,
            metadata={k: v for k, v in (getattr(p, "payload") or {}).items() if k != "content"},
        )
        for p in points
    ]
    return SearchResponse(results=items)


async def ingest_chunk(req: IngestChunkRequest) -> None:
    await ensure_collection()
    client = _get_client()
    client.upsert(
        collection_name=req.collection,
        points=[
            PointStruct(
                id=req.id,
                vector=req.embedding,
                payload={"content": req.content, **req.metadata},
            )
        ],
    )


async def ingest_batch(requests: list[IngestChunkRequest]) -> None:
    client = _get_client()
    if not requests:
        return
    await ensure_collection()
    coll = requests[0].collection
    points = [
        PointStruct(
            id=r.id,
            vector=r.embedding,
            payload={"content": r.content, **r.metadata},
        )
        for r in requests
    ]
    client.upsert(collection_name=coll, points=points)
