# Q10. Vectorized pairwise Euclidean distance for 100 2D points (no loops).
#
# Pseudocode:
# 1. SET points = np.random.rand(100, 2)
# 2. SET diff = points[:, None, :] - points[None, :, :]   # shape (100,100,2)
# 3. SET sq_dist = np.sum(diff ** 2, axis=-1)
# 4. SET dist_matrix = np.sqrt(sq_dist)                   # shape (100,100)
# 5. PRINT dist_matrix

import numpy as np

points = np.random.rand(100, 2)
diff = points[:, None, :] - points[None, :, :]  # shape (100,100,2)
sq_dist = np.sum(diff ** 2, axis=-1)
dist_matrix = np.sqrt(sq_dist)  # shape (100,100)

print(dist_matrix)
