import pandas as pd
data = {
    'Name': ['siyal', 'hisham', 'asim', 'zubair', 'adnan', 'akil', 'amir', 'hazrat', None],
    'Age': [20, 19, 18, 18, 18, 21, 20, 22, None],
    'address' : ['Peshawar', 'Peshawar', 'Lahore', 'Karachi', 'Islamabad', 'Rawalpindi', 'Faisalabad', 'Lahore', None],
    'Salary' : [90000, 40000, 30000, 20000, 60000, 70000, 80000, 40000, None],
    'Performance score' : [90, None, 70, 60, 50, 40, 30, 20, None]
}
df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)

grouped = df.groupby(['Age'])['Salary'].sum()
print("Grouped DataFrame by Age with Salary Sum:")
print(grouped)

print("Grouped DataFrame by address")
grouped_address = df.groupby(['address'])['Salary'].sum()
print(grouped_address)

print("Grouping by multiple columns: Age and address")
grouped_multiple = df.groupby(['Age', 'address'])['Salary'].sum()
print(grouped_multiple)