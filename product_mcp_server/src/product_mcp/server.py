from mcp.server.mcpserver import MCPServer

from product_mcp.tools.branches import (
    check_product_stock,
    find_product_branches,
    get_branch_stock,
    list_branches,
)
from product_mcp.tools.products import get_product, list_products


server = MCPServer(
    name="HBntory Product Server",
    version="0.1.0",
)


server.tool()(list_products)
server.tool()(get_product)
server.tool()(list_branches)
server.tool()(get_branch_stock)
server.tool()(check_product_stock)
server.tool()(find_product_branches)


if __name__ == "__main__":
    server.run(transport="stdio")
