import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("dirty_cafe_sales.csv")
print(df.head())

# Display number of rows and columns
print(df.shape)

# Display column information
print(df.info())

# Statistical summary
print(df.describe())

# Check missing values
print(df.isnull().sum())


# 1. Check number of rows and columns
print("Dataset Shape:")
print(df.shape)

# 2. Check column names
print("\nColumn Names:")
print(df.columns)

# 3. Check data types and non-null values
print("\nDataset Information:")
df.info()

# 4. Check missing values in each column
print("\nMissing Values:")
print(df.isnull().sum())

# 5. Check total missing values
print("\nTotal Missing Values:")
print(df.isnull().sum().sum())

# 6. Check duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# 7. Display duplicate records
print("\nDuplicate Records:")
print(df[df.duplicated()])
df.info()
df.isnull().sum()
df.duplicated().sum()

# Create a copy
cleaned_df = df.copy()

# Step 1: Replace UNKNOWN with missing values
cleaned_df.replace("UNKNOWN", np.nan, inplace=True)

# Step 2: Convert numerical columns
cleaned_df["Quantity"] = pd.to_numeric(
    cleaned_df["Quantity"], errors="coerce"
)

cleaned_df["Price Per Unit"] = pd.to_numeric(
    cleaned_df["Price Per Unit"], errors="coerce"
)

cleaned_df["Total Spent"] = pd.to_numeric(
    cleaned_df["Total Spent"], errors="coerce"
)

# Step 3: Convert date column
cleaned_df["Transaction Date"] = pd.to_datetime(
    cleaned_df["Transaction Date"], errors="coerce"
)

# Step 4: Remove extra spaces from text columns
text_columns = ["Item", "Payment Method", "Location"]

for col in text_columns:
    cleaned_df[col] = cleaned_df[col].str.strip()

# Step 5: Handle missing values

# Categorical columns
cleaned_df["Item"] = cleaned_df["Item"].fillna("Unknown")
cleaned_df["Payment Method"] = cleaned_df["Payment Method"].fillna("Unknown")
cleaned_df["Location"] = cleaned_df["Location"].fillna("Unknown")

# Numerical columns
cleaned_df["Quantity"] = cleaned_df["Quantity"].fillna(
    cleaned_df["Quantity"].median()
)

cleaned_df["Price Per Unit"] = cleaned_df["Price Per Unit"].fillna(
    cleaned_df["Price Per Unit"].median()
)

cleaned_df["Total Spent"] = cleaned_df["Total Spent"].fillna(
    cleaned_df["Total Spent"].median()
)

# Save cleaned dataset
cleaned_df.to_csv("cleaned_dataset.csv", index=False)

print("Cleaning completed!")
print(cleaned_df.info())
print(cleaned_df.isnull().sum())

print("\nSUMMARY STATISTICS")

print(cleaned_df.describe())

print("\nCATEGORICAL SUMMARY")

print(cleaned_df.describe(include="object"))

# Set visualization style
sns.set_theme(style="whitegrid")

# 1. Most popular items
plt.figure(figsize=(10, 5))
item_counts = cleaned_df[cleaned_df["Item"] != "Unknown"]["Item"].value_counts()
sns.barplot(x=item_counts.index, y=item_counts.values)
plt.title("Most Popular Cafe Items")
plt.xlabel("Items")
plt.ylabel("Number of Transactions")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("01_popular_items.png")
plt.show()


# 2. Payment Method Distribution
payment_counts = cleaned_df[
    cleaned_df["Payment Method"] != "Unknown"
]["Payment Method"].value_counts()

plt.figure(figsize=(7, 7))
plt.pie(payment_counts.values, labels=payment_counts.index,
        autopct="%1.1f%%", startangle=90)
plt.title("Payment Method Distribution")
plt.tight_layout()
plt.savefig("02_payment_methods.png")
plt.show()


# 3. Sales by Location
location_sales = cleaned_df[
    cleaned_df["Location"] != "Unknown"
].groupby("Location")["Total Spent"].sum().sort_values(ascending=False)

plt.figure(figsize=(8, 5))
sns.barplot(x=location_sales.index, y=location_sales.values)
plt.title("Total Sales by Location")
plt.xlabel("Location")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("03_sales_location.png")
plt.show()


# 4. Monthly Sales Trend
date_data = cleaned_df.dropna(subset=["Transaction Date"]).copy()

date_data["Month"] = date_data["Transaction Date"].dt.to_period("M").astype(str)

monthly_sales = date_data.groupby("Month")["Total Spent"].sum()

plt.figure(figsize=(12, 5))
sns.lineplot(x=monthly_sales.index, y=monthly_sales.values, marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("04_monthly_sales.png")
plt.show()


# 5. Distribution of Total Spending
plt.figure(figsize=(8, 5))
sns.histplot(cleaned_df["Total Spent"].dropna(), bins=30, kde=True)
plt.title("Distribution of Customer Spending")
plt.xlabel("Total Spent")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("05_spending_distribution.png")
plt.show()


# 6. Correlation Heatmap
numeric_data = cleaned_df[
    ["Quantity", "Price Per Unit", "Total Spent"]
].dropna()

plt.figure(figsize=(7, 5))
sns.heatmap(numeric_data.corr(), annot=True, cmap="coolwarm",
            fmt=".2f")
plt.title("Correlation Between Numerical Variables")
plt.tight_layout()
plt.savefig("06_correlation_heatmap.png")
plt.show()

print("All 6 visualizations created successfully!")


print("\n========== 8 DATA ANALYSIS INSIGHTS ==========\n")

# Insight 1: Most popular item
items = cleaned_df[cleaned_df["Item"] != "Unknown"]["Item"].value_counts()
print("1. Most Popular Item:")
print(items.head(1))


# Insight 2: Least popular item
print("\n2. Least Popular Item:")
print(items.tail(1))


# Insight 3: Highest revenue item
item_revenue = cleaned_df[
    cleaned_df["Item"] != "Unknown"
].groupby("Item")["Total Spent"].sum().sort_values(ascending=False)

print("\n3. Item Generating Highest Revenue:")
print(item_revenue.head(1))


# Insight 4: Most popular payment method
payments = cleaned_df[
    cleaned_df["Payment Method"] != "Unknown"
]["Payment Method"].value_counts()

print("\n4. Most Popular Payment Method:")
print(payments.head(1))


# Insight 5: Highest sales location
locations = cleaned_df[
    cleaned_df["Location"] != "Unknown"
].groupby("Location")["Total Spent"].sum().sort_values(ascending=False)

print("\n5. Highest Revenue Location:")
print(locations.head(1))


# Insight 6: Highest sales month
print("\n6. Highest Sales Month:")
print(monthly_sales.sort_values(ascending=False).head(1))


# Insight 7: Average transaction spending
print("\n7. Average Transaction Spending:")
print(cleaned_df["Total Spent"].mean())


# Insight 8: Average quantity per transaction
print("\n8. Average Quantity per Transaction:")
print(cleaned_df["Quantity"].mean())

print("\n========== END OF INSIGHTS ==========")
