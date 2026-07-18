'''
 Load a CSV and count missing values per column.
Pseudocode:
1. SET df = pd.read_csv('file.csv')
2. SET missing_counts = df.isnull().sum()
3. PRINT missing_counts
'''
import pandas as pd
df = pd.read_csv('data.csv')
missing_counts = df.isnull().sum()
print(missing_counts)