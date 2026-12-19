import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)

data = []

food_items = {
    "Idli": 180,
    "Fried Rice": 130,
    "Samosa": 100
}

start_date = datetime(2026, 11, 1)

for i in range(30):

    date = start_date + timedelta(days=i)
    day = date.strftime("%A")

    # Skip Sundays
    if day == "Sunday":
        continue

    for food, base_demand in food_items.items():

        # Saturday has lower demand
        if day == "Saturday":
            demand = int(base_demand * 0.6)
        else:
            demand = base_demand

        # Simulate daily demand variation
        sold = demand + random.randint(-15, 15)

        prepared = sold + random.randint(5, 30)

        wasted = prepared - sold

        data.append([
            date.strftime("%Y-%m-%d"),
            day,
            food,
            prepared,
            sold,
            wasted
        ])

df = pd.DataFrame(data, columns=[
    "Date",
    "Day",
    "Food",
    "Prepared",
    "Sold",
    "Wasted"
])

df.to_csv("canteen_data.csv", index=False)

print("Dataset generated successfully!")
print("Total records:", len(df))
print(df.head(10))