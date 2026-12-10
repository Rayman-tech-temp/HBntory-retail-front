"""placeholder imoprt"""
from typing import Any


PRODUCTS: list[dict[str, Any]] = [ #PLACEHOLDER UNTIL API IS FINISHED
    {
        "id": 1,
        "title": "Placeholder Item",
        "category": "Placeholder category",
        "price": 1.99,
    }
]


def list_products() -> list[dict[str, Any]]:
    """Return the placeholder products"""
    return PRODUCTS


def get_product(product_id: int) -> dict[str, Any]:
    """Return placeholder product ID"""
    for product in PRODUCTS:
        if product["id"] == product_id:
            return product

    return {"error": "Product not found"}