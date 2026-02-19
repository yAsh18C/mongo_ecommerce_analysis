
import pandas as pd
import matplotlib.pyplot as plt
from config.db_config import db

data = list(db.orders.find({"order_status": "DELIVERED"}))
df = pd.DataFrame(data)

df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

monthly_sales = df.groupby("month")["order_value"].sum()

monthly_sales.plot(kind="bar", color="skyblue")
plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.show()
