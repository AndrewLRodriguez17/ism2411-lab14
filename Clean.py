# Lab 14
# Exercise 1
import pandas as pd

df = pd.read_csv('messy_sales.csv')

df.info()

print(df.isnull().sum())

# Exercise 2

df.columns = df.columns.str.lower().str.replace(' ', '_')
print(df.columns.tolist())

# Exercise 3

print("Shape before cleaning:", df.shape)

df = df.dropna(subset=["order_id", "order_date"])

numeric_columns = df.select_dtypes(include="number").columns

for columns in numeric_columns:
    df[columns] = df[columns].fillna(df[columns].mean())

print("Shape after cleaning:", df.shape)
print(df.isnull().sum())

# Exercise 4

df['order_date'] = pd.to_datetime(
    df['order_date'], format="mixed", errors='coerce')

print("Datas converted to NaT:", df['order_date'].isna().sum())

df["unit_price"] = (
    df["unit_price"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)
df["unit_price"] = df["unit_price"].astype(float)
df['quantity_sold'] = df['quantity_sold'].astype(int)

df["revenue"] = (
    df["unit_price"] * df["quantity_sold"]
).round(2)

print(df.dtypes)

# Exercise 5
print("Duplicate rows:", df.duplicated().sum())
df = df.drop_duplicates()
print("Shape after removing duplicates:", df.shape)

# Exercise 6
print(df.describe())

df = df[df["quantity_sold"] != 9999]
print("Shape after removing placeholder rows:", df.shape)

# Exercise 7
df.to_csv("clean_sales.csv", index=False)
df_check = pd.read_csv("clean_sales.csv")
df_check.info()
df_check = pd.read_csv(
    "clean_sales.csv",
    parse_dates=["order_date"]
)
df_check.info()