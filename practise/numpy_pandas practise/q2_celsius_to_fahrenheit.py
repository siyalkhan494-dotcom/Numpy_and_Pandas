# Q2. Convert Celsius column to Fahrenheit using vectorized formula on a Pandas Series.
#
# Pseudocode:
# 1. READ or CREATE df with 'Celsius' column
# 2. SET df['Fahrenheit'] = df['Celsius'] * 9/5 + 32
# 3. PRINT df.head()

import numpy as np
import pandas as pd

# CREATE df with 'Celsius' column
df = pd.DataFrame({'Celsius': np.random.uniform(-10, 40, size=10)})

df['Fahrenheit'] = df['Celsius'] * 9 / 5 + 32
print(df.head())
