# Q7. Compute correlation matrix between products (rows) across months using
#     np.corrcoef; relabel as DataFrame.
#
# Pseudocode:
# 1. SET arr = df.values          # rows = products, columns = months
# 2. SET corr_matrix = np.corrcoef(arr)
# 3. SET corr_df = pd.DataFrame(corr_matrix, index=df.index, columns=df.index)
# 4. PRINT corr_df

import numpy as np
import pandas as pd

# CREATE df: rows = products, columns = months
months = [f'Month{i}' for i in range(1, 7)]
products = ['ProductA', 'ProductB', 'ProductC', 'ProductD']
df = pd.DataFrame(np.random.randint(50, 500, size=(len(products), len(months))),
                   index=products, columns=months)

arr = df.values  # rows = products, columns = months
corr_matrix = np.corrcoef(arr)
corr_df = pd.DataFrame(corr_matrix, index=df.index, columns=df.index)

print(corr_df)
