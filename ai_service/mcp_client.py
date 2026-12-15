import os
import sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


PROJECT_ROOT = Path(__file__).resolve().parents[1]
MCP_SERVER = PROJECT_ROOT / "product_mcp_server" / "src" / "product_mcp" / "server.py"


async def list_mcp_tools():
    environment = os.environ.copy()
    environment["PYTHONPATH"] = str(
        PROJECT_ROOT / "product_mcp_server" / "src"
    )

    server_parameters = StdioServerParameters(
        command=sys.executable,
        args=[str(MCP_SERVER)],
        env=environment,
        cwd=PROJECT_ROOT,
    )

    async with stdio_client(server_parameters) as streams:
        async with ClientSession(*streams) as session:
            await session.initialize()
            result = await session.list_tools()
            return result.tools

async def call_mcp_tool(tool_name: str, arguments: dict,):
    environment = os.environ.copy()
    environment["PYTHONPATH"] = str(
    PROJECT_ROOT / "product_mcp_server" / "src"
    )

    server_parameters = StdioServerParameters(
        command=sys.executable,
        args=[str(MCP_SERVER)],
        env=environment,
        cwd=PROJECT_ROOT,
    )

    async with stdio_client(server_parameters) as streams:
        async with ClientSession(*streams) as session:
            await session.initialize()
            result = await session.call_tool(
                tool_name,
                arguments,
            )
            return result.structured_content

def convert_tool_ollama(tool) -> dict:
    return {
        "type": "function",
        "function": {
            "name": tool.name,
            "description": tool.description or "",
            "parameters": tool.input_schema,
        },
    }

async def get_ollama_tools() -> list[dict]:
    mcp_tools = await list_mcp_tools()
    return [
        convert_tool_ollama(tool)
        for tool in mcp_tools
    ]
