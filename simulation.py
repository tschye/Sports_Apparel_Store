import random
import matplotlib.pyplot as plt

MIN_DEMAND = 0
MAX_DEMAND = 5
DAYS_IN_MONTH = 30
TRIALS = 1000

def simulate_month(reorder_level):
    inventory = reorder_level
    out_of_stock_days = 0

    for day in range(DAYS_IN_MONTH):
        demand = random.randint(MIN_DEMAND, MAX_DEMAND)

        if demand > inventory:
            out_of_stock_days = out_of_stock_days + 1
            inventory = 0
        else:
            inventory = inventory - demand

        if inventory == 0:
            inventory = reorder_level

    return out_of_stock_days

def average_out_of_stock_days(reorder_level, trials):
    total = 0

    for trial in range(trials):
        total = total + simulate_month(reorder_level)

    return total / trials

def run_simulation():
    options = [5, 10, 15, 20, 25]
    results = []
    print("\nSimulating", TRIALS, "months for each reorder level...")
    print("Reorder Level    Average Out-of-Stock Days")

    for level in options:
        average = average_out_of_stock_days(level, TRIALS)
        results.append(average)
        print(level, "              ", round(average, 2))
    recommended = 0
    for i in range(len(options)):
        if results[i] < 2 and recommended == 0:
            recommended = options[i]
    if recommended == 0:
        print("\nNone of the reorder levels met the goal.")
    else:
        print("\nRecommendation: Use a reorder level of", recommended, "units.")   
    plt.figure(figsize=(9, 5))
    plt.bar(options, results)
    plt.axhline(y=2, color="red", linestyle="--",
            label="Goal: Fewer than 2 Days")
    plt.title("Average Out-of-Stock Days by Reorder Level")
    plt.xlabel("Reorder Level (Units)")
    plt.ylabel("Average Out-of-Stock Days")
    plt.legend()
    plt.grid(axis="y", linestyle="--", alpha=0.4)
    plt.tight_layout()
    plt.savefig("simulation_results.png", dpi=300)
    plt.show()


