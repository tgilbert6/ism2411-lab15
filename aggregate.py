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

