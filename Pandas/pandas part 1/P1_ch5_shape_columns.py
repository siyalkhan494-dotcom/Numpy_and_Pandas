'''
1.how big is your dataset
2. what are the names of columns in your dataset

shapes and columns = df.shape, df.columns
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
print(f'Shape: {df.shape}')
print(f'Columns: {df.columns}')

