
def display_menu():
    print("\n========================================")
    print(" RETAIL INVENTORY AND SUPPLIER MANAGER")
    print("========================================")
    print("1. Product Management")
    print("2. Supplier Management")
    print("3. Stock Management")
    print("4. Search Products")
    print("5. Reports")
    print("6. Purchase Orders")
    print("7. Backup and Export")
    print("0. Exit")
    print("========================================")

def main():
    while True:
        display_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            print("Product Management selected")
        elif choice == "2":
            print("Supplier Management selected")
        elif choice == "3":
            print("Stock Management selected")
        elif choice == "4":
            print("Search Products selected")
        elif choice == "5":
            print("Reports selected")
        elif choice == "6":
            print("Purchase Orders selected")
        elif choice == "7":
            print("Backup and Export selected")
        elif choice == "0":
            print("Thank you for using the system!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()