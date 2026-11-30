# Self Assessment Questions
# Q1: A boolean filter asks a True or False question about every row, like "is the region South?", and only keeps the rows where the answer is True. It works like the filter dropdown in Excel, except I write the condition in code.
# Q2: df["revenue"] with one set of brackets gives me a Series, which is just that one column of values. df[["revenue"]] with two sets of brackets gives me a DataFrame that happens to have one column, because I'm passing a list of column names. It matters when the next step needs a table, like picking more than one column or saving it with to_csv, but for math like .mean() a Series works fine.
# Q3: The biggest reason is that every step is written down in the script, so I can run the whole analysis again on next month's file in seconds and get the same result. In Excel the steps are clicks that aren't saved anywhere, so I would have to redo them by hand and hope I don't miss one.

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
