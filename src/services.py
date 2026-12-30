
def record_stock_movement(product, movement_type, quantity):

    if quantity <= 0:
        raise ValueError("Quantity must be positive")

    if movement_type == "stock-in":
        product.quantity += quantity

    elif movement_type == "stock-out":
        if quantity > product.quantity:
            raise ValueError("Insufficient stock")

        product.quantity -= quantity

    else:
        raise ValueError("Invalid movement type")

    return product.quantity
