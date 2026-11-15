from inventory import load_inventory, save_inventory, view_inventory, add_or_update_product
def show_menu():
    print("\n===== SPORTS APPAREL STORE =====")
    print("1. View Inventory")
    print("2. Add or Update Product")
    print("3. Restock Product")
    print("4. Record a Sale")
    print("5. Show Low-Stock Alerts")
    print("6. View Sales Report")
    print("7. Run 30-Day Simulation")
    print("8. Save and Exit")

def main():
    inventory = load_inventory()
    choice = ""

    while choice != "8":
        show_menu()
        choice = input("Choose an option: ")
        if choice == "8":
            save_inventory(inventory)
            print("Inventory saved successfully.")
            print("Thank you for using Sports Apparel Store Manager!")
        elif choice == "1":
            view_inventory(inventory)
        elif choice == "2":
            add_or_update_product(inventory)
        elif choice == "3":
            print("Coming soon")
        elif choice == "4":
            print("Coming soon")
        elif choice == "5":
            print("Coming soon")
        elif choice == "6":
            print("Coming soon")
        elif choice == "7":
            print("Coming soon")
        else:
            print("Invalid choice. Please select an option from 1 to 8.")
main()
