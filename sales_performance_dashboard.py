import pandas as pd

# =========================================
# Load Superstore Dataset
# =========================================

store_df = pd.read_csv(
    r"try\tasks\Sample - Superstore.csv",
    encoding="latin1"
)

print("\n========== SUPERSTORE DATA ==========\n")

print(store_df.head())


# =========================================
# Dataset Information
# =========================================

print("\nDataset Dimensions :")
print(f"Rows    : {store_df.shape[0]}")
print(f"Columns : {store_df.shape[1]}")

print("\nDataset Columns:\n")

for column in store_df.columns:
    print(column)


# =========================================
# Region Based Sales & Profit
# =========================================

region_analysis = (
    store_df.groupby("Region")[["Sales", "Profit"]]
    .sum()
    .sort_values(by="Sales", ascending=False)
)

print("\nRegion Wise Sales Report:\n")
print(region_analysis)


# =========================================
# Product Category Insights
# =========================================

category_summary = (
    store_df.groupby("Category")
    .agg({
        "Sales": "sum",
        "Profit": "mean"
    })
)

print("\nCategory Performance:\n")
print(category_summary)


# =========================================
# Best Selling Sub-Categories
# =========================================

best_subcategories = (
    store_df.groupby("Sub-Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

print("\nTop Selling Sub-Categories:\n")
print(best_subcategories)


# =========================================
# Profit Ratio Calculation
# =========================================

store_df["Profit_Ratio"] = (
    store_df["Profit"]
    /
    store_df["Sales"]
) * 100

print("\nProfit Ratio Column Added Successfully\n")

print(
    store_df[
        ["Sales", "Profit", "Profit_Ratio"]
    ].head()
)


# =========================================
# Sales Performance Label
# =========================================

store_df["Sales_Status"] = store_df["Sales"].apply(
    lambda amount:
    "High Sales"
    if amount >= 500
    else "Low Sales"
)

print("\nSales Status Preview:\n")

print(
    store_df[
        ["Sales", "Sales_Status"]
    ].head()
)


# =========================================
# Date Conversion & Monthly Profit
# =========================================

store_df["Order Date"] = pd.to_datetime(
    store_df["Order Date"]
)

store_df["Order_Month"] = (
    store_df["Order Date"]
    .dt.month_name()
)

month_profit = (
    store_df.groupby("Order_Month")["Profit"]
    .sum()
)

print("\nMonthly Profit Analysis:\n")
print(month_profit)


# =========================================
# Region & Segment Pivot Table
# =========================================

sales_pivot = pd.pivot_table(
    store_df,
    values="Sales",
    index="Region",
    columns="Segment",
    aggfunc="sum",
    fill_value=0
)

print("\nSales Pivot Table:\n")
print(sales_pivot)


# =========================================
# Quarterly Sales Analysis
# =========================================

store_df.set_index(
    "Order Date",
    inplace=True
)

quarterly_sales = (
    store_df["Sales"]
    .resample("Q")
    .sum()
)

print("\nQuarter Wise Sales:\n")
print(quarterly_sales)


# =========================================
# Top Profitable States
# =========================================

top_states = (
    store_df.groupby("State")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTop Profitable States:\n")
print(top_states.head())


# =========================================
# Missing Value Check
# =========================================

print("\nMissing Values In Dataset:\n")
print(store_df.isnull().sum())


# =========================================
# Final Output
# =========================================

print("\nSuperstore Data Analysis Completed Successfully 🚀")