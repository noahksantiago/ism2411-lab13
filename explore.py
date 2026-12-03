import pandas as pd

print("\nExercise 1:")
df = pd.read_csv("data/retail_sales.csv")
print("First 5 rows:")
print(df.head())
print("\nShape:")
print(df.shape)
print("\nColumns:")
print(df.columns.tolist())
print("\nData types:")
print(df.dtypes)

print("\nExercise 2:")
south = df[df["region"] == "South"]
print("Number of South orders:")
print(len(south))
print("\nFirst 5 South orders:")
print(south.head())

print("\nExercise 3:")
top_five = df.sort_values("revenue", ascending=False).head(5)
print(top_five)

print("\nExercise 4:")
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
print("Number of South orders over $1000:")
print(len(big_south))
print("\nFirst 5 qualifying orders:")
print(big_south.head())

print("\nExercise 5:")
df["per_unit"] = df["revenue"] / df["quantity"]
print("DataFrame with per_unit column:")
print(df.head())
print("\nMean per-unit price:")
print(df["per_unit"].mean())

print("\nExercise 6:")
print("Unique regions:")
print(df["region"].unique())
print("\nOrders by region:")
print(df["region"].value_counts())

print("\nExercise 7:")
selected = df[["region", "product", "revenue"]]
print("Selected DataFrame shape:")
print(selected.shape)

print("\nExercise 8:")
df.to_csv("data/explored.csv", index=False)
print("explored.csv saved successfully.")

#1. boolean filter selects rows depending on if they meet a certain condition or not
#2. df["revenue"] returns a one-dimensional Series, while df[["revenue"]] returns a
#two-dimensional DataFrame.
#3. I'd choose pandas because it automates repetititve tasks. Instead of manually
#applying filters and formulas in excel i can run the Python script whenever there is
#new data