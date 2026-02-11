FROM python:3.11-slim
WORKDIR /app
COPY packages/shared /app/packages/shared
COPY services/ingestion/requirements.txt /app/services/ingestion/requirements.txt
RUN pip install --no-cache-dir -e /app/packages/shared
RUN pip install --no-cache-dir -r /app/services/ingestion/requirements.txt
COPY services/ingestion /app/services/ingestion
WORKDIR /app/services/ingestion
ENV PYTHONPATH=/app/services/ingestion:/app
EXPOSE 8005
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8005"]
