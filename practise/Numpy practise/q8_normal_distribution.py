# Q8. Generate 1000 normal(50,10) samples; verify sample mean/std close to expected.
#
# Pseudocode:
# 1. SET samples = np.random.normal(loc=50, scale=10, size=1000)
# 2. SET sample_mean = samples.mean()
# 3. SET sample_std = samples.std()
# 4. PRINT sample_mean   # should be close to 50
# 5. PRINT sample_std    # should be close to 10

import numpy as np

samples = np.random.normal(loc=50, scale=10, size=1000)
sample_mean = samples.mean()
sample_std = samples.std()

print(sample_mean)  # should be close to 50
print(sample_std)   # should be close to 10
