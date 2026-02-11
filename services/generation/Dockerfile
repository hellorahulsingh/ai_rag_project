FROM python:3.11-slim
WORKDIR /app
COPY packages/shared /app/packages/shared
COPY services/generation/requirements.txt /app/services/generation/requirements.txt
RUN pip install --no-cache-dir -e /app/packages/shared
RUN pip install --no-cache-dir -r /app/services/generation/requirements.txt
COPY services/generation /app/services/generation
WORKDIR /app/services/generation
ENV PYTHONPATH=/app/services/generation:/app
EXPOSE 8003
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8003"]
