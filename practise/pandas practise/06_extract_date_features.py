'''
Convert Date string column to datetime; extract year and month.
Pseudocode:
1. SET df['Date'] = pd.to_datetime(df['Date'])
2. SET df['Year'] = df['Date'].dt.year
3. SET df['Month'] = df['Date'].dt.month
4. PRINT df.head()
'''
import pandas as pd 
df = pd.read_csv('data.csv')
df['Date']=pd.to_datetime(df['Date'])
df['Year']=df['Date'].dt.year
df['Month']=df['Date'].dt.month
print(df.head())