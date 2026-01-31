import pandas as pd

df = pd.read_csv("final_food_delivery_dataset.csv")

print(df.head())
print(df.columns)


gold_revenue_city = (
    df[df["membership"] == "Gold"]
    .groupby("city")["total_amount"]
    .sum()
    .sort_values(ascending=False)
)

print(gold_revenue_city)

avg_order_cuisine = (
    df.groupby("cuisine")["total_amount"]
    .mean()
    .sort_values(ascending=False)
)

print(avg_order_cuisine)

user_total_spend = (
    df.groupby("user_id")["total_amount"]
    .sum()
)

count_users = (user_total_spend > 1000).sum()

print("Number of users with total spend > 1000:", count_users)

bins = [3.0, 3.5, 4.0, 4.5, 5.0]
labels = ["3.0–3.5", "3.6–4.0", "4.1–4.5", "4.6–5.0"]

df["rating_range"] = pd.cut(df["rating"], bins=bins, labels=labels, include_lowest=True)

rating_revenue = (
    df.groupby("rating_range")["total_amount"]
    .sum()
    .sort_values(ascending=False)
)

print(rating_revenue)

gold_city_avg = (
    df[df["membership"] == "Gold"]
    .groupby("city")["total_amount"]
    .mean()
    .sort_values(ascending=False)
)

print(gold_city_avg)

restaurant_count = df.groupby("cuisine")["restaurant_id"].nunique()

# Total revenue per cuisine
revenue = df.groupby("cuisine")["total_amount"].sum()

# Combine both
summary = pd.concat([restaurant_count, revenue], axis=1)
summary.columns = ["restaurant_count", "total_revenue"]

# Sort by restaurant count (ascending)
print(summary.sort_values("restaurant_count"))

gold_orders = len(df[df["membership"] == "Gold"])
total_orders = len(df)

percentage = round((gold_orders / total_orders) * 100)

print("Gold orders:", gold_orders)
print("Total orders:", total_orders)
print("Percentage of Gold orders:", percentage, "%")

restaurant_stats = (
    df.groupby("restaurant_name_y")
    .agg(
        avg_order_value=("total_amount", "mean"),
        total_orders=("order_id", "count")
    )
)
filtered_restaurants = restaurant_stats[restaurant_stats["total_orders"] < 20]

# Sort by average order value
result = filtered_restaurants.sort_values(
    "avg_order_value", ascending=False
)

print(result.head(10))

combo_revenue = (
    df.groupby(["membership", "cuisine"])["total_amount"]
    .sum()
    .sort_values(ascending=False)
)

print(combo_revenue)

df["order_date"] = pd.to_datetime(df["order_date"], dayfirst=True)

# Extract quarter
df["quarter"] = df["order_date"].dt.quarter

# Calculate revenue per quarter
quarter_revenue = (
    df.groupby("quarter")["total_amount"]
    .sum()
    .sort_values(ascending=False)
)

print(quarter_revenue)
gold_orders_count = df[df["membership"] == "Gold"].shape[0]
print("Total Gold orders:", gold_orders_count)

hyderabad_revenue = df[df["city"] == "Hyderabad"]["total_amount"].sum()
print("Hyderabad revenue (rounded):", round(hyderabad_revenue))

distinct_users = df["user_id"].nunique()
print("Distinct users:", distinct_users)

gold_avg_order = df[df["membership"] == "Gold"]["total_amount"].mean()
print("Gold average order value:", round(gold_avg_order, 2))

high_rating_orders = df[df["rating"] >= 4.5].shape[0]
print("Orders with rating >= 4.5:", high_rating_orders)

gold_chennai_orders = df[
    (df["membership"] == "Gold") & (df["city"] == "Chennai")
].shape[0]

print("Gold orders in Chennai:", gold_chennai_orders)

print("Total rows in final dataset:", len(df))
