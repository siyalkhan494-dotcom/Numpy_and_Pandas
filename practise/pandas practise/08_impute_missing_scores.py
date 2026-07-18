'''
Fill missing Score values with column mean; verify no NaNs remain.
Pseudocode:
1. SET mean_score = df['Score'].mean()
2. SET df['Score'] = df['Score'].fillna(mean_score)
3. SET remaining_nans = df['Score'].isnull().sum()
4. PRINT remaining_nans # should be 0
'''
import pandas as pd
df = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Score': [85, None, 90, None]
})
mean_score = df['Score'].mean()
df['Score'] = df['Score'].fillna(mean_score)
remaining_nans = df['Score'].isnull().sum()
print(remaining_nans)
print(df)