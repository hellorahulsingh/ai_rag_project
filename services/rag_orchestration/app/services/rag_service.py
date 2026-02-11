from shared import (
    RAGQueryRequest,
    RAGQueryResponse,
    SourceChunk,
    Message,
)

from app.core.config import get_settings
from app.repositories.embedding_client import EmbeddingClient
from app.repositories.retrieval_client import RetrievalClient
from app.repositories.rerank_client import RerankClient
from app.repositories.generation_client import GenerationClient


class RAGService:
    def __init__(self):
        self._embed = EmbeddingClient()
        self._retrieval = RetrievalClient()
        self._rerank = RerankClient()
        self._generation = GenerationClient()

    async def query(self, request: RAGQueryRequest) -> RAGQueryResponse:
        settings = get_settings()
        # 1. Embed query
        [query_embedding] = await self._embed.embed([request.query])
        # 2. Retrieve more candidates for reranking
        retrieve_k = settings.retrieve_top_k if request.rerank else request.top_k
        search_resp = await self._retrieval.search(query_embedding, top_k=retrieve_k)
        if not search_resp.results:
            return RAGQueryResponse(
                answer="I couldn't find any relevant information in the knowledge base.",
                sources=[],
            )
        # 3. Optionally rerank
        if request.rerank and len(search_resp.results) > request.top_k:
            docs = [r.content for r in search_resp.results]
            rerank_resp = await self._rerank.rerank(request.query, docs)
            top_indices = rerank_resp.indices[: request.top_k]
            sources = [
                SourceChunk(
                    content=search_resp.results[i].content,
                    score=rerank_resp.scores[j] if j < len(rerank_resp.scores) else 0.0,
                    metadata=search_resp.results[i].metadata,
                )
                for j, i in enumerate(top_indices)
            ]
        else:
            sources = [
                SourceChunk(
                    content=r.content,
                    score=r.score,
                    metadata=r.metadata,
                )
                for r in search_resp.results[: request.top_k]
            ]
        context = "\n\n".join(s.content for s in sources)
        # 4. Generate
        messages = [Message(role="user", content=request.query)]
        gen_resp = await self._generation.complete(messages, context=context)
        return RAGQueryResponse(answer=gen_resp.content, sources=sources)
