'''
Select rows where age > 30; show only First Name, gender and age columns.
Pseudocode:
1. READ DataFrame df with Name and Score columns
2. SET filtered = df[df['Age'] > 30]
3. SET result = filtered[['First Name', 'Gender', 'Age']]
4. PRINT result
'''
import pandas as pd
# selecting and printing only three columns of the data frame
df = pd.read_csv('data.csv')
print(df.head())
filtered = df[df['Age']> 29]
result = filtered[['First Name', 'Gender', 'Age']]
print(result)

print(f"name of the columns of data frame \n{df.columns}")