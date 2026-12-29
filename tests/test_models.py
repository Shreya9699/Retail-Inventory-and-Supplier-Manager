
import sys
import os
import unittest

sys.path.insert(0, os.path.abspath("src"))

from models import Product, Supplier, StockMovement, PurchaseOrder


class TestModels(unittest.TestCase):

    def test_product(self):
        p = Product("P101", "Pen", 20, 5)
        self.assertEqual(p.name, "Pen")

    def test_invalid_product(self):
        with self.assertRaises(ValueError):
            Product("", "Pen", 20, 5)

    def test_supplier(self):
        s = Supplier("S101", "ABC", "9876543210", "Pune")
        self.assertEqual(s.name, "ABC")

    def test_stock_movement(self):
        m = StockMovement("M101", "P101", "stock-in", 10)
        self.assertEqual(m.quantity, 10)

    def test_purchase_order(self):
        o = PurchaseOrder("PO101", "S101", "P101", 50)
        self.assertEqual(o.status, "Pending")


if __name__ == "__main__":
    unittest.main()
