# Q1. Create 1D array 10..50; reshape into 5x8 array.
#
# Pseudocode:
# 1. IMPORT numpy as np
# 2. SET arr = np.arange(10, 50)  # adjust length to 40 for exact 5x8
# 3. SET reshaped = arr.reshape(5, 8)
# 4. PRINT reshaped

import numpy as np

arr = np.arange(10, 50)  # 40 elements: 10..49
reshaped = arr.reshape(5, 8)
print(reshaped)
