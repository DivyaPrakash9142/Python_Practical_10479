
# Name: Divya Prakash
# Roll No: _RU-25-10479_________
# Unit: 5
# Question: 5.1

import pandas as pd
import numpy as np

# Create sales dataset
data = {
    "Order_ID": list(range(1, 16)),
    "Date": ["2026-12-01"] * 15,
    "Region": [
        "North", "South", "East", "West", "North",
        "South", "East", "West", "North", "South",
        "East", "West", "North", "South", "East"
    ],
    "Category": [
        "Electronics", "Clothing", "Food", "Electronics",
        "Clothing", "Food", "Electronics", "Clothing",
        "Food", "Electronics", "Clothing", "Food",
        "Electronics", "Clothing", "Food"
    ],
    "Product": [
        "Laptop", "Shirt", "Rice", "Mobile", "Jeans",
        "Wheat", "Tablet", "Shoes", "Oil", "Phone",
        "Jacket", "Sugar", "Mouse", "Tshirt", "Milk"
    ],
    "Units_Sold": [
        2, 5, np.nan, 3, 4, 6, 2, 3, 5, 2,
        4, 6, 3, 5, 2
    ],
    "Unit_Price": [
        50000, 800, 100, np.nan, 1200,
        50, 15000, 2000, 150, 25000,
        1800, 60, 500, 700, 50
    ]
}

df = pd.DataFrame(data)

# Add two duplicate rows
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("Original Dataset:")
print(df)

# Remove duplicates
df = df.drop_duplicates()

# Handle missing values
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Calculate total sales using Series arithmetic
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\nCleaned Dataset:")
print(df)

# loc operation
print("\nNorth Region Sales:")
print(df.loc[df["Region"] == "North"])

# iloc operation
print("\nFirst Five Records:")
print(df.iloc[0:5])

# Group by Region
print("\nRegion-wise Summary:")
print(df.groupby("Region")["Total_Sales"].agg(
    ["sum", "mean", "count"]
))

# Group by Category
print("\nCategory-wise Summary:")
print(df.groupby("Category")["Total_Sales"].agg(
    ["sum", "mean", "count"]
))

# Statistical description
print("\nStatistical Description:")
print(df.describe())

# Save cleaned data
df.to_csv("cleaned_sales.csv", index=False)

print("\nSales Analysis Completed!")
print("File saved: cleaned_sales.csv")
