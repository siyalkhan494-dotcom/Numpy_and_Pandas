'''
Merge customers and orders DataFrames on CustomerID (inner join).
Pseudocode:
1. CREATE df1 with CustomerID, Name
2. CREATE df2 with CustomerID, OrderAmount
3. SET merged = pd.merge(df1, df2, on='CustomerID', how='inner')
4. PRINT merged
'''
import pandas as pd
df1 = pd.DataFrame({
    'CustomerID': [1, 2, 3],
    'Name': ['Alice', 'Bob', 'Charlie']
})
df2 = pd.DataFrame({
    'CustomerID': [1, 2, 3],
    'OrderAmount': [100, 200, 300]
})
merged = pd.merge(df1, df2, on='CustomerID', how='inner')
print(merged)