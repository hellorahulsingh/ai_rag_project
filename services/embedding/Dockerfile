FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends build-essential && rm -rf /var/lib/apt/lists/*

COPY packages/shared /app/packages/shared
COPY services/embedding/requirements.txt /app/services/embedding/requirements.txt

RUN pip install --no-cache-dir -e /app/packages/shared
RUN pip install --no-cache-dir -r /app/services/embedding/requirements.txt

COPY services/embedding /app/services/embedding
WORKDIR /app/services/embedding
ENV PYTHONPATH=/app/services/embedding:/app
EXPOSE 8001
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8001"]
