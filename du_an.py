import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.ticker import FuncFormatter

df = pd.read_csv("sales.csv")

print(df.head())
print(df.dtypes)
print(df.isna().sum())

df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")

df["revenue"] = df["quantity"] * df["unit_price"]

print("Số dòng trùng:", df.duplicated().sum())
df = df.drop_duplicates()
print("Số dòng trùng sau khi xóa:", df.duplicated().sum())

sales_by_date = df.groupby("date")["revenue"].sum()

fig, axes = plt.subplots(1, 3, figsize=(15, 5))

sales_by_date.plot(kind="barh", ax=axes[0])
axes[0].set_title("Revenue by Date")

sns.histplot(df["revenue"].dropna(), ax=axes[1])
axes[1].set_title("Revenue Distribution")

sns.boxplot(x=df["revenue"].dropna(), ax=axes[2])
axes[2].set_title("Revenue Boxplot")

plt.tight_layout()
plt.show()