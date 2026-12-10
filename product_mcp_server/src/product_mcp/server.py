from mcp.server.mcpserver import MCPServer

from product_mcp.tools.products import get_product, list_products


server = MCPServer(
    name="HBnstory Product Server",
    version="0.1.0",
)


server.tool()(list_products)
server.tool()(get_product)


if __name__ == "__main__":
    server.run(transport="stdio")
