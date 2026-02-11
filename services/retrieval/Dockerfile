FROM python:3.11-slim

WORKDIR /app
COPY packages/shared /app/packages/shared
COPY services/retrieval/requirements.txt /app/services/retrieval/requirements.txt
RUN pip install --no-cache-dir -e /app/packages/shared
RUN pip install --no-cache-dir -r /app/services/retrieval/requirements.txt
COPY services/retrieval /app/services/retrieval
WORKDIR /app/services/retrieval
ENV PYTHONPATH=/app/services/retrieval:/app
EXPOSE 8002
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8002"]
