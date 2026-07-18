import pandas as pd
# head and tail methods are used to view the first few and last few rows of a DataFrame, respectively.
df = pd.read_csv('employes.csv')
print("Display the first 5 rows")
print(df.head())  # View the first 5 rows
print("Display the last 5 rows")
print(df.tail())  # View the last 5 rows

print("Display the first 10 rows")
print(df.head(10))  # View the first 10 rows
print("Display the last 10 rows")
print(df.tail(10))  # View the last 10 rows
