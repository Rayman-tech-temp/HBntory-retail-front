import os
import re

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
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
    history: list[dict[str, str]] = Field(default_factory=list)


def clean_answer(answer: str) -> str:
    """Convert the model's basic Markdown output into readable plain text."""
    answer = answer.replace("\\", "")
    answer = re.sub(r"\*\*(.*?)\*\*", r"\1", answer)
    answer = re.sub(r"__(.*?)__", r"\1", answer)
    answer = re.sub(r"\*([^*\n]+)\*", r"\1", answer)
    answer = re.sub(r"^\s*#{1,6}\s+", "", answer, flags=re.MULTILINE)
    answer = re.sub(r"\s+\*\s+", "\n• ", answer)
    answer = re.sub(r"^\s*(?:[-*+] |\d+\. )", "• ", answer, flags=re.MULTILINE)
    answer = answer.replace("*", "")
    return answer.strip()


@app.get("/health")
async def health():
    return {
        "status": "ok",
        "service": "ai-service",
    }


@app.post("/ask")
async def ask(request: QuestionRequest):
    try:
        answer = await answer_question(request.question, request.history)
    except Exception as error:
        print(f"AI service error: {error}")
        raise HTTPException(
            status_code=503,
            detail="Herbert is temporarily unavailable. Please try again later.",
        ) from error

    return {
        "answer": clean_answer(answer["answer"]),
        "images": answer["images"],
    }
