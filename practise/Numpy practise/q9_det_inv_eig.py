# Q9. Compute determinant, inverse, eigenvalues of a square matrix;
#     confirm M @ inverse ~= identity.
#
# Pseudocode:
# 1. SET M = np.random.rand(3, 3)
# 2. SET det = np.linalg.det(M)
# 3. SET inv = np.linalg.inv(M)
# 4. SET eigenvalues, eigenvectors = np.linalg.eig(M)
# 5. SET check = M @ inv
# 6. PRINT det, inv, eigenvalues
# 7. PRINT check   # approximately the identity matrix

import numpy as np

M = np.random.rand(3, 3)
det = np.linalg.det(M)
inv = np.linalg.inv(M)
eigenvalues, eigenvectors = np.linalg.eig(M)
check = M @ inv

print(det, inv, eigenvalues)
print(check)  # approximately the identity matrix
