
from pymongo import MongoClient
import certifi

MONGO_URI = "mongodb+srv://yash18chabukswar_db_user:QBt7MqXQliW4YjFI@ecommerce-analytics-clu.8fbfikj.mongodb.net/?retryWrites=true&w=majority"

client = MongoClient(
    MONGO_URI,
    tls=True,
    tlsCAFile=certifi.where()
)

db = client["ecommerce_db"]

print("Connected to MongoDB successfully!")
