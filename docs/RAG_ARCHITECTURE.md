# AI-Based RAG Application – Microservices Plan

## Architecture Overview

```mermaid
flowchart TB
    subgraph clients [Clients]
        REST[REST Client]
        MCPClient[MCP Client e.g. Claude]
    end

    subgraph gateway [API Gateway]
        GW[FastAPI Gateway]
    end

    subgraph services [Microservices]
        RAG[RAG Orchestration]
        EMB[Embedding Service]
        RET[Retrieval Service]
        ING[Ingestion Service]
        RERANK[Rerank Service]
        GEN[Generation Service]
        MCP[MCP Server]
    end

    subgraph storage [Storage]
        VDB[(Vector DB)]
        DOCS[Document Store]
    end

    REST --> GW
    MCPClient --> MCP
    GW --> RAG
    MCP --> RAG
    RAG --> EMB
    RAG --> RET
    RAG --> RERANK
    RAG --> GEN
    ING --> EMB
    ING --> RET
    EMB --> VDB
    RET --> VDB
    ING --> DOCS
```

- **Entry points**: REST API via Gateway and MCP for AI clients (e.g. Claude Desktop).
- **Orchestration**: One RAG service coordinates embedding, retrieval, optional rerank, and generation.
- **Specialized services**: Embedding, Retrieval (vector store), Ingestion, Rerank, Generation; each stateless and scalable.

---

## Microservices and Responsibilities

| Service                | Responsibility                                                   | Key dependencies                                             |
| ---------------------- | ---------------------------------------------------------------- | ------------------------------------------------------------ |
| **API Gateway**        | Single entry, routing, optional auth, rate limiting              | Routes to RAG Orchestration (and optionally Ingestion)       |
| **RAG Orchestration**  | Run RAG pipeline: query → embed → retrieve → [rerank] → generate | Calls Embedding, Retrieval, Rerank, Generation via HTTP      |
| **Embedding Service**  | Text → vector (batch support)                                    | sentence-transformers or OpenAI Embeddings API               |
| **Retrieval Service**  | Store vectors and run similarity / hybrid search                 | Qdrant (recommended) or Chroma                               |
| **Ingestion Service**  | Parse docs, chunk, embed, index                                  | Embedding + Retrieval (or direct vector DB client)           |
| **Rerank Service**     | Re-rank retrieved chunks (optional, improves quality)            | Cross-encoder or Cohere/Jina rerank API                      |
| **Generation Service** | LLM completion with context                                      | OpenAI / Anthropic / LiteLLM                                 |
| **MCP Server**         | Expose RAG as MCP tools (search, query_rag) for AI clients       | Calls RAG Orchestration (or Retrieval + Generation) via HTTP |

---

## Layering (Per Service)

Each Python service follows the same three layers:

```mermaid
flowchart LR
    subgraph svc [One Microservice]
        API[API Layer]
        SVC[Service Layer]
        REPO[Repository Layer]
        API --> SVC
        SVC --> REPO
    end
```

- **API layer**: FastAPI routers, Pydantic request/response models, validation. No business logic.
- **Service layer**: Business logic, orchestration, error handling. Calls repositories or other services.
- **Repository layer**: External I/O (vector DB client, embedding API, LLM API, file/store access). Abstracted behind interfaces for testability.

Shared code (DTOs, env config, HTTP client helpers) lives in a **shared lib** package used by all services.

---

## Technology Stack

- **Runtime**: Python 3.11+ (or 3.10 minimum).
- **API**: FastAPI, Pydantic v2, uvicorn.
- **MCP**: Official MCP Python SDK and **FastMCP** for a decorator-based MCP server (e.g. `search_documents`, `query_rag`).
- **Embeddings**: sentence-transformers (e.g. `all-MiniLM-L6-v2`) or OpenAI `text-embedding-3-small`.
- **Vector DB**: **Qdrant** (recommended) or **Chroma**; Python client per service.
- **LLM**: OpenAI API or **LiteLLM** for multi-provider.
- **Rerank**: Cross-encoder (e.g. `cross-encoder/ms-marco-MiniLM-L-6-v2`) or Cohere/Jina API.
- **Ingestion**: LangChain document loaders and text splitters (RecursiveCharacterTextSplitter).
- **Comms**: Async HTTP between services (`httpx.AsyncClient`); service URLs via env.
- **Config**: Pydantic Settings per service; `.env` and Docker Compose for local dev.

---

## Repository Layout (Monorepo)

```
ai_projects/
├── docker-compose.yml
├── .env.example
├── README.md
├── docs/
│   └── RAG_ARCHITECTURE.md
├── packages/
│   └── shared/
│       ├── pyproject.toml
│       └── src/shared/...
├── services/
│   ├── gateway/
│   ├── rag_orchestration/
│   ├── embedding/
│   ├── retrieval/
│   ├── ingestion/
│   ├── rerank/
│   ├── generation/
│   └── mcp_server/
└── docker/
    └── qdrant/
```

Each service contains `app/api/`, `app/services/`, `app/repositories/`, `app/core/`, plus `requirements.txt` and `Dockerfile`.

---

## API Surface (REST)

- **Gateway**: `POST /v1/rag/query`, `POST /v1/ingest`.
- **RAG Orchestration**: `POST /query` (embed → retrieve → rerank → generate).
- **Embedding**: `POST /embed` – `{ "texts": ["..."] }` → `{ "embeddings": [[...]] }`.
- **Retrieval**: `POST /search`, `POST /ingest` (store chunks + vectors).
- **Ingestion**: `POST /ingest` – document → chunk → embed → store.
- **Rerank**: `POST /rerank` – `{ "query": "...", "documents": ["..."] }` → reordered list.
- **Generation**: `POST /complete` – `{ "messages": [...], "context": "..." }` → `{ "content": "..." }`.

---

## MCP Integration

- **MCP Server** uses FastMCP with Streamable HTTP or SSE.
- **Tools**: `search_documents` (query, top_k), `query_rag` (query, top_k, rerank).
- MCP server calls RAG Orchestration HTTP API via a repository-layer client.

---

## Implementation Order

1. Scaffold monorepo: `packages/shared`, `services/*`, docker-compose, `.env.example`.
2. Shared package: Pydantic models, base config.
3. Embedding service.
4. Retrieval service (Qdrant).
5. Generation service.
6. Rerank service.
7. Ingestion service.
8. RAG Orchestration.
9. API Gateway.
10. MCP Server.
11. README and documentation.
