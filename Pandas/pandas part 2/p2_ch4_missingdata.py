# NaN (not a number) values are used to represent missing data in pandas.
# You can handle missing data in various ways, such as removing or filling them.
# None(for object data type)

# isnull() function is used to detect missing values in a DataFrame or Series. 
# true means value is missing and false means value is present.

import pandas as pd
data = {
    'Name': ['siyal', 'hisham', 'asim', 'zubair', 'adnan', 'akil', 'amir', 'hazrat', None],
    'Age': [20, 19, 18, 18, 20, 21, 20, 22, None],
    'address' : ['Peshawar', 'Peshawar', 'Lahore', 'Karachi', 'Islamabad', 'Rawalpindi', 'Faisalabad', 'Lahore', None],
    'Salary' : [90000, 40000, 30000, 20000, 60000, 70000, 80000, 40000, None],
    'Performance score' : [90, 80, 70, 60, 50, 40, 30, 20, None]
}
df = pd.DataFrame(data)
print(df)
print("\nMissing values in each column:")
print(df.isnull())

# isnull().sum() 
print("\nTotal missing values in each column:")
print(df.isnull().sum())