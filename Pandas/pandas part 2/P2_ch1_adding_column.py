import pandas as pd
data = {
    'Name': ['siyal', 'hisham', 'asim', 'zubair', 'adnan', 'akil', 'amir', 'hazrat'],
    'Age': [20, 19, 18, 18, 20, 21, 20, 22],
    'address' : ['Peshawar', 'Peshawar', 'Lahore', 'Karachi', 'Islamabad', 'Rawalpindi', 'Faisalabad', 'Lahore'],
    'Salary' : [90000, 40000, 30000, 20000, 60000, 70000, 80000, 40000],
    'Performance score' : [90, 80, 70, 60, 50, 40, 30, 20]
}
df = pd.DataFrame(data)
print("two methoda to add new column in dataframe")
print("Method 1: Using assignment operator.")
print("syntax: df['new_column_name'] = value")
df['Department'] = ['IT', 'HR', 'Finance', 'Marketing', 'IT', 'HR', 'Finance', 'Marketing'] 
df['Bonus'] = df['Salary'] * 0.1
print(df)

print("Method 2: Using insert() method.")
print("syntax: df.insert(loc, column, value)")
df.insert(2, 'City', ['Peshawar', 'Peshawar', 'Lahore', 'Karachi', 'Islamabad', 'Rawalpindi', 'Faisalabad', 'Lahore'])
print(df)
