# Q4. Generate 50 clipped-normal exam scores; count students above one std from mean.
#
# Pseudocode:
# 1. SET scores = np.random.normal(loc=70, scale=12, size=50)
# 2. SET scores = np.clip(scores, 0, 100)
# 3. SET df = pd.DataFrame({'Score': scores})
# 4. SET mean_val = df['Score'].mean()
# 5. SET std_val = df['Score'].std()
# 6. SET above_one_std = df[df['Score'] > mean_val + std_val]
# 7. PRINT len(above_one_std)

import numpy as np
import pandas as pd

scores = np.random.normal(loc=70, scale=12, size=50)
scores = np.clip(scores, 0, 100)
df = pd.DataFrame({'Score': scores})

mean_val = df['Score'].mean()
std_val = df['Score'].std()
above_one_std = df[df['Score'] > mean_val + std_val]

print(len(above_one_std))
