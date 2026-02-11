FROM python:3.11-slim
WORKDIR /app
COPY services/mcp_server/requirements.txt /app/services/mcp_server/requirements.txt
RUN pip install --no-cache-dir -r /app/services/mcp_server/requirements.txt
COPY services/mcp_server /app/services/mcp_server
WORKDIR /app/services/mcp_server
ENV PYTHONPATH=/app/services/mcp_server
EXPOSE 8007
CMD ["python", "-m", "app.server"]
