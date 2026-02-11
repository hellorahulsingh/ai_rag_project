from shared import RerankRequest, RerankResponse

from app.core.config import get_settings

_model = None


def _get_model():
    global _model
    if _model is None:
        from sentence_transformers import CrossEncoder
        _model = CrossEncoder(get_settings().rerank_model)
    return _model


async def rerank(request: RerankRequest) -> RerankResponse:
    model = _get_model()
    pairs = [[request.query, doc] for doc in request.documents]
    scores = model.predict(pairs)
    scores_list = scores.tolist() if hasattr(scores, "tolist") else list(scores)
    indices = sorted(range(len(scores_list)), key=lambda i: scores_list[i], reverse=True)
    ordered_scores = [scores_list[i] for i in indices]
    return RerankResponse(indices=indices, scores=ordered_scores)


class RerankRepository:
    async def rerank(self, request: RerankRequest) -> RerankResponse:
        return await rerank(request)
