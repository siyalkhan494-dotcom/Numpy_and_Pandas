# Q2. Create a 4x4 identity matrix and a 4x4 array of random ints 1-20.
#
# Pseudocode:
# 1. SET identity = np.eye(4)
# 2. SET random_matrix = np.random.randint(1, 21, size=(4, 4))
# 3. PRINT identity
# 4. PRINT random_matrix

import numpy as np

identity = np.eye(4)
random_matrix = np.random.randint(1, 21, size=(4, 4))

print(identity)
print(random_matrix)
