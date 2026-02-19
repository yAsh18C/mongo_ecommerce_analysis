
import random
from config.db_config import db

categories = ["Electronics", "Fashion", "Grocery", "Books"]
products = []

for i in range(200):
    products.append({
        "product_id": f"P{i+1}",
        "name": f"Product {i+1}",
        "category": random.choice(categories),
        "price": random.randint(100, 5000)
    })

db.products.insert_many(products)
print("200 products inserted successfully!")
