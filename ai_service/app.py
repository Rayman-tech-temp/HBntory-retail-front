from fastapi import FastAPI
from pydantic import BaseModel
from ai_service.agent import answer_question


app = FastAPI()


class QuestionRequest(BaseModel):
    question: str


@app.post("/ask")
async def ask(request: QuestionRequest):
    answer = await answer_question(request.question)
    return {
        "answer": answer,
    }