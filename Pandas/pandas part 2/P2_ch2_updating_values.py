import pandas as pd
data = {
    'Name': ['siyal', 'hisham', 'asim', 'zubair', 'adnan', 'akil', 'amir', 'hazrat'],
    'Age': [20, 19, 18, 18, 20, 21, 20, 22],
    'address' : ['Peshawar', 'Peshawar', 'Lahore', 'Karachi', 'Islamabad', 'Rawalpindi', 'Faisalabad', 'Lahore'],
    'Salary' : [90000, 40000, 30000, 20000, 60000, 70000, 80000, 40000],
    'Performance score' : [90, 80, 70, 60, 50, 40, 30, 20]
}
df = pd.DataFrame(data) 
print("before updating values in dataframe")
print(df)

print(".loc[] method is used to update values in dataframe")
print("syntax: df.loc[row_index, column_name] = new_value")
df.loc[0, 'Salary'] = 100000
print("after updating values in dataframe")
print(df)

print("iloc[] method is used to update values in dataframe")
print("syntax: df.iloc[row_index, column_index] = new_value")
df.iloc[0, 3] = 100000  # Updating the Salary column (index 3) of the first row (index 0)
print("after updating values in dataframe")
print(df)

print("at once updating values in dataframe")
print("removing 5% from all the values in Salary column for pension")
df['Salary'] = df['Salary'] * 0.95
print("after updating values in dataframe")
print(df)