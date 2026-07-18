'''
Pivot table: average salary per department; rank departments by average salary.
Pseudocode:
1. SET pivot = pd.pivot_table(df, values='Salary', index='Department', aggfunc='mean')
2. SET pivot['Rank'] = pivot['Salary'].rank(ascending=False)
3. SORT pivot BY 'Rank'
4. PRINT pivot
'''
import pandas as pd
df = pd.DataFrame({
    'Department': ['HR', 'IT', 'Finance', 'IT', 'HR'],
    'Salary': [50000, 80000, 60000, 90000, 55000]
})
pivot = pd.pivot_table(df, values='Salary', index='Department', aggfunc='mean')
pivot['Rank'] = pivot['Salary'].rank(ascending=False)
pivot = pivot.sort_values('Rank')
print(pivot)