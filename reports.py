import matplotlib.pyplot as plt

def show_sales_report(sales):
    if len(sales) == 0:
        print("\nNo sales have been recorded yet.")
        return

    total_revenue = 0
    total_units = 0
    product_totals = {}

    for sale in sales:
        total_revenue = total_revenue + sale["total"]
        total_units = total_units + sale["qty"]

        item = sale["item"]

        if item in product_totals:
            product_totals[item] = product_totals[item] + sale["qty"]
        else:
            product_totals[item] = sale["qty"]

    best_seller = ""
    best_seller_units = 0

    for item in product_totals:
        if product_totals[item] > best_seller_units:
            best_seller = item
            best_seller_units = product_totals[item]

    average_sale = total_revenue / len(sales)

    print("\n========================================")
    print("              SALES REPORT")
    print("========================================")
    print("Total Transactions: ", len(sales))
    print("Total Units Sold:   ", total_units)
    print("Total Revenue:      $", format(total_revenue, ".2f"))
    print("Average Sale:       $", format(average_sale, ".2f"))
    print("----------------------------------------")
    print("BEST-SELLING PRODUCT")
    print(best_seller, "-", best_seller_units, "units sold")
    print("----------------------------------------")
    print("SALES BY PRODUCT")

    for item in product_totals:
        print(item, "-", product_totals[item], "units sold")
    print("========================================")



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

    # Chart 1
    plt.figure(figsize=(9, 5))
    plt.bar(product_totals.keys(), product_totals.values())
    plt.title("Total Units Sold by Product", fontsize=14)
    plt.xlabel("Product", fontsize=11)
    plt.ylabel("Units Sold", fontsize=11)
    plt.grid(axis="y", linestyle="--", alpha=0.4)
    plt.tight_layout()
    plt.savefig("units_sold_by_product.png", dpi=300)
    plt.show()

    # Chart 2
    plt.figure(figsize=(9, 5))
    plt.plot(daily_revenue.keys(), daily_revenue.values(),
             marker="o", linewidth=2)
    plt.title("Daily Sales Revenue", fontsize=14)
    plt.xlabel("Date", fontsize=11)
    plt.ylabel("Revenue ($)", fontsize=11)
    plt.xticks(rotation=45)
    plt.grid(axis="y", linestyle="--", alpha=0.4)
    plt.tight_layout()
    plt.savefig("revenue_by_day.png", dpi=300)
    plt.show()
    print("\nCharts saved successfully!")

