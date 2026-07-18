# Handling Missing Values in Pandas 
# 1 removing missing values      df.dropna(axis=0, inplace=True) is used to remove missing values from a DataFrame or Series.
# 2 filling missing values       df.fillna() is used to fill missing values in a DataFrame or Series with a specified value or method. 


import pandas as pd
from sympy import true
data = {    
    'Name': ['siyal', 'hisham', 'asim', 'zubair', 'adnan', 'akil', 'amir', 'hazrat', None],
    'Age': [20, 19, 18, 18, 20, 21, 20, 22, None],
    'address' : ['Peshawar', 'Peshawar', 'Lahore', 'Karachi', 'Islamabad', 'Rawalpindi', 'Faisalabad', 'Lahore', None],
    'Salary' : [90000, 40000, 30000, 20000, 60000, 70000, 80000, 40000, None],
    'Performance score' : [90, 80, 70, 60, 50, 40, 30, 20, None]
}
df = pd.DataFrame(data)
print(df)
print("\nRemoving missing values using dropna() method:")
rem_val = df.dropna()
print(rem_val)

print("\nFilling missing values using fillna() method:")
fill_val = df.fillna(0)
print(fill_val)

