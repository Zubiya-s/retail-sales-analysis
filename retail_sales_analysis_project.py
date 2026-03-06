import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt

os.makedirs("data", exist_ok=True)
os.makedirs("output/charts", exist_ok=True)

np.random.seed(42)

regions = ["North","South","East","West"]
categories = ["Electronics","Furniture","Office Supplies","Home Decor"]

rows = []

for i in range(5000):

    order_id = f"ORD{i}"
    region = np.random.choice(regions)
    category = np.random.choice(categories)

    quantity = np.random.randint(1,10)
    unit_price = np.random.randint(20,500)
    discount = np.random.choice([0,0.05,0.1,0.15])

    sales = quantity * unit_price * (1-discount)
    profit = sales * np.random.uniform(0.1,0.3)

    rows.append([
        order_id,
        region,
        category,
        quantity,
        unit_price,
        discount,
        sales,
        profit
    ])

df = pd.DataFrame(rows,columns=[
    "Order_ID",
    "Region",
    "Category",
    "Quantity",
    "Unit_Price",
    "Discount",
    "Sales",
    "Profit"
])

df.to_csv("data/retail_sales_data.csv",index=False)

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order_ID"].nunique()

print("Total Sales:",total_sales)
print("Total Profit:",total_profit)
print("Total Orders:",total_orders)

region_sales = df.groupby("Region")["Sales"].sum()
region_sales.to_csv("output/region_sales.csv")

category_sales = df.groupby("Category")["Sales"].sum()
category_sales.to_csv("output/category_sales.csv")

plt.figure()
region_sales.plot(kind="bar")
plt.title("Sales by Region")
plt.savefig("output/charts/sales_by_region.png")

plt.figure()
category_sales.plot(kind="bar")
plt.title("Sales by Category")
plt.savefig("output/charts/sales_by_category.png")

print("Project Completed Successfully")