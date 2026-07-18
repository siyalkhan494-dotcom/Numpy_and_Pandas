'''
Create a DataFrame from a dictionary with 'Name','Age','City' for 5 people; show shape, columns, dtypes.
Pseudocode:
1. IMPORT pandas as pd
2. DEFINE dictionary data with keys Name, Age, City and 5 values each
3. SET df = pd.DataFrame(data)
4. PRINT df.shape
5. PRINT df.columns
6. PRINT df.dtypes
'''
import pandas as pd 
Data = {
    'Name' : ['ali', 'umar', 'usman', 'ubaid', 'asim'],
    'Age' : [17, 18, 18, 19, 20],
    'City' : ['Peshawar', 'Peshawar', 'Islamabad', 'Mardan', 'Lahour']
}
df = pd.DataFrame(Data)
print(df)
print(f"order of dataframe \n{df.shape}")
print(f"name of the columns of data frame \n{df.columns}")
print(f"data types of the columns \n{df.dtypes}")