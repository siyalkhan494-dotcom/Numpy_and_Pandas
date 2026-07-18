'''
. Total sales per region using groupby, sorted descending.
Pseudocode:
1. READ or CREATE df with Region, Product, Sales columns
2. SET grouped = df.groupby('Region')['Sales'].sum()
3. SET sorted_result = grouped.sort_values(ascending=False)
4. PRINT sorted_result
'''
import pandas as pd
data = {
    'Region': ['Punjab', 'Sindh', 'KPK', 'Balochistan', 'Punjab', 'Sindh', 'KPK', 'Balochistan'],
    'Product': ['Basmati Rice', 'Cotton Fabric', 'Pine Nuts', 'Chromite', 'Wheat', 'Mangoes', 'Tobacco', 'Dates'],
    'Sales': [450000, 320000, 150000, 280000, 600000, 210000, 130000, 95000]
}
df = pd.DataFrame(data)
print(df)

grouped = df.groupby('Region')['Sales'].sum()
sorted= grouped.sort_values(ascending=True)
print(sorted)
