# Q3. Find min, max, mean, std of 20 random numbers without loops.
#
# Pseudocode:
# 1. SET arr = np.random.rand(20)
# 2. SET minimum = arr.min()
# 3. SET maximum = arr.max()
# 4. SET mean_val = arr.mean()
# 5. SET std_val = arr.std()
# 6. PRINT minimum, maximum, mean_val, std_val

import numpy as np

arr = np.random.rand(20)
minimum = arr.min()
maximum = arr.max()
mean_val = arr.mean()
std_val = arr.std()

print(minimum, maximum, mean_val, std_val)
