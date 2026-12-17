from ai_service.llm_client import ask_model
from ai_service.mcp_client import (call_mcp_tool, get_ollama_tools)
from ai_service.prompts import SYSTEM_PROMPT
import json


def collect_thumbnails(value) -> list[str]:
    """Find product thumbnail URLs in MCP tool results."""
    thumbnails = []

    if isinstance(value, dict):
        thumbnail = value.get("thumbnail")
        if isinstance(thumbnail, str) and thumbnail.startswith(("http://", "https://")):
            thumbnails.append(thumbnail)
        for child in value.values():
            thumbnails.extend(collect_thumbnails(child))
    elif isinstance(value, list):
        for child in value:
            thumbnails.extend(collect_thumbnails(child))

    return list(dict.fromkeys(thumbnails))


async def answer_question(
    question: str,
    history: list[dict[str, str]] | None = None,
) -> dict:
    recent_history = [
        {
            "role": message["role"],
            "content": message["content"],
        }
        for message in (history or [])
        if message.get("role") in {"user", "assistant"}
        and isinstance(message.get("content"), str)
    ][-10:]
    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT,
        },
        *recent_history,
        {"role": "user", "content": question},
    ]
    tools = await get_ollama_tools()
    max_tool_rounds = 5
    thumbnails = []

    for _ in range(max_tool_rounds):
        response = await ask_model(
            messages,
            tools=tools,
        )

        message = response["message"]
        tool_calls = message.get("tool_calls", [])

        if not tool_calls:
            return {
                "answer": message.get("content", ""),
                "images": thumbnails,
            }

        messages.append(message)

        for tool_call in tool_calls:
            function = tool_call["function"]
            tool_name = function["name"]
            arguments = function.get("arguments", {})

            if isinstance(arguments, str):
                arguments = json.loads(arguments)

            try:
                tool_result = await call_mcp_tool(
                    tool_name,
                    arguments,
                )
            except Exception:
                tool_result = {
                    "error": (
                        "The requested inventory information is temporarily "
                        "unavailable. Please try again later."
                    )
                }

            messages.append(
                {
                    "role": "tool",
                    "content": json.dumps(tool_result),
                }
            )

            thumbnails.extend(collect_thumbnails(tool_result))
            thumbnails = list(dict.fromkeys(thumbnails))

    return {
        "answer": "I was unable to complete the request using the available tools.",
        "images": thumbnails,
    }
