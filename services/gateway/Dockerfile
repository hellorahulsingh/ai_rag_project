FROM python:3.11-slim
WORKDIR /app
COPY services/gateway/requirements.txt /app/services/gateway/requirements.txt
RUN pip install --no-cache-dir -r /app/services/gateway/requirements.txt
COPY services/gateway /app/services/gateway
WORKDIR /app/services/gateway
ENV PYTHONPATH=/app/services/gateway:/app
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
