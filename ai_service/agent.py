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
    response = await ask_model(
        messages,
        tools=tools,
    )

    message = response["message"]
    tool_calls = message.get("tool_calls", [])
    if not tool_calls:
        return message["content"]

    tool_call = tool_calls[0]

    tool_name = tool_call["function"]["name"]
    arguments = tool_call["function"]["arguments"]

    tool_result = await call_mcp_tool(
        tool_name,
        arguments,
    )

    messages.append(message)
    messages.append(
        {
            "role": "tool",
            "content": json.dumps(tool_result),
        }
    )

    final_response = await ask_model(
        messages,
        tools=tools,
    )
    return final_response["message"]["content"]