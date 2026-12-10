import inventory
import sales
import reports
import simulation

def show_menu():
    print("\n========================================")
    print("         SPORTS APPAREL STORE")
    print("       Inventory & Sales Manager")
    print("========================================")
    print("               MAIN MENU")
    print("----------------------------------------")
    print("  1. View Inventory")
    print("  2. Add or Update Product")
    print("  3. Restock Product")
    print("  4. Record a Sale")
    print("  5. Show Low-Stock Alerts")
    print("  6. View Sales Report")
    print("  7. View Sales Charts")
    print("  8. Run Inventory Simulation")
    print("  9. Save and Exit")
    print("========================================")

def main():
    inventory_data = inventory.load_inventory()
    sales_data = sales.load_sales()

    choice = ""
    while choice != "9":
        show_menu()
        choice = input("Choose an option: ")
        if choice == "1":
            inventory.view_inventory(inventory_data)
        elif choice == "2":
            inventory.add_or_update_product(inventory_data)
        elif choice == "3":
            inventory.restock_product(inventory_data)
        elif choice == "4":
            sales.record_sale(inventory_data, sales_data)
        elif choice == "5":
            inventory.show_low_stock_alerts(inventory_data)
        elif choice == "6":
            reports.show_sales_report(sales_data)
        elif choice == "7":
            reports.show_sales_charts(sales_data)
        elif choice == "8":
            simulation.run_simulation()
        elif choice == "9":
            inventory.save_inventory(inventory_data)
            sales.save_sales(sales_data)
            print("Inventory and sales saved successfully.")
            print("Thank you for using Sports Apparel Store Manager!")
main()
