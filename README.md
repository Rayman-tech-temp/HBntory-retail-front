# HBntory project - online retail web app.
## This project is worked on by Albert Cale and Ray

the Name of the retail businees is yet to be chosen.

the kinds of place hold products will be electronic.

## the High level System Compoents are divided like this:

### Albert 
 - Client Web Interface
 - Backoffice Serviceis

### Cale
 - AI Query Service
 - Product MCP Server

### Ray
 - External Product API
 - Relational Database

## REST API IS USED FOR THIS PROJECT

## AI use guide
Herbert will assist you with any questions you have regarding the stock and available products.
He is able to help you by accessing the database and relaying information back to you for any question you have regarding any item in the database.
He will not provide irrelevent information and is only 


## USE THIS FOR LOCAL AI SETUP WITHOUT DOCKER
Use three terminals.

Terminal 1: make sure Ollama is running:
ollama list
If it is not running:
ollama serve

Terminal 2: start the AI service locally:
***
cd HBntory-retail-front

source .venv/bin/activate

export CLIENT_ORIGIN="http://127.0.0.1:8080"

PYTHONPATH=. \
python -m uvicorn ai_service.app:app --reload --port 8000
***

Terminal 3: start the public webpage:
***
cd /Users/caledawson/Documents/playground/HBntory/HBntory-retail-front/client_web

python3 -m http.server 8080
***

Open:
http://127.0.0.1:8080
Test AI health:
curl http://127.0.0.1:8000/health
Expected:
{"status":"ok","service":"ai-service"}