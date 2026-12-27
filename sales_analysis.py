import random
import sqlite3
from datetime import date, timedelta

import matplotlib.pyplot as plt
import pandas as pd

# STEP 1: Create messy sample data (replace with a real CSV later)
random.seed(42)
products = {"Laptop": 45000, "Phone": 18000, "Headphones": 2000,
            "Monitor": 11000, "Keyboard": 900}
regions = ["North", "South", "East", "West"]
rows = []
for order_id in range(1, 501):
    product = random.choice(list(products))
    rows.append({
        "order_id": order_id,
        "order_date": date(2025, 1, 1) + timedelta(days=random.randrange(365)),
        "region": random.choice(regions),
        "product": product,
        "quantity": random.choice([1, 1, 1, 2, 3, None]),
        "price": products[product],
    })
rows += rows[:10]  # add duplicates on purpose
pd.DataFrame(rows).to_csv("sales_raw.csv", index=False)

# STEP 2: Load and clean with pandas
df = pd.read_csv("sales_raw.csv", parse_dates=["order_date"])
print("Rows before cleaning:", len(df))
df = df.drop_duplicates()
df["quantity"] = df["quantity"].fillna(1).astype(int)  # assumption: blank = 1
df["revenue"] = df["quantity"] * df["price"]
df["month"] = df["order_date"].dt.strftime("%Y-%m")
print("Rows after cleaning:", len(df))

# STEP 3: Save into an SQL database (SQLite comes with Python)
conn = sqlite3.connect("sales.db")
df.to_sql("sales", conn, if_exists="replace", index=False)

# STEP 4: Answer business questions with SQL
queries = {
    "Revenue by region": """
        SELECT region, SUM(revenue) AS total
        FROM sales GROUP BY region ORDER BY total DESC""",
    "Top 3 products": """
        SELECT product, SUM(revenue) AS total
        FROM sales GROUP BY product ORDER BY total DESC LIMIT 3""",
    "Best product in each region": """
        SELECT region, product, total FROM (
            SELECT region, product, SUM(revenue) AS total,
                   RANK() OVER (PARTITION BY region
                                ORDER BY SUM(revenue) DESC) AS rnk
            FROM sales GROUP BY region, product
        ) AS ranked WHERE rnk = 1""",
}
for title, sql in queries.items():
    print(f"\n{title}\n{pd.read_sql(sql, conn).to_string(index=False)}")

# STEP 5: Chart the monthly trend
monthly = pd.read_sql(
    "SELECT month, SUM(revenue) AS total FROM sales "
    "GROUP BY month ORDER BY month", conn)
monthly.plot(x="month", y="total", kind="bar", legend=False, figsize=(10, 5))
plt.title("Monthly revenue")
plt.ylabel("Revenue (INR)")
plt.tight_layout()
plt.savefig("monthly_revenue.png")
conn.close()
