"""placeholder imoprt"""
from product_mcp.clients.product_api import ProductAPI
from typing import Any
import httpx

api = ProductAPI()


async def list_products() -> list[dict[str, Any]]:
    """Return the placeholder products"""
    result = await api.list_products()
    return result["products"]


async def get_product(product_id: int) -> dict[str, Any]:
    """Return placeholder product ID"""
    try:
        return await api.get_product(product_id)
    except httpx.HTTPStatusError as error:
        if error.response.status_code == 404:
            return {"error": "Product not found"}
        raise