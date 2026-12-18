import os

import httpx


OLLAMA_URL = os.getenv(
    "OLLAMA_URL",
    "http://host.docker.internal:11434/api/chat",
)
MODEL_NAME = os.getenv("MODEL_NAME", "qwen3.5:4b")


async def ask_model(messages: list[dict], tools: list[dict] | None = None,) -> dict:
    payload = {
        "model":MODEL_NAME,
        "messages": messages,
        "think": False,
        "stream": False,
        "options": {
            "temperature": 0,
            "num_ctx": 16384,
        },
    }

    if tools:
        payload["tools"] = tools

    async with httpx.AsyncClient(timeout=130) as client:
        response = await client.post(OLLAMA_URL, json=payload)
        response.raise_for_status()
        data = response.json()

    return data
