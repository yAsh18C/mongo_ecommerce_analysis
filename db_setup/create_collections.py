
from config.db_config import db

collections = ["customers", "products", "orders"]
for collection in collections:
    if collection not in db.list_collection_names():
        db.create_collection(collection)

print("Collections created successfully!")
