# Interpolation fills missing data by estimating values based on neighboring points.
# methods like linear, polynomial, time and spline can be used for interpolation.
#  df.interpolate(method='linear',axis=0, inplace=True) 

import pandas as pd
data = {
    'Name': ['siyal', 'hisham', 'asim', 'zubair', 'adnan', 'akil', 'amir', 'hazrat', None],
    'Age': [20, 19, 18, 18, None, 21, 20, 22, None],
    'address' : ['Peshawar', 'Peshawar', 'Lahore', 'Karachi', 'Islamabad', 'Rawalpindi', 'Faisalabad', 'Lahore', None],
    'Salary' : [90000, 40000, None, 20000, 60000, 70000, 80000, 40000, None],
    'Performance score' : [90, None, 70, 60, 50, 40, 30, 20, None]
}
df = pd.DataFrame(data)
print(df)
print("\nInterpolating missing values using interpolate() method:")
df['Age'] = df['Age'].interpolate(method='linear')
df['Salary'] = df['Salary'].interpolate(method='linear')
df['Performance score'] = df['Performance score'].interpolate(method='linear')
# df[['Age', 'Salary', 'Performance score']] = df[['Age', 'Salary', 'Performance score']].interpolate(method='linear') # both are same this work same as in above three lines.
print(df)