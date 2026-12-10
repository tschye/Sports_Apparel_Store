# Sports Apparel Store

## Business Problem
A small sports apparel store sells products such as hoodies, shirts, shorts, and hats. The store needs a simple way to track inventory and customer purchases. Without a system, it can be difficult to know how much stock is available and which products are selling.

## Business Question
How much inventory should the store keep for each product to avoid running out of popular items while not ordering too much extra stock?

## How to Run
1. Open the Sports Apparel Store project folder in VS Code.
2. Make sure the CSV files are in the same folder as the Python files.
3. Run `main.py`.
4. Choose an option from the menu.
5. Choose Save and Exit when finished to save inventory and sales.

## Menu Options
1. View Inventory
2. Add or Update Product
3. Restock Product
4. Record a Sale
5. Show Low-Stock Alerts
6. View Sales Report
7. View Sales Charts
8. Run Inventory Simulation
9. Save and Exit

## Files
- `main.py` - Runs the main menu and connects the program features.
- `inventory.py` - Loads, saves, displays, and updates product inventory.
- `sales.py` - Records customer sales and loads and saves sales transactions.
- `reports.py` - Contains sales reports and charts.
- `simulation.py` - Simulates inventory demand and compares reorder levels.
- `inventory.csv` - Stores product inventory information.
- `sales.csv` - Stores customer sales transactions.
- `simulation_results.png`
- `README.md`

## Charts
![Units sold by product](units_sold_by_product.png)
This chart shows which products sell the most, helping the store decide which products need more inventory.

![Revenue by day](revenue_by_day.png)
This chart shows how much revenue the store makes each day, helping identify sales trends.

![Inventory Simulation](simulation_results.png)
This chart shows the average days out of stock by reorder level. The red line represents the goal if fewer than 2 days out of stock per month.

## Simulation

**Business Question:** How much inventory should the store keep to avoid running out of popular products?

**How it works:** The simulation randomly generates customer demand between 0 and 5 units per day. It tests reorder levels of 5, 10, 15, 20, and 25 units. Each option is simulated 1,000 times over a 30-day month. The simulation measures the average number of days the store runs out of stock.The red dashed line on the chart represents the goal of fewer than 2 out-of-stock days per month. Reorder levels below this line meet the goal.

![Simulation Results](simulation_results.png)

**Recommendation:** Use a reorder level of 25 units. The simulation showed an average of 1.6 out-of-stock days per month, which meets the goal of fewer than 2 days.

**Trade-off:** Keeping more inventory helps prevent products from selling out, but it also means the store has more money tied up in products that have not sold yet.

**Assumption:** The simulation assumes customers buy between 0 and 5 units every day and that the store can restock immediately when inventory reaches zero. Real customer demand and restocking times may be different.

## Author
Tobin Schye