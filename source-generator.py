import pandas as pd
import numpy as np

np.random.seed(42)

n = 5000

data = pd.DataFrame({
    "order_id": np.arange(1, n+1),
    "customer_id": np.random.randint(1000, 1100, n),
    "product_id": np.random.randint(200, 250, n),
    "order_date": pd.date_range(start="2023-01-01", periods=n, freq="H"),
    "region": np.random.choice(["North", "South", "East", "West"], n),
    "sales_amount": np.round(np.random.uniform(100, 1000, n), 2),
    "quantity": np.random.randint(1, 10, n)
})

data.to_csv("sales_data.csv", index=False)

# Customer Table
customers = pd.DataFrame({
    "customer_id": np.arange(1000, 1100),
    "customer_name": ["Customer_" + str(i) for i in range(100)],
    "country": np.random.choice(["India", "USA", "UK"], 100)
})

customers.to_csv("customers.csv", index=False)

# Product Table
products = pd.DataFrame({
    "product_id": np.arange(200, 250),
    "product_name": ["Product_" + str(i) for i in range(50)],
    "category": np.random.choice(["Electronics", "Clothing", "Food"], 50)
})

products.to_csv("products.csv", index=False)

print("CSV files created successfully!")