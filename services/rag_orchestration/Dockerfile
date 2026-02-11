FROM python:3.11-slim
WORKDIR /app
COPY packages/shared /app/packages/shared
COPY services/rag_orchestration/requirements.txt /app/services/rag_orchestration/requirements.txt
RUN pip install --no-cache-dir -e /app/packages/shared
RUN pip install --no-cache-dir -r /app/services/rag_orchestration/requirements.txt
COPY services/rag_orchestration /app/services/rag_orchestration
WORKDIR /app/services/rag_orchestration
ENV PYTHONPATH=/app/services/rag_orchestration:/app
EXPOSE 8006
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8006"]
