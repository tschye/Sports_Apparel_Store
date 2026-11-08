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
