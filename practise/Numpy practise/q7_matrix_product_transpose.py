# Q7. Compute matrix product of A(3x2) and B(2x4); compute transpose of A.
#
# Pseudocode:
# 1. SET A = np.random.rand(3, 2)
# 2. SET B = np.random.rand(2, 4)
# 3. SET product = A @ B          # or np.dot(A, B)
# 4. SET A_transpose = A.T
# 5. PRINT product
# 6. PRINT A_transpose

import numpy as np

A = np.random.rand(3, 2)
B = np.random.rand(2, 4)
product = A @ B  # or np.dot(A, B)
A_transpose = A.T

print(product)
print(A_transpose)
