
from config.db_config import db

pipeline = [
    {
        "$group": {
            "_id": "$product_id",
            "total_quantity": {"$sum": "$quantity"}
        }
    },
    {"$sort": {"total_quantity": -1}},
    {"$limit": 5}
]

results = list(db.orders.aggregate(pipeline))

for result in results:
    print(result)
