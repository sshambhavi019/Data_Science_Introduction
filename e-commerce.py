# =========================================
# E-Commerce Sales Analysis Project
# =========================================

import pandas as pd
import numpy as np

print("\nLoading E-Commerce datasets...\n")

# -----------------------------------------
# Reading CSV Files
# -----------------------------------------

orders_df = pd.read_csv(r"try\tasks\olist_orders_dataset.csv")

customers_df = pd.read_csv(
    r"try\tasks\olist_customers_dataset.csv"
)

items_df = pd.read_csv(
    r"try\tasks\olist_order_items_dataset.csv"
)

products_df = pd.read_csv(
    r"try\tasks\olist_products_dataset.csv"
)

payments_df = pd.read_csv(
    r"try\tasks\olist_order_payments_dataset.csv"
)


# -----------------------------------------
# Merging All Tables
# -----------------------------------------

merged_df = orders_df.merge(
    customers_df,
    on="customer_id",
    how="inner"
)

merged_df = merged_df.merge(
    items_df,
    on="order_id",
    how="inner"
)

merged_df = merged_df.merge(
    products_df,
    on="product_id",
    how="left"
)

merged_df = merged_df.merge(
    payments_df,
    on="order_id",
    how="left"
)


# -----------------------------------------
# Basic Dataset Information
# -----------------------------------------

print("=" * 50)
print("DATASET INFORMATION")
print("=" * 50)

print("\nDataset Dimensions:")
print(f"Rows    : {merged_df.shape[0]}")
print(f"Columns : {merged_df.shape[1]}")

print("\nAvailable Columns:\n")
for column in merged_df.columns:
    print(column)


# -----------------------------------------
# Top Spending Customers
# -----------------------------------------

top_customers = (
    merged_df.groupby("customer_unique_id")["price"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTop 5 Customers By Spending:\n")
print(top_customers.head())


# -----------------------------------------
# Customer Order Frequency
# -----------------------------------------

order_frequency = (
    merged_df.groupby("customer_unique_id")["order_id"]
    .nunique()
)

one_time_buyers = order_frequency[
    order_frequency == 1
]

print(f"\nOne-Time Customers : {len(one_time_buyers)}")


# -----------------------------------------
# Date & Time Operations
# -----------------------------------------

merged_df["order_purchase_timestamp"] = pd.to_datetime(
    merged_df["order_purchase_timestamp"]
)

merged_df["Purchase_Year"] = (
    merged_df["order_purchase_timestamp"].dt.year
)

merged_df["Purchase_Month"] = (
    merged_df["order_purchase_timestamp"].dt.month_name()
)


# -----------------------------------------
# Cleaning Product Category
# -----------------------------------------

merged_df["product_category_name"] = (
    merged_df["product_category_name"]
    .fillna("Not Available")
    .str.title()
)

print("\nProduct category cleaning completed.")


# -----------------------------------------
# State Wise Revenue Pivot Table
# -----------------------------------------

revenue_table = pd.pivot_table(
    merged_df,
    values="price",
    index="Purchase_Year",
    columns="customer_state",
    aggfunc="sum",
    fill_value=0
)

print("\nRevenue Pivot Table:\n")
print(revenue_table.head())


# -----------------------------------------
# Monthly Revenue Analysis
# -----------------------------------------

monthly_revenue = (
    merged_df.groupby(
        ["Purchase_Year", "Purchase_Month"]
    )["price"]
    .sum()
    .sort_values(ascending=False)
)

print("\nMonthly Revenue Overview:\n")
print(monthly_revenue.head(10))


# -----------------------------------------
# Delivery Performance Analysis
# -----------------------------------------

merged_df["order_delivered_customer_date"] = pd.to_datetime(
    merged_df["order_delivered_customer_date"]
)

merged_df["Delivery_Days"] = (
    merged_df["order_delivered_customer_date"]
    -
    merged_df["order_purchase_timestamp"]
).dt.days


average_days = merged_df["Delivery_Days"].mean()

print(f"\nAverage Delivery Time : {average_days:.2f} days")


# -----------------------------------------
# Cities With Highest Delivery Time
# -----------------------------------------

late_delivery_cities = (
    merged_df.groupby("customer_city")["Delivery_Days"]
    .mean()
    .sort_values(ascending=False)
)

print("\nTop Cities With Slow Deliveries:\n")
print(late_delivery_cities.head())


# -----------------------------------------
# Payment Type Analysis
# -----------------------------------------

payment_summary = (
    merged_df["payment_type"]
    .value_counts()
)

print("\nPayment Methods Distribution:\n")
print(payment_summary)


# -----------------------------------------
# Highest Revenue States
# -----------------------------------------

best_states = (
    merged_df.groupby("customer_state")["price"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTop Revenue Generating States:\n")
print(best_states.head())


# -----------------------------------------
# Missing Value Analysis
# -----------------------------------------

print("\nMissing Values In Dataset:\n")
print(merged_df.isnull().sum())


# -----------------------------------------
# Final Message
# -----------------------------------------

print("\nAnalysis Successfully Completed 🚀")