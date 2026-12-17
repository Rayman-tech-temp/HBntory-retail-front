from product_mcp.clients.product_api import ProductAPI
from typing import Any
import httpx

api = ProductAPI()
PRODUCT_FIELDS = (
    "id",
    "title",
    "description",
    "category",
    "price",
    "stock",
    "brand",
    "sku",
    "availabilityStatus",
    "thumbnail",
)

LIST_PRODUCT_FIELDS = PRODUCT_FIELDS[:-1]


async def list_products() -> list[dict[str, Any]]:
    """Return the products"""
    result = await api.list_products()
    return [
        {
            field: product.get(field)
            for field in LIST_PRODUCT_FIELDS
        }
        for product in result["products"]
    ]


async def get_product(product_id: int) -> dict[str, Any]:
    """Return product ID"""
    try:
        product = await api.get_product(product_id)
        return {
            field: product.get(field)
            for field in PRODUCT_FIELDS
        }

    except httpx.HTTPStatusError as error:
        if error.response.status_code == 404:
            return {"error": "Product not found"}
        raise
