import pandas as pd
sales = pd.DataFrame({    
	"Order": ["O01", "O02", "O03", "O04","O05""O06""O07,"O08" "May", "Jun"],    
	"sales_k": [80, 85, 82, 95, 110, 130]
})
# Calculate average sales
average = sales["sales_k"].mean()
# Find the highest sales value
highest_sales = sales["sales_k"].max()
# Find the row index of the highest sales
highest_index = sales["sales_k"].idxmax()
# Find the corresponding month
highest_month = sales.loc[highest_index, "month"]
# Display results
print("Average sales ($k):", average)
print("Highest sales ($k):", highest_sales)
print("Highest-sales month:", highest_month)
