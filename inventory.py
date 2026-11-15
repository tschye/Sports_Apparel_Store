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
                "reorder": int(row["reorder"])
            }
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
                inventory[item]["reorder"]
            ])

def view_inventory(inventory):
    print("\n===== CURRENT INVENTORY =====")
    for item in inventory:
        print("Product:", item)
        print("Price: $", inventory[item]["price"])
        print("Quantity:", inventory[item]["qty"])
        print("Reorder Level:", inventory[item]["reorder"])
        print("------------------------")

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
        "reorder": int(reorder)
    }
    print(item, "has been added or updated successfully.")
