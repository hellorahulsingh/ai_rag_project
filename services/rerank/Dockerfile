FROM python:3.11-slim
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends build-essential && rm -rf /var/lib/apt/lists/*
COPY packages/shared /app/packages/shared
COPY services/rerank/requirements.txt /app/services/rerank/requirements.txt
RUN pip install --no-cache-dir -e /app/packages/shared
RUN pip install --no-cache-dir -r /app/services/rerank/requirements.txt
COPY services/rerank /app/services/rerank
WORKDIR /app/services/rerank
ENV PYTHONPATH=/app/services/rerank:/app
EXPOSE 8004
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8004"]
