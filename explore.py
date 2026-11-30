import os

import pandas as pd

# --- Exercise 1 ---
df = pd.read_csv('data/retail_sales.csv')

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# --- Exercise 2 ---
south = df[df['region'] == 'South']
print(len(south))
print(south.head())

# --- Exercise 3 ---
top5 = df.sort_values('revenue', ascending=False).head(5)
print(top5)
# The index numbers on the left are the original row numbers, not 0-4,
# because sorting moves the rows but keeps their old index.

# --- Exercise 4 ---
big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]
print(len(big_south))
print(big_south.head())

# --- Exercise 5 ---
df['per_unit'] = df['revenue'] / df['quantity']
print(df.head())
print(df['per_unit'].mean())

# --- Exercise 6 ---
print(df['region'].unique())
print(df['region'].value_counts())
# unique() shows nan because 50 orders have no region,
# but value_counts() leaves those out by default.

# --- Exercise 7 ---
focus = df[['region', 'product', 'revenue']]
print(focus.shape)

# --- Exercise 8 ---
df.to_csv('data/explored.csv', index=False)
print(os.path.exists('data/explored.csv'))

with open('data/explored.csv') as file:
    print(file.readline().strip())
