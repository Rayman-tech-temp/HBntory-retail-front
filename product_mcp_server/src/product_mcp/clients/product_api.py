import os
from typing import Any
import httpx

BASE_URL = "https://dummyjson.com"


class ProductAPI:
    def __init__(self) -> None:
        self.base_url = os.getenv("API_URL", BASE_URL).rstrip("/")

    async def list_products(self) -> dict[str, Any]:
        """Return all products from external API"""
        async with httpx.AsyncClient(timeout=10) as client:
            response = await client.get(f"{self.base_url}/products")
            response.raise_for_status()
            return response.json()

    async def get_product(self, product_id: int)-> dict[str, Any]:
        """Return a single product from the external API"""
        async with httpx.AsyncClient(timeout=10) as client:
            response = await client.get(f"{self.base_url}/products/{product_id}")
            response.raise_for_status()
            return response.json()
