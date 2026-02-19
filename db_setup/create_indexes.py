
from config.db_config import db

db.orders.create_index("customer_id")
db.orders.create_index("product_id")
db.orders.create_index("order_date")

print("Indexes created successfully!")
