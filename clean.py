# 1. The most ambiguous cleaning decision was whether to drop or fill missing values. I would want to know why the data is missing and whether the missing info could affect business decisions before deciding how to handle it.
# 2. My comments explain why I dropped rows with missing order IDs or dates, filled missing numeric values, removed duplicates and removed the placeholder quantity of 9999. I tried to explain the reasoning behind each decision.
# 3. One think I notices was that the data contained unusual quantities and negative revenues. Negative revenues can represent returns, while a quantity of 9999 was likely a dataentry placeholder. this showed me that data cleaning needs understanding the business missing of values, not just fixing techinal errors. 
# Exercise 1 
import pandas as pd 

df = pd.read_csv("data/messy_sales.csv")

print("Dataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())
# Data quality issues observed:
# 1. Some columns have missing values that need to be handled.
# 2. Some columns may have incorrect data types, such as dates or prices stored as strings.
# 3. Some rows may contain invalid or unusual values that need to be investigated.

# Exercise 2 
df.columns = df.columns.str.lower().str.replace(" ", "_")

print("\nUpdated Column Names:")
print(df.columns.tolist())

# Exercise 3
print("\nShape before handling missing values:")
print(df.shape)

# Order ID and Order Date are essential to identify and track an order.
# Rows missing either cannot reliably be used, so we drop those rows.
df = df.dropna(subset=["order_id", "order_date"])

# Missing quantities are filled with the column mean to preserve rows
# while estimating the missing value based on the existing data.
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

print("\nShape after dropping missing values:")
print(df.shape)

print("\nMissing Values after handling:")
print(df.isnull().sum())

# Exercise 4
# Convert dates to datetime.
# Mixed date formats and invalid entries may become NaT.
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

print("\nDates converted to NaT:")
print(df["order_date"].isna().sum())

# Convert unit_price to a numeric float.
# Remove dollar signs and commas first so strings like "$1,299.00"
# can be converted into numbers.
df["unit_price"] = (
    df["unit_price"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)

# Convert quantity_sold to an integer. 
df["quantity_sold"] = df["quantity_sold"].astype(int)

# Calculate revenue for each order. 
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print("\nData Types after conversion:")
print(df.dtypes)

# Exercise 5 

# Count rows that are exact duplicates of other rows.
print("\nDuplicate Rows:")
print(df.duplicated().sum())

df = df.drop_duplicates()

print("\nShape after removing duplicates:")
print(df.shape)

# Exercise 6 
print("\nSummary Statistics:")
print(df.describe())
# Observations:
# 1. Negative revenue values may represent product returns or refunds, so they are legitimate business transactions and should be kept.
# 2. A quantity_sold value of 9999 is suspiciously high and likely represents a data-entry placeholder rather than a real sale.
# 3. Large differences between the mean and median may indicate unusually large transactions or outliers in the sales data.

# Remove rows where quantity_sold is the placeholder value 9999.
# This value is not a realistic sales quantity and was likely entered
# to represent missing or invalid data.
df = df[df["quantity_sold"] != 9999]

print("\n Shape after removing placeholder quantities:")
print(df.shape)

print("\nUpdated Summary Statistics:")
print(df.describe())

# Exercise 7

# Save the cleaned data without an extra index column.
df.to_csv("data/clean_sales.csv", index=False)

print("\n Cleaned dataset saved!")

# Reload the CSV without parsing dates to show that CSV stores dates as text.
df_check = pd.read_csv("data/clean_sales.csv")

print("\nReloaded without parsing dates:")
df_check.info()

# Reload the CSV with dates parsed correctly.
df_check = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

print("\nReloaded with dates parsed:")
df_check.info()