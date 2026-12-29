
# ==========================================
# 1. PRODUCT VALIDATION
# ==========================================

def validate_product(name, quantity, reorder_level):

    if not isinstance(name, str) or not name.strip():
        raise ValueError("Product name cannot be empty")

    if type(quantity) is not int or quantity < 0:
        raise ValueError("Quantity must be a non-negative integer")

    if type(reorder_level) is not int or reorder_level < 0:
        raise ValueError("Reorder level must be non-negative")

    return True


# ==========================================
# 2. SUPPLIER VALIDATION
# ==========================================

def validate_supplier(name, phone, address):

    if not isinstance(name, str) or not name.strip():
        raise ValueError("Supplier name cannot be empty")

    if not isinstance(phone, str) or not phone.strip():
        raise ValueError("Supplier phone cannot be empty")

    if not isinstance(address, str) or not address.strip():
        raise ValueError("Supplier address cannot be empty")

    return True


# ==========================================
# 3. STOCK QUANTITY VALIDATION
# ==========================================

def validate_stock_quantity(quantity):

    if type(quantity) is not int or quantity <= 0:
        raise ValueError(
            "Stock quantity must be a positive integer"
        )

    return True


# ==========================================
# 4. STOCK IN
# ==========================================

def calculate_stock_in(current_stock, quantity):

    if type(current_stock) is not int or current_stock < 0:
        raise ValueError("Invalid current stock")

    validate_stock_quantity(quantity)

    new_stock = current_stock + quantity

    return new_stock


# ==========================================
# 5. STOCK OUT
# ==========================================

def calculate_stock_out(current_stock, quantity):

    if type(current_stock) is not int or current_stock < 0:
        raise ValueError("Invalid current stock")

    validate_stock_quantity(quantity)

    if quantity > current_stock:
        raise ValueError("Insufficient stock available")

    new_stock = current_stock - quantity

    return new_stock


# ==========================================
# 6. GENERAL STOCK MOVEMENT
# ==========================================

def calculate_new_stock(current_stock, movement_type, quantity):

    if movement_type == "stock-in":

        return calculate_stock_in(current_stock, quantity)

    elif movement_type == "stock-out":

        return calculate_stock_out(current_stock, quantity)

    else:

        raise ValueError("Invalid stock movement type")


# ==========================================
# 7. LOW STOCK ALERT
# ==========================================

def is_low_stock(product):

    return product.quantity <= product.reorder_level


def get_low_stock_products(products):

    low_stock = []

    for product in products:

        if is_low_stock(product):
            low_stock.append(product)

    return low_stock


# ==========================================
# 8. PURCHASE ORDER VALIDATION
# ==========================================

def validate_purchase_order(quantity, status):

    if type(quantity) is not int or quantity <= 0:
        raise ValueError(
            "Purchase quantity must be positive"
        )

    valid_statuses = [
        "Pending",
        "Approved",
        "Completed",
        "Cancelled"
    ]

    if status not in valid_statuses:
        raise ValueError("Invalid purchase order status")

    return True


# ==========================================
# 9. PRODUCT AVAILABILITY CHECK
# ==========================================

def check_product_availability(product, requested_quantity):

    validate_stock_quantity(requested_quantity)

    if requested_quantity > product.quantity:
        return False

    return True


# ==========================================
# 10. INVENTORY VALUE CALCULATION
# ==========================================

def calculate_inventory_value(products):

    total_value = 0

    for product in products:

        total_value += product.quantity * product.price

    return total_value


# ==========================================
# 11. TESTING BUSINESS RULES
# ==========================================

if __name__ == "__main__":

    print("RETAIL INVENTORY BUSINESS RULES")
    print("--------------------------------")

    # Product validation
    print("\n1. Product Validation")

    try:
        validate_product("Pen", 20, 5)
        print("Product validation successful")

    except ValueError as error:
        print(error)

    # Supplier validation
    print("\n2. Supplier Validation")

    try:
        validate_supplier(
            "ABC Suppliers",
            "9876543210",
            "Pune"
        )
        print("Supplier validation successful")

    except ValueError as error:
        print(error)

    # Stock in
    print("\n3. Stock In")

    result = calculate_stock_in(20, 10)

    print("Updated stock:", result)

    # Stock out
    print("\n4. Stock Out")

    result = calculate_stock_out(30, 5)

    print("Updated stock:", result)

    # Insufficient stock
    print("\n5. Insufficient Stock Test")

    try:
        calculate_stock_out(10, 20)

    except ValueError as error:
        print("Validation successful:", error)

    # Purchase order
    print("\n6. Purchase Order Validation")

    try:
        validate_purchase_order(50, "Pending")
        print("Purchase order validation successful")

    except ValueError as error:
        print(error)

    print("\n--------------------------------")
    print("Business Rules Testing Completed")