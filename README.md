# RAG Microservices Application

A microservice-based **Retrieval-Augmented Generation (RAG)** application built with **Python**, **FastAPI**, and **MCP** (Model Context Protocol). It follows a layered architecture (API → Service → Repository) and 2025–2026 best practices.

## Architecture

- **API Gateway** (port 8000): Single entry for REST clients; proxies to RAG and Ingestion.
- **RAG Orchestration** (8006): Runs the full pipeline: embed → retrieve → rerank → generate.
- **Embedding Service** (8001): Text to vectors (sentence-transformers).
- **Retrieval Service** (8002): Vector store (Qdrant); search and ingest.
- **Rerank Service** (8004): Re-ranks retrieved chunks (cross-encoder).
- **Generation Service** (8003): LLM completions (OpenAI-compatible API).
- **Ingestion Service** (8005): Chunk documents, embed, and index.
- **MCP Server** (8007): Exposes RAG as MCP tools (`search_documents`, `query_rag`) for AI clients (e.g. Claude Desktop).

See [docs/RAG_ARCHITECTURE.md](docs/RAG_ARCHITECTURE.md) for the full plan and diagrams.

## Prerequisites

- **Docker & Docker Compose** (for Docker install) or **Python 3.10+** (for local install)
- **OpenAI API key** (required for the Generation service)

## Installation

**For step-by-step instructions (Docker and local), see [docs/INSTALLATION.md](docs/INSTALLATION.md).**

- **Docker:** Copy `.env.example` to `.env`, set `OPENAI_API_KEY`, then run `docker compose up --build`. All services and Qdrant run in containers.
- **Local:** Create a virtualenv, install the shared package, run Qdrant (e.g. via Docker), then start each service in order with the correct `PYTHONPATH` and environment variables. The installation guide lists exact commands per service.

## API Summary

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/v1/rag/query` | POST | RAG query: `{"query": "...", "top_k": 5, "rerank": true}` |
| `/v1/ingest/text` | POST | Ingest text: `{"text": "...", "collection": "default"}` |
| `/v1/ingest/file` | POST | Ingest file (multipart) |
| `/v1/ingest/documents` | POST | Ingest list of documents |

All services expose `GET /health`.

## MCP Integration

The MCP server runs an HTTP transport on port 8007. Tools exposed:

- **search_documents(query, top_k)**: Returns relevant document chunks.
- **query_rag(query, top_k, rerank)**: Returns an answer plus optional source snippets.

To connect **Claude Desktop** (or another MCP client) to the RAG MCP server, configure the client to use the SSE or Streamable HTTP endpoint, e.g. `http://localhost:8007` (see your client’s docs for the exact path and transport).

## Environment Variables

See [.env.example](.env.example). Important ones:

- `OPENAI_API_KEY`: Required for the Generation service.
- `OPENAI_BASE_URL`: Optional; use for LiteLLM or another OpenAI-compatible endpoint.
- Service URLs (e.g. `EMBEDDING_URL`, `RETRIEVAL_URL`) are set in docker-compose for inter-service communication.

## Project Layout

```
├── docs/RAG_ARCHITECTURE.md   # Architecture and plan
├── packages/shared/           # Shared Pydantic schemas
├── services/
│   ├── gateway/
│   ├── rag_orchestration/
│   ├── embedding/
│   ├── retrieval/
│   ├── ingestion/
│   ├── rerank/
│   ├── generation/
│   └── mcp_server/
├── docker-compose.yml
├── .env.example
└── README.md
```

Each service uses:

- **API layer**: FastAPI routes and request/response models.
- **Service layer**: Business logic and orchestration.
- **Repository layer**: External I/O (HTTP clients, Qdrant, LLM API).

## License

MIT.
