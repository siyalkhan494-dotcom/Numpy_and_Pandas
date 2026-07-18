# Q6. Convert categorical Grade column (A-F) to numeric GPA using NumPy mapping.
#
# Pseudocode:
# 1. SET grade_map = {'A':4.0, 'B':3.0, 'C':2.0, 'D':1.0, 'F':0.0}
# 2. SET conditions = [df['Grade']==g for g in grade_map]
# 3. SET choices = list(grade_map.values())
# 4. SET df['GPA'] = np.select(conditions, choices)
# 5. PRINT df.head()

import numpy as np
import pandas as pd

# CREATE df with a 'Grade' column
df = pd.DataFrame({'Grade': np.random.choice(['A', 'B', 'C', 'D', 'F'], size=10)})

grade_map = {'A': 4.0, 'B': 3.0, 'C': 2.0, 'D': 1.0, 'F': 0.0}
conditions = [df['Grade'] == g for g in grade_map]
choices = list(grade_map.values())
df['GPA'] = np.select(conditions, choices)

print(df.head())
