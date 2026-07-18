# Q5. Label rows as 'Missing' or 'Complete' using np.where based on NaNs.
#
# Pseudocode:
# 1. SET has_nan = df.isnull().any(axis=1)
# 2. SET df['Status'] = np.where(has_nan, 'Missing', 'Complete')
# 3. PRINT df

import numpy as np
import pandas as pd

# CREATE df with some missing values
df = pd.DataFrame({
    'A': [1, 2, np.nan, 4, 5],
    'B': [np.nan, 2, 3, 4, 5],
    'C': [1, 2, 3, 4, 5]
})

has_nan = df.isnull().any(axis=1)
df['Status'] = np.where(has_nan, 'Missing', 'Complete')

print(df)
