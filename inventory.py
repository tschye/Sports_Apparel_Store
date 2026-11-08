inventory = {
    "Griz Hoodie": {"price": 45.00, "qty": 15, "reorder": 5},
    "Athletic Shirt": {"price": 25.00, "qty": 20, "reorder": 8},
    "Sports Shorts": {"price": 30.00, "qty": 12, "reorder": 4},
    "Baseball Hat": {"price": 22.00, "qty": 10, "reorder": 3}
}

def view_inventory():
    print("\n===== CURRENT INVENTORY =====")
    for item in inventory:
        print("Product:", item)
        print("Price: $", inventory[item]["price"])
        print("Quantity:", inventory[item]["qty"])
        print("Reorder Level:", inventory[item]["reorder"])
        print("------------------------")

def add_or_update_product():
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
