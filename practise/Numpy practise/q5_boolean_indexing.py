# Q5. Replace values > 10 with 0 in a 5x5 array using boolean indexing.
#
# Pseudocode:
# 1. SET arr = np.random.randint(0, 20, size=(5, 5))
# 2. SET arr[arr > 10] = 0
# 3. PRINT arr

import numpy as np

arr = np.random.randint(0, 20, size=(5, 5))
arr[arr > 10] = 0
print(arr)
