"""
MCP Server exposing RAG as tools for AI clients (e.g. Claude Desktop).
Run: fastmcp run app.server:mcp (or uvicorn for HTTP)
"""
from fastmcp import FastMCP

from app.clients.rag_client import rag_query

mcp = FastMCP("RAG MCP Server")

# Expose /health if this FastMCP version supports custom_route (for check-services.sh and healthchecks)
if hasattr(mcp, "custom_route"):
    from starlette.requests import Request
    from starlette.responses import JSONResponse

    @mcp.custom_route("/health", methods=["GET"])
    async def health(_request: Request) -> JSONResponse:
        return JSONResponse({"status": "ok", "service": "mcp_server"})


@mcp.tool()
async def search_documents(query: str, top_k: int = 5) -> str:
    """Search the knowledge base for documents relevant to the query. Returns relevant text chunks."""
    result = await rag_query(query=query, top_k=top_k, rerank=False)
    sources = result.get("sources", [])
    if not sources:
        return "No relevant documents found."
    parts = [f"[{i+1}] (score: {s.get('score', 0):.3f})\n{s.get('content', '')}" for i, s in enumerate(sources)]
    return "\n\n---\n\n".join(parts)


@mcp.tool()
async def query_rag(query: str, top_k: int = 5, rerank: bool = True) -> str:
    """Ask a question against the knowledge base. Returns an answer grounded in retrieved context and optional source snippets."""
    result = await rag_query(query=query, top_k=top_k, rerank=rerank)
    answer = result.get("answer", "No answer generated.")
    sources = result.get("sources", [])
    if sources:
        refs = "\n".join([f"- {s.get('content', '')[:200]}..." for s in sources[:3]])
        return f"{answer}\n\nSources:\n{refs}"
    return answer


if __name__ == "__main__":
    # Default: stdio. For HTTP use: mcp.run(transport="http", host="0.0.0.0", port=8007)
    mcp.run(transport="http", host="0.0.0.0", port=8007)
