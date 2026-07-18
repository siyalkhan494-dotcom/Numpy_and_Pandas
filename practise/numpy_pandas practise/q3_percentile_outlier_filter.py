# Q3. Use 1st/99th percentiles (NumPy) to filter outliers from a DataFrame column.
#
# Pseudocode:
# 1. SET low = np.percentile(df['Value'], 1)
# 2. SET high = np.percentile(df['Value'], 99)
# 3. SET filtered = df[(df['Value'] >= low) & (df['Value'] <= high)]
# 4. PRINT filtered

import numpy as np
import pandas as pd

# CREATE df with a 'Value' column (includes some outliers)
df = pd.DataFrame({'Value': np.concatenate([np.random.normal(50, 10, 200), [500, -300]])})

low = np.percentile(df['Value'], 1)
high = np.percentile(df['Value'], 99)
filtered = df[(df['Value'] >= low) & (df['Value'] <= high)]

print(filtered)
