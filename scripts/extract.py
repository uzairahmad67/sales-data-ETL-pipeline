import pandas as pd

df = pd.read_csv("data/sales.csv")

print(df)


import pandas as pd

# Extract data
df = pd.read_csv("data/sales.csv")

# Inspect the data
print("First 5 records:")
print(df.head())

print("\nDataset information:")
df.info()

print("\nStatistical summary:")
print(df.describe())

print("\nNumber of rows and columns:")
print(df.shape)

print("\nColumn names:")
print(df.columns)


# Check missing values
print("Missing values:")
print(df.isnull().sum())

# Check duplicate rows
print("\nDuplicate rows:")
print(df.duplicated().sum())

# Check data types
print("\nData types:")
print(df.dtypes)

# Check empty rows
print("\nEmpty rows:")
print(df.isna().all(axis=1).sum())


# Remove duplicate rows
df = df.drop_duplicates()

# Remove completely empty rows
df = df.dropna(how="all")

# Remove rows with missing important values
df = df.dropna(subset=["order_id", "customer", "product", "price", "quantity"])

# Display cleaned data
print("\nCleaned dataset:")
print(df)

print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("\nDuplicate rows after cleaning:")
print(df.duplicated().sum())


# Calculate total revenue
df["total_revenue"] = df["price"] * df["quantity"]

# Display transformed data
print("\nTransformed sales data:")
print(df)

# Calculate total sales revenue
total_sales = df["total_revenue"].sum()

print("\nTotal Sales Revenue:", total_sales)

import pandas as pd

def extract_data():
    df = pd.read_csv("data/sales.csv")
    print("Data extracted successfully!")
    return df