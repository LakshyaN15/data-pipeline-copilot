import csv
import random
from pathlib import Path

products = {
    "Headphones": 1499.00,
    "Keyboard": 999.00,
    "Mouse": 799.00,
    "Monitor": 12999.00,
    "Webcam": 2499.00,
}

# Create 200 orders
orders = []
for i in range(200):
    product_name = random.choice(list(products))
    quantity = random.randint(1, 10)
    unit_price = products[product_name]

    orders.append({
        "order_id": 1001 + i,
        "customer_id": random.randint(501, 550),
        "product_name": product_name,
        "quantity": quantity,
        "unit_price": unit_price,
        "total_amount": quantity * unit_price,
        "order_date": "2026-12-21",
        "status": random.choice(["Completed", "Pending", "Cancelled"]),
    })

# Save them to data/orders.csv
data_folder = Path(__file__).resolve().parent.parent / "data"
data_folder.mkdir(exist_ok=True)

with open(data_folder / "orders.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=orders[0].keys())
    writer.writeheader()
    writer.writerows(orders)

print(f"Saved {len(orders)} orders")