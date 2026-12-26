import sys
import tempfile
import unittest
from pathlib import Path

# Use a separate temporary database for tests.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src import repository, services


class InventoryTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        repository.DB_PATH = Path(self.temp_dir.name) / "test.db"
        repository.DATA_DIR = Path(self.temp_dir.name)
        repository.create_tables()
        self.supplier_id = services.add_supplier("Test Supplier", "1234567890",
                                                 "test@example.test")
        self.product_id = services.add_product("Test Mouse", 100, 5, 2,
                                                self.supplier_id)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_stock_in(self):
        ok, message = services.update_stock(self.product_id, "IN", 3)
        self.assertTrue(ok)
        self.assertEqual(repository.get_product(self.product_id)["quantity"], 8)

    def test_stock_out(self):
        ok, message = services.update_stock(self.product_id, "OUT", 2)
        self.assertTrue(ok)
        self.assertEqual(repository.get_product(self.product_id)["quantity"], 3)

    def test_prevent_stock_below_zero(self):
        ok, message = services.update_stock(self.product_id, "OUT", 10)
        self.assertFalse(ok)
        self.assertEqual(repository.get_product(self.product_id)["quantity"], 5)

    def test_low_stock(self):
        services.update_stock(self.product_id, "OUT", 4)
        self.assertEqual(len(repository.get_low_stock()), 1)

    def test_reject_negative_price(self):
        with self.assertRaises(ValueError):
            services.add_product("Bad Product", -10, 1, 1)


if __name__ == "__main__":
    unittest.main()
