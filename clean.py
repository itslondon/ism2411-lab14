# Self Assessment: The drop feels the most ambiguous because deleting data could remove useful information. I would want to know why the information is missing before removing it.
#I would make sure my comments explain why I filled missing values, dropped rows, and kept negative revenues so someone else could understand my decisions.
# I was surprised that some revenues were negative because they came from customer returns.

# Exercise 1: Inspect



import pandas as pd

df = pd.read_csv("data/messy_sales.csv")

df.info()

print(df.isnull().sum())



# Exercise 2: Standardize column names


df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns)

# Exercise 3: Handle missing values

print("Identify missing values:", df.shape)
df = df.fillna(df.mean(numeric_only=True))
df = df.dropna(subset=["order_id", "order_date"])
print("After handling missing values:", df.shape)

# Exercise 4: Fix Types

df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print("Invalid dates:", df["order_date"].isna().sum())
df["unit_price"] = df["unit_price"].str.replace("$", "").str.replace(",", "").astype(float)
df["quantity_sold"] = df["quantity_sold"].astype(int)
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)
print(df.dtypes)

# Exercise 5: Check Duplicates


print("Duplicates:", df.duplicated().sum())
# Remove duplicates
df = df.drop_duplicates()

# Print updated shape
print("Shape after removing duplicates:", df.shape)


# Exercise 6: Describe
print(df.describe())
# Remove rows with exact same placeholder quantities
df = df[df["quantity_sold"] != 9999]
# I keep Negative revenues because they represent real life customer returns.
print("Shape after removing placeholders:", df.shape)

# Exercise 7: Save

df.to_csv("data/clean_sales.csv", index=False)
cleaned_df = pd.read_csv("data/clean_sales.csv")
cleaned_df.info()


cleaned_df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
cleaned_df.info()
print(df.shape)
