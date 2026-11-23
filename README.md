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
7. Run 30-Day Simulation
8. Save and Exit

## Files
- `main.py` - Runs the main menu and connects the program features.
- `inventory.py` - Loads, saves, displays, and updates product inventory.
- `sales.py` - Records customer sales and loads and saves sales transactions.
- `reports.py` - Will contain sales reports.
- `simulation.py` - Will contain the 30-day inventory simulation.
- `inventory.csv` - Stores product inventory information.
- `sales.csv` - Stores customer sales transactions.

## Charts
![Units sold by product](units_sold_by_product.png)
This chart shows which products sell the most, helping the store decide which products need more inventory.

![Revenue by day](revenue_by_day.png)
This chart shows how much revenue the store makes each day, helping identify sales trends.

## Author
Tobin Schye