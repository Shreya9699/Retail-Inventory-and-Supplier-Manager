"""Simple data models used by the inventory application."""

class Product:
    def __init__(self, product_id, name, price, quantity, minimum_stock, supplier_id=None):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity
        self.minimum_stock = minimum_stock
        self.supplier_id = supplier_id


class Supplier:
    def __init__(self, supplier_id, name, phone, email):
        self.supplier_id = supplier_id
        self.name = name
        self.phone = phone
        self.email = email
