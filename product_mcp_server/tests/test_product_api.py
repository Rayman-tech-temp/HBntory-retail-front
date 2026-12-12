import pytest
from product_mcp.clients.product_api import ProductAPI


@pytest.mark.asyncio
async def test_product_api():
    api = ProductAPI()

    result = await api.list_products()

    assert hasattr(api, "list_products")
    assert hasattr(api, "get_product")


@pytest.mark.asyncio
async def test_get_product():
    api = ProductAPI()

    product = await api.get_product(1)

    assert product["id"] == 1
    assert product["title"] == "Essence Mascara Lash Princess"