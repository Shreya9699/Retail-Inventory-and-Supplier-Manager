
class Product:
    def __init__(self, product_id, name, quantity, reorder_level):

        if not product_id.strip():
            raise ValueError("Product ID cannot be empty")

        if not name.strip():
            raise ValueError("Product name cannot be empty")

        if quantity < 0:
            raise ValueError("Quantity cannot be negative")

        if reorder_level < 0:
            raise ValueError("Reorder level cannot be negative")

        self.product_id = product_id
        self.name = name
        self.quantity = quantity
        self.reorder_level = reorder_level


class Supplier:
    def __init__(self, supplier_id, name, phone, address):

        if not supplier_id.strip():
            raise ValueError("Supplier ID cannot be empty")

        if not name.strip():
            raise ValueError("Supplier name cannot be empty")

        if not phone.strip():
            raise ValueError("Phone cannot be empty")

        if not address.strip():
            raise ValueError("Address cannot be empty")

        self.supplier_id = supplier_id
        self.name = name
        self.phone = phone
        self.address = address


class StockMovement:
    def __init__(self, movement_id, product_id, movement_type, quantity):

        if not movement_id.strip():
            raise ValueError("Movement ID cannot be empty")

        if not product_id.strip():
            raise ValueError("Product ID cannot be empty")

        if movement_type not in ["stock-in", "stock-out"]:
            raise ValueError("Invalid movement type")

        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero")

        self.movement_id = movement_id
        self.product_id = product_id
        self.movement_type = movement_type
        self.quantity = quantity


class PurchaseOrder:
    def __init__(self, order_id, supplier_id, product_id,
                 quantity, status="Pending"):

        if not order_id.strip():
            raise ValueError("Order ID cannot be empty")

        if not supplier_id.strip():
            raise ValueError("Supplier ID cannot be empty")

        if not product_id.strip():
            raise ValueError("Product ID cannot be empty")

        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        if status not in ["Pending", "Approved", "Completed", "Cancelled"]:
            raise ValueError("Invalid order status")

        self.order_id = order_id
        self.supplier_id = supplier_id
        self.product_id = product_id
        self.quantity = quantity
        self.status = status
