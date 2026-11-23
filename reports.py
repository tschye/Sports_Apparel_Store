import matplotlib.pyplot as plt
def show_sales_report(sales):
    print("\n===== SALES REPORT =====")

    if len(sales) == 0:
        print("No sales have been recorded yet.")
        return

    total_sales = 0
    total_units = 0
    total_revenue = 0
    product_totals = {}

    for sale in sales:
        total_sales = total_sales + 1
        total_units = total_units + sale["qty"]
        total_revenue = total_revenue + sale["total"]

        item = sale["item"]

        if item in product_totals:
            product_totals[item] = product_totals[item] + sale["qty"]
        else:
            product_totals[item] = sale["qty"]

    average_sale = total_revenue / total_sales

    top_product = ""
    top_quantity = 0

    for item in product_totals:
        if product_totals[item] > top_quantity:
            top_product = item
            top_quantity = product_totals[item]

    print("Number of sales:", total_sales)
    print("Total units sold:", total_units)
    print("Total revenue: $", round(total_revenue, 2))
    print("Average sale: $", round(average_sale, 2))
    print("Best-selling product:", top_product)
    print("Units sold:", top_quantity)

    print("\n===== UNITS SOLD BY PRODUCT =====")

    for item in product_totals:
        print(item + ":", product_totals[item], "units")

def show_sales_charts(sales):
    if len(sales) == 0:
        print("No sales available to create charts.")
        return

    product_totals = {}
    daily_revenue = {}

    for sale in sales:
        item = sale["item"]
        date = sale["date"]
        if item in product_totals:
            product_totals[item] = product_totals[item] + sale["qty"]
        else:
            product_totals[item] = sale["qty"]
        if date in daily_revenue:
            daily_revenue[date] = daily_revenue[date] + sale["total"]
        else:
            daily_revenue[date] = sale["total"]

    plt.figure()
    plt.bar(product_totals.keys(), product_totals.values())
    plt.title("Units Sold by Product")
    plt.xlabel("Product")
    plt.ylabel("Units Sold")
    plt.savefig("units_sold_by_product.png")
    plt.show()
    plt.figure()
    plt.plot(daily_revenue.keys(), daily_revenue.values(), marker="o")
    plt.title("Revenue by Day")
    plt.xlabel("Date")
    plt.ylabel("Revenue ($)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("revenue_by_day.png")
    plt.show()
    print("Charts saved successfully.")
