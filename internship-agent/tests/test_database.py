import unittest
from unittest.mock import patch

from database import db


class DatabasePoolTests(unittest.IsolatedAsyncioTestCase):
    async def test_memory_database_keeps_schema_and_rows_between_borrows(self):
        self.addAsyncCleanup(db.close_db_pool)
        with patch.object(db, "DB_PATH", ":memory:"):
            await db.init_db()
            await db.execute(
                "INSERT INTO companies (name) VALUES (?)", ("Example Company",)
            )
            row = await db.fetch_one("SELECT name FROM companies")

        self.assertEqual(row["name"], "Example Company")
