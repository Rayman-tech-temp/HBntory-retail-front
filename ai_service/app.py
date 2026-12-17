import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from ai_service.agent import answer_question


app = FastAPI()

# Use the local client origin by default. Set CLIENT_ORIGIN to the deployed
# client URL in production instead of allowing every origin.
CLIENT_ORIGIN = os.getenv(
    "CLIENT_ORIGIN",
    "http://127.0.0.1:8080",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[CLIENT_ORIGIN],
    allow_credentials=False,
    allow_methods=["POST"],
    allow_headers=["Content-Type"],
)


class QuestionRequest(BaseModel):
    question: str


@app.get("/health")
async def health():
    return {
        "status": "ok",
        "service": "ai-service",
    }


@app.post("/ask")
async def ask(request: QuestionRequest):
    answer = await answer_question(request.question)
    return {
        "answer": answer,
    }
