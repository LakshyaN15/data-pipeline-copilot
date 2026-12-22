import random 
products= {
    "Headphones": 1499.00,
    "Keyboard": 999.00,
    "Mouse": 799.00,
    "Monitor": 12999.00,
    "Webcam": 2499.00
}
statuses= ["Completed", "Pending", "Cancelled"]
orders = []
for i in range(10):
    order_id=1001+i
    customer_id=random.randint(501,550)
    product_name=random.choice(list(products.keys()))
    quantity=random.randint(1,10)
    unit_price=products[product_name]
    total_amount=quantity*unit_price
    order_date="2026-12-21"
    status= random.choice(statuses)

    # Creating an individual order
    order = {
        "order_id": order_id,
        "customer_id": customer_id,
        "product_name": product_name,
        "quantity": quantity,
        "unit_price": unit_price,
        "total_amount": total_amount,
        "order_date": order_date,
        "status": status
        }
    # Add orders to list
    orders.append(order)

# Display each gen order
for order in orders:
    print(order)

# Display total number of generated records
print(f"\nTotal orders generated: {len(orders)}")