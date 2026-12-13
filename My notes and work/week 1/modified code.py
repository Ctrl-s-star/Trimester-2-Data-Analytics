import pandas as pd

sales = pd.DataFrame({
    "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "sales_k": [80, 85, 82, 95, 110, 130],
    # Replace these example counts with the actual number of products sold each month
    "products_sold": [400, 425, 410, 475, 550, 650]
})

# Calculate average and total sales
average_sales = sales["sales_k"].mean()
total_sales_k = sales["sales_k"].sum()

# Find the highest and lowest sales months
highest_index = sales["sales_k"].idxmax()
lowest_index = sales["sales_k"].idxmin()

highest_sales = sales.loc[highest_index, "sales_k"]
highest_month = sales.loc[highest_index, "month"]
lowest_sales = sales.loc[lowest_index, "sales_k"]
lowest_month = sales.loc[lowest_index, "month"]

# Calculate average sale price per product.
# sales_k is in thousands of dollars, so multiply by 1,000.
sales["average_price_per_product"] = (
    sales["sales_k"] * 1000 / sales["products_sold"]
)

# Display results
print("Average monthly sales ($k):", average_sales)
print("Total sales for 6 months ($k):", total_sales_k)
print("Highest sales ($k):", highest_sales)
print("Highest-sales month:", highest_month)
print("Lowest sales ($k):", lowest_sales)
print("Lowest-sales month:", lowest_month)

print("\nAverage sale price per product by month:")
for _, row in sales.iterrows():
    print(f"{row['month']}: ${row['average_price_per_product']:.2f}")