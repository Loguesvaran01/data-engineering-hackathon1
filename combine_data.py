import pandas as pd
import sqlite3

# Load orders.csv
orders = pd.read_csv("orders.csv")

# Load users.json
users = pd.read_json("users.json")

# Load restaurants.sql
conn = sqlite3.connect("restaurants.db")
cursor = conn.cursor()

with open("restaurants.sql", "r") as f:
    sql_script = f.read()

cursor.executescript(sql_script)

restaurants = pd.read_sql("SELECT * FROM restaurants", conn)

# Merge data
order_user = pd.merge(orders, users, on="user_id", how="left")
final_df = pd.merge(order_user, restaurants, on="restaurant_id", how="left")

# Save output
final_df.to_csv("final_food_delivery_dataset.csv", index=False)

print("✅ Final dataset created successfully!")
