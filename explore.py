import os
import pandas as pd

# ---------------- EXERCISE 1: Load it ----------------
print("=== Exercise 1: Load it ===")
df = pd.read_csv('data/retail_sales.csv')
print(df.head())
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
print(df.dtypes)

# ---------------- EXERCISE 2: Filter by region ----------------
print("\n=== Exercise 2: Filter by region ===")
south = df[df['region'] == 'South']
print("South rows:", len(south))
print(south.head())

# ---------------- EXERCISE 3: Top 5 by revenue ----------------
print("\n=== Exercise 3: Top 5 by revenue ===")
top5 = df.sort_values('revenue', ascending=False).head(5)
print(top5)
# Note: the index values are NOT 0-4 because we didn't reset the index.

# ---------------- EXERCISE 4: Two-condition filter ----------------
print("\n=== Exercise 4: Two-condition filter ===")
big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]
print("South AND revenue > 1000:", len(big_south))
print(big_south.head())

# ---------------- EXERCISE 5: A new column ----------------
print("\n=== Exercise 5: A new column ===")
df['per_unit'] = df['revenue'] / df['quantity']
print(df.head())
print("Mean per-unit price:", df['per_unit'].mean())

# ---------------- EXERCISE 6: Unique values ----------------
print("\n=== Exercise 6: Unique values ===")
print(df['region'].unique())
print(df['region'].value_counts(dropna=False))  # dropna=False also shows nulls

# ---------------- EXERCISE 7: Select columns ----------------
print("\n=== Exercise 7: Select columns ===")
subset = df[['region', 'product', 'revenue']]
print("Subset shape:", subset.shape)

# ---------------- EXERCISE 8: Save ----------------
print("\n=== Exercise 8: Save ===")
df.to_csv('data/explored.csv', index=False)
print("File exists:", os.path.exists('data/explored.csv'))
