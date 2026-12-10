import csv

def load_sales():
    sales = []
    with open("sales.csv", "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            sale = {
                "date": row["date"],
                "item": row["item"],
                "qty": int(row["qty"]),
                "total": float(row["total"])}
            sales.append(sale)
    return sales

def save_sales(sales):
    with open("sales.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["date", "item", "qty", "total"])
        for sale in sales:
            writer.writerow([
                sale["date"],
                sale["item"],
                sale["qty"],
                sale["total"]])

def record_sale(inventory, sales):
    print("\n===== RECORD A SALE =====")
    date = input("Enter sale date (YYYY-MM-DD): ")
    if date == "":
        print("Date cannot be empty.")
        return
    item = input("Enter product name: ")
    if item not in inventory:
        print("That product does not exist.")
        return
    qty = input("Enter quantity sold: ")
    if not qty.isdigit():
        print("Invalid quantity. Please enter a whole number.")
        return
    if int(qty) <= 0:
        print("Quantity must be greater than zero.")
        return
    if int(qty) > inventory[item]["qty"]:
        print("Not enough inventory available.")
        return
    total = int(qty) * inventory[item]["price"]
    inventory[item]["qty"] = inventory[item]["qty"] - int(qty)
    sale = {
        "date": date,
        "item": item,
        "qty": int(qty),
        "total": total}
    sales.append(sale)

    print("\n========================================")
    print("         SALE RECORDED SUCCESSFULLY!")
    print("========================================")
    print("Product:             ", item)
    print("Quantity Sold:       ", qty)
    print("Total:               $", format(total, ".2f"))
    print("Remaining Inventory: ", inventory[item]["qty"])
    print("========================================")

