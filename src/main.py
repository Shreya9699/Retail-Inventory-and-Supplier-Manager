"""Command-line menu for Retail Inventory and Supplier Manager."""

from . import repository, services


def show_products():
    products = repository.get_products()
    if not products:
        print("\nNo products found.")
        return
    print("\nID | Product | Price | Quantity | Minimum | Supplier")
    print("-" * 72)
    for p in products:
        print(f"{p['product_id']} | {p['name']} | Rs.{p['price']:.2f} | "
              f"{p['quantity']} | {p['minimum_stock']} | {p['supplier_name'] or '-'}")


def show_suppliers():
    suppliers = repository.get_suppliers()
    if not suppliers:
        print("\nNo suppliers found.")
        return
    print("\nID | Supplier | Phone | Email")
    for s in suppliers:
        print(f"{s['supplier_id']} | {s['name']} | {s['phone']} | {s['email']}")


def choose_supplier():
    show_suppliers()
    value = input("Supplier ID (press Enter for none): ").strip()
    return int(value) if value else None


def main():
    repository.create_tables()
    repository.seed_sample_data()

    while True:
        print("""
========== RETAIL INVENTORY MANAGER ==========
1. Add product
2. View products
3. Update product details
4. Delete product
5. Add supplier
6. View suppliers
7. Stock in
8. Stock out
9. View low-stock products
10. View stock movement history
0. Exit
""")
        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                name = input("Product name: ")
                price = float(input("Price: "))
                quantity = int(input("Opening quantity: "))
                minimum = int(input("Minimum stock level: "))
                supplier_id = choose_supplier()
                product_id = services.add_product(name, price, quantity, minimum, supplier_id)
                print(f"Product added. Product ID: {product_id}")

            elif choice == "2":
                show_products()

            elif choice == "3":
                product_id = int(input("Product ID to update: "))
                product = repository.get_product(product_id)
                if not product:
                    print("Product not found.")
                    continue
                name = input(f"New name [{product['name']}]: ").strip() or product["name"]
                price_text = input(f"New price [{product['price']}]: ").strip()
                minimum_text = input(f"New minimum stock [{product['minimum_stock']}]: ").strip()
                price = float(price_text) if price_text else product["price"]
                minimum = int(minimum_text) if minimum_text else product["minimum_stock"]
                supplier_id = choose_supplier()
                if repository.update_product(product_id, name, price, minimum, supplier_id):
                    print("Product details updated.")
                else:
                    print("Product not found.")

            elif choice == "4":
                product_id = int(input("Product ID to delete: "))
                print("Product deleted." if repository.delete_product(product_id)
                      else "Product not found.")

            elif choice == "5":
                name = input("Supplier name: ")
                phone = input("Phone: ")
                email = input("Email: ")
                supplier_id = services.add_supplier(name, phone, email)
                print(f"Supplier added. Supplier ID: {supplier_id}")

            elif choice == "6":
                show_suppliers()

            elif choice in ("7", "8"):
                product_id = int(input("Product ID: "))
                quantity = int(input("Quantity: "))
                note = input("Note (optional): ")
                movement = "IN" if choice == "7" else "OUT"
                ok, message = services.update_stock(product_id, movement, quantity, note)
                print(message)

            elif choice == "9":
                low = repository.get_low_stock()
                if not low:
                    print("No low-stock products.")
                else:
                    print("\nLOW STOCK ALERT")
                    for p in low:
                        print(f"{p['name']}: {p['quantity']} left "
                              f"(minimum: {p['minimum_stock']})")

            elif choice == "10":
                movements = repository.get_stock_movements()
                if not movements:
                    print("No stock movements recorded.")
                for m in movements:
                    print(f"{m['created_at']} | {m['product_name']} | "
                          f"{m['movement_type']} {m['quantity']} | {m['note']}")

            elif choice == "0":
                print("Thank you for using the system.")
                break
            else:
                print("Invalid choice. Please try again.")

        except (ValueError, TypeError) as error:
            print(f"Input error: {error}")
        except Exception as error:
            print(f"Something went wrong: {error}")


if __name__ == "__main__":
    main()
