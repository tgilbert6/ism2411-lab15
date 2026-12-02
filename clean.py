# Self Reflection -------
#
# 1) Dropping is the most ambiguous to me, because filling data only changes one cell but dropping removes a whole row. Flagging does not do anything to the data, so its not as
# destructive as the other two. I would want a lot of additional information to make that call, such as the context or why, because removing data without
# a trace can weaken the validity of the rest of the data.
#
# 2) I think anyone who did not read the original dataset would understand my comments/code, because I only looked over the data setmyself a few times
# and I was able to figure it out. It is all pretty self explanatory; empty cells should be removed, column titles should be in lowercase and underscores for easier and safer
# data processing, etc.
#
# 3) The most important thing I noticed about the dataset that I did not expect was that there were placeholder values in certain columns, such as the 9999 quantity sold. I was expecting
# missing cells, but placeholder values make it a bit more difficult because it is not as detectable because it could pass as a regular value.
#
# ------------------------ 

import pandas as pd

# Exercise 1
print("\n--- Exercise 1 ---\n")

with open ("data/messy_sales.csv") as csv:
    df = pd.read_csv(csv)
    df.info()
    print(df.isnull().sum())
# Three data quality issues that I can see are:
# 1) Order Dates should be in data format, not strings
# 2) Unit Price should be float, not str
# 3) Quantity sold should be int, not float
#


# Exercise 2
print("\n--- Exercise 2 ---\n")

df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns)



# Exercise 3
print("\n--- Exercise 3 ---\n")

print(f"Shape before drops: {df.shape}")

df = df.dropna(subset=["order_id", "order_date"])
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

print(f"Shape after drops: {df.shape}")

print(df.isnull().sum())

# Exercise 4
print("\n--- Exercise 4 ---\n")

df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print(f"Bad dates: {df['order_date'].isnull().sum()}")

df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False)
df["unit_price"] = df["unit_price"].str.replace(",", "", regex=False)
df["unit_price"] = df["unit_price"].astype(float)
df["quantity_sold"] = df["quantity_sold"].astype(int)
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print(df.dtypes)

# Exercise 5
print("\n--- Exercise 5 ---\n")

print(f"Duplicate rows before drop: {df.duplicated().sum()}")
df = df.drop_duplicates()
print(f"Shape after drops: {df.shape}")

# Exercise 6
print("\n--- Exercise 6 ---\n")

print(df.describe())
#
# One statistic that looks suspicious is the minimum unit price, which is -$1774.99. The minimum should be greater than 0. A business explanation could be that the company had to
# recall a product and issue refunds, which would result in a negative unit price.
#
# Another statistic that looks suspicious is the maximum unit price, which is $1898. The 75th percentile for unit price is $147.99, which makes it very unlikely that the
# maximum unit price is $1898. A business explanation could be that when the data was entered, a decimal point could have been mistakenly removed. $18.98 makes much more sense as a price.

df = df[df["quantity_sold"] != 9999]

# I removed the row with a quantity sold of 9999 because it was added as a placeholder. The second highest quantity sold was 30, which makes it very likely that 9999
# was added as a placeholder and not removed. So, I removed the row to ensure the statistics are accurate.

print(f"\nDescription after quantity placeholder removed: \n{df.describe()}")

# Exercise 7
print("\n--- Exercise 7 ---\n")

df.to_csv("data/clean_sales.csv", index=False)
print("Cleaned data saved to data/clean_sales.csv")

pd.read_csv("data/clean_sales.csv").info()

pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"]).info()