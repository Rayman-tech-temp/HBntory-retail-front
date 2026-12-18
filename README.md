# HBntory

HBntory is an online retail and inventory management application. It includes a public client website, a Flask back-office service, Herbert (an AI assistant), an MCP product server, an external product API, and a relational database.

## Project responsibilities

- Albert: client web interface and back-office service
- Cale: AI query service and product MCP server
- Ray: external product API and relational database

The application uses REST between the web client and AI service. Herbert uses MCP tools to retrieve product information.

## Current status and limitations

- Product information currently comes from DummyJSON.
- `get_product` includes DummyJSON's overall product stock value.
- Branch-specific stock is stored in the project's MySQL database.
- Branch-specific MCP tools are planned but are not yet connected to Herbert.
- The AI service uses the local Ollama model `qwen3.5:4b`.
- The MCP server runs as a subprocess inside the AI service.

## Prerequisites

- Python 3.11 or newer
- Docker Desktop, if using containers
- Ollama, if running the AI service locally or connecting Docker to the host model

## Local Python setup

From the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r ai_service/requirements.txt
python -m pip install -r backoffice/requirements.txt
python -m pip install -e product_mcp_server
```

On Windows, activate the environment with:

```powershell
.venv\Scripts\activate
```

## Ollama setup

```bash
ollama list
ollama pull qwen3.5:4b
```

If Ollama is not running, start it in a separate terminal:

```bash
ollama serve
```

## Run locally without Docker

Use separate terminals.

For a local showcase without Docker or MySQL, enable the in-memory branch
database before starting the AI service:

```bash
export USE_MOCK_DATABASE=true
```

This provides predictable branch and stock data for demonstrations. It does
not persist changes and should not be used as the production database.

### AI service

```bash
cd HBntory-retail-front
source .venv/bin/activate
export CLIENT_ORIGIN="http://127.0.0.1:8080"
PYTHONPATH=. python -m uvicorn ai_service.app:app --reload --port 8000
```

### Public client website

```bash
cd HBntory-retail-front/client_web
python3 -m http.server 8080
```

Open `http://127.0.0.1:8080`.

### Back-office service

The back office requires the database to be running and a valid `DATABASE_URL`.

```bash
cd HBntory-retail-front/backoffice
source ../.venv/bin/activate
python app.py
```

Open `http://127.0.0.1:5000`.

## Environment variables

Create a `.env` file in the repository root. Do not commit it to Git.

```env
MYSQL_ROOT_PASSWORD=local-password
MYSQL_DATABASE=HBntory_retail
MYSQL_USER=hbntory
MYSQL_PASSWORD=local-password
DATABASE_URL=mysql+pymysql://hbntory:local-password@127.0.0.1:3306/HBntory_retail
SECRET_KEY=local-development-secret
```

The AI service also supports `OLLAMA_URL`, `MODEL_NAME`, and `CLIENT_ORIGIN` as variables for conifguration with different AI models.

## API endpoints

Health check:

```bash
curl http://127.0.0.1:8000/health
```

Expected response:

```json
{"status":"ok","service":"ai-service"}
```

Ask Herbert:

```bash
curl -X POST http://127.0.0.1:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question":"What are the details of product 1?"}'
```

## Tests

```bash
source .venv/bin/activate
PYTHONPATH=product_mcp_server/src python -m pytest product_mcp_server/tests
node --check client_web/js/client.js
```

## Docker

Validate the Compose file:

```bash
docker compose config
```

Build and start the services:

```bash
docker compose up --build
```

Expected ports:

- Back office: `5000`
- AI service: `8000`
- MySQL: `3306`

The AI container connects to Ollama running on the host through `host.docker.internal`.

The Docker Compose setup is still being completed. The back-office service requires a valid `backoffice/Dockerfile`, and the database volume must use MySQL's `/var/lib/mysql` path.

## Main components

```
client_web/          Public Herbert chat interface
backoffice/          Flask back-office application and database models
ai_service/          FastAPI AI service and agent loop
product_mcp_server/  MCP server and product tools
database-set-up.sql  Database schema and sample data
docker-compose.yml   Container orchestration configuration
```
