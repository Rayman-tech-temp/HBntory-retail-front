from product_mcp.tools.products import get_product
from product_mcp.tools.products import list_products
import pytest


@pytest.mark.asyncio
async def test_get_existing_product():
    product = await get_product(1)

    assert product["id"] == 1
    assert product["title"] == "Essence Mascara Lash Princess"


@pytest.mark.asyncio
async def test_list_products():
    products = await list_products()

    assert isinstance(products, list)
    assert len(products) > 0


@pytest.mark.asyncio
async def test_get_missing_product():
    no_product = await get_product(999)

    assert no_product["error"] == "Product not found"
