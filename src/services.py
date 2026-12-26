"""Business rules and validation for the inventory application."""

from . import repository


def add_supplier(name, phone, email):
    name = name.strip()
    if not name:
        raise ValueError("Supplier name cannot be empty.")
    return repository.add_supplier(name, phone.strip(), email.strip())


def add_product(name, price, quantity, minimum_stock, supplier_id=None):
    name = name.strip()
    if not name:
        raise ValueError("Product name cannot be empty.")
    if price < 0:
        raise ValueError("Price cannot be negative.")
    if quantity < 0 or minimum_stock < 0:
        raise ValueError("Stock values cannot be negative.")
    if supplier_id == 0:
        supplier_id = None
    return repository.add_product(name, price, quantity, minimum_stock, supplier_id)


def update_stock(product_id, movement_type, quantity, note=""):
    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero.")
    if movement_type not in ("IN", "OUT"):
        raise ValueError("Movement must be IN or OUT.")
    return repository.change_stock(product_id, movement_type, quantity, note.strip())
