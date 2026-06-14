import pandas as pd
df=pd.read_csv("../data/Sample - Superstore.csv",encoding="latin1")
print(df.head(10))

print("Column Name:")
print(df.columns)

print("\nNumber of rows and columns")
print(df.shape)

print("\nTotal revenue: ")
print(df["Sales"].sum())

print("\nTotal Porfit: ")
print(df["Profit"].sum())

profit_margin=(df["Profit"].sum()/df["Sales"].sum())*100
print("\nProfit Margin: ")
print(round(profit_margin,2),'%')

print("\nSales by Category")
category_sales=(df.groupby("Category")["Sales"].sum())
print(category_sales)

print("\nProfit by Category")
category_profit=(df.groupby("Category")["Profit"].sum())
print(category_profit)

print("\nProfit margin by Category")
category_summary=(df.groupby("Category")[["Sales","Profit"]].sum())
category_summary["Profit Margin %"]=(
    category_summary["Profit"]/
    category_summary["Sales"]
)*100
print(category_summary)

print("\n Average Discount Category")
discount_analysis=(df.groupby("Category")["Discount"].mean())
print(discount_analysis)

print("\nTop 10 Sales by State")
state_sales=(df.groupby("State")["Sales"].sum().sort_values(ascending=False))
print(state_sales.head(10))

print("California Contribution")
california_sales = 457687.6315
total_sales = 2297200.8603
california_contribution=(california_sales/total_sales)*100
print(round(california_contribution,2))

print("\nTop 10 Customer by Sales")
top_customer=(df.groupby("Customer Name")["Sales"].sum().sort_values(ascending=False))
print(top_customer.head(10))

