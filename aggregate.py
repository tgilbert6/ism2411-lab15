import pandas as pd
import matplotlib.pyplot as plt

# Exercise 1
print("\n--- Exercise 1 --- \n")

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

revenue_by_region = (df.groupby("region")["revenue"].sum().sort_values(ascending=False).reset_index())
#print(revenue_by_region["revenue"])
plt.bar(revenue_by_region["region"], revenue_by_region["revenue"], color="#4cba59")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
print(f"Saved chart to charts/q1_revenue_by_region.png")
plt.show()


# Top region: South, $605,454.95

# Exercise 2
print("\n--- Exercise 2 --- \n")

df['month'] = df['order_date'].dt.month
revenue_by_month = (df.groupby("month")["revenue"].sum().reset_index())
plt.plot(revenue_by_month["month"], revenue_by_month["revenue"], color="#4cba59", marker="o", linewidth=2)
plt.title("Total Revenue by Month")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
print(f"Saved chart to charts/q2_monthly_trend.png")
plt.show()

# Exercise 3
print("\n--- Exercise 3 --- \n")

plt.hist(df["revenue"], bins=20, color="#4cba59")
plt.title("Distribution of Revenue")
plt.xlabel("Revenue ($)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)

print(f"Median Order Size (qty): {df['quantity_sold'].median()}\nMean Order Size (qty): {round(df["quantity_sold"].mean(),2)}")
print(f"\nMedian Order Size (rev): {df['revenue'].median()}\nMean Order Size (rev): {round(df["revenue"].mean(),2)}")

# The distribution is left skewed, with some outliers on the low and high ends. Due to the skewness, I would choose to analyze the median, since it is more resistant to
# outliers compared to means.

plt.show()

# Exercise 4
print("\n --- Exercise 4 --- \n")

# I created a bar chart to show the quantity of products sold in each category. This is an important metric for an analyst to know, because it can determine how resources are allocated for production. For
# example, the chart shows that the category with the highest quantity is Paper, so they should put more resources towards manufacturing paper than electronics to ensure they meet supply requirements.
# Otherwise, they could produce too little paper and lose potential profits, or produce too much of another category and waste money on creating products with little demand.

customers_by_category = df.groupby("product_category")["quantity_sold"].sum().sort_values(ascending=False).reset_index()
plt.figure(figsize=(10, 6))
plt.bar(customers_by_category["product_category"], customers_by_category["quantity_sold"], color="#4cba59")
plt.title("Quantity sold in each category")
plt.xlabel("Category")
plt.ylabel("Quantity Sold")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.show()