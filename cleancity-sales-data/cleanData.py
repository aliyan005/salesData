
import pandas as pd

# Load raw data
df = pd.read_csv(
    r"C:\cleancity-sales-data\data\raw_data.csv"
)

# Remove invalid quantities
df = df[df["quantity"] > 0].copy()

# Handle missing values
df["customer_name"] = df["customer_name"].fillna("Unknown")
df["city"] = df["city"].fillna("Unknown")

# Standardize text
for col in ["city", "customer_name", "payment_method"]:
    df[col] = df[col].str.strip()

df["customer_name"] = df["customer_name"].str.replace(
    r"\s+", " ", regex=True
)

df["city"] = df["city"].replace("Pindi", "Rawalpindi")

df["payment_method"] = df["payment_method"].str.title()

# Convert dates
df["order_date"] = pd.to_datetime(
    df["order_date"], format="mixed", errors="coerce"
)

df = df.dropna(subset=["order_date"]).copy()

# Format dates
df["order_date"] = df["order_date"].dt.strftime("%Y-%m-%d")

# Calculate sales
df["total_sales"] = df["quantity"] * df["unit_price"]

# Save cleaned dataset
df.to_csv(
    r"C:\cleancity-sales-data\data\clean_sales.csv",
    index=False
)

print("Cleaning completed!")
print(df.info())
print(df.isnull().sum())
print("Duplicate records:", df.duplicated().sum())
