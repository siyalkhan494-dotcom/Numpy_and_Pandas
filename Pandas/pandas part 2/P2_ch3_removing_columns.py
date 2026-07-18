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

print("drop() method is used to remove columns in dataframe")
print("syntax: df.drop(columns=['column_name1'], inplace=True)")
df.drop(columns=['Performance score'], inplace=True)
print("after removing one column in dataframe")
print(df)

print("syntax: df.drop(columns=['column_name1', 'column_name2'], inplace=True)")
df.drop(columns=['address', 'Age'], inplace=True)
print("after removing multiple columns in dataframe")
print(df)