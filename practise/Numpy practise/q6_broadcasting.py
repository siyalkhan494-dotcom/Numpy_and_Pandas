# Q6. Broadcast a (3,1) array and a (1,4) array to form a (3,4) array.
#
# Pseudocode:
# 1. SET a = np.array([[1],[2],[3]])          # shape (3,1)
# 2. SET b = np.array([[10,20,30,40]])        # shape (1,4)
# 3. SET result = a + b                       # broadcasts to (3,4)
# 4. PRINT result
# 5. NOTE: dimensions of size 1 stretch to match the other array's size

import numpy as np

a = np.array([[1], [2], [3]])          # shape (3,1)
b = np.array([[10, 20, 30, 40]])       # shape (1,4)
result = a + b                         # broadcasts to (3,4)

print(result)
