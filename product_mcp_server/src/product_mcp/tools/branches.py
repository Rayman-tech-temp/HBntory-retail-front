from typing import Any

import os

from product_mcp.clients.database import DatabaseClient, MockDatabaseClient


database = (
    MockDatabaseClient()
    if os.getenv("USE_MOCK_DATABASE", "false").lower() == "true"
    else DatabaseClient()
)


async def list_branches() -> list[dict[str, Any]]:
    """Return all inventory branches and their addresses."""
    return await database.list_branches()


async def get_branch_stock(branch_id: int) -> list[dict[str, Any]]:
    """Return the stock records for one inventory branch."""
    return await database.get_branch_stock(branch_id)


async def check_product_stock(product_id: int, branch_id: int) -> dict[str, Any]:
    """Return the stock quantity for a product at one branch."""
    result = await database.get_product_stock(product_id, branch_id)

    if result is None:
        return {
            "error": "No stock record found",
            "product_id": product_id,
            "branch_id": branch_id,
        }

    return result


async def find_product_branches(product_id: int) -> list[dict[str, Any]]:
    """Return every branch with a stock record for a product."""
    return await database.find_product_branches(product_id)
