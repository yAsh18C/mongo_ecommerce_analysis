
from faker import Faker
from config.db_config import db

fake = Faker()
customers = []

for i in range(1000):
    customers.append({
        "customer_id": f"CUST{i+1}",
        "name": fake.name(),
        "email": fake.email(),
        "city": fake.city(),
        "created_at": fake.date_time_this_decade()
    })

db.customers.insert_many(customers)
print("1000 customers inserted successfully!")
