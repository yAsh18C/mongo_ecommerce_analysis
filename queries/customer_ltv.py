
from config.db_config import db

pipeline = [
    {
        "$group": {
            "_id": "$customer_id",
            "lifetime_value": {"$sum": "$order_value"}
        }
    },
    {"$sort": {"lifetime_value": -1}},
    {"$limit": 5}
]

results = list(db.orders.aggregate(pipeline))

for result in results:
    print(result)
