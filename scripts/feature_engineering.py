import os
import pandas as pd

# -----------------------------
# Create required folders
# -----------------------------
os.makedirs("data/processed", exist_ok=True)
os.makedirs("outputs", exist_ok=True)

# -----------------------------
# Load cleaned dataset
# -----------------------------
df = pd.read_csv("data/processed/olist_cleaned.csv")

# -----------------------------
# Convert date column
# -----------------------------
df['order_date'] = pd.to_datetime(df['order_purchase_timestamp'])

# -----------------------------
# 1. Cohort Month (First Purchase)
# -----------------------------
df['cohort_month'] = (
    df.groupby('customer_id')['order_date']
      .transform('min')
      .dt.to_period('M')
)

# -----------------------------
# 2. Order Month
# -----------------------------
df['order_month'] = df['order_date'].dt.to_period('M')

# -----------------------------
# 3. Cohort Index
# -----------------------------
df['cohort_index'] = (
    (df['order_month'].dt.year - df['cohort_month'].dt.year) * 12 +
    (df['order_month'].dt.month - df['cohort_month'].dt.month)
)

# -----------------------------
# 4. Customer Lifetime
# -----------------------------
customer_lifetime = (
    df.groupby('customer_id')
      .agg(
          first_order=('order_date', 'min'),
          last_order=('order_date', 'max'),
          frequency=('order_id', 'nunique'),
          monetary=('revenue', 'sum')
      )
      .reset_index()
)

customer_lifetime['lifetime_days'] = (
    customer_lifetime['last_order'] - customer_lifetime['first_order']
).dt.days

# -----------------------------
# 5. RFM Table
# -----------------------------
latest_date = df['order_date'].max()

rfm = (
    df.groupby('customer_id')
      .agg(
          recency=('order_date', lambda x: (latest_date - x.max()).days),
          frequency=('order_id', 'nunique'),
          monetary=('revenue', 'sum')
      )
      .reset_index()
)

# -----------------------------
# Save Files
# -----------------------------
df.to_csv("data/processed/olist_featured.csv", index=False)
customer_lifetime.to_csv("outputs/customer_lifetime.csv", index=False)
rfm.to_csv("outputs/rfm_table.csv", index=False)

print("=" * 50)
print("✅ Feature Engineering Completed Successfully")
print("=" * 50)

print(f"Featured Dataset Shape : {df.shape}")
print(f"Unique Customers       : {df['customer_id'].nunique()}")
print(f"Unique Orders          : {df['order_id'].nunique()}")
print(f"Total Revenue          : ₹{df['revenue'].sum():,.2f}")

print("\nGenerated Files:")
print("✔ data/processed/olist_featured.csv")
print("✔ outputs/customer_lifetime.csv")
print("✔ outputs/rfm_table.csv")