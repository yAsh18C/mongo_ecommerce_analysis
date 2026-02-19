
from config.db_config import db

pipeline = [
    {"$match": {"order_status": "DELIVERED"}},
    {
        "$group": {
            "_id": {"$month": "$order_date"},
            "total_revenue": {"$sum": "$order_value"}
        }
    },
    {"$sort": {"_id": 1}}
]

results = list(db.orders.aggregate(pipeline))

for result in results:
    print(f"Month {result['_id']} → Revenue: {result['total_revenue']}")
