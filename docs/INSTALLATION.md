# Installation Guide

This guide covers two ways to run the RAG microservices application:

1. **Docker** – All services and Qdrant run in containers (recommended for first run).
2. **Local** – Python and services run on your machine; Qdrant can run in Docker or locally.

---

## Prerequisites

| Requirement | Docker | Local |
|-------------|--------|--------|
| Docker & Docker Compose | Required | Optional (only for Qdrant) |
| Python 3.10 or 3.11+ | Not needed | Required |
| OpenAI API key | Required | Required |
| ~2 GB disk (models + images) | Yes | Yes (for embedding/rerank models) |

---

# Option 1: Installation with Docker

Use this option to run the entire stack with minimal setup.

## Step 1: Clone and enter the project

```bash
cd /path/to/ai_projects
```

## Step 2: Create environment file

```bash
cp .env.example .env
```

Edit `.env` and set your OpenAI API key:

```bash
# Required for the Generation service
OPENAI_API_KEY=sk-your-actual-openai-key-here
```

You can leave other variables as-is for default ports and service URLs.

## Step 3: Build and start all services

```bash
docker compose up --build
```

- First run will download images and build service images (several minutes).
- Embedding and Rerank services download ML models on first start; allow 1–2 extra minutes.
- All services use the same network; no need to change URLs in `.env` for Docker.

## Step 4: Verify services

In another terminal:

```bash
# Gateway (entry point)
curl http://localhost:8000/health

# Individual services (optional)
curl http://localhost:8001/health  # embedding
curl http://localhost:8002/health # retrieval
curl http://localhost:8006/health # rag_orchestration
```

Expected response: `{"status":"ok","service":"..."}`.

To see which services are up in one go:

```bash
bash scripts/check-services.sh
```

If some ports show "NOT reachable", check container status and logs:

```bash
docker compose ps
docker compose logs retrieval    # if 8002 is down
docker compose logs rag_orchestration
docker compose logs gateway
```

Then ensure all containers are running: `docker compose up -d` (or `docker compose up --build` to rebuild).

## Step 5: Run a quick test

Ingest some text:

```bash
curl -X POST http://localhost:8000/v1/ingest/text \
  -H "Content-Type: application/json" \
  -d '{"text": "FastAPI is a modern Python web framework. RAG stands for Retrieval-Augmented Generation.", "collection": "default"}'
```

Query RAG:

```bash
curl -X POST http://localhost:8000/v1/rag/query \
  -H "Content-Type: application/json" \
  -d '{"query": "What is RAG?", "top_k": 3, "rerank": true}'
```

## Docker: Stopping and cleaning up

```bash
# Stop all services
docker compose down

# Stop and remove volumes (clears Qdrant data)
docker compose down -v
```

---

# Option 2: Local installation (without Docker for services)

Use this when you want to run each service locally (e.g. for development or debugging). You still need Qdrant; the easiest way is to run only Qdrant in Docker.

## Step 1: Python and virtual environment

Ensure Python 3.10 or 3.11+ is installed:

```bash
python3 --version
```

From the project root, create and activate a virtual environment:

```bash
cd /path/to/ai_projects

python3 -m venv .venv

# On macOS/Linux:
source .venv/bin/activate

# On Windows (PowerShell):
# .venv\Scripts\Activate.ps1
```

Your prompt should show `(.venv)`.

## Step 2: Install the shared package

From the project root (with the venv activated):

```bash
pip install -e packages/shared
```

This installs the `shared` package in editable mode so all services can import it.

## Step 3: Start Qdrant (vector database)

Qdrant must be running for the Retrieval service. Easiest is Docker:

```bash
docker run -d --name qdrant -p 6333:6333 qdrant/qdrant
```

To stop later: `docker stop qdrant && docker rm qdrant`.

If you run Qdrant elsewhere, set `QDRANT_HOST` and `QDRANT_PORT` when starting the Retrieval service.

## Step 4: Set environment variables for local runs

Create `.env` from the example and set URLs to `localhost` and your OpenAI key:

```bash
cp .env.example .env
```

Edit `.env` and ensure at least:

```bash
OPENAI_API_KEY=sk-your-actual-key

# For local runs, services call each other on localhost
EMBEDDING_URL=http://localhost:8001
RETRIEVAL_URL=http://localhost:8002
RERANK_URL=http://localhost:8004
GENERATION_URL=http://localhost:8003
QDRANT_HOST=localhost
```

Export the vars (or use a tool that loads `.env`). From project root:

```bash
export $(grep -v '^#' .env | xargs)
```

Or set them manually in each terminal where you start a service.

## Step 5: Run services in dependency order

Use **one terminal per service**. Run from the **project root** so `PYTHONPATH` and paths are correct.

**Terminal 1 – Embedding (port 8001)**

```bash
cd /path/to/ai_projects
source .venv/bin/activate
export PYTHONPATH=$PWD
pip install -r services/embedding/requirements.txt
cd services/embedding && uvicorn app.main:app --host 0.0.0.0 --port 8001
```

**Terminal 2 – Retrieval (port 8002)**

```bash
cd /path/to/ai_projects
source .venv/bin/activate
export PYTHONPATH=$PWD
pip install -r services/retrieval/requirements.txt
cd services/retrieval && uvicorn app.main:app --host 0.0.0.0 --port 8002
```

**Terminal 3 – Generation (port 8003)**

```bash
cd /path/to/ai_projects
source .venv/bin/activate
export PYTHONPATH=$PWD
export OPENAI_API_KEY=sk-your-key
pip install -r services/generation/requirements.txt
cd services/generation && uvicorn app.main:app --host 0.0.0.0 --port 8003
```

**Terminal 4 – Rerank (port 8004)**

```bash
cd /path/to/ai_projects
source .venv/bin/activate
export PYTHONPATH=$PWD
pip install -r services/rerank/requirements.txt
cd services/rerank && uvicorn app.main:app --host 0.0.0.0 --port 8004
```

**Terminal 5 – Ingestion (port 8005)**

```bash
cd /path/to/ai_projects
source .venv/bin/activate
export PYTHONPATH=$PWD
export EMBEDDING_URL=http://localhost:8001
export RETRIEVAL_URL=http://localhost:8002
pip install -r services/ingestion/requirements.txt
cd services/ingestion && uvicorn app.main:app --host 0.0.0.0 --port 8005
```

**Terminal 6 – RAG Orchestration (port 8006)**

```bash
cd /path/to/ai_projects
source .venv/bin/activate
export PYTHONPATH=$PWD
export EMBEDDING_URL=http://localhost:8001
export RETRIEVAL_URL=http://localhost:8002
export RERANK_URL=http://localhost:8004
export GENERATION_URL=http://localhost:8003
pip install -r services/rag_orchestration/requirements.txt
cd services/rag_orchestration && uvicorn app.main:app --host 0.0.0.0 --port 8006
```

**Terminal 7 – Gateway (port 8000)**

```bash
cd /path/to/ai_projects
source .venv/bin/activate
export PYTHONPATH=$PWD
export RAG_URL=http://localhost:8006
export INGESTION_URL=http://localhost:8005
pip install -r services/gateway/requirements.txt
cd services/gateway && uvicorn app.main:app --host 0.0.0.0 --port 8000
```

**Terminal 8 – MCP Server (port 8007, optional)**

```bash
cd /path/to/ai_projects
source .venv/bin/activate
export PYTHONPATH=$PWD
export RAG_URL=http://localhost:8006
pip install -r services/mcp_server/requirements.txt
cd services/mcp_server && python -m app.server
```

## Step 6: Verify local setup

With all services running:

```bash
curl http://localhost:8000/health
curl -X POST http://localhost:8000/v1/ingest/text \
  -H "Content-Type: application/json" \
  -d '{"text": "RAG combines retrieval and generation.", "collection": "default"}'
curl -X POST http://localhost:8000/v1/rag/query \
  -H "Content-Type: application/json" \
  -d '{"query": "What is RAG?", "top_k": 3, "rerank": true}'
```

## Local: Minimum set for RAG only

If you only need the RAG pipeline (no Gateway or MCP), run in this order:

1. Qdrant (Docker)
2. Embedding (8001)
3. Retrieval (8002)
4. Generation (8003)
5. Rerank (8004)
6. RAG Orchestration (8006)

Then call `http://localhost:8006/query` instead of the gateway.

---

## Troubleshooting

| Issue | What to check |
|-------|----------------|
| `ModuleNotFoundError: No module named 'shared'` | Run from project root with `export PYTHONPATH=$PWD` and ensure `pip install -e packages/shared` was run. |
| Connection refused to embedding/retrieval/etc. | Start services in dependency order; for local runs use `http://localhost:PORT` in env vars. |
| Qdrant connection failed | Ensure Qdrant is running on 6333 (`docker ps` if using Docker). Set `QDRANT_HOST=localhost` for local runs. |
| OpenAI API errors | Set `OPENAI_API_KEY` in the environment where the Generation service runs. |
| Embedding/Rerank slow first run | First request downloads models (~100–400 MB); wait a minute and retry. |
| Some ports (8000, 8002, 8006) not reachable | Run `bash scripts/check-services.sh`. With Docker: `docker compose ps` and `docker compose logs <service>`. Start all with `docker compose up -d` (no `--build` needed after first build). Locally: start every service in order; retrieval needs Qdrant on 6333. |

---

## Next steps

- API overview and endpoints: [README.md](../README.md#api-summary)
- Architecture and design: [RAG_ARCHITECTURE.md](RAG_ARCHITECTURE.md)
- Environment reference: [.env.example](../.env.example)
