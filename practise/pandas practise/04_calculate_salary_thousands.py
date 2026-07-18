'''
Add a column Salary_in_thousands = Salary / 1000.
Pseudocode:
1. READ or CREATE df with Salary column
2. SET df['Salary_in_thousands'] = df['Salary'] / 1000
3. PRINT df.head()
'''
import pandas as pd
data = {
    'Name': ['siyal', 'hisham', 'asim', 'zubair', 'adnan', 'akil', 'amir', 'hazrat'],
    'Age': [20, 19, 18, 18, 20, 21, 20, 22],
    'address' : ['Peshawar', 'Peshawar', 'Lahore', 'Karachi', 'Islamabad', 'Rawalpindi', 'Faisalabad', 'Lahore'],
    'Salary' : [90000, 40000, 30000, 20000, 60000, 70000, 80000, 40000],
    'Performance score' : [90, 80, 70, 60, 50, 40, 30, 20]
}
df = pd.DataFrame(data)
df['Salary_in_thousands'] = df['Salary'] / 1000
print(df.head())