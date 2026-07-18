# Q1. Create DataFrame from a 6x3 random int NumPy array; compute column sums via Pandas and NumPy.
#
# Pseudocode:
# 1. SET arr = np.random.randint(0, 100, size=(6, 3))
# 2. SET df = pd.DataFrame(arr, columns=['A', 'B', 'C'])
# 3. SET pandas_sum = df.sum()
# 4. SET numpy_sum = df.values.sum(axis=0)
# 5. PRINT pandas_sum
# 6. PRINT numpy_sum

import numpy as np
import pandas as pd

arr = np.random.randint(0, 100, size=(6, 3))
df = pd.DataFrame(arr, columns=['A', 'B', 'C'])
pandas_sum = df.sum()
numpy_sum = df.values.sum(axis=0)

print(pandas_sum)
print(numpy_sum)
