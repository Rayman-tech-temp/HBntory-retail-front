from ai_service.llm_client import ask_model
from ai_service.mcp_client import (call_mcp_tool, get_ollama_tools)
from ai_service.prompts import SYSTEM_PROMPT
import json


async def answer_question(question: str) -> str:
    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT,
        },
        {
            "role": "user",
            "content": question,
        }
    ]
    tools = await get_ollama_tools()
    max_tool_rounds = 5

    for _ in range(max_tool_rounds):
        response = await ask_model(
            messages,
            tools=tools,
        )

        message = response["message"]
        tool_calls = message.get("tool_calls", [])

        if not tool_calls:
            return message.get("content", "")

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

    return "I was unable to complete the request using the available tools."
