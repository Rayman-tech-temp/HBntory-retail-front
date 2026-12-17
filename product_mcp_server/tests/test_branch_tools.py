import pytest

from product_mcp.tools import branches


class FakeDatabase:
    async def list_branches(self):
        return [
            {
                "branch_id": 0,
                "address": "1234 Collins St, Docklands",
                "postcode": "3008",
            }
        ]

    async def get_branch_stock(self, branch_id):
        return [
            {
                "product_id": 3,
                "branch_id": branch_id,
                "stock": 100,
            }
        ]

    async def get_product_stock(self, product_id, branch_id):
        if product_id == 3 and branch_id == 0:
            return {
                "product_id": product_id,
                "branch_id": branch_id,
                "stock": 100,
            }
        return None

    async def find_product_branches(self, product_id):
        return [
            {
                "product_id": product_id,
                "branch_id": 0,
                "address": "1234 Collins St, Docklands",
                "postcode": "3008",
                "stock": 100,
            }
        ]


@pytest.fixture
def fake_database(monkeypatch):
    fake = FakeDatabase()
    monkeypatch.setattr(branches, "database", fake)
    return fake


@pytest.mark.asyncio
async def test_list_branches(fake_database):
    result = await branches.list_branches()

    assert result[0]["address"] == "1234 Collins St, Docklands"


@pytest.mark.asyncio
async def test_get_branch_stock(fake_database):
    result = await branches.get_branch_stock(0)

    assert result[0]["product_id"] == 3
    assert result[0]["stock"] == 100


@pytest.mark.asyncio
async def test_check_product_stock(fake_database):
    result = await branches.check_product_stock(3, 0)

    assert result["stock"] == 100


@pytest.mark.asyncio
async def test_check_product_stock_missing_record(fake_database):
    result = await branches.check_product_stock(999, 0)

    assert result["error"] == "No stock record found"


@pytest.mark.asyncio
async def test_find_product_branches(fake_database):
    result = await branches.find_product_branches(3)

    assert result[0]["branch_id"] == 0
