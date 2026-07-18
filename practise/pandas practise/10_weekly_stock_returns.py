'''
Resample daily stock prices to weekly average close; compute week-over-week percent change.
Pseudocode:
1. SET df.index = pd.to_datetime(df['Date'])
2. SET weekly = df['Close'].resample('W').mean()
3. SET pct_change = weekly.pct_change()
4. PRINT weekly
5. PRINT pct_change
'''
import pandas as pd
# Sample daily stock prices DataFrame
df = pd.DataFrame({
    'Date': ['2023-01-01', '2023-01-02', '2023-01-03', '2023-01-04', '2023-01-05'],
    'Close': [100, 105, 102, 108, 110]
})
df.index = pd.to_datetime(df['Date'])
weekly = df['Close'].resample('W').mean()
pct_change = weekly.pct_change()
print(weekly)
print(pct_change)