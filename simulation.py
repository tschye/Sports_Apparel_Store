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
