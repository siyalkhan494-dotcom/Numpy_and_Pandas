# Q9. Standardize Amount column into z-scores using NumPy; flag |z| > 3 as anomaly.
#
# Pseudocode:
# 1. SET mean_val = df['Amount'].mean()
# 2. SET std_val = df['Amount'].std()
# 3. SET df['z_score'] = (df['Amount'] - mean_val) / std_val
# 4. SET df['Anomaly'] = np.abs(df['z_score']) > 3
# 5. PRINT df[df['Anomaly']]

import numpy as np
import pandas as pd

# CREATE df with an 'Amount' column (includes a few anomalies)
amounts = np.concatenate([np.random.normal(100, 15, 200), [1000, -800, 900]])
df = pd.DataFrame({'Amount': amounts})

mean_val = df['Amount'].mean()
std_val = df['Amount'].std()
df['z_score'] = (df['Amount'] - mean_val) / std_val
df['Anomaly'] = np.abs(df['z_score']) > 3

print(df[df['Anomaly']])
