FROM python:3.11-slim

WORKDIR /app

COPY ai_service/requirements.txt /app/ai_service/requirements.txt

RUN pip install --no-cache-dir -r /app/ai_service/requirements.txt

# The AI service launches the MCP server as a stdio subprocess, so the
# product MCP source must be present in this same image for now.
COPY ai_service /app/ai_service
COPY product_mcp_server /app/product_mcp_server

ENV PYTHONPATH=/app

EXPOSE 8000

CMD ["uvicorn", "ai_service.app:app", "--host", "0.0.0.0", "--port", "8000"]
