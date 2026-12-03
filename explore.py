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