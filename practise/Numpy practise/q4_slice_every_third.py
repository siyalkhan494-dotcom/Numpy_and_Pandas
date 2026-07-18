# Q4. Create array 1..30; slice every third element.
#
# Pseudocode:
# 1. SET arr = np.arange(1, 31)
# 2. SET every_third = arr[::3]
# 3. PRINT every_third

import numpy as np

arr = np.arange(1, 31)
every_third = arr[::3]
print(every_third)
