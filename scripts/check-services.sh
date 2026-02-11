#!/usr/bin/env bash
# Check which RAG services are reachable on localhost.
# Usage: ./scripts/check-services.sh   (or bash scripts/check-services.sh)

set -e
BASE="${BASE:-http://localhost}"

echo "Checking RAG services at $BASE..."
echo ""

for port in 8000 8001 8002 8003 8004 8005 8006 8007; do
  name=""
  case $port in
    8000) name="gateway           " ;;
    8001) name="embedding         " ;;
    8002) name="retrieval         " ;;
    8003) name="generation        " ;;
    8004) name="rerank            " ;;
    8005) name="ingestion         " ;;
    8006) name="rag_orchestration " ;;
    8007) name="mcp_server        " ;;
  esac
  if [ "$port" = "8007" ]; then
    # MCP server may not expose /health; accept any HTTP response (e.g. 404 on /)
    if curl -s -o /dev/null -w '%{http_code}' --connect-timeout 2 "$BASE:$port/health" 2>/dev/null | grep -q '^2'; then
      echo "  $name (port $port): OK"
    elif curl -s -o /dev/null --connect-timeout 2 "$BASE:$port/" 2>/dev/null; then
      echo "  $name (port $port): OK"
    else
      echo "  $name (port $port): NOT reachable"
    fi
  elif curl -sf --connect-timeout 2 "$BASE:$port/health" >/dev/null 2>&1; then
    echo "  $name (port $port): OK"
  else
    echo "  $name (port $port): NOT reachable"
  fi
done

echo ""
echo "For Docker: run 'docker compose ps' to see container status."
echo "To start all: docker compose up -d"
