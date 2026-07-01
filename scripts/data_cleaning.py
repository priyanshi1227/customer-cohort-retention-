import pandas as pd
import numpy as np

# LOAD DATA

orders = pd.read_csv(r"C:\Users\Priyanshi Rawat\CustomerandCohortRentention\data\raw\olist_orders_dataset.csv")
customers = pd.read_csv(r"C:\Users\Priyanshi Rawat\CustomerandCohortRentention\data\raw\olist_customers_dataset.csv")
items = pd.read_csv(r"C:\Users\Priyanshi Rawat\CustomerandCohortRentention\data\raw\olist_order_items_dataset.csv")
payments = pd.read_csv(r"C:\Users\Priyanshi Rawat\CustomerandCohortRentention\data\raw\olist_order_payments_dataset.csv")

# DATA TYPES FIX
orders['order_purchase_timestamp'] = pd.to_datetime(orders['order_purchase_timestamp'])

# REMOVE DUPLICATES
orders = orders.drop_duplicates()
customers = customers.drop_duplicates()
items = items.drop_duplicates()
payments = payments.drop_duplicates()

# HANDLE MISSING VALUES
orders = orders.dropna(subset=['order_id', 'customer_id'])
items = items.dropna(subset=['order_id', 'price'])
payments = payments.dropna(subset=['order_id', 'payment_value'])

# MERGE ALL TABLES
df = orders.merge(customers, on="customer_id", how="left") \
           .merge(items, on="order_id", how="left") \
           .merge(payments, on="order_id", how="left")

# FEATURE: REVENUE
df['revenue'] = df['price'] + df['freight_value']

# REMOVE INVALID VALUES
df = df[(df['price'] > 0) & (df['payment_value'] > 0)]

# DATE FEATURES
df['order_date'] = df['order_purchase_timestamp'].dt.date
df['order_month'] = df['order_purchase_timestamp'].dt.to_period('M').astype(str)

# FINAL CLEAN OUTPUT
df.to_csv("data/processed/olist_cleaned.csv", index=False)

print(" Data Cleaning Completed Successfully")
print(f"Final Shape: {df.shape}")