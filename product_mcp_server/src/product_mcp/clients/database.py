import os
from typing import Any

import aiomysql


class DatabaseClient:
    """Small async client for the HBntory MySQL database."""

    def _connection_settings(self) -> dict[str, Any]:
        return {
            "host": os.getenv("DB_HOST", "127.0.0.1"),
            "port": int(os.getenv("DB_PORT", "3306")),
            "user": os.getenv("DB_USER", "hbntory"),
            "password": os.getenv("DB_PASSWORD", "local-password"),
            "db": os.getenv("DB_NAME", "HBntory_retail"),
        }

    async def list_branches(self) -> list[dict[str, Any]]:
        """Return all branches from the database."""
        connection = await aiomysql.connect(**self._connection_settings())

        try:
            async with connection.cursor(aiomysql.DictCursor) as cursor:
                await cursor.execute(
                    """
                    SELECT branch_id, address, post_code AS postcode
                    FROM branches
                    ORDER BY branch_id
                    """
                )
                return list(await cursor.fetchall())
        finally:
            connection.close()

    async def get_branch_stock(self, branch_id: int) -> list[dict[str, Any]]:
        """Return all stock records for one branch."""
        connection = await aiomysql.connect(**self._connection_settings())

        try:
            async with connection.cursor(aiomysql.DictCursor) as cursor:
                await cursor.execute(
                    """
                    SELECT product_id, branch_id, stock, last_updated
                    FROM stock
                    WHERE branch_id = %s
                    ORDER BY product_id
                    """,
                    (branch_id,),
                )
                return list(await cursor.fetchall())
        finally:
            connection.close()

    async def get_product_stock(
        self,
        product_id: int,
        branch_id: int,
    ) -> dict[str, Any] | None:
        """Return one product's stock record at one branch."""
        connection = await aiomysql.connect(**self._connection_settings())

        try:
            async with connection.cursor(aiomysql.DictCursor) as cursor:
                await cursor.execute(
                    """
                    SELECT product_id, branch_id, stock, last_updated
                    FROM stock
                    WHERE product_id = %s AND branch_id = %s
                    """,
                    (product_id, branch_id),
                )
                return await cursor.fetchone()
        finally:
            connection.close()

    async def find_product_branches(self, product_id: int) -> list[dict[str, Any]]:
        """Return branches that have a stock record for one product."""
        connection = await aiomysql.connect(**self._connection_settings())

        try:
            async with connection.cursor(aiomysql.DictCursor) as cursor:
                await cursor.execute(
                    """
                    SELECT s.product_id, s.branch_id, b.address,
                           b.post_code AS postcode, s.stock, s.last_updated
                    FROM stock AS s
                    JOIN branches AS b ON b.branch_id = s.branch_id
                    WHERE s.product_id = %s
                    ORDER BY s.branch_id
                    """,
                    (product_id,),
                )
                return list(await cursor.fetchall())
        finally:
            connection.close()
