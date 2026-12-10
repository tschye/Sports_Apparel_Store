import csv
def load_inventory():
    inventory = {}
    with open("inventory.csv", "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            item = row["item"]
            inventory[item] = {
                "price": float(row["price"]),
                "qty": int(row["qty"]),
                "reorder": int(row["reorder"])}
    return inventory

def save_inventory(inventory):
    with open("inventory.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["item", "price", "qty", "reorder"])
        for item in inventory:
            writer.writerow([
                item,
                inventory[item]["price"],
                inventory[item]["qty"],
                inventory[item]["reorder"]])

def view_inventory(inventory):
    print("\n==============================================")
    print("              CURRENT INVENTORY")
    print("==============================================")
    print(f"{'Product':<20} {'Price':>8} {'Quantity':>10} {'Reorder':>10}")
    print("----------------------------------------------")
    for item in inventory:
        print(f"{item:<20} ${inventory[item]['price']:>7.2f} {inventory[item]['qty']:>10} {inventory[item]['reorder']:>10}")
    print("----------------------------------------------")
    print("Total Products:", len(inventory))
    print("==============================================")

def add_or_update_product(inventory):
    item = input("Enter product name: ")
    if item == "":
        print("Product name cannot be empty.")
        return
    price = input("Enter product price: ")
    if not price.replace(".", "", 1).isdigit() or price.count(".") > 1:
        print("Invalid price. Please enter a number.")
        return
    if float(price) <= 0:
        print("Price must be greater than zero.")
        return
    qty = input("Enter product quantity: ")
    if not qty.isdigit():
        print("Invalid quantity. Please enter a whole number.")
        return
    reorder = input("Enter reorder level: ")
    if not reorder.isdigit():
        print("Invalid reorder level. Please enter a whole number.")
        return
    inventory[item] = {
        "price": float(price),
        "qty": int(qty),
        "reorder": int(reorder)}
    print("\nSUCCESS: Product added or updated!")
    print("Product:", item)

def restock_product(inventory):
    print("\n===== RESTOCK PRODUCT =====")
    item = input("Enter product name: ")
    if item not in inventory:
        print("That product does not exist.")
        return
    quantity = input("Enter quantity to add: ")
    if not quantity.isdigit():
        print("Invalid quantity. Please enter a whole number.")
        return
    if int(quantity) <= 0:
        print("Quantity must be greater than zero.")
        return

    inventory[item]["qty"] = inventory[item]["qty"] + int(quantity)
    print("\nRestock successful!")
    print("Product:", item)
    print("Units added:", quantity)
    print("New inventory:", inventory[item]["qty"])

def show_low_stock_alerts(inventory):
    print("\n===== LOW-STOCK ALERTS =====")
    low_stock_found = False
    for item in inventory:
        if inventory[item]["qty"] <= inventory[item]["reorder"]:
            print("WARNING: LOW STOCK!:", item)
            print("Current quantity:", inventory[item]["qty"])
            print("Reorder level:", inventory[item]["reorder"])
            print("------------------------")
            low_stock_found = True
    if low_stock_found == False:
        print("All products have enough inventory.")
