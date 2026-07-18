# Q8. Simulate a random walk; store as Series with datetime index; compute max drawdown.
#
# Pseudocode:
# 1. SET steps = np.random.choice([1, -1], size=500)
# 2. SET walk = steps.cumsum()
# 3. SET dates = pd.date_range(start='2024-01-01', periods=500, freq='D')
# 4. SET series = pd.Series(walk, index=dates)
# 5. SET running_max = series.cummax()
# 6. SET drawdown = series - running_max
# 7. SET max_drawdown = drawdown.min()
# 8. PRINT max_drawdown

import numpy as np
import pandas as pd

steps = np.random.choice([1, -1], size=500)
walk = steps.cumsum()
dates = pd.date_range(start='2024-01-01', periods=500, freq='D')
series = pd.Series(walk, index=dates)

running_max = series.cummax()
drawdown = series - running_max
max_drawdown = drawdown.min()

print(max_drawdown)
