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

df_sorted_name = df.sort_values(by='Name', ascending=True)
print('Sorted By Name')
print(df_sorted_name)

df_sorted_age = df.sort_values(by='Age', ascending=True)
print('Sorted By Age')
print(df_sorted_age)

df_sorted_salary = df.sort_values(by='Salary', ascending=False) # False is for descending
print('Sorted By Salary')
print(df_sorted_salary)

