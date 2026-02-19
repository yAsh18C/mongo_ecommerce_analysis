
import random
from faker import Faker
from config.db_config import db

fake = Faker()
customers = list(db.customers.find())
products = list(db.products.find())
orders = []

for i in range(5000):
    customer = random.choice(customers)
    product = random.choice(products)
    quantity = random.randint(1, 3)
    order_value = product["price"] * quantity

    orders.append({
        "order_id": f"ORD{i+1}",
        "customer_id": customer["customer_id"],
        "product_id": product["product_id"],
        "quantity": quantity,
        "order_value": order_value,
        "order_status": random.choice(["PLACED", "DELIVERED"]),
        "order_date": fake.date_time_this_year()
    })

db.orders.insert_many(orders)
print("5000 orders inserted successfully!")
